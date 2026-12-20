import { useEffect, useLayoutEffect, useRef, useState } from "react";
import { Link } from "react-router-dom";
import {
  AnimatePresence,
  motion,
  useMotionValueEvent,
  useReducedMotion,
  useScroll,
  useSpring,
  useTransform,
} from "framer-motion";
import { api } from "../api.js";
import {
  CountUp,
  EASE,
  Magnetic,
  Marquee,
  Reveal,
  Scramble,
  SplitText,
  Stagger,
  TiltCard,
  itemVariants,
} from "../motion/primitives.jsx";

const DEFAULT_PAIRS = [
  ["sahi bt h", "sahi baat hai"],
  ["mujhy kl ghr jana h", "mujhe kal ghar jana hai"],
  ["bht acha laga", "bohat acha laga"],
  ["kia hal h yar", "kya haal hai yaar"],
];

const CAPABILITIES = [
  {
    title: "Spell repair",
    copy: "Turns chat spelling into one stable Roman Urdu form. mujhy kl ghr jana h becomes mujhe kal ghar jana hai.",
    demo: ["mujhy", "mujhe"],
  },
  {
    title: "Language guard",
    copy: "English words and names stay as written. please, movie, and Nawaz are not rewritten.",
    demo: ["Nawaz", "Nawaz"],
  },
  {
    title: "Hold when unsure",
    copy: "If a change looks risky, the original spelling stays. The sentence is never forced.",
    demo: ["wse", "wse"],
  },
  {
    title: "Fine-tuned rewrite",
    copy: "A frozen rewrite model handles spellings the dictionary misses, then the guard and hold steps clean the rest.",
    demo: ["zeli", "zaili"],
  },
];

/* One sentence walked through the pipeline in the pinned story. */
const STORY = [
  { typed: "mujhy", clean: "mujhe", lang: "UR", conf: 0.94 },
  { typed: "kl", clean: "kal", lang: "UR", conf: 0.88 },
  { typed: "ghr", clean: "ghar", lang: "UR", conf: 0.81 },
  { typed: "jana", clean: "jana", lang: "UR", conf: 0.97 },
  { typed: "h", clean: "hai", lang: "UR", conf: 0.9 },
  { typed: "please", clean: "please", lang: "EN", conf: 1 },
  { typed: "Nawaz", clean: "Nawaz", lang: "NE", conf: 1 },
  { typed: "movie", clean: "movie", lang: "EN", conf: 1 },
  { typed: "dekhni", clean: "dekhni", lang: "UR", conf: 0.96 },
  { typed: "hai", clean: "hai", lang: "UR", conf: 0.98 },
];

const STEPS = [
  { title: "Typed", copy: "The comment as people actually write it: vowels dropped, letters swapped, English mixed in." },
  { title: "Repair spelling", copy: "Each Urdu word moves to one stable project spelling." },
  { title: "Tag every word", copy: "Urdu, English, or a name — each word gets a language tag." },
  { title: "Keep English and names", copy: "please, movie and Nawaz are locked. Only Urdu spelling is in play." },
  { title: "Hold when unsure", copy: "Every change must clear the confidence line. Anything below it keeps the typed spelling." },
];

function useIsWide(query = "(min-width: 901px)") {
  const [wide, setWide] = useState(() =>
    typeof window === "undefined" ? true : window.matchMedia(query).matches
  );
  useEffect(() => {
    const mq = window.matchMedia(query);
    const update = () => setWide(mq.matches);
    mq.addEventListener?.("change", update);
    return () => mq.removeEventListener?.("change", update);
  }, [query]);
  return wide;
}

