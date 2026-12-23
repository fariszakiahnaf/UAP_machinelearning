import { useEffect } from "react";
import Lenis from "lenis";

/**
 * Lenis smooth inertial wheel scroll — identical to Jockey's smooth scroll engine.
 * Automatically pauses when modal is open and disables wheel hijacking on touch/minimal motion.
 */
export function useSmoothScroll(minimalMotion: boolean, locked: boolean): void {
  useEffect(() => {
    if (minimalMotion) return;
    const isTouch =
      typeof window !== "undefined" &&
      ("ontouchstart" in window || navigator.maxTouchPoints > 0);
    if (isTouch) return;

    const lenis = new Lenis({
      lerp: 0.085,
      smoothWheel: true,
      wheelMultiplier: 0.95,
    });

    let raf = 0;
    const loop = (time: number) => {
      lenis.raf(time);
      raf = requestAnimationFrame(loop);
    };
    raf = requestAnimationFrame(loop);

    (window as unknown as { __eduaskLenis?: Lenis }).__eduaskLenis = lenis;

    return () => {
      cancelAnimationFrame(raf);
      lenis.destroy();
      delete (window as unknown as { __eduaskLenis?: Lenis }).__eduaskLenis;
    };
  }, [minimalMotion]);

  useEffect(() => {
    const lenis = (window as unknown as { __eduaskLenis?: Lenis }).__eduaskLenis;
    if (!lenis) return;
    if (locked) lenis.stop();
    else lenis.start();
  }, [locked]);
}

export function scrollToSection(sectionId: string): void {
  const target = document.getElementById(sectionId);
  if (!target) return;
  const lenis = (window as unknown as { __eduaskLenis?: Lenis }).__eduaskLenis;
  if (lenis) {
    lenis.scrollTo(target, { offset: -64, duration: 1.0 });
  } else {
    target.scrollIntoView({ behavior: "smooth", block: "start" });
  }
}
