import { useEffect, useState } from "react";
import { motion } from "framer-motion";
import { api } from "../api.js";
import { CountUp, EASE, Reveal, SplitText, Stagger, TiltCard, itemVariants } from "../motion/primitives.jsx";

const rowList = { hidden: {}, show: { transition: { staggerChildren: 0.04 } } };
const rowItem = {
  hidden: { opacity: 0, y: 12 },
  show: { opacity: 1, y: 0, transition: { duration: 0.4, ease: EASE } },
};

export default function Corpus() {
  const [stats, setStats] = useState(null);
  const [q, setQ] = useState("");
  const [split, setSplit] = useState("");
  const [label, setLabel] = useState("");
  const [page, setPage] = useState(1);
  const [data, setData] = useState(null);
  const [error, setError] = useState("");

  async function load(nextPage = page, query = q) {
    const params = new URLSearchParams({
      q: query,
      split,
      label,
      page: String(nextPage),
      page_size: "10",
    });
    const rows = await api(`/api/sentiment?${params}`);
    setData(rows);
    setPage(rows.page);
  }

  useEffect(() => {
    api("/api/sentiment/stats")
      .then(setStats)
      .catch((err) => setError(err.message));
  }, []);

  useEffect(() => {
    load(1).catch((err) => setError(err.message));
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [split, label]);

  return (
    <div className="page">
      <p className="kicker">Corpus</p>
      <SplitText as="h1" text="Every sentiment comment, rewritten." highlight={["rewritten."]} delay={0.3} />
      <Reveal delay={0.5}>
        <p className="hero-copy">
          Original IDs, labels, and splits stay attached. Search a line, then
          compare the typed comment with the rewrite.
        </p>
      </Reveal>

      {error && <p className="error">{error}</p>}
      {stats && (
        <Stagger className="stat-row">
          <TiltCard className="stat-card" variants={itemVariants}>
            <strong><CountUp value={stats.n} /></strong>
            <span>comments in the rewrite file</span>
          </TiltCard>
          <TiltCard className="stat-card" variants={itemVariants}>
            <strong><CountUp value={stats.changed_by_llm} /></strong>
            <span>lines the model changed</span>
          </TiltCard>
          <TiltCard className="stat-card" variants={itemVariants}>
            <strong><CountUp value={stats.hit_token_limit} /></strong>
            <span>lines that hit the length cap</span>
          </TiltCard>
        </Stagger>
      )}

      <Reveal className="panel" delay={0.15}>
        <form
          className="toolbar"
          onSubmit={(e) => {
            e.preventDefault();
            load(1, q).catch((err) => setError(err.message));
          }}
        >
          <input
            value={q}
            onChange={(e) => setQ(e.target.value)}
            placeholder="Search id, typed text, or rewrite"
          />
          <select value={split} onChange={(e) => setSplit(e.target.value)}>
            <option value="">All splits</option>
            <option value="train">train</option>
            <option value="dev">dev</option>
            <option value="test">test</option>
          </select>
          <select value={label} onChange={(e) => setLabel(e.target.value)}>
            <option value="">All labels</option>
            <option value="pos">positive</option>
            <option value="neu">neutral</option>
            <option value="neg">negative</option>
          </select>
          <button className="btn primary" type="submit">
            Search
          </button>
        </form>

        <div className="table-wrap" data-lenis-prevent>
          <table>
            <thead>
              <tr>
                <th>ID</th>
                <th>Split</th>
                <th>Label</th>
                <th>Typed</th>
                <th>Rewrite</th>
              </tr>
            </thead>
            <motion.tbody
              key={`${data?.page}-${split}-${label}-${data?.total}`}
              variants={rowList}
              initial="hidden"
              animate="show"
            >
              {(data?.rows || []).map((row) => (
                <motion.tr key={row.id} variants={rowItem}>
                  <td>{row.id}</td>
                  <td>{row.split}</td>
                  <td>{row.label}</td>
                  <td>{row.text}</td>
                  <td>
                    {row.llm_normalized || "—"}
                    {row.hit_token_limit ? " · length cap" : ""}
                  </td>
                </motion.tr>
              ))}
            </motion.tbody>
          </table>
        </div>

        <div className="pager">
          <button
            className="btn ghost"
            type="button"
            disabled={!data || page <= 1}
            onClick={() => load(page - 1).catch((err) => setError(err.message))}
          >
            Previous
          </button>
          <span>
            Page {data?.page || 1} / {data?.pages || 1} · {data?.total || 0} rows
          </span>
          <button
            className="btn ghost"
            type="button"
            disabled={!data || page >= (data?.pages || 1)}
            onClick={() => load(page + 1).catch((err) => setError(err.message))}
          >
            Next
          </button>
        </div>
      </Reveal>
    </div>
  );
}
