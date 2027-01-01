"""Runtime rule functions from the project v4 normalizer."""
import argparse
import csv
import difflib
import functools
import hashlib
import html
import json
import os
import random
import re
import sys
from collections import Counter, defaultdict

import v4_resources as R
import v4_review as V
TOKEN_RE = re.compile(r"[^\W\d_]+(?:'[^\W\d_]+)*|\d+(?:[.:,/]\d+)*(?:%|[^\W\d_]+)?|([^\w\s])\1*", re.UNICODE)
WORD_RE = re.compile(r"^[^\W\d_]+(?:'[^\W\d_]+)*$", re.UNICODE)
LAUGH_RE = re.compile(r"^(?:h+a+)+h*$|^(?:h+e+)+h*$|^(?:a*ha){2,}h*$|^l+o+l+$|^(?:x+d+)$")
URDU_PUNCT = {"?": "؟", ",": "،", ".": "۔"}

def tokenize(text):
    return [m.group(0) for m in TOKEN_RE.finditer(text)]


def is_word(t):
    return bool(WORD_RE.match(t))


def detok(parts):
    s = " ".join(p for p in parts if p)
    s = re.sub(r"\s+([.,!?;:%)\]}؟،۔])", r"\1", s)
    s = re.sub(r"([(\[{#@])\s+", r"\1", s)
    return s


def collapse_punct(t):
    """'...' -> '.', '!!!' -> '!' ; other tokens unchanged."""
    return t[0] if len(t) > 1 and not is_word(t) and len(set(t)) == 1 and not t[0].isdigit() else t


@functools.lru_cache(maxsize=500000)
def sim(a, b):
    return difflib.SequenceMatcher(None, a, b).ratio()


def squash(w, n=1):
    return re.sub(r"(.)\1{2,}", lambda m: m.group(1) * n, w)


def key_of(text):
    """case / punctuation / spacing insensitive key used for duplicate and leakage checks"""
    return " ".join(re.findall(r"[^\W_]+", text.lower()))


def skeleton(w):
    """first letter + consonants, doubled letters collapsed: behen / bhn -> bhn"""
    sk = w[0] + re.sub(r"[aeiouy]", "", w[1:])
    return re.sub(r"(.)\1+", r"\1", sk)


def parse_social_map():
    """noisy -> canonical from v4_resources.SOCIAL_MAP_RAW, then the reviewed v4_review.SOCIAL_MAP_2 (wins)"""
    m = {}
    for line in R.SOCIAL_MAP_RAW.strip().splitlines():
        if ":" not in line:
            continue
        canon, vs = line.split(":", 1)
        canon = canon.strip()
        for v in vs.split():
            if "_" not in v and v != canon:
                m[v] = canon
    for item in V.SOCIAL_MAP_2.split():
        v, c = item.split(">")
        m[v] = c.replace("+", " ")
    return m


