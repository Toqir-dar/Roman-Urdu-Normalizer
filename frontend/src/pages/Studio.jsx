import { useEffect, useState } from "react";
import { AnimatePresence, motion } from "framer-motion";
import { api, fmt } from "../api.js";
import { EASE, Magnetic, SplitText } from "../motion/primitives.jsx";

const BACKENDS = [
  { id: "rules", label: "Dictionary" },
  { id: "hybrid", label: "Balanced" },
  { id: "llm", label: "Rewrite model" },
  { id: "guarded", label: "Guarded rewrite" },
];

const list = { hidden: {}, show: { transition: { staggerChildren: 0.06 } } };
const rise = {
  hidden: { opacity: 0, y: 14 },
  show: { opacity: 1, y: 0, transition: { duration: 0.5, ease: EASE } },
};
const pop = {
  hidden: { opacity: 0, scale: 0.4 },
  show: { opacity: 1, scale: 1, transition: { type: "spring", stiffness: 420, damping: 22 } },
};

export default function Studio({ status }) {
  const [examples, setExamples] = useState([]);
  const [text, setText] = useState("mujhy kl ghr jana h please Nawaz movie dekhni hai");
  const [backend, setBackend] = useState("rules");
  const [threshold, setThreshold] = useState(0.5);
  const [guardLang, setGuardLang] = useState(true);
  const [hold, setHold] = useState(true);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const [result, setResult] = useState(null);
  const [runId, setRunId] = useState(0);
  const adapter = status?.hardware?.adapter_ready;

  useEffect(() => {
    api("/api/examples")
      .then((data) => setExamples(data.examples || []))
      .catch(() => setExamples([]));
  }, []);

  async function run() {
    setBusy(true);
    setError("");
    try {
      const out = await api("/api/normalize", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          text,
          backend,
          lid_enabled: guardLang,
          protect_en_ne: guardLang,
          confidence_enabled: hold,
          confidence_threshold: Number(threshold),
          abstain_sentence: true,
        }),
      });
      setResult(out);
      setRunId((n) => n + 1);
    } catch (err) {
      setError(err.message);
    } finally {
      setBusy(false);
    }
  }

  async function tagOnly() {
    setBusy(true);
    setError("");
    try {
      const out = await api("/api/lid", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text }),
      });
      setResult({ lid_only: true, lid: out.lid, noisy_text: text });
      setRunId((n) => n + 1);
    } catch (err) {
      setError(err.message);
    } finally {
      setBusy(false);
    }
  }

  return (
    <div className="page studio">
      <motion.p className="kicker" initial={{ opacity: 0 }} animate={{ opacity: 1 }} transition={{ delay: 0.3 }}>
        Studio
      </motion.p>
      <SplitText as="h1" text="Write the noisy line. Read the clean one." highlight={["clean", "one."]} delay={0.3} />
      <motion.p
        className="hero-copy"
        initial={{ opacity: 0, y: 14 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ delay: 0.7, duration: 0.7, ease: EASE }}
      >
        Dictionary mode answers immediately on this machine. Balanced, rewrite, and
        guarded modes load the frozen model and take longer on CPU.
      </motion.p>

      <motion.div className="example-row" variants={list} initial="hidden" animate="show">
        {examples.slice(0, 8).map((ex) => (
          <motion.button
            key={ex.id}
            type="button"
            variants={rise}
            whileHover={{ y: -3, backgroundColor: "#545b67" }}
            whileTap={{ scale: 0.95 }}
            onClick={() => setText(ex.noisy)}
            data-cursor="Use"
          >
            {ex.noisy.length > 36 ? `${ex.noisy.slice(0, 36)}…` : ex.noisy}
          </motion.button>
        ))}
      </motion.div>

      <div className="studio-grid">
        <motion.section
          className="panel"
          initial={{ opacity: 0, y: 30 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.5, duration: 0.8, ease: EASE }}
        >
          <label htmlFor="noisy">Your text</label>
          <textarea
            id="noisy"
            data-lenis-prevent
            value={text}
            onChange={(e) => setText(e.target.value)}
          />
          <div className="controls">
            <label>
              Engine
              <select value={backend} onChange={(e) => setBackend(e.target.value)}>
                {BACKENDS.map((b) => (
                  <option key={b.id} value={b.id} disabled={b.id !== "rules" && !adapter}>
                    {b.label}
                  </option>
                ))}
              </select>
            </label>
            <label>
              Hold threshold
              <input
                type="number"
                min="0"
                max="1"
                step="0.05"
                value={threshold}
                onChange={(e) => setThreshold(e.target.value)}
              />
            </label>
            <label className="check">
              <input type="checkbox" checked={guardLang} onChange={(e) => setGuardLang(e.target.checked)} />
              Keep English and names
            </label>
            <label className="check">
              <input type="checkbox" checked={hold} onChange={(e) => setHold(e.target.checked)} />
              Hold when unsure
            </label>
          </div>
          <div className="hero-actions">
            <Magnetic>
              <motion.button
                className="btn primary"
                type="button"
                disabled={busy}
                onClick={run}
                whileTap={{ scale: 0.94 }}
                data-cursor="Clean"
              >
                {busy ? "Working…" : "Clean text"}
              </motion.button>
            </Magnetic>
            <Magnetic>
              <motion.button
                className="btn ghost"
                type="button"
                disabled={busy}
                onClick={tagOnly}
                whileTap={{ scale: 0.94 }}
              >
                Tag words only
              </motion.button>
            </Magnetic>
          </div>
          {backend !== "rules" && (
            <p className="note">The rewrite model loads on the first request. CPU can take a while.</p>
          )}
          <AnimatePresence>
            {error && (
              <motion.p className="error" initial={{ opacity: 0, x: -8 }} animate={{ opacity: 1, x: 0 }} exit={{ opacity: 0 }}>
                {error}
              </motion.p>
            )}
          </AnimatePresence>
        </motion.section>

        <motion.section
          className={`panel result-panel ${busy ? "busy" : ""}`}
          layout
          initial={{ opacity: 0, y: 30 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.62, duration: 0.8, ease: EASE, layout: { duration: 0.5, ease: EASE } }}
        >
          {busy && <span className="scan-sheen" aria-hidden="true" />}
          <AnimatePresence mode="wait">
            {!result && (
              <motion.p key="empty" className="muted placeholder" exit={{ opacity: 0 }}>
                The cleaned line will land here.
              </motion.p>
            )}
            {result?.lid_only && (
              <motion.div key={`lid-${runId}`} className="tag-row" variants={list} initial="hidden" animate="show" exit={{ opacity: 0 }}>
                {result.lid.map((t, i) => (
                  <motion.span key={`${t.word}-${i}`} variants={pop} className={`tag ${t.lang.toLowerCase()}`}>
                    {t.word}/{t.lang}
                  </motion.span>
                ))}
              </motion.div>
            )}
            {result && !result.lid_only && (
              <motion.div key={`res-${runId}`} variants={list} initial="hidden" animate="show" exit={{ opacity: 0, y: -10 }}>
                <motion.p variants={rise} className="muted">
                  {result.elapsed_ms} ms · {prettyStages(result.stages)}
                </motion.p>
                <Step label="Typed" value={result.noisy_text} />
                <Step label="Dictionary" value={result.rules_preview?.normalized_text} />
                {result.llm_text && <Step label="Rewrite model" value={result.llm_text} />}
                {result.normalized_before_confidence && (
                  <Step label="Before hold" value={result.normalized_before_confidence} />
                )}
                <FinalLine typed={result.noisy_text} text={result.normalized_text} />
                {"sentence_confidence" in result && (
                  <ConfidenceBar
                    value={result.sentence_confidence}
                    threshold={Number(threshold)}
                    held={result.sentence_abstained}
                  />
                )}
                {result.lid?.length > 0 && (
                  <motion.div className="tag-row" variants={list}>
                    {result.lid.map((t, i) => (
                      <motion.span key={`${t.word}-${i}`} variants={pop} className={`tag ${t.lang.toLowerCase()}`}>
                        {t.word}/{t.lang}
                      </motion.span>
                    ))}
                  </motion.div>
                )}
                {result.token_confidence?.length > 0 && (
                  <motion.div className="table-wrap" variants={rise} data-lenis-prevent>
                    <table>
                      <thead>
                        <tr>
                          <th>Typed</th>
                          <th>Tag</th>
                          <th>Proposed</th>
                          <th>Final</th>
                          <th>Score</th>
                          <th>Action</th>
                        </tr>
                      </thead>
                      <motion.tbody variants={list}>
                        {result.token_confidence.map((t, i) => (
                          <motion.tr key={`${t.noisy}-${i}`} variants={rise}>
                            <td>{t.noisy}</td>
                            <td>{t.lang}</td>
                            <td>{t.proposed}</td>
                            <td>{t.final}</td>
                            <td>
                              <span className="mini-bar">
                                <motion.i
                                  initial={{ scaleX: 0 }}
                                  animate={{ scaleX: Math.max(0, Math.min(1, Number(t.confidence) || 0)) }}
                                  transition={{ duration: 0.8, ease: EASE, delay: 0.3 + i * 0.03 }}
                                />
                              </span>
                              {fmt(t.confidence, 3)}
                            </td>
                            <td>
                              {t.kept_original ? "held" : t.final === t.noisy ? "unchanged" : "rewritten"}
                            </td>
                          </motion.tr>
                        ))}
                      </motion.tbody>
                    </table>
                  </motion.div>
                )}
              </motion.div>
            )}
          </AnimatePresence>
        </motion.section>
      </div>
    </div>
  );
}