/* ------------------------------------------------------------------ hero */
function Orbs() {
  const reduce = useReducedMotion();
  const mx = useSpring(0, { stiffness: 40, damping: 20 });
  const my = useSpring(0, { stiffness: 40, damping: 20 });
  useEffect(() => {
    if (reduce) return undefined;
    const move = (e) => {
      mx.set(e.clientX / window.innerWidth - 0.5);
      my.set(e.clientY / window.innerHeight - 0.5);
    };
    window.addEventListener("pointermove", move, { passive: true });
    return () => window.removeEventListener("pointermove", move);
  }, [mx, my, reduce]);
  const x1 = useTransform(mx, (v) => v * 90);
  const y1 = useTransform(my, (v) => v * 70);
  const x2 = useTransform(mx, (v) => v * -120);
  const y2 = useTransform(my, (v) => v * -90);
  return (
    <div className="orbs" aria-hidden="true">
      <motion.span className="orb orb-a" style={{ x: x1, y: y1 }} />
      <motion.span className="orb orb-b" style={{ x: x2, y: y2 }} />
      <motion.span className="orb orb-c" style={{ x: y1, y: x2 }} />
    </div>
  );
}

function PairStage({ pairs }) {
  const reduce = useReducedMotion();
  const [i, setI] = useState(0);
  useEffect(() => {
    if (reduce) return undefined;
    const id = setInterval(() => setI((v) => (v + 1) % pairs.length), 3600);
    return () => clearInterval(id);
  }, [pairs.length, reduce]);
  const [noisy, clean] = pairs[i % pairs.length];

  return (
    <div className="hero-stage" data-cursor="Live">
      <AnimatePresence mode="popLayout">
        <motion.div
          key={`n-${i}`}
          className="chip noisy"
          initial={{ opacity: 0, x: -50, rotate: -6 }}
          animate={{ opacity: 1, x: 0, rotate: -2 }}
          exit={{ opacity: 0, x: -30, rotate: -8, filter: "blur(6px)" }}
          transition={{ duration: 0.7, ease: EASE }}
        >
          <span className="chip-label">typed</span>
          {noisy}
        </motion.div>
      </AnimatePresence>
      <div className="scan">
        <motion.span
          key={`beam-${i}`}
          className="scan-beam"
          initial={{ x: "-100%" }}
          animate={{ x: "100%" }}
          transition={{ duration: 0.9, ease: "easeInOut", delay: 0.25 }}
        />
      </div>
      <AnimatePresence mode="popLayout">
        <motion.div
          key={`c-${i}`}
          className="chip clean"
          initial={{ opacity: 0, x: 50, rotate: 6, scale: 0.94 }}
          animate={{ opacity: 1, x: 0, rotate: 2, scale: 1 }}
          exit={{ opacity: 0, x: 30, rotate: 8, filter: "blur(6px)" }}
          transition={{ duration: 0.7, ease: EASE, delay: 0.55 }}
        >
          <span className="chip-label">clean</span>
          <Scramble text={clean} duration={800} />
        </motion.div>
      </AnimatePresence>
    </div>
  );
}

function Hero({ rows, pairs }) {
  const ref = useRef(null);
  const reduce = useReducedMotion();
  const { scrollYProgress } = useScroll({ target: ref, offset: ["start start", "end start"] });
  const y = useTransform(scrollYProgress, [0, 1], ["0%", "28%"]);
  const opacity = useTransform(scrollYProgress, [0, 0.8], [1, 0]);
  const scale = useTransform(scrollYProgress, [0, 1], [1, 0.94]);

  return (
    <section className="hero" ref={ref}>
      <Orbs />
      <motion.div className="hero-inner" style={reduce ? undefined : { y, opacity, scale }}>
        <motion.p
          className="kicker"
          initial={{ opacity: 0, y: 12 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6, delay: 0.25, ease: EASE }}
        >
          A product for noisy Roman Urdu
        </motion.p>
        <SplitText
          as="h1"
          text={"Clean the comment.\nKeep the meaning."}
          highlightLines={[1]}
          delay={0.35}
        />
        <motion.p
          className="hero-copy"
          initial={{ opacity: 0, y: 18 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8, delay: 0.85, ease: EASE }}
        >
          RUMI reads the Roman Urdu people actually type, repairs the spelling, and
          leaves English and names alone. Built for comments, captions, and later
          sentiment work.
        </motion.p>
        <motion.div
          className="hero-actions"
          initial={{ opacity: 0, y: 18 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8, delay: 1, ease: EASE }}
        >
          <Magnetic>
            <Link to="/studio" className="btn primary" data-cursor="Try">
              Try a sentence
            </Link>
          </Magnetic>
          <Magnetic>
            <Link to="/corpus" className="btn ghost" data-cursor="Browse">
              Browse {rows.toLocaleString()} comments
            </Link>
          </Magnetic>
        </motion.div>
        <PairStage pairs={pairs} />
      </motion.div>
      <motion.div
        className="scroll-hint"
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        transition={{ delay: 1.6 }}
        aria-hidden="true"
      >
        <span>Scroll</span>
        <motion.i animate={reduce ? undefined : { y: [0, 10, 0] }} transition={{ repeat: Infinity, duration: 1.6 }} />
      </motion.div>
    </section>
  );
}

