import React, { useEffect, useRef, useState } from "react";
import type { ResultsSummary } from "../../types/eduask";
import { JockeyPill } from "../primitives/JockeyPill";
import { ModelsStage3D } from "../canvas/ModelsStage3D";

interface ModelsSectionProps {
  results: ResultsSummary;
  minimalMotion: boolean;
}

/**
 * Zona 05 [LIGHT #FFFFFF] — Mengenal 2 Model AI (Bi-LSTM & DistilBERT) + LIME
 * dijelaskan dengan bahasa yang ramah orang awam sambil mempertahankan visual 3D Jockey.
 */
export const ModelsSection: React.FC<ModelsSectionProps> = ({ results, minimalMotion }) => {
  const trackRef = useRef<HTMLDivElement>(null);
  const [scrollAct, setScrollAct] = useState<0 | 1 | 2>(1);
  const [manualOverride, setManualOverride] = useState<0 | 1 | 2 | null>(null);

  const activeAct = manualOverride ?? scrollAct;

  useEffect(() => {
    let raf = 0;
    const measure = () => {
      raf = 0;
      const el = trackRef.current;
      if (!el) return;
      const rect = el.getBoundingClientRect();
      const maxScroll = Math.max(1, el.offsetHeight - window.innerHeight);
      const raw = Math.max(0, Math.min(1, -rect.top / maxScroll));
      const next: 0 | 1 | 2 = raw < 0.34 ? 0 : raw < 0.72 ? 1 : 2;
      setScrollAct((prev) => {
        if (prev !== next) {
          setManualOverride(null);
          return next;
        }
        return prev;
      });
    };

    const onScroll = () => {
      if (!raf) raf = requestAnimationFrame(measure);
    };
    measure();
    window.addEventListener("scroll", onScroll, { passive: true });
    return () => {
      if (raf) cancelAnimationFrame(raf);
      window.removeEventListener("scroll", onScroll);
    };
  }, []);

  const acts = [
    {
      pill: "Bi-LSTM",
      title: "Bi-LSTM: Super cepat dan ringan, langsung jawab dalam 0,018 detik.",
      desc: `Model Bi-LSTM membaca kalimat dari kiri-ke-kanan dan kanan-ke-kiri sekaligus. Ukurannya sangat ringan (${results.bilstm.model_size_mb.toFixed(
        1
      )} MB) dengan ketepatan ${(results.bilstm.accuracy * 100).toFixed(
        2
      )}%, sehingga cocok dipakai langsung di laptop atau web praktikum biasa.`,
    },
    {
      pill: "DistilBERT",
      title: "DistilBERT: Lebih cermat memahami istilah ngoding & kalimat panjang.",
      desc: `Model DistilBERT meraih ketepatan tertinggi ${(
        results.distilbert.accuracy * 100
      ).toFixed(2)}% (unggul +${(results.comparison.accuracy_diff * 100).toFixed(
        2
      )}% dari Bi-LSTM) dan sangat jitu mengenali pertanyaan Bagus hingga ${(
        results.distilbert.roc_auc_per_class.HQ * 100
      ).toFixed(2)}%.`,
    },
    {
      pill: "LIME + Panduan",
      title: "LIME: Menunjukkan alasan di balik nilai agar pengguna benar-benar belajar.",
      desc: "Agar penilaian AI tidak seperti kotak hitam yang misterius, LIME menandai kata-kata penyebab nilai lalu menyandingkannya dengan 6 saran perbaikan yang mudah diikuti pelajar.",
    },
  ];

  const heatmapCallouts = [
    {
      label: `Deteksi Soal Bagus · ${(results.distilbert.roc_auc_per_class.HQ * 100).toFixed(1)}%`,
      pos: "top-[16%] left-[8%] lg:left-[14%]",
      stemH: "h-10",
    },
    {
      label: `Teruji Statistik · 15.000 Soal Nyata`,
      pos: "top-[12%] right-[8%] lg:right-[15%]",
      stemH: "h-12",
    },
    {
      label: `+${results.comparison.contingency.distilbert_only_correct.toLocaleString()} Soal Diselamatkan DistilBERT`,
      pos: "bottom-[16%] left-[12%] lg:left-[20%]",
      stemH: "h-9",
    },
    {
      label: `Akurasi Total ${(results.distilbert.accuracy * 100).toFixed(2)}% (+${(
        results.comparison.accuracy_diff * 100
      ).toFixed(2)}%)`,
      pos: "bottom-[14%] right-[10%] lg:right-[18%]",
      stemH: "h-9",
    },
  ];

  const current = acts[activeAct];

  return (
    <section id="models" data-polarity="light" className="light bg-white text-[#1D1C1B]">
      {/* === DESKTOP STICKY 3-ACT 3D STAGE (>= 768px) === */}
      <div ref={trackRef} className="hidden md:block relative h-[260vh]">
        <div className="sticky top-0 h-[100dvh] w-full flex flex-col justify-between pt-24 pb-10 px-6 md:px-10 max-w-[1920px] mx-auto overflow-hidden">
          <div className="relative z-20 text-center max-w-[800px] mx-auto space-y-4">
            <div className="flex items-center justify-center gap-2 flex-wrap">
              <JockeyPill variant="light">MENGENAL 2 MODEL AI</JockeyPill>
              <div className="inline-flex items-center p-1 rounded-[12px] bg-[#F5F5F4] border border-black/[0.08]">
                {acts.map((a, idx) => (
                  <button
                    key={a.pill}
                    type="button"
                    onClick={() => setManualOverride(idx as 0 | 1 | 2)}
                    className={`h-[30px] px-3 rounded-[9px] font-mono-tech text-[10.5px] uppercase tracking-[0.03em] transition-colors cursor-pointer whitespace-nowrap ${
                      activeAct === idx
                        ? "bg-[#141414] text-white"
                        : "text-[#525252] hover:text-[#1D1C1B]"
                    }`}
                  >
                    0{idx + 1} · {a.pill}
                  </button>
                ))}
              </div>
            </div>

            <h2 className="font-display text-[36px] lg:text-[46px] font-normal leading-[1.1] tracking-[-0.025em] text-[#1D1C1B] m-0">
              {current.title}
            </h2>
            <p className="text-[15.5px] text-[#525252] leading-[1.58] max-w-[640px] mx-auto m-0">
              {current.desc}
            </p>
          </div>

          <div className="relative flex-1 min-h-[340px] w-full my-2">
            <ModelsStage3D actIndex={activeAct} minimalMotion={minimalMotion} />

            <div
              className={`pointer-events-none absolute inset-0 z-10 transition-opacity duration-500 ${
                activeAct === 1 ? "opacity-100" : "opacity-0"
              }`}
            >
              {heatmapCallouts.map((c) => (
                <div key={c.label} className={`absolute ${c.pos} flex flex-col items-center`}>
                  <span className="px-3 py-1.5 rounded-[10px] bg-white/95 border border-black/12 shadow-[0_10px_28px_rgba(0,0,0,0.08)] font-mono-tech text-[11px] font-medium text-[#1D1C1B] whitespace-nowrap">
                    {c.label}
                  </span>
                  <span className={`w-[1px] ${c.stemH} bg-black/25`} />
                  <span className="w-2 h-2 rounded-full bg-[#1D1C1B] ring-4 ring-white" />
                </div>
              ))}
            </div>
          </div>

          <div className="relative z-20 flex items-center justify-center gap-6 font-mono-tech text-[11px] text-[#525252]">
            {acts.map((a, idx) => (
              <button
                key={a.pill}
                type="button"
                onClick={() => setManualOverride(idx as 0 | 1 | 2)}
                className={`flex items-center gap-2 cursor-pointer transition-colors ${
                  activeAct === idx ? "text-[#1D1C1B] font-medium" : "text-black/40 hover:text-black/70"
                }`}
              >
                <span
                  className={`h-1.5 rounded-full transition-all ${
                    activeAct === idx ? "w-8 bg-[#1D1C1B]" : "w-2 bg-black/20"
                  }`}
                />
                <span>{a.pill}</span>
              </button>
            ))}
          </div>
        </div>
      </div>

      {/* === TAMPILAN MOBILE (< 768px) === */}
      <div className="md:hidden py-16 px-5 space-y-6">
        <div className="text-center space-y-3">
          <JockeyPill variant="light">MENGENAL 2 MODEL AI</JockeyPill>
          <h2 className="font-display text-[30px] font-normal leading-[1.12] text-[#1D1C1B]">
            Cara Kerja Bi-LSTM, DistilBERT, &amp; LIME
          </h2>
        </div>

        <div className="grid grid-cols-3 gap-1.5 p-1 rounded-[12px] bg-[#F5F5F4] border border-black/10">
          {acts.map((a, idx) => (
            <button
              key={a.pill}
              type="button"
              onClick={() => setManualOverride(idx as 0 | 1 | 2)}
              className={`h-[38px] rounded-[9px] font-mono-tech text-[10.5px] cursor-pointer whitespace-nowrap ${
                activeAct === idx ? "bg-[#141414] text-white" : "text-[#525252]"
              }`}
            >
              {a.pill}
            </button>
          ))}
        </div>

        <div className="h-[250px] rounded-[20px] border border-black/10 overflow-hidden bg-white">
          <ModelsStage3D actIndex={activeAct} minimalMotion={minimalMotion} />
        </div>

        <div className="space-y-2 text-center">
          <h3 className="font-display text-[21px] font-normal text-[#1D1C1B] leading-snug">
            {current.title}
          </h3>
          <p className="text-[14.5px] text-[#525252] leading-relaxed m-0">{current.desc}</p>
        </div>

        <div className="flex flex-wrap justify-center gap-2">
          {heatmapCallouts.map((c) => (
            <span
              key={c.label}
              className="px-2.5 py-1 rounded-[8px] bg-[#FAF9F7] border border-black/10 font-mono-tech text-[10.5px] text-[#1D1C1B] whitespace-nowrap"
            >
              {c.label}
            </span>
          ))}
        </div>
      </div>
    </section>
  );
};
