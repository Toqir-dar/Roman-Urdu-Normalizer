import { useEffect, useRef, useState } from "react";
import { NavLink, Route, Routes, useLocation } from "react-router-dom";
import {
  AnimatePresence,
  MotionConfig,
  motion,
  useMotionValueEvent,
  useReducedMotion,
  useScroll,
  useTransform,
} from "framer-motion";
import { ReactLenis, useLenis } from "lenis/react";
import { api } from "./api.js";
import { Cursor, Curtain, ScrollProgress } from "./motion/chrome.jsx";
import { EASE, Magnetic } from "./motion/primitives.jsx";
import Home from "./pages/Home.jsx";
import Studio from "./pages/Studio.jsx";
import Accuracy from "./pages/Accuracy.jsx";
import Corpus from "./pages/Corpus.jsx";
import Archive from "./pages/Archive.jsx";

const NAV = [
  { to: "/", label: "Home" },
  { to: "/studio", label: "Studio" },
  { to: "/accuracy", label: "Accuracy" },
  { to: "/corpus", label: "Corpus" },
  { to: "/archive", label: "Archive" },
];

/* Header slides away while scrolling down, returns on scroll up. */
function useHideOnScroll() {
  const { scrollY } = useScroll();
  const [hidden, setHidden] = useState(false);
  const last = useRef(0);
  useMotionValueEvent(scrollY, "change", (y) => {
    const diff = y - last.current;
    if (y < 120) setHidden(false);
    else if (diff > 6) setHidden(true);
    else if (diff < -6) setHidden(false);
    last.current = y;
  });
  return hidden;
}

function Header() {
  const [open, setOpen] = useState(false);
  const hidden = useHideOnScroll();
  const location = useLocation();
  useEffect(() => setOpen(false), [location.pathname]);

  return (
    <motion.header
      className="topbar"
      animate={{ y: hidden && !open ? "-110%" : "0%" }}
      transition={{ duration: 0.45, ease: EASE }}
    >
      <NavLink to="/" className="logo" data-cursor="Home">
        <motion.span className="logo-mark" whileHover={{ rotate: -8, scale: 1.08 }}>
          R
        </motion.span>
        <span>
          RUMI
          <small>Roman Urdu, cleaned</small>
        </span>
      </NavLink>
      <button
        className="menu-btn"
        type="button"
        aria-expanded={open}
        aria-label={open ? "Close menu" : "Open menu"}
        onClick={() => setOpen((v) => !v)}
      >
        {open ? "Close" : "Menu"}
      </button>
      <nav className="nav">
        {NAV.map((item) => (
          <NavLink key={item.to} to={item.to} end={item.to === "/"}>
            {({ isActive }) => (
              <>
                {isActive && (
                  <motion.span
                    layoutId="nav-pill"
                    className="nav-pill"
                    transition={{ type: "spring", stiffness: 380, damping: 32 }}
                  />
                )}
                <span className="nav-label">{item.label}</span>
              </>
            )}
          </NavLink>
        ))}
      </nav>
      <Magnetic className="cta-wrap">
        <NavLink to="/studio" className="cta" data-cursor="Try">
          Open studio
        </NavLink>
      </Magnetic>

      <AnimatePresence>
        {open && (
          <motion.nav
            className="mobile-nav"
            initial={{ clipPath: "inset(0 0 100% 0 round 18px)" }}
            animate={{ clipPath: "inset(0 0 0% 0 round 18px)" }}
            exit={{ clipPath: "inset(0 0 100% 0 round 18px)" }}
            transition={{ duration: 0.5, ease: EASE }}
          >
            {NAV.map((item, i) => (
              <motion.div
                key={item.to}
                initial={{ opacity: 0, y: 18 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: 0.08 + i * 0.05, duration: 0.45, ease: EASE }}
              >
                <NavLink to={item.to} end={item.to === "/"}>
                  <span>0{i + 1}</span>
                  {item.label}
                </NavLink>
              </motion.div>
            ))}
          </motion.nav>
        )}
      </AnimatePresence>
    </motion.header>
  );
}

function Footer({ status }) {
  const ref = useRef(null);
  const reduce = useReducedMotion();
  const { scrollYProgress } = useScroll({ target: ref, offset: ["start end", "end end"] });
  const y = useTransform(scrollYProgress, [0, 1], ["45%", "0%"]);
  const opacity = useTransform(scrollYProgress, [0, 1], [0.15, 1]);

  return (
    <footer className="footer" ref={ref}>
      <div className="footer-row">
        <p>RUMI · Group 3</p>
        <p>
          {status?.hardware?.cuda ? "GPU runtime" : "CPU runtime"}
          {status?.hardware?.adapter_ready ? " · rewrite model ready" : ""}
        </p>
      </div>
      <motion.div className="footer-mark" style={reduce ? undefined : { y, opacity }} aria-hidden="true">
        RUMI
      </motion.div>
    </footer>
  );
}

function Pages({ status }) {
  const location = useLocation();
  const lenis = useLenis();

  return (
    <AnimatePresence
      mode="wait"
      onExitComplete={() => {
        // reset only after the old page has left, so the exit never jumps
        lenis?.scrollTo(0, { immediate: true, force: true });
        window.scrollTo(0, 0);
      }}
    >
      <motion.main
        key={location.pathname}
        initial={{ opacity: 0 }}
        animate={{ opacity: 1, transition: { duration: 0.35, delay: 0.1 } }}
        exit={{ opacity: 1, transition: { duration: 0.55 } }}
      >
        <Curtain />
        <Routes location={location}>
          <Route path="/" element={<Home status={status} />} />
          <Route path="/studio" element={<Studio status={status} />} />
          <Route path="/accuracy" element={<Accuracy />} />
          <Route path="/corpus" element={<Corpus />} />
          <Route path="/archive" element={<Archive />} />
        </Routes>
      </motion.main>
    </AnimatePresence>
  );
}

export default function App() {
  const [status, setStatus] = useState(null);
  const reduce = useReducedMotion();

  useEffect(() => {
    api("/api/status").then(setStatus).catch(() => setStatus(null));
  }, []);

  return (
    <MotionConfig reducedMotion="user">
      <ReactLenis
        root
        options={{
          lerp: reduce ? 1 : 0.085,
          smoothWheel: !reduce,
          wheelMultiplier: 1,
          touchMultiplier: 1.4,
        }}
      >
        <div className="app">
          <div className="grain" aria-hidden="true" />
          <ScrollProgress />
          <Cursor />
          <Header />
          <Pages status={status} />
          <Footer status={status} />
        </div>
      </ReactLenis>
    </MotionConfig>
  );
}
