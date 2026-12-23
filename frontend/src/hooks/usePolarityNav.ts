import { useEffect, useState } from "react";

export type NavPolarity = "dark" | "light";

/**
 * Passive rAF detector mirroring Jockey's hard-edge dark (#000) <-> light (#FFF)
 * top navbar polarity transition (500ms ease). Zero ResizeObserver feedback loops!
 */
export function usePolarityNav(): { polarity: NavPolarity; scrolled: boolean } {
  const [state, setState] = useState<{ polarity: NavPolarity; scrolled: boolean }>({
    polarity: "dark",
    scrolled: false,
  });

  useEffect(() => {
    let raf = 0;
    const measure = () => {
      raf = 0;
      const probeY = 44; // Vertical center of fixed top navbar
      const bands = document.querySelectorAll<HTMLElement>("[data-polarity]");
      let active: NavPolarity = "dark";
      bands.forEach((el) => {
        const r = el.getBoundingClientRect();
        if (r.top <= probeY && r.bottom > probeY) {
          active = (el.getAttribute("data-polarity") as NavPolarity) || "dark";
        }
      });
      const scrolled = window.scrollY > 24;
      setState((prev) =>
        prev.polarity === active && prev.scrolled === scrolled
          ? prev
          : { polarity: active, scrolled }
      );
    };

    const onScroll = () => {
      if (!raf) raf = requestAnimationFrame(measure);
    };

    measure();
    window.addEventListener("scroll", onScroll, { passive: true });
    window.addEventListener("resize", onScroll, { passive: true });
    return () => {
      if (raf) cancelAnimationFrame(raf);
      window.removeEventListener("scroll", onScroll);
      window.removeEventListener("resize", onScroll);
    };
  }, []);

  return state;
}
