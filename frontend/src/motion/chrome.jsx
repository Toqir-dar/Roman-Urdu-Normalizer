/* App-wide motion chrome: custom cursor, scroll progress, page curtain. */
import { useEffect, useState } from "react";
import { motion, useMotionValue, useReducedMotion, useScroll, useSpring } from "framer-motion";
import { EASE } from "./primitives.jsx";

/* ------------------------------------------------------------------ Cursor
   Dot + trailing ring. Fine pointers only. Grows over links/buttons; shows the
   text of a `data-cursor` attribute (e.g. data-cursor="Open"). */
export function Cursor() {
  const reduce = useReducedMotion();
  const [enabled, setEnabled] = useState(false);
  const [mode, setMode] = useState({ hover: false, label: "", down: false, hidden: true });
  const x = useMotionValue(-100);
  const y = useMotionValue(-100);
  const rx = useSpring(x, { stiffness: 260, damping: 26, mass: 0.6 });
  const ry = useSpring(y, { stiffness: 260, damping: 26, mass: 0.6 });

  useEffect(() => {
    const mq = window.matchMedia("(pointer: fine)");
    const update = () => setEnabled(mq.matches && !reduce);
    update();
    mq.addEventListener?.("change", update);
    return () => mq.removeEventListener?.("change", update);
  }, [reduce]);

  useEffect(() => {
    if (!enabled) return undefined;
    document.documentElement.classList.add("has-cursor");
    const move = (e) => {
      x.set(e.clientX);
      y.set(e.clientY);
      const el = e.target instanceof Element ? e.target.closest("a, button, [data-cursor], select, label.check") : null;
      const typing = e.target instanceof Element && e.target.closest("textarea, input:not([type=checkbox])");
      setMode((m) => {
        const next = {
          ...m,
          hidden: Boolean(typing),
          hover: Boolean(el),
          label: el?.getAttribute?.("data-cursor") || "",
        };
        return next.hover === m.hover && next.label === m.label && next.hidden === m.hidden ? m : next;
      });
    };
    const down = () => setMode((m) => ({ ...m, down: true }));
    const up = () => setMode((m) => ({ ...m, down: false }));
    const leave = () => setMode((m) => ({ ...m, hidden: true }));
    window.addEventListener("pointermove", move, { passive: true });
    window.addEventListener("pointerdown", down);
    window.addEventListener("pointerup", up);
    document.addEventListener("pointerleave", leave);
    return () => {
      document.documentElement.classList.remove("has-cursor");
      window.removeEventListener("pointermove", move);
      window.removeEventListener("pointerdown", down);
      window.removeEventListener("pointerup", up);
      document.removeEventListener("pointerleave", leave);
    };
  }, [enabled, x, y]);

  if (!enabled) return null;
  const size = mode.label ? 84 : mode.hover ? 56 : 34;
  // Outer elements carry the pointer position (Framer owns their transform);
  // inner elements are centred on that point with plain CSS.
  return (
    <>
      <motion.div
        className="cursor-anchor"
        style={{ x: rx, y: ry }}
        animate={{ opacity: mode.hidden ? 0 : 1, scale: mode.down ? 0.85 : 1 }}
        transition={{ type: "spring", stiffness: 300, damping: 24 }}
        aria-hidden="true"
      >
        <motion.div
          className="cursor-ring"
          animate={{
            width: size,
            height: size,
            backgroundColor: mode.label ? "rgba(255, 90, 31, 0.95)" : "rgba(255, 90, 31, 0)",
            borderColor: mode.label ? "rgba(255, 90, 31, 0)" : "rgba(255, 122, 69, 0.85)",
          }}
          transition={{ type: "spring", stiffness: 300, damping: 24 }}
        >
          {mode.label && (
            <motion.span initial={{ opacity: 0, scale: 0.6 }} animate={{ opacity: 1, scale: 1 }}>
              {mode.label}
            </motion.span>
          )}
        </motion.div>
      </motion.div>
      <motion.div
        className="cursor-anchor"
        style={{ x, y }}
        animate={{ opacity: mode.hidden || mode.label ? 0 : 1, scale: mode.hover ? 0 : 1 }}
        aria-hidden="true"
      >
        <div className="cursor-dot" />
      </motion.div>
    </>
  );
}

/* ------------------------------------------------------------------ ScrollProgress */
export function ScrollProgress() {
  const { scrollYProgress } = useScroll();
  const scaleX = useSpring(scrollYProgress, { stiffness: 120, damping: 24, restDelta: 0.001 });
  return <motion.div className="scroll-progress" style={{ scaleX }} aria-hidden="true" />;
}

/* ------------------------------------------------------------------ Curtain
   Rendered inside each keyed page: wipes up off the new page on enter,
   wipes up over the old page on exit. */
export function Curtain() {
  const reduce = useReducedMotion();
  if (reduce) return null;
  return (
    <>
      <motion.div
        className="curtain curtain-orange"
        initial={{ scaleY: 1 }}
        animate={{ scaleY: 0, transition: { duration: 0.7, ease: EASE, delay: 0.05 } }}
        exit={{ scaleY: 1, transition: { duration: 0.5, ease: EASE } }}
        style={{ originY: 0 }}
        aria-hidden="true"
      />
      <motion.div
        className="curtain curtain-dark"
        initial={{ scaleY: 1 }}
        animate={{ scaleY: 0, transition: { duration: 0.7, ease: EASE, delay: 0.15 } }}
        exit={{ scaleY: 1, transition: { duration: 0.5, ease: EASE, delay: 0.08 } }}
        style={{ originY: 0 }}
        aria-hidden="true"
      />
    </>
  );
}
