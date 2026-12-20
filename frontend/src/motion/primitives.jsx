/* Reusable motion building blocks (Framer Motion + Lenis).
   Everything here respects prefers-reduced-motion via useReducedMotion. */
import { Children, Fragment, cloneElement, useEffect, useRef, useState } from "react";
import {
  animate,
  motion,
  useAnimationFrame,
  useInView,
  useMotionValue,
  useReducedMotion,
  useScroll,
  useSpring,
  useTransform,
  useVelocity,
  wrap,
} from "framer-motion";

export const EASE = [0.22, 1, 0.36, 1];

/* ------------------------------------------------------------------ SplitText
   Words rise out of a mask, staggered. Screen readers get the plain text. */
export function SplitText({
  text,
  as: Tag = "span",
  className = "",
  delay = 0,
  stagger = 0.06,
  inView = false,
  highlight = [],
  highlightLines = [],
}) {
  const reduce = useReducedMotion();
  const ref = useRef(null);
  const seen = useInView(ref, { once: true, amount: 0.4 });
  const show = inView ? seen : true;
  const lines = String(text).split("\n");
  let index = 0;
  const MotionTag = motion[Tag] || motion.span;

  return (
    <MotionTag ref={ref} className={`split ${className}`} aria-label={String(text).replace(/\n/g, " ")}>
      {lines.map((line, li) => (
        <span className="split-line" key={li} aria-hidden="true">
          {line.split(" ").map((word, wi, words) => {
            const i = index++;
            const hot =
              highlightLines.includes(li) ||
              highlight.includes(word) ||
              highlight.includes(word.replace(/[.,!?]/g, ""));
            return (
              <Fragment key={`${li}-${wi}`}>
                <span className="split-mask">
                  <motion.span
                    className={`split-word ${hot ? "hot" : ""}`}
                    initial={reduce ? false : { y: "110%", rotate: 4 }}
                    animate={show ? { y: "0%", rotate: 0 } : undefined}
                    transition={{ delay: delay + i * stagger, duration: 0.9, ease: EASE }}
                  >
                    {word}
                  </motion.span>
                </span>
                {/* the space must sit outside the inline-block mask or it collapses */}
                {wi < words.length - 1 ? " " : null}
              </Fragment>
            );
          })}
        </span>
      ))}
    </MotionTag>
  );
}

/* ------------------------------------------------------------------ Reveal */
export function Reveal({ children, delay = 0, y = 32, className = "", as = "div", amount = 0.25 }) {
  const reduce = useReducedMotion();
  const MotionTag = motion[as] || motion.div;
  return (
    <MotionTag
      className={className}
      initial={reduce ? false : { opacity: 0, y, filter: "blur(6px)" }}
      whileInView={{ opacity: 1, y: 0, filter: "blur(0px)" }}
      viewport={{ once: true, amount }}
      transition={{ delay, duration: 0.8, ease: EASE }}
    >
      {children}
    </MotionTag>
  );
}

/* Stagger children in when the group scrolls into view. */
export function Stagger({ children, className = "", as = "div", gap = 0.07, amount = 0.2 }) {
  const reduce = useReducedMotion();
  const MotionTag = motion[as] || motion.div;
  return (
    <MotionTag
      className={className}
      initial="hidden"
      whileInView="show"
      viewport={{ once: true, amount }}
      variants={{ hidden: {}, show: { transition: { staggerChildren: reduce ? 0 : gap } } }}
    >
      {children}
    </MotionTag>
  );
}

export const itemVariants = {
  hidden: { opacity: 0, y: 26 },
  show: { opacity: 1, y: 0, transition: { duration: 0.7, ease: EASE } },
};

/* ------------------------------------------------------------------ Magnetic
   Pulls its child toward the pointer while hovered. */
export function Magnetic({ children, strength = 0.35, className = "" }) {
  const reduce = useReducedMotion();
  const ref = useRef(null);
  const x = useSpring(0, { stiffness: 220, damping: 16, mass: 0.4 });
  const y = useSpring(0, { stiffness: 220, damping: 16, mass: 0.4 });

  function move(e) {
    if (reduce || !ref.current) return;
    const r = ref.current.getBoundingClientRect();
    x.set((e.clientX - (r.left + r.width / 2)) * strength);
    y.set((e.clientY - (r.top + r.height / 2)) * strength);
  }
  function leave() {
    x.set(0);
    y.set(0);
  }
  return (
    <motion.span
      ref={ref}
      className={`magnetic ${className}`}
      style={{ x, y }}
      onPointerMove={move}
      onPointerLeave={leave}
    >
      {children}
    </motion.span>
  );
}

/* ------------------------------------------------------------------ TiltCard
   3D tilt + moving glare on hover. */