/* Final sentence lands word by word; words that differ from the typed text flip in orange-dark. */
function FinalLine({ typed, text }) {
  const typedWords = new Set(String(typed || "").toLowerCase().split(/\s+/));
  const words = String(text || "").split(/\s+/).filter(Boolean);
  return (
    <motion.div className="final-line" variants={rise} aria-label={text}>
      <motion.span
        aria-hidden="true"
        initial="hidden"
        animate="show"
        variants={{ hidden: {}, show: { transition: { staggerChildren: 0.07, delayChildren: 0.25 } } }}
      >
        {words.map((w, i) => {
          const changed = !typedWords.has(w.toLowerCase());
          return (
            <motion.span
              key={`${w}-${i}`}
              className={`fw ${changed ? "changed" : ""}`}
              variants={{
                hidden: { opacity: 0, y: 18, rotateX: -90 },
                show: { opacity: 1, y: 0, rotateX: 0, transition: { duration: 0.55, ease: EASE } },
              }}
            >
              {w}
            </motion.span>
          );
        })}
      </motion.span>
    </motion.div>
  );
}

function ConfidenceBar({ value, threshold, held }) {
  const v = Math.max(0, Math.min(1, Number(value) || 0));
  return (
    <motion.div className="conf" variants={rise}>
      <div className="conf-track">
        <motion.span
          className={`conf-fill ${held ? "held" : ""}`}
          initial={{ scaleX: 0 }}
          animate={{ scaleX: v }}
          transition={{ duration: 1, ease: EASE, delay: 0.4 }}
        />
        <span className="conf-mark" style={{ left: `${Math.max(0, Math.min(1, threshold)) * 100}%` }} />
      </div>
      <p className="muted">
        Sentence confidence {fmt(value, 3)} · {held ? "held original" : "accepted"}
      </p>
    </motion.div>
  );
}

function prettyStages(stages) {
  const labels = {
    "normalize:rules": "dictionary",
    "normalize:hybrid": "balanced",
    "normalize:llm": "rewrite",
    "normalize:guarded": "guarded rewrite",
    "lid:tag": "word tags",
    "lid:protect_en_ne": "keep English and names",
    "confidence:gate": "hold check",
  };
  return (stages || []).map((stage) => labels[stage] || stage).join(" → ");
}

function Step({ label, value }) {
  if (!value) return null;
  return (
    <motion.div className="step" variants={rise}>
      <span>{label}</span>
      <p>{value}</p>
    </motion.div>
  );
}
