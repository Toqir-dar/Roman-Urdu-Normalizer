# Module 6 — Transliteration to Urdu script

## Why

Most strong Urdu models (Urdu BERT, Urdu sentiment classifiers) are trained on Urdu script, not Roman Urdu.
Module 6 writes the normalized output in Urdu script so that Module 7 can compare sentiment F1 on three inputs:
raw text, normalized Roman Urdu, and Urdu script.

```text
noisy  : mujhy kl ghr jana h please Nawaz
norm   : mujhe kal ghar jana hai please Nawaz      ← Modules 1–5
urdu   : مجھے کل گھر جانا ہے please Nawaz            ← Module 6
```

## What it does

Per token, first match wins:

| step | `how` | example |
|---|---|---|
| punctuation, digits, emoji | `punct` / `symbol` | `.` → `۔`, `,` → `،`, `?` → `؟`; digits and emoji unchanged |
| EN / NE word (Module 4 LID) | `keep_latin` | `please`, `Nawaz` stay in Latin (`latin_policy: keep`, default) |
| ambiguous word, decided by the previous word | `context` | `kaha ke` → کہ, `ali ke` → کے |
| dictionary word | `dict` | `ghar` → گھر |
| known misspelling of a dictionary word | `variant` | `ghr` → گھر (words the normalizer left unchanged) |
| anything else | `model` | character model: `zindabad` → زندباد |
| no char model on disk | `unknown` | word stays in Latin |

With `latin_policy: transliterate`, EN / NE words also go through the dictionary and the model (`lahore` → لاہور).

## Data (training only, nothing from eval)

| resource | what | used for |
|---|---|---|
| Dakshina train sentences (`train.jsonl`, source `dakshina`, 3,146) | every token aligned Roman ↔ Urdu | 7,873 words, `ke` context counts |
| `lexicon_trainsafe.tsv` | v4 canonicals with Urdu spelling, eval-only words removed | 19,290 more words, 77,960 misspelling variants |

The only Roman word with two frequent Urdu spellings is `ke` (کے 87%, کہ 13%). Other cases of two spellings were
alignment noise. Dakshina gold has almost no diacritics, so scoring and training strip diacritics and tatweel, and
map Arabic code points to Urdu ones (ي → ی, ك → ک, ه → ہ) ([`urdu_text.py`](../src/translit/urdu_text.py)).

## Char model

A Transformer encoder-decoder over characters (1.41M parameters: d_model 128, 3 + 3 layers, 4 heads), trained on
27,142 dictionary word pairs, with beam search (5) at inference. It was validated on the 378 Dakshina dev words
missing from the dictionary, which are the words it will really see. CPU training took 48 min for 50 epochs.
Validation word accuracy rose from 16% (epoch 5) to 41% (epochs 45–50). d_model 256 was 2.5× slower per step on
this CPU.

## Results

Dakshina is the only split with real Urdu-script gold. `dev` was used for every decision: the `ke` features, the
variant cut-off and the model checkpoint. `test_real` was run once at the end. Full output:
[`results/translit/`](../results/translit/).

### Word level, gold normalized input and gold language tags

EN/NE are transliterated here, because the gold writes them in Urdu script.

| system (test_real, 394 sentences, 5,958 UR words) | UR word acc | UR CER | `ke` acc | sentence exact |
|---|---:|---:|---:|---:|
| dictionary | 91.22 | 15.50 | 86.59 | 37.56 |
| + context (`ke`) | 91.69 | 15.37 | 96.74 | 38.58 |
| + misspelling variants | 91.69 | 14.02 | 96.74 | 38.83 |
| **+ char model (default)** | **94.78** | **2.69** | 96.74 | 54.06 |
| same, variants seen ≥ 5× in train only | 95.22 | 2.51 | 96.74 | 57.61 |

CER is high without the model because unknown words stay in Latin and count as fully wrong. In the full system,
dictionary words are 99.6% right (5,217 words), `ke` 96.7% (276), words decided by the model 46%
(397, exact match), and misspelling variants 0% (68). On this clean input, "variant" hits are correct words
the dictionary lacks. Many model misses
are one letter: sounds with several letters, such as ت / ط, س / ص / ث and ز / ذ / ض / ظ.

The dev numbers are similar: 94.2 word acc, CER 2.88, `ke` 98.3.

### Sentence level, word error rate against the gold Urdu sentence

| input to Module 6 (test_real) | WER, default | WER, variants ≥ 5× only |
|---|---:|---:|
| gold normalized text | 8.84 | 8.54 |
| noisy → rules normalize (Module 1 + 4 + 5) | **14.44** | 15.67 |
| noisy, no normalization | 15.84 | 17.06 |

On dev, the same three rows are 10.27 / 16.09 / 17.46 (default) and 9.98 / 17.50 / 18.80 (≥ 5×).

### Reading the results

- **Default variant setting:** the default trusts every lexicon variant (`min_variant_train: 0`). On clean input,
  a few correct unseen words are mapped to a different word (`blog` → `baligh`), costing 0.4 points of word
  accuracy. On noisy input, as in the real pipeline, it is 1.2 to 1.4 WER better. The cut-off was chosen on dev.
- **The normalizer helps:** rules normalization lowers transliteration WER by 1.4 points against no
  normalization. Dakshina's noisy side is fairly clean, so the gap should be larger on social text.
- **Upper bound:** perfect normalization would give WER 8.8. The rest of the gap (14.4 → 8.8) is
  normalization error. The LLM backends (`--backend hybrid`) were not run end to end here, because they are slow
  on CPU.

## Known limits

- **No social-text gold:** the 297 `test_social` sentences have Urdu only where the lexicon had a word, so the
  numbers are Dakshina only (formal, Wikipedia-style).
- **Names and English depend on the LID:** with `keep`, a name the LID tags as UR is transliterated, so
  `Imran khan` → `Imran خان`.
- **Compound words:** a compound the dictionary lacks can lose a letter (`zindabad` → `زندباد`, should be
  `زندہ باد`).
- **Writer's word splitting:** words written joined or split the writer's way (`usne` → `اسنے`; Dakshina often
  writes `اس نے`) are kept as normalized.

## Try it

```bash
python scripts/train_translit.py              # dictionary + char model (≈ 50 min CPU)
python scripts/train_translit.py --dict-only  # dictionary only (seconds)
python scripts/eval_translit.py               # dev + test_real tables
python scripts/infer_normalize.py "mujhy kl ghr jana h please Nawaz" --backend rules
```

```python
from src.translit import Transliterator

tr = Transliterator.from_config()
tr.transliterate("mujhe kal ghar jana hai please")["urdu_text"]   # 'مجھے کل گھر جانا ہے please'
```

The dictionary is kept in git (`data/translit/dictionary.json`). The char model goes to
`adapters/translit_char/` (gitignored, 5.7 MB). Without the model, the pipeline still runs, and unknown words stay
in Latin (stage `translit:urdu(dict-only)`).

Config: `translit:` in [`configs/default.yaml`](../configs/default.yaml).
Code: [`src/translit/`](../src/translit/).