export function TiltCard({ children, className = "", max = 9, as = "article", variants }) {
  const reduce = useReducedMotion();
  const ref = useRef(null);
  const px = useMotionValue(0.5);
  const py = useMotionValue(0.5);
  const rx = useSpring(useTransform(py, [0, 1], [max, -max]), { stiffness: 180, damping: 18 });
  const ry = useSpring(useTransform(px, [0, 1], [-max, max]), { stiffness: 180, damping: 18 });
  const glare = useTransform(
    [px, py],
    ([a, b]) => `radial-gradient(420px circle at ${a * 100}% ${b * 100}%, rgba(255,122,69,0.22), transparent 55%)`
  );
  const MotionTag = motion[as] || motion.article;

  function move(e) {
    if (reduce || !ref.current) return;
    const r = ref.current.getBoundingClientRect();
    px.set((e.clientX - r.left) / r.width);
    py.set((e.clientY - r.top) / r.height);
  }
  function leave() {
    px.set(0.5);
    py.set(0.5);
  }
  return (
    <MotionTag
      ref={ref}
      className={`tilt ${className}`}
      style={reduce ? undefined : { rotateX: rx, rotateY: ry, transformPerspective: 900 }}
      onPointerMove={move}
      onPointerLeave={leave}
      variants={variants}
    >
      {!reduce && <motion.span className="tilt-glare" style={{ background: glare }} aria-hidden="true" />}
      {children}
    </MotionTag>
  );
}

/* ------------------------------------------------------------------ CountUp */
export function CountUp({ value, duration = 1.6, decimals = 0, suffix = "" }) {
  const reduce = useReducedMotion();
  const ref = useRef(null);
  const inView = useInView(ref, { once: true, amount: 0.6 });
  const target = Number(value);
  const [shown, setShown] = useState(reduce || !Number.isFinite(target) ? target : 0);

  useEffect(() => {
    if (!inView || reduce || !Number.isFinite(target)) {
      setShown(target);
      return undefined;
    }
    const controls = animate(0, target, {
      duration,
      ease: EASE,
      onUpdate: (v) => setShown(v),
    });
    return () => controls.stop();
  }, [inView, target, duration, reduce]);

  if (!Number.isFinite(target)) return <span ref={ref}>{value}</span>;
  const text = decimals
    ? shown.toFixed(decimals)
    : Math.round(shown).toLocaleString();
  return (
    <span ref={ref} className="countup">
      {text}
      {suffix}
    </span>
  );
}

/* ------------------------------------------------------------------ Scramble
   Decodes `text` from random glyphs whenever it changes — the product in one effect. */
const GLYPHS = "abcdefghijklmnopqrstuvwxyz";

export function Scramble({ text, duration = 900, className = "" }) {
  const reduce = useReducedMotion();
  const [out, setOut] = useState(text);
  const frame = useRef(0);

  useEffect(() => {
    if (reduce) {
      setOut(text);
      return undefined;
    }
    const start = performance.now();
    const chars = [...text];
    const tick = (now) => {
      const t = Math.min(1, (now - start) / duration);
      const settled = Math.floor(t * chars.length);
      setOut(
        chars
          .map((c, i) =>
            i < settled || c === " " ? c : GLYPHS[Math.floor(Math.random() * GLYPHS.length)]
          )
          .join("")
      );
      if (t < 1) frame.current = requestAnimationFrame(tick);
    };
    frame.current = requestAnimationFrame(tick);
    return () => cancelAnimationFrame(frame.current);
  }, [text, duration, reduce]);

  return (
    <span className={className} aria-label={text}>
      <span aria-hidden="true">{out}</span>
    </span>
  );
}

/* ------------------------------------------------------------------ Marquee
   Infinite ticker whose speed and direction follow scroll velocity (Lenis drives
   window scroll, so Framer's useScroll sees the smoothed value). */
export function Marquee({ children, baseVelocity = -2, className = "" }) {
  const reduce = useReducedMotion();
  const baseX = useMotionValue(0);
  const { scrollY } = useScroll();
  const velocity = useVelocity(scrollY);
  const smooth = useSpring(velocity, { damping: 50, stiffness: 400 });
  const factor = useTransform(smooth, [-1500, 0, 1500], [-4, 0, 4], { clamp: false });
  const x = useTransform(baseX, (v) => `${wrap(-50, 0, v)}%`);
  const dir = useRef(1);

  useAnimationFrame((_, delta) => {
    if (reduce) return;
    const f = factor.get();
    if (f < 0) dir.current = -1;
    else if (f > 0) dir.current = 1;
    const move = dir.current * baseVelocity * (delta / 1000) * (1 + Math.abs(f));
    baseX.set(baseX.get() + move);
  });

  const items = Children.toArray(children);
  return (
    <div className={`marquee ${className}`} aria-hidden="true">
      <motion.div className="marquee-track" style={{ x }}>
        {items.map((c, i) => cloneElement(c, { key: `a-${i}` }))}
        {items.map((c, i) => cloneElement(c, { key: `b-${i}` }))}
      </motion.div>
    </div>
  );
}

/* ------------------------------------------------------------------ Parallax */
export function Parallax({ children, speed = 0.2, className = "" }) {
  const reduce = useReducedMotion();
  const ref = useRef(null);
  const { scrollYProgress } = useScroll({ target: ref, offset: ["start end", "end start"] });
  const y = useTransform(scrollYProgress, [0, 1], [`${speed * 100}%`, `${-speed * 100}%`]);
  return (
    <motion.div ref={ref} className={className} style={reduce ? undefined : { y }}>
      {children}
    </motion.div>
  );
}
