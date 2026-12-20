import { useEffect, useState } from "react";
import { motion } from "framer-motion";
import { api } from "../api.js";
import { CountUp, EASE, Reveal, SplitText, Stagger, TiltCard, itemVariants } from "../motion/primitives.jsx";

const rowItem = {
  hidden: { opacity: 0, y: 12 },
  show: { opacity: 1, y: 0, transition: { duration: 0.4, ease: EASE } },
};

const SPLIT_COPY = {
  train: "Training pairs",
  dev: "Tuning pairs",
  test_real: "Formal test",
  test_social: "Social test",
  test_social_uci: "UCI gold test",
  test_synth_iid: "Seen synthetic test",
  test_synth_ood: "Unseen synthetic test",
};

export default function Archive() {
  const [data, setData] = useState(null);
  const [sample, setSample] = useState(null);
  const [error, setError] = useState("");

  useEffect(() => {
    Promise.all([
      api("/api/dataset"),
      api("/api/dataset/sample?split=test_social&limit=8"),
    ])
      .then(([stats, rows]) => {
        setData(stats);
        setSample(rows);
      })
      .catch((err) => setError(err.message));
  }, []);

  if (error) return <div className="page"><p className="error">{error}</p></div>;
  if (!data) return <div className="page"><p className="muted loading">Loading archive…</p></div>;

  return (
    <div className="page">
      <p className="kicker">Archive</p>
      <SplitText as="h1" text="The gold text behind the product." highlight={["gold"]} delay={0.3} />
      <Reveal delay={0.5}>
        <p className="hero-copy">
          Training, tuning, and test sets stay separate. Social comments, formal
          sentences, and UCI gold are never mixed into one score.
        </p>
      </Reveal>

      <Stagger className="stat-row wrap" gap={0.05}>
        {Object.entries(data.splits).map(([name, n]) => (
          <TiltCard className="stat-card" key={name} variants={itemVariants}>
            <strong><CountUp value={n} /></strong>
            <span>{SPLIT_COPY[name] || name}</span>
          </TiltCard>
        ))}
      </Stagger>

      <Reveal className="panel">
        <h2>Social test sample</h2>
        <div className="table-wrap" data-lenis-prevent>
          <table>
            <thead>
              <tr>
                <th>ID</th>
                <th>Typed</th>
                <th>Gold</th>
              </tr>
            </thead>
            <Stagger as="tbody" gap={0.05} amount={0.05}>
              {(sample?.rows || []).map((row) => (
                <motion.tr key={row.id} variants={rowItem}>
                  <td>{row.id}</td>
                  <td>{row.noisy}</td>
                  <td>{row.normalized}</td>
                </motion.tr>
              ))}
            </Stagger>
          </table>
        </div>
      </Reveal>
    </div>
  );
}
