import React, { useEffect, useRef } from "react";

interface FooterTrackingCanvasProps {
  minimalMotion: boolean;
}

/**
 * Zona 10 [DARK #000000] — Canvas neon animatif dengan label ramah pengguna awam.
 */
export const FooterTrackingCanvas: React.FC<FooterTrackingCanvasProps> = ({ minimalMotion }) => {
  const canvasRef = useRef<HTMLCanvasElement>(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = canvas.getContext("2d");
    if (!ctx) return;

    let visible = false;
    const io = new IntersectionObserver(
      (entries) => {
        visible = entries[0]?.isIntersecting ?? false;
      },
      { threshold: 0.05 }
    );
    io.observe(canvas);

    let W = 1;
    let H = 1;
    const resize = () => {
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      W = Math.max(1, canvas.clientWidth);
      H = Math.max(1, canvas.clientHeight);
      canvas.width = Math.floor(W * dpr);
      canvas.height = Math.floor(H * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    };
    resize();
    window.addEventListener("resize", resize, { passive: true });

    const boxes = [
      { label: "BAGUS · 96.7%", baseX: 0.22, baseY: 0.42, w: 126, h: 68, phase: 0.0 },
      { label: "LIME · KATA ERROR +0.24", baseX: 0.54, baseY: 0.34, w: 174, h: 74, phase: 1.9 },
      { label: "KELENGKAPAN · 100/100", baseX: 0.78, baseY: 0.56, w: 158, h: 62, phase: 3.4 },
    ];

    let t = 0;
    let rafId = 0;

    const draw = () => {
      rafId = requestAnimationFrame(draw);
      if (!visible) return;
      if (!minimalMotion) t += 0.012;

      ctx.fillStyle = "#000000";
      ctx.fillRect(0, 0, W, H);

      const glow = ctx.createRadialGradient(W * 0.55, H * 0.48, 20, W * 0.55, H * 0.48, W * 0.52);
      glow.addColorStop(0, "rgba(255, 105, 160, 0.20)");
      glow.addColorStop(0.45, "rgba(255, 122, 60, 0.12)");
      glow.addColorStop(1, "rgba(0, 0, 0, 0)");
      ctx.fillStyle = glow;
      ctx.fillRect(0, 0, W, H);

      const grad = ctx.createLinearGradient(0, 0, W, H);
      grad.addColorStop(0, "rgba(255, 105, 160, 0.55)");
      grad.addColorStop(0.5, "rgba(255, 122, 60, 0.52)");
      grad.addColorStop(1, "rgba(255, 207, 156, 0.45)");

      const lines = 9;
      for (let l = 0; l < lines; l++) {
        ctx.beginPath();
        const yBase = H * (0.22 + (l / lines) * 0.62);
        const amp = 18 + l * 4.5;
        for (let x = 0; x <= W; x += 18) {
          const nx = x / W;
          const y =
            yBase +
            Math.sin(nx * 5.2 + t * (0.9 + l * 0.06) + l * 0.6) * amp +
            Math.cos(nx * 10.5 - t * 0.7 + l) * (amp * 0.32);
          if (x === 0) ctx.moveTo(x, y);
          else ctx.lineTo(x, y);
        }
        ctx.strokeStyle = grad;
        ctx.lineWidth = l % 3 === 0 ? 1.35 : 0.75;
        ctx.globalAlpha = 0.28 + (l / lines) * 0.35;
        ctx.stroke();
      }
      ctx.globalAlpha = 1;

      boxes.forEach((b) => {
        const bx = W * b.baseX + Math.sin(t * 0.8 + b.phase) * 26 - b.w / 2;
        const by = H * b.baseY + Math.cos(t * 0.7 + b.phase) * 16 - b.h / 2;

        ctx.fillStyle = "rgba(255, 105, 160, 0.07)";
        ctx.fillRect(bx, by, b.w, b.h);

        ctx.strokeStyle = "rgba(255, 255, 255, 0.55)";
        ctx.lineWidth = 1;
        ctx.strokeRect(bx, by, b.w, b.h);

        const c = 8;
        ctx.strokeStyle = "#FFFFFF";
        ctx.lineWidth = 1.6;
        ctx.beginPath();
        ctx.moveTo(bx, by + c);
        ctx.lineTo(bx, by);
        ctx.lineTo(bx + c, by);
        ctx.moveTo(bx + b.w - c, by);
        ctx.lineTo(bx + b.w, by);
        ctx.lineTo(bx + b.w, by + c);
        ctx.moveTo(bx, by + b.h - c);
        ctx.lineTo(bx, by + b.h);
        ctx.lineTo(bx + c, by + b.h);
        ctx.moveTo(bx + b.w - c, by + b.h);
        ctx.lineTo(bx + b.w, by + b.h);
        ctx.lineTo(bx + b.w, by + b.h - c);
        ctx.stroke();

        ctx.font = "500 9.5px 'Geist Mono', monospace";
        const tw = ctx.measureText(b.label).width + 12;
        ctx.fillStyle = "rgba(255, 255, 255, 0.94)";
        ctx.fillRect(bx, by - 18, tw, 16);
        ctx.fillStyle = "#000000";
        ctx.fillText(b.label, bx + 6, by - 6.5);
      });

      const topMask = ctx.createLinearGradient(0, 0, 0, H * 0.35);
      topMask.addColorStop(0, "rgba(0,0,0,0.92)");
      topMask.addColorStop(1, "rgba(0,0,0,0)");
      ctx.fillStyle = topMask;
      ctx.fillRect(0, 0, W, H * 0.35);

      const botMask = ctx.createLinearGradient(0, H * 0.65, 0, H);
      botMask.addColorStop(0, "rgba(0,0,0,0)");
      botMask.addColorStop(1, "rgba(0,0,0,0.96)");
      ctx.fillStyle = botMask;
      ctx.fillRect(0, H * 0.65, W, H * 0.35);
    };

    draw();

    return () => {
      cancelAnimationFrame(rafId);
      io.disconnect();
      window.removeEventListener("resize", resize);
    };
  }, [minimalMotion]);

  return (
    <canvas
      ref={canvasRef}
      aria-hidden="true"
      className="w-full h-full block pointer-events-none"
    />
  );
};