/* ------------------------------------------------------------------ ticker */
function Ticker({ pairs }) {
  return (
    <div className="ticker-clip">
    <section className="ticker-band">
      <Marquee baseVelocity={-2.2}>
        {pairs.map(([noisy]) => (
          <span className="tick noisy" key={`a-${noisy}`}>
            {noisy}
            <b>✦</b>
          </span>
        ))}
      </Marquee>
      <Marquee baseVelocity={2.2} className="reverse">
        {pairs.map(([, clean]) => (
          <span className="tick clean" key={`b-${clean}`}>
            {clean}
            <b>✦</b>
          </span>
        ))}
      </Marquee>
    </section>
    </div>
  );
}

/* ------------------------------------------------------------------ pinned story */
function Story() {
  const ref = useRef(null);
  const reduce = useReducedMotion();
  const { scrollYProgress } = useScroll({ target: ref, offset: ["start start", "end end"] });
  const [step, setStep] = useState(0);
  const line = useSpring(scrollYProgress, { stiffness: 120, damping: 26 });

  useMotionValueEvent(scrollYProgress, "change", (p) => {
    const next = Math.max(0, Math.min(STEPS.length - 1, Math.floor(p * STEPS.length)));
    setStep((s) => (s === next ? s : next));
  });

  return (
    <section className="story" ref={ref} style={{ height: `${STEPS.length * 90 + 40}vh` }}>
      <div className="story-sticky">
        <div className="story-copy">
          <p className="kicker">How a sentence moves</p>
          <h2>From typed noise to a stable line.</h2>
          <div className="story-steps">
            <div className="story-rail">
              <motion.span style={{ scaleY: reduce ? scrollYProgress : line }} />
            </div>
            <ol>
              {STEPS.map((s, i) => (
                <motion.li
                  key={s.title}
                  animate={{ opacity: i === step ? 1 : i < step ? 0.55 : 0.28, x: i === step ? 10 : 0 }}
                  transition={{ duration: 0.45, ease: EASE }}
                >
                  <span>0{i + 1}</span>
                  <div>
                    <strong>{s.title}</strong>
                    <AnimatePresence initial={false}>
                      {i === step && (
                        <motion.p
                          initial={{ height: 0, opacity: 0 }}
                          animate={{ height: "auto", opacity: 1 }}
                          exit={{ height: 0, opacity: 0 }}
                          transition={{ duration: 0.4, ease: EASE }}
                        >
                          {s.copy}
                        </motion.p>
                      )}
                    </AnimatePresence>
                  </div>
                </motion.li>
              ))}
            </ol>
          </div>
        </div>

        <div className={`story-stage step-${step}`}>
          <div className="story-tokens">
            {STORY.map((t, i) => {
              const repaired = step >= 1;
              const word = repaired ? t.clean : t.typed;
              const changed = t.typed !== t.clean;
              const locked = step >= 3 && t.lang !== "UR";
              return (
                <motion.div
                  key={i}
                  className={`tok lang-${t.lang.toLowerCase()} ${locked ? "locked" : ""} ${changed && repaired ? "changed" : ""}`}
                  layout
                  transition={{ type: "spring", stiffness: 260, damping: 26 }}
                >
                  <AnimatePresence mode="popLayout" initial={false}>
                    <motion.span
                      key={word}
                      className="tok-word"
                      initial={{ y: 22, opacity: 0, rotateX: -80 }}
                      animate={{ y: 0, opacity: 1, rotateX: 0 }}
                      exit={{ y: -22, opacity: 0, rotateX: 80 }}
                      transition={{ duration: 0.5, ease: EASE, delay: changed ? i * 0.05 : 0 }}
                    >
                      {word}
                    </motion.span>
                  </AnimatePresence>
                  <AnimatePresence>
                    {step >= 2 && (
                      <motion.span
                        className="tok-tag"
                        initial={{ scale: 0, opacity: 0 }}
                        animate={{ scale: 1, opacity: 1 }}
                        exit={{ scale: 0, opacity: 0 }}
                        transition={{ type: "spring", stiffness: 420, damping: 22, delay: i * 0.04 }}
                      >
                        {t.lang}
                      </motion.span>
                    )}
                  </AnimatePresence>
                  <AnimatePresence>
                    {locked && (
                      <motion.span
                        className="tok-lock"
                        initial={{ scale: 0, rotate: -30 }}
                        animate={{ scale: 1, rotate: 0 }}
                        exit={{ scale: 0 }}
                        transition={{ type: "spring", stiffness: 380, damping: 18 }}
                        aria-hidden="true"
                      >
                        ●
                      </motion.span>
                    )}
                  </AnimatePresence>
                  <div className="tok-meter" aria-hidden="true">
                    <motion.span
                      animate={{ scaleY: step >= 4 ? t.conf : 0 }}
                      transition={{ duration: 0.8, ease: EASE, delay: i * 0.05 }}
                    />
                  </div>
                </motion.div>
              );
            })}
          </div>
          <motion.p
            className="threshold-legend"
            animate={{ opacity: step >= 4 ? 1 : 0, y: step >= 4 ? 0 : 8 }}
            transition={{ duration: 0.5, ease: EASE }}
          >
            <i aria-hidden="true" /> hold line 0.50 — every change cleared it, so the clean line ships
          </motion.p>
          <motion.div
            className="story-final"
            animate={{
              opacity: step >= 4 ? 1 : 0.35,
              backgroundColor: step >= 4 ? "rgba(255, 90, 31, 1)" : "rgba(60, 66, 76, 0.6)",
              color: step >= 4 ? "#140b07" : "#c5cad3",
            }}
            transition={{ duration: 0.6, ease: EASE }}
          >
            {STORY.map((t) => (step >= 1 ? t.clean : t.typed)).join(" ")}
          </motion.div>
        </div>
      </div>
    </section>
  );
}