class Normalizer:
    """Rule + lexicon normalizer used to (re)write gold for real social comments.

    Every decision is labelled (`how`) so that rows can be graded: 'gold' rows contain only tokens whose
    normalization is known (canonical word, curated variant, context rule, English, name, symbol);
    'silver' rows contain at least one word the normalizer does not know (kept as written) or only guessed
    with a fuzzy chat-spelling rule."""

    CTX = set("""main mai mein me may ma mn mei mey men he han ha or the thay bad chor day pay key say both bt gay kia
    kiya kya ta wha yea den lie jan ku ana sara hotai mian per pr ty bar zada kise raah see too mare ata ur""".split())

    def __init__(self, lex, core_freq, names):
        self.lex = lex
        self.english = set(R.ENGLISH_SYN) | set(R.ENGLISH_COMMON) | set(V.ENGLISH_MORE)
        self.names = names | set(V.NAMES_MORE)
        self.curated = parse_social_map()
        self.ok = set(V.SOCIAL_OK.split())
        self.canon = set(lex) | {w for c in self.curated.values() for w in c.split()} | self.ok | set(core_freq)
        # strictly English words (not also common Roman Urdu spellings) for context detection and EN tags
        self.en_only = {w for w in self.english if w not in R.URDU_HOMOGRAPHS and w not in self.curated
                        and w not in self.CTX}
        # fuzzy targets: frequent gold words (templated + Dakshina gold, curated outputs, reviewed social words)
        self.core = Counter(core_freq)
        for c in {w for c in self.curated.values() for w in c.split()} | self.ok:
            self.core[c] += 50
        self.skel = defaultdict(list)
        for c in self.core:
            if c not in self.english:
                self.skel[skeleton(c)].append(c)

    def fuzzy(self, w):
        """Conservative chat-spelling rules -> a frequent gold word, or None."""
        cands = []
        if len(w) >= 3:
            if w.endswith(("ay", "ey")):
                cands.append(w[:-2] + "e")
            elif w.endswith("y") and not w.endswith(("oy", "uy")):
                cands.append(w[:-1] + "e")
            if w.endswith("ain"):
                cands.append(w[:-3] + "ein")
        d = re.sub(r"([^aeiou])\1", r"\1", w)
        if d != w:
            cands.append(d)
        for c in cands:
            if c in self.core and c not in self.en_only:
                return c
        if len(w) >= 2 and not re.search(r"[aeiou]", w[1:]):
            end = {"y": "e", "i": "i", "a": "a", "e": "e"}.get(w[-1])
            opts = [c for c in self.skel.get(skeleton(w), []) if self.core[c] >= 20 and c[0] == w[0]
                    and len(c) <= len(w) + 3 and len(w) >= 0.6 * len(c) and sim(w, c) >= 0.5
                    and (end is None or c.endswith(end))
                    and (end is not None or c[-1] not in "aeiou")]
            if opts:
                best = max(opts, key=lambda c: self.core[c])
                if self.core[best] >= 0.8 * sum(self.core[c] for c in opts):
                    return best
        return None

    # ---------------------------------------------------------------- word lookup (no context)
    def lookup(self, w):
        """-> (norm, how) or None"""
        if w in self.curated:
            return self.curated[w], "curated"
        if w in V.UNCLEAR:
            return None
        if w in R.SPLIT_MAP:
            return R.SPLIT_MAP[w], "split"
        if w in R.KEEP or LAUGH_RE.match(w):
            return w, "keep"
        if w in self.canon:
            return w, "canon"
        if w in self.names:
            return w, "name"
        if w in self.english:
            return w, "english"
        f = self.fuzzy(w)
        if f:
            return f, "fuzzy"
        return None

    def lang_of(self, w, how):
        if how == "english" or w in self.en_only or (w in self.english and w in R.LOANS):
            return "EN"
        if how == "name":
            return "NE"
        return "UR"

    # ---------------------------------------------------------------- context rules
    def _ctx(self, w, prev, nxt, en_ctx, clause_start, prev_tok=None, ne_before=False):
        """Context-dependent words. Returns (norm, ambiguous_flag)."""
        if w in ("main", "mai", "mein", "me", "may", "ma", "mn", "mei", "mey", "men"):
            if w == "may" and nxt in ("allah", "god"):
                return "may", True                        # may allah bless ...
            if w in ("me", "may", "men") and (self._sent_en or prev in R.EN_BEFORE_ME):
                return w, True
            if w == "may" and prev_tok is not None and prev_tok[:1].isdigit():
                return "may", False                       # 9 may (the month)
            if w == "ma" and nxt in ("baap", "ki", "ka", "ke", "ko", "behen", "behin", "bhen", "bhai",
                                     "beti", "bete", "beta", "bache", "bachay", "bacche", "jaan"):
                return "maa", True
            if clause_start or prev in R.CONJ_START:
                return "main", True
            if nxt in ("ne", "nay", "ny", "khud", "hoon", "hun", "hu"):
                return "main", True
            if nxt is not None and (nxt.endswith("unga") or nxt.endswith("ungi") or nxt in ("hoon", "hun", "hu")):
                return "main", True
            return "mein", True
        if w == "he":
            if en_ctx or nxt in ("is", "was", "has", "will", "can", "does", "did", "should", "would", "said", "says")                     or prev in ("is", "was", "did", "does", "can", "will", "would", "should", "has", "have", "and"):
                return "he", True
            if nxt in R.AUX_AFTER_HI or nxt in ("nahi", "nhi", "nh", "ni", "na", "nai"):
                return "hi", True                         # daku he hongy -> daku hi honge
            if nxt is None or nxt in R.NEW_CLAUSE or prev in R.VERB_AUX:
                return "hai", True
            if prev in R.HI_PREV:
                return "hi", True
            if nxt in R.POSSESSIVE:
                return "hai", True                        # yeh he mera ghar -> yeh hai mera ghar
            return "hi", True                             # apas me he ladte -> apas mein hi ladte
        if w in ("han", "ha"):
            if w == "ha" and en_ctx:
                return "ha", True
            if clause_start and w == "han" or (clause_start and nxt in ("ji", "jee", "g", "bhai", "yaar", "yar")):
                return "haan", True
            return ("hain", True) if w == "han" else ("hai", True)
        if w == "or":
            return ("or", True) if en_ctx else ("aur", True)
        if w in ("the", "thay"):
            return "the", en_ctx is False
        if w == "bad":
            if self._sent_en or prev in ("very", "so", "too", "not", "is", "was", "a", "its", "it's", "how") or \
                    nxt in ("luck", "news", "boy", "girl", "day", "time", "behaviour", "habit"):
                return "bad", True
            return "baad", True
        if w == "chor":
            return ("chhor", True) if nxt in R.CHHOR_NEXT else ("chor", True)
        if w in ("day", "pay", "key", "say", "per", "pr", "bar"):
            if en_ctx:
                return w, True
            return {"day": "de", "pay": "pe", "key": "ke", "say": "se", "per": "par", "pr": "par",
                    "bar": "baar"}[w], True
        if w == "both":
            return ("both", True) if en_ctx else ("bohat", True)
        if w == "bt":
            return ("but", True) if en_ctx else ("baat", True)
        if w == "gay":
            return ("gaye", True) if prev in R.GAYE_PREV else ("ge", True)
        if w == "kya":
            if ne_before and not clause_start and (nxt is None or nxt in R.AFTER_KIYA):
                return "kiya", True                       # main ne graduation kya hai -> kiya
            return "kya", False
        if w == "zada":
            return ("zada", True) if prev in ("haram", "haraam", "shah", "nawab", "sahib", "sahab", "peer")                 else ("zyada", True)
        if w == "kise":
            if nxt is None or nxt in R.KAISE_NEXT:
                return "kaise", True                      # kise ho / kise pata -> kaise
            return "kisi", True                           # kise din / kise ne / kise insaan -> kisi
        if w == "raah":
            return ("raah", True) if nxt in ("e", "mein", "main", "par", "pe", "se", "dikhaye", "dikha") else ("raha", True)
        if w == "ur":
            return ("your", True) if en_ctx else ("aur", True)
        if w in ("see", "too"):
            return (w, True) if en_ctx else ({"see": "se", "too": "to"}[w], True)
        if w == "mare":
            if nxt is None or nxt in R.MARE_NEXT or prev in ("mar", "maar", "ko", "goli", "joote", "jootay", "thappar"):
                return "mare", True                       # headshot mare / mare gaye
            return "mere", True                           # mare bhai / mare pas -> mere
        if w == "ata":
            return ("ata", True) if nxt in ("karein", "karen", "kare", "kre", "kren", "kry", "farmaye", "farmay", "farma",
                                            "kiya", "kia", "ki", "kar", "karta", "karte") else ("aata", True)
        if w in ("kia", "kiya"):
            if ne_before and not clause_start and (nxt is None or nxt in R.AFTER_KIYA):
                return "kiya", True
            if clause_start or nxt in ("?", None) or nxt in ("baat", "aap", "ap", "tum", "hum", "yeh", "ye",
                                                            "woh", "wo", "kabhi", "sach"):
                return "kya", True
            return ("kiya", True) if w == "kiya" else ("kya", True)
        if w == "ta":
            return ("ta", True) if en_ctx else ("tha", True)
        if w == "wha":
            if clause_start or prev in ("are", "arey", "aray", "wah", "wha", "waah") or nxt in ("kya", "wha", "wah", "bhai",
                                                                                     "ji", "yaar", "yar"):
                return "wah", True
            return "wahan", True
        if w == "yea":
            return ("yeah", True) if en_ctx else ("yeh", True)
        if w == "den":
            return ("den", True) if en_ctx else ("dein", True)
        if w == "lie":
            return ("lie", True) if en_ctx else ("liye", True)
        if w == "jan":
            return ("jan", True) if en_ctx else ("jaan", True)
        if w == "ku":
            return ("ko", True) if prev not in (None,) and nxt in ("bhi", "pata", "kya", "kuch") else ("kyun", True)
        if w == "ana":
            return "aana", True
        if w == "sara":
            return ("sara", True) if clause_start else ("saara", True)
        if w == "hotai":
            return "hoti", True
        if w == "mian":
            return "mian", True
        if w == "ty":
            return "ty", True
        return w, True

    # ---------------------------------------------------------------- sentence
    def normalize(self, text):
        """-> list of token dicts {noisy, norm, lang, how, ambiguous}"""
        spans = [(m.start(), m.end()) for m in TOKEN_RE.finditer(text)]
        raw = [text[a:b] for a, b in spans]
        low = [t.lower() for t in raw]
        words = [t for t in low if is_word(t)]
        en_n = sum(w in self.en_only for w in words)
        ur_n = sum((w in self.canon or w in self.curated) and w not in self.en_only for w in words)
        sent_en = en_n >= 3 and en_n > 1.5 * ur_n
        self._sent_en = sent_en
        out = []
        for i, (t, w) in enumerate(zip(raw, low)):
            if not is_word(t):
                out.append({"noisy": t, "norm": collapse_punct(t), "lang": "OTH", "how": "symbol",
                            "ambiguous": False})
                continue
            prev = low[i - 1] if i > 0 and is_word(low[i - 1]) else None
            nxt = low[i + 1] if i + 1 < len(low) and is_word(low[i + 1]) else None
            clause_start = i == 0 or bool(re.match(r"^[.,!?;:()\"\-]+$", low[i - 1]))
            en_ctx = sent_en or ((prev in self.en_only) and (nxt in self.en_only or nxt is None)) or \
                (prev is None and nxt in self.en_only and (i + 2 >= len(low) or low[i + 2] in self.en_only))
            if w == "e" and prev is not None and nxt is not None and not en_ctx:
                out.append({"noisy": t, "norm": "e", "lang": "UR", "how": "izafat", "ambiguous": False})
                continue
            if w in self.CTX and w not in self.curated:
                ne_before = any(x in R.NE_WORDS for x in low[max(0, i - 15):i])
                norm, amb = self._ctx(w, prev, nxt, en_ctx, clause_start,
                                      prev_tok=low[i - 1] if i > 0 else None, ne_before=ne_before)
                lang = "EN" if (norm == w and w in self.english and en_ctx) else "UR"
                out.append({"noisy": t, "norm": norm, "lang": lang, "how": "context", "ambiguous": amb})
                continue
            hit = self.lookup(w)
            if hit is None and re.search(r"(.)\1{2,}", w):
                for cand in (squash(w, 1), squash(w, 2), re.sub(r"(.)\1+", r"\1", w)):
                    h = self.lookup(cand)
                    if h:
                        hit = (h[0], "elongation")
                        break
                if hit is None:
                    hit = (squash(w, 1), "elongation-unknown")
            if hit is None:
                out.append({"noisy": t, "norm": w, "lang": "UR", "how": "unknown", "ambiguous": False})
                continue
            norm, how = hit
            out.append({"noisy": t, "norm": norm, "lang": self.lang_of(norm, how), "how": how, "ambiguous": False})
        for o, sp in zip(out, spans):
            o["span"] = sp
        return out


def render(text, toks):
    """Gold text = the input with each token replaced in place (keeps the writer's spacing around symbols).
    Repeated punctuation is collapsed ('...' -> '.') and followed by a space before a word; spaces before
    , . ! ? are removed; deleted tokens (izafat) take one neighbouring space with them."""
    out, pos = [], 0
    for t in toks:
        a, b = t["span"]
        gap = text[pos:a]
        if gap:
            out.append(" " if gap.strip() == "" else gap)
        norm = t["norm"]
        if norm == "" and out and out[-1] == " ":
            out.pop()
        out.append(norm)
        if t["lang"] == "OTH" and len(t["noisy"]) > 1 and len(norm) == 1 and b < len(text) and                 re.match(r"[^\W\d_]", text[b]):
            out.append(" ")
        pos = b
    s = "".join(out)
    s = re.sub(r"\s+([.,!?;:])", r"\1", s)
    return re.sub(r"\s{2,}", " ", s).strip()

