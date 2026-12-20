import { useEffect, useState } from "react";
import { motion } from "framer-motion";
import { api, fmt } from "../api.js";
import { EASE, Reveal, SplitText, Stagger, TiltCard, itemVariants } from "../motion/primitives.jsx";

const SPLIT_LABEL = {
  test_social: "Social comments",
  test_real: "Formal sentences",
  test_social_uci: "UCI comments",
};

const ENGINE_LABEL = {
  rules: "Dictionary",
  llm: "Rewrite model",
  guarded: "Guarded rewrite",
  hybrid: "Balanced",
};

const rowVariants = {
  hidden: { opacity: 0, x: -14 },
  show: { opacity: 1, x: 0, transition: { duration: 0.45, ease: EASE } },
};

/* Word error per engine, one block per test set; the lowest bar is highlighted. */
function WerBars({ splits }) {
  return (
    <div className="bars-grid">
      {Object.entries(splits).map(([split, backends], si) => {
        const entries = Object.entries(backends);
        const max = Math.max(...entries.map(([, m]) => Number(m.wer) || 0), 0.0001);
        const best = Math.min(...entries.map(([, m]) => Number(m.wer) || Infinity));
        return (
          <Reveal key={split} delay={si * 0.08} className="bars-card">
            <h3>{SPLIT_LABEL[split] || split}</h3>
            <p className="muted small">Word error · lower is better</p>
            <div className="bars">
              {entries.map(([backend, m], i) => {
                const wer = Number(m.wer) || 0;
                const isBest = wer === best;
                return (
                  <div className={`bar-row ${isBest ? "best" : ""}`} key={backend}>
                    <span className="bar-name">{ENGINE_LABEL[backend] || backend}</span>
                    <span className="bar-track">
                      <motion.i
                        initial={{ scaleX: 0 }}
                        whileInView={{ scaleX: wer / max }}
                        viewport={{ once: true, amount: 0.6 }}
                        transition={{ duration: 1.1, ease: EASE, delay: 0.15 + i * 0.09 }}
                      />
                    </span>
                    <span className="bar-val">{fmt(wer, 3)}</span>
                  </div>
                );
              })}
            </div>
          </Reveal>
        );
      })}
    </div>
  );
}

export default function Accuracy() {
  const [data, setData] = useState(null);
  const [misses, setMisses] = useState([]);
  const [error, setError] = useState("");

  useEffect(() => {
    Promise.all([
      api("/api/eval"),
      api("/api/eval/errors?split=test_social&backend=rules&limit=6"),
    ])
      .then(([evalData, errData]) => {
        setData(evalData);
        setMisses(errData.misses || []);
      })
      .catch((err) => setError(err.message));
  }, []);

  if (error) return <div className="page"><p className="error">{error}</p></div>;
  if (!data) return <div className="page"><p className="muted loading">Loading accuracy…</p></div>;

  const rows = [];
  for (const [split, backends] of Object.entries(data.run2.splits || {})) {
    for (const [backend, metrics] of Object.entries(backends)) {
      rows.push({ split, backend, ...metrics });
    }
  }

  return (
    <div className="page">
      <p className="kicker">Accuracy</p>
      <SplitText as="h1" text="Where each engine is strongest." highlight={["strongest."]} delay={0.3} />
      <Reveal delay={0.5}>
        <p className="hero-copy">
          Lower error is better. Social comments still prefer the dictionary.
          Formal sentences prefer the rewrite model.
        </p>
      </Reveal>

      <Stagger className="stat-row">
        <TiltCard className="stat-card" variants={itemVariants}>
          <strong>40/40</strong>
          <span>human review agreed with the social gold labels</span>
        </TiltCard>
        <TiltCard className="stat-card" variants={itemVariants}>
          <strong>Dictionary</strong>
          <span>best on social comments</span>
        </TiltCard>
        <TiltCard className="stat-card" variants={itemVariants}>
          <strong>Rewrite</strong>
          <span>best word error on formal sentences</span>
        </TiltCard>
      </Stagger>

      <section className="section">
        <WerBars splits={data.run2.splits || {}} />
      </section>

      <Reveal className="panel">
        <h2>Character and word error</h2>
        <div className="table-wrap" data-lenis-prevent>
          <table>
            <thead>
              <tr>
                <th>Set</th>
                <th>Engine</th>
                <th>Rows</th>
                <th>Character error</th>
                <th>Word error</th>
                <th>Vs dictionary</th>
              </tr>
            </thead>
            <Stagger as="tbody" gap={0.04} amount={0.05}>
              {rows.map((r) => {
                const delta = r.delta_wer_vs_rules?.delta;
                return (
                  <motion.tr key={`${r.split}-${r.backend}`} variants={rowVariants}>
                    <td>{SPLIT_LABEL[r.split] || r.split}</td>
                    <td>{ENGINE_LABEL[r.backend] || r.backend}</td>
                    <td>{r.n}</td>
                    <td>{fmt(r.cer)}</td>
                    <td>{fmt(r.wer)}</td>
                    <td className={delta < 0 ? "good" : delta > 0 ? "bad" : ""}>
                      {delta === undefined || delta === null ? "–" : `${delta > 0 ? "+" : ""}${fmt(delta)}`}
                    </td>
                  </motion.tr>
                );
              })}
            </Stagger>
          </table>
        </div>
      </Reveal>

      <Reveal className="panel">
        <h2>Hold step on the dictionary engine</h2>
        <div className="table-wrap" data-lenis-prevent>
          <table>
            <thead>
              <tr>
                <th>Set</th>
                <th>Rows</th>
                <th>Word error before</th>
                <th>Word error after</th>
                <th>Calibration</th>
                <th>Held %</th>
              </tr>
            </thead>
            <Stagger as="tbody" gap={0.05} amount={0.05}>
              {data.module5_rules.map((r) => (
                <motion.tr key={r.split} variants={rowVariants}>
                  <td>{SPLIT_LABEL[r.split] || r.split}</td>
                  <td>{r.n}</td>
                  <td>{fmt(r.wer_before)}</td>
                  <td>{fmt(r.wer_after)}</td>
                  <td>{fmt(r.ece)}</td>
                  <td>{fmt(r.keep_pct, 1)}</td>
                </motion.tr>
              ))}
            </Stagger>
          </table>
        </div>
      </Reveal>

      <section className="panel">
        <h2>Hardest social misses</h2>
        <Stagger className="miss-list" gap={0.08}>
          {misses.map((row) => (
            <TiltCard key={row.id} className="miss" variants={itemVariants} max={4}>
              <p><b>Typed</b> {row.noisy}</p>
              <p><b>Gold</b> {row.gold}</p>
              <p><b>Output</b> {row.pred}</p>
            </TiltCard>
          ))}
        </Stagger>
      </section>
    </div>
  );
}