/* ------------------------------------------------------------------ horizontal capabilities */
function CapabilityCard({ item, i }) {
  return (
    <TiltCard className="cap-card" variants={itemVariants}>
      <span className="cap-num">0{i + 1}</span>
      <h3>{item.title}</h3>
      <p>{item.copy}</p>
      <div className="cap-demo">
        <code className="from">{item.demo[0]}</code>
        <i>→</i>
        <code className="to">{item.demo[1]}</code>
      </div>
    </TiltCard>
  );
}

function Capabilities() {
  const wide = useIsWide();
  const reduce = useReducedMotion();
  const ref = useRef(null);
  const track = useRef(null);
  const [distance, setDistance] = useState(0);
  const { scrollYProgress } = useScroll({ target: ref, offset: ["start start", "end end"] });
  const x = useTransform(scrollYProgress, [0.05, 0.95], [0, -distance]);

  useLayoutEffect(() => {
    if (!track.current) return undefined;
    const measure = () =>
      setDistance(Math.max(0, track.current.scrollWidth - window.innerWidth + 48));
    measure();
    const ro = new ResizeObserver(measure);
    ro.observe(track.current);
    window.addEventListener("resize", measure);
    return () => {
      ro.disconnect();
      window.removeEventListener("resize", measure);
    };
  }, [wide]);

  if (!wide || reduce) {
    return (
      <section className="section page-width">
        <p className="kicker">What the product does</p>
        <h2>One pass. Four jobs.</h2>
        <Stagger className="cap-grid">
          {CAPABILITIES.map((item, i) => (
            <CapabilityCard key={item.title} item={item} i={i} />
          ))}
        </Stagger>
      </section>
    );
  }

  return (
    <section className="hscroll" ref={ref}>
      <div className="hscroll-sticky">
        <motion.div className="hscroll-track" ref={track} style={{ x }}>
          <div className="hscroll-intro">
            <p className="kicker">What the product does</p>
            <SplitText as="h2" text={"One pass.\nFour jobs."} inView highlight={["Four", "jobs."]} />
            <p className="muted">Keep scrolling — the cards slide past.</p>
          </div>
          <Stagger className="hscroll-cards" amount={0.1}>
            {CAPABILITIES.map((item, i) => (
              <CapabilityCard key={item.title} item={item} i={i} />
            ))}
          </Stagger>
        </motion.div>
      </div>
    </section>
  );
}

/* ------------------------------------------------------------------ outro */
function Outro() {
  const ref = useRef(null);
  const reduce = useReducedMotion();
  const { scrollYProgress } = useScroll({ target: ref, offset: ["start end", "center center"] });
  const scale = useTransform(scrollYProgress, [0, 1], [0.82, 1]);
  const spacing = useTransform(scrollYProgress, [0, 1], ["0.08em", "-0.03em"]);

  return (
    <section className="outro page-width" ref={ref}>
      <p className="kicker">Coming next</p>
      <motion.h2 className="outro-title" style={reduce ? undefined : { scale, letterSpacing: spacing }}>
        Urdu script, then <em>sentiment lift.</em>
      </motion.h2>
      <Reveal>
        <p className="hero-copy">
          The rewrite corpus is ready. Next the product will write Urdu script and
          measure whether cleaner text improves sentiment scores.
        </p>
      </Reveal>
      <Reveal delay={0.1} className="hero-actions">
        <Magnetic>
          <Link to="/studio" className="btn primary big" data-cursor="Go">
            Open the studio
          </Link>
        </Magnetic>
      </Reveal>
    </section>
  );
}

/* ------------------------------------------------------------------ page */
export default function Home({ status }) {
  const rows = status?.progress?.sentiment_export_rows || 19417;
  const [pairs, setPairs] = useState(DEFAULT_PAIRS);

  useEffect(() => {
    api("/api/examples")
      .then((data) => {
        // short social comments read as chat noise; formal Dakshina sentences do not
        const real = (data.examples || [])
          .filter((e) => String(e.source || "").startsWith("test_social"))
          .filter((e) => e.gold && e.noisy.length <= 34 && e.gold !== e.noisy)
          .map((e) => [e.noisy, e.gold]);
        if (real.length) setPairs([...DEFAULT_PAIRS, ...real]);
      })
      .catch(() => {});
  }, []);

  return (
    <div className="home">
      <Hero rows={rows} pairs={pairs} />
      <Ticker pairs={pairs} />

      <section className="band page-width">
        <Stagger className="stat-row">
          {[
            [rows, "comments already rewritten"],
            [19417, "sentiment rows with labels kept"],
            [4, "live steps in every pass"],
          ].map(([n, label]) => (
            <TiltCard key={label} className="stat-card" variants={itemVariants}>
              <strong>
                <CountUp value={n} />
              </strong>
              <span>{label}</span>
            </TiltCard>
          ))}
        </Stagger>
      </section>

      <Story />
      <Capabilities />
      <Outro />
    </div>
  );
}
