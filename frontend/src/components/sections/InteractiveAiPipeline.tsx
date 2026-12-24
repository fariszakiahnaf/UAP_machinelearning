import React, { useEffect, useRef, useState } from "react";
import { AnimatePresence, motion } from "framer-motion";
import {
  ArrowRight,
  CheckCircle2,
  ChevronLeft,
  ChevronRight,
  Cpu,
  FileText,
  Pause,
  Play,
  ShieldCheck,
  Sparkles,
  XCircle,
} from "lucide-react";
import type { ResultsSummary } from "../../types/eduask";
import { scrollToSection } from "../../hooks/useSmoothScroll";

interface InteractiveAiPipelineProps {
  results: ResultsSummary;
  minimalMotion: boolean;
}

type SampleScenario = "hq" | "close";

const STAGES = [
  {
    step: 1,
    code: "01",
    shortTitle: "Teks Masuk",
    fullTitle: "1. Pertanyaan & Format Mentah Masuk",
    accent: "#FF7A59",
    accentBg: "rgba(255, 122, 89, 0.14)",
    accentBorder: "rgba(255, 122, 89, 0.55)",
    icon: FileText,
    caption: "Pertanyaan dari pelajar atau Stack Overflow sering masih membawa tag HTML (<p>, <code>) atau ditulis dalam Bahasa Indonesia.",
  },
  {
    step: 2,
    code: "02",
    shortTitle: "Pembersihan",
    fullTitle: "2. Bersihkan 'Contekan' HTML & Siapkan Bahasa",
    accent: "#A6EF80",
    accentBg: "rgba(166, 239, 128, 0.14)",
    accentBorder: "rgba(166, 239, 128, 0.55)",
    icon: ShieldCheck,
    caption: "Tag HTML bawaan dibersihkan (100% → 4,3%) agar AI tidak curang menebak dari format, sementara kode seperti vector<int> tetap utuh & Bahasa Indonesia diterjemahkan otomatis.",
  },
  {
    step: 3,
    code: "03",
    shortTitle: "Penilaian AI",
    fullTitle: "3. Bi-LSTM & DistilBERT Menilai Kualitas",
    accent: "#FFCF9C",
    accentBg: "rgba(255, 207, 156, 0.14)",
    accentBorder: "rgba(255, 207, 156, 0.55)",
    icon: Cpu,
    caption: "Teks bersih dibaca oleh Bi-LSTM (cepat 0,018 detik) dan DistilBERT (paling akurat 75,34%) untuk menghitung peluang 3 tingkat kualitas.",
  },
  {
    step: 4,
    code: "04",
    shortTitle: "LIME & Saran",
    fullTitle: "4. Alasan Kata LIME + 6 Saran Perbaikan",
    accent: "#FF8FBF",
    accentBg: "rgba(255, 143, 191, 0.14)",
    accentBorder: "rgba(255, 143, 191, 0.55)",
    icon: Sparkles,
    caption: "LIME menandai kata penyebab nilai (hijau = menguatkan, merah = melemahkan) dan sistem menyusun 6 checklist perbaikan agar pertanyaan makin jelas.",
  },
] as const;

const SCENARIOS: Record<
  SampleScenario,
  {
    label: string;
    rawHtmlPrefix: string;
    coreSnippet: string;
    rawHtmlSuffix: string;
    cleanSnippet: string;
    preservedCode: string;
    verdictLabel: string;
    verdictColor: string;
    biScore: number;
    dtScore: number;
    limeTokens: { word: string; weight: string; positive: boolean; note: string }[];
    mcveScore: number;
    mcveChecks: { name: string; ok: boolean }[];
  }
> = {
  hq: {
    label: "Contoh Soal Bagus",
    rawHtmlPrefix: "<p><code>",
    coreSnippet: "pd.read_html(url) raises ImportError: html5lib not found",
    rawHtmlSuffix: "</code></p>",
    cleanSnippet: "pd.read_html(url) raises ImportError: html5lib not found",
    preservedCode: "vector<int> & pd.read_html() tetap utuh",
    verdictLabel: "✓ Bagus & Siap Dijawab (HQ)",
    verdictColor: "#A6EF80",
    biScore: 93.2,
    dtScore: 96.7,
    limeTokens: [
      { word: "importerror", weight: "+0.24", positive: true, note: "pesan error jelas" },
      { word: "html5lib", weight: "+0.19", positive: true, note: "library spesifik" },
      { word: "read_html", weight: "+0.15", positive: true, note: "kode nyata" },
    ],
    mcveScore: 100,
    mcveChecks: [
      { name: "Judul jelas", ok: true },
      { name: "Ada kode", ok: true },
      { name: "Ada error", ok: true },
      { name: "Sudah coba", ok: true },
      { name: "Topik tepat", ok: true },
      { name: "Bahasa rapi", ok: true },
    ],
  },
  close: {
    label: "Contoh Kurang Jelas",
    rawHtmlPrefix: "<p>",
    coreSnippet: "Print list content in a given order, urgent pls help!",
    rawHtmlSuffix: "</p>",
    cleanSnippet: "Print list content in a given order, urgent pls help!",
    preservedCode: "Tag <p> dibuang, kalimat asli tetap terbaca utuh",
    verdictLabel: "✕ Kurang Jelas (LQ_CLOSE)",
    verdictColor: "#FF7A59",
    biScore: 57.5,
    dtScore: 85.4,
    limeTokens: [
      { word: "urgent", weight: "−0.21", positive: false, note: "frasa memohon" },
      { word: "order", weight: "+0.14", positive: true, note: "terlalu umum" },
      { word: "help", weight: "−0.16", positive: false, note: "tanpa detail error" },
    ],
    mcveScore: 45,
    mcveChecks: [
      { name: "Judul jelas", ok: true },
      { name: "Ada kode", ok: false },
      { name: "Ada error", ok: false },
      { name: "Sudah coba", ok: false },
      { name: "Topik tepat", ok: true },
      { name: "Bahasa rapi", ok: false },
    ],
  },
};

/**
 * Interactive Animated 4-Stage AI Pipeline (Section 3.3 — Cara Kerja AI).
 * Follows /ui-ux-pro-max rules:
 * - Clear multi-step progress indicator ("Tahap X / 4")
 * - User-controlled Play/Pause + clickable nodes + keyboard arrow nav (no forced infinite distraction)
 * - Auto-pauses offscreen via IntersectionObserver & respects minimalMotion
 * - 100% GPU-composited animations (transform & opacity)
 */
export const InteractiveAiPipeline: React.FC<InteractiveAiPipelineProps> = ({
  results,
  minimalMotion,
}) => {
  const containerRef = useRef<HTMLDivElement>(null);
  const [activeIdx, setActiveIdx] = useState<number>(0);
  const [scenario, setScenario] = useState<SampleScenario>("hq");
  const [isPlaying, setIsPlaying] = useState<boolean>(!minimalMotion);
  const [inView, setInView] = useState<boolean>(false);

  // Only advance automatically when visible in viewport AND playing AND motion is enabled
  useEffect(() => {
    const el = containerRef.current;
    if (!el) return;
    const io = new IntersectionObserver(
      (entries) => setInView(entries[0]?.isIntersecting ?? false),
      { threshold: 0.25 }
    );
    io.observe(el);
    return () => io.disconnect();
  }, []);

  useEffect(() => {
    if (!isPlaying || !inView || minimalMotion) return;
    const id = window.setInterval(() => {
      setActiveIdx((prev) => (prev + 1) % STAGES.length);
    }, 3400);
    return () => window.clearInterval(id);
  }, [isPlaying, inView, minimalMotion]);

  const stage = STAGES[activeIdx];
  const data = SCENARIOS[scenario];

  const handleSelectStage = (idx: number) => {
    setActiveIdx(idx);
    setIsPlaying(false); // Give user immediate full control on manual click
  };

  const handleKeyNav = (e: React.KeyboardEvent) => {
    if (e.key === "ArrowRight") {
      e.preventDefault();
      handleSelectStage((activeIdx + 1) % STAGES.length);
    } else if (e.key === "ArrowLeft") {
      e.preventDefault();
      handleSelectStage((activeIdx + STAGES.length - 1) % STAGES.length);
    }
  };

  return (
    <div
      ref={containerRef}
      onKeyDown={handleKeyNav}
      className="rounded-[28px] bg-[#060606] border border-white/10 p-5 sm:p-6 space-y-5 shadow-[0_24px_70px_rgba(0,0,0,0.8)]"
    >
      {/* === TOP BAR: PROGRESS INDICATOR + SCENARIO SWITCH + PLAY/PAUSE === */}
      <div className="flex items-center justify-between flex-wrap gap-3 pb-4 border-b border-white/10">
        <div className="flex items-center gap-2.5">
          <span
            className="inline-flex items-center px-2.5 py-1 rounded-[8px] font-mono-tech text-[10.5px] font-medium uppercase tracking-[0.06em] whitespace-nowrap"
            style={{
              backgroundColor: stage.accentBg,
              color: stage.accent,
              border: `1px solid ${stage.accentBorder}`,
            }}
          >
            TAHAP {stage.code} / 04
          </span>
          <span className="font-mono-tech text-[11px] text-[#B5B5B0] hidden sm:inline">
            Klik tahap mana saja untuk melihat detailnya
          </span>
        </div>

        <div className="flex items-center gap-2 flex-wrap">
          {/* Scenario switcher: Good vs Weak question */}
          <div
            role="group"
            aria-label="Pilih contoh skenario simulasi"
            className="inline-flex p-0.5 rounded-[10px] bg-[#141413] border border-white/10"
          >
            {(["hq", "close"] as SampleScenario[]).map((sc) => (
              <button
                key={sc}
                type="button"
                aria-pressed={scenario === sc}
                onClick={() => setScenario(sc)}
                className={`h-[30px] px-2.5 rounded-[8px] font-mono-tech text-[10.5px] transition-colors cursor-pointer whitespace-nowrap focus-ring-dark ${
                  scenario === sc
                    ? "bg-white text-black font-medium"
                    : "text-[#B5B5B0] hover:text-white"
                }`}
              >
                {sc === "hq" ? "Soal Bagus" : "Kurang Jelas"}
              </button>
            ))}
          </div>

          {/* Play / Pause simulation button */}
          <button
            type="button"
            onClick={() => setIsPlaying((v) => !v)}
            aria-label={isPlaying ? "Jeda animasi alur pipeline" : "Putar animasi alur pipeline"}
            className="inline-flex items-center gap-1.5 h-[34px] px-3 rounded-[10px] border border-white/15 bg-[#141413] hover:bg-white/10 font-mono-tech text-[10.5px] text-white cursor-pointer transition-colors whitespace-nowrap focus-ring-dark"
          >
            {isPlaying ? (
              <>
                <Pause className="w-3.5 h-3.5 text-[#FFCF9C]" />
                <span>Jeda</span>
              </>
            ) : (
              <>
                <Play className="w-3.5 h-3.5 text-[#A6EF80]" />
                <span>Putar Alur</span>
              </>
            )}
          </button>
        </div>
      </div>

      {/* === CONNECTED 4-NODE INTERACTIVE PIPELINE DIAGRAM === */}
      <div
        role="tablist"
        aria-label="4 tahap alur kerja AI EduAsk"
        className="relative grid grid-cols-2 sm:grid-cols-4 gap-2.5 sm:gap-3 pt-1"
      >
        {STAGES.map((st, idx) => {
          const Icon = st.icon;
          const isActive = idx === activeIdx;
          const isCompleted = idx < activeIdx;
          const hasNext = idx < STAGES.length - 1;

          return (
            <div key={st.code} className="relative flex items-center">
              <button
                role="tab"
                type="button"
                aria-selected={isActive}
                onClick={() => handleSelectStage(idx)}
                className={`relative z-10 w-full rounded-[14px] p-3 text-left border transition-all duration-200 cursor-pointer focus-ring-dark ${
                  isActive
                    ? "bg-[#161614] shadow-[0_12px_32px_rgba(0,0,0,0.65)] -translate-y-0.5"
                    : isCompleted
                    ? "bg-[#111110] border-white/15 hover:border-white/30"
                    : "bg-[#0C0C0B] border-white/[0.08] opacity-70 hover:opacity-100 hover:border-white/20"
                }`}
                style={{
                  borderColor: isActive ? st.accentBorder : undefined,
                  boxShadow: isActive ? `0 0 24px -8px ${st.accentBg}` : undefined,
                }}
              >
                <div className="flex items-center justify-between gap-1.5 mb-2">
                  <span
                    className="w-7 h-7 rounded-[8px] flex items-center justify-center shrink-0 transition-colors"
                    style={{
                      backgroundColor: isActive || isCompleted ? st.accentBg : "rgba(255,255,255,0.05)",
                      color: isActive || isCompleted ? st.accent : "#A3A3A3",
                    }}
                  >
                    <Icon className="w-3.5 h-3.5" strokeWidth={1.75} />
                  </span>
                  <span
                    className="font-mono-tech text-[10px]"
                    style={{ color: isActive ? st.accent : "#737373" }}
                  >
                    {st.code}
                  </span>
                </div>

                <div
                  className={`font-display text-[13.5px] leading-tight ${
                    isActive ? "text-white font-medium" : "text-[#D4D4D0]"
                  }`}
                >
                  {st.shortTitle}
                </div>

                {/* Active bottom indicator bar */}
                <div className="mt-2.5 h-[2.5px] rounded-full bg-white/[0.07] overflow-hidden">
                  <motion.div
                    className="h-full rounded-full origin-left"
                    style={{ backgroundColor: st.accent }}
                    initial={false}
                    animate={{
                      scaleX: isCompleted ? 1 : isActive ? 1 : 0,
                      opacity: isCompleted || isActive ? 1 : 0,
                    }}
                    transition={{
                      duration: minimalMotion ? 0.15 : isActive && isPlaying ? 3.2 : 0.35,
                      ease: "linear",
                    }}
                  />
                </div>
              </button>

              {/* Animated Horizontal Pipeline Conduit Connector between Nodes (sm+) */}
              {hasNext && (
                <div
                  aria-hidden="true"
                  className="hidden sm:flex items-center justify-center absolute -right-[14px] top-1/2 -translate-y-1/2 w-[16px] z-20 pointer-events-none"
                >
                  <div className="relative w-full h-[2px] bg-white/12 rounded-full overflow-hidden">
                    <motion.div
                      className="absolute inset-0 rounded-full origin-left"
                      style={{ backgroundColor: STAGES[idx + 1].accent }}
                      initial={false}
                      animate={{ scaleX: idx < activeIdx ? 1 : 0 }}
                      transition={{ duration: 0.35, ease: "easeOut" }}
                    />
                    {idx === activeIdx && !minimalMotion && (
                      <motion.span
                        className="absolute top-1/2 -translate-y-1/2 w-2 h-2 rounded-full"
                        style={{
                          backgroundColor: st.accent,
                          boxShadow: `0 0 8px ${st.accent}`,
                        }}
                        animate={{ x: [-4, 16] }}
                        transition={{ duration: 1.1, repeat: Infinity, ease: "easeInOut" }}
                      />
                    )}
                  </div>
                </div>
              )}
            </div>
          );
        })}
      </div>

      {/* === ANIMATED STAGE DETAIL INSPECTOR (TRANSFORMS LIVE PER STEP) === */}
      <div className="rounded-[20px] bg-[#111110] border border-white/10 p-4 sm:p-5 min-h-[235px] flex flex-col justify-between">
        <AnimatePresence mode="wait" initial={false}>
          <motion.div
            key={`${stage.code}-${scenario}`}
            initial={minimalMotion ? { opacity: 0 } : { opacity: 0, y: 8 }}
            animate={{ opacity: 1, y: 0 }}
            exit={minimalMotion ? { opacity: 0 } : { opacity: 0, y: -6 }}
            transition={{ duration: minimalMotion ? 0.12 : 0.24, ease: [0.16, 1, 0.3, 1] }}
            className="space-y-4"
          >
            {/* Stage Heading & Plain Indonesian Explanation */}
            <div className="space-y-1">
              <div className="flex items-center justify-between gap-2 flex-wrap">
                <h3 className="font-display text-[18px] font-medium text-white m-0">
                  {stage.fullTitle}
                </h3>
                <span className="font-mono-tech text-[10.5px] text-[#A3A3A3]">
                  {data.label}
                </span>
              </div>
              <p className="text-[13.5px] text-[#B5B5B0] leading-relaxed m-0">
                {stage.caption}
              </p>
            </div>

            {/* STAGE 1 VISUAL: RAW INPUT WITH HTML RISK HIGHLIGHT */}
            {activeIdx === 0 && (
              <div className="rounded-[14px] bg-black/70 border border-[#FF5C3E]/30 p-3.5 space-y-2.5">
                <div className="flex items-center justify-between font-mono-tech text-[10px]">
                  <span className="text-[#FF7A59]">CONTOH TEKS MENTAH SEBELUM DIBERSIHKAN</span>
                  <span className="px-2 py-0.5 rounded bg-[#FF5C3E]/15 text-[#FF7A59]">
                    100% mengandung tag HTML
                  </span>
                </div>
                <div className="font-mono-tech text-[12px] text-[#F5F5F4] leading-relaxed break-words">
                  <span className="px-1 py-0.5 rounded bg-[#FF5C3E]/25 text-[#FF8C73]">
                    {data.rawHtmlPrefix}
                  </span>{" "}
                  <span>{data.coreSnippet}</span>{" "}
                  <span className="px-1 py-0.5 rounded bg-[#FF5C3E]/25 text-[#FF8C73]">
                    {data.rawHtmlSuffix}
                  </span>
                </div>
                <div className="text-[12px] text-[#D4D4D0]">
                  ⚠️ Jika tag <code className="text-[#FF8C73]">&lt;p&gt;</code> tidak dibuang, AI bisa menebak kualitas hanya dari ada/tidaknya tag HTML.
                </div>
              </div>
            )}

            {/* STAGE 2 VISUAL: BEFORE -> AFTER CLEANING + CODE PROTECTION */}
            {activeIdx === 1 && (
              <div className="grid grid-cols-1 sm:grid-cols-11 gap-2.5 items-center">
                <div className="sm:col-span-5 rounded-[12px] bg-black/65 border border-white/10 p-3 space-y-1.5">
                  <div className="font-mono-tech text-[9.5px] text-[#FF7A59]">DIHAPUS OTOMATIS</div>
                  <div className="font-mono-tech text-[11.5px] text-[#A3A3A3] line-through decoration-[#FF5C3E]">
                    {data.rawHtmlPrefix} ... {data.rawHtmlSuffix}
                  </div>
                  <div className="font-mono-tech text-[10px] text-[#B5B5B0]">
                    Sisa HTML turun: 100% → <span className="text-[#A6EF80]">4,32%</span>
                  </div>
                </div>

                <div className="sm:col-span-1 flex justify-center text-[#A6EF80]">
                  <ArrowRight className="w-4 h-4 rotate-90 sm:rotate-0" />
                </div>

                <div className="sm:col-span-5 rounded-[12px] bg-[#A6EF80]/[0.06] border border-[#A6EF80]/35 p-3 space-y-1.5">
                  <div className="font-mono-tech text-[9.5px] text-[#A6EF80]">
                    TEKS BERSIH SIAP DINILAI AI
                  </div>
                  <div className="font-mono-tech text-[11.5px] text-white leading-snug">
                    {data.cleanSnippet}
                  </div>
                  <div className="font-mono-tech text-[10px] text-[#A6EF80]">
                    ✓ {data.preservedCode}
                  </div>
                </div>
              </div>
            )}

            {/* STAGE 3 VISUAL: DUAL MODEL SCORING (Bi-LSTM vs DistilBERT) */}
            {activeIdx === 2 && (
              <div className="rounded-[14px] bg-black/70 border border-white/10 p-3.5 space-y-3">
                <div className="flex items-center justify-between flex-wrap gap-2">
                  <span className="font-mono-tech text-[10.5px] text-[#B5B5B0]">
                    HASIL PENILAIAN 2 MODEL AI
                  </span>
                  <span
                    className="font-display text-[14px] font-medium"
                    style={{ color: data.verdictColor }}
                  >
                    {data.verdictLabel}
                  </span>
                </div>

                <div className="space-y-2.5">
                  {[
                    {
                      name: `Bi-LSTM (${results.bilstm.cpu_latency_ms.toFixed(1)} ms · super cepat)`,
                      val: data.biScore,
                      color: "#FFCF9C",
                    },
                    {
                      name: `DistilBERT (${(results.distilbert.accuracy * 100).toFixed(1)}% akurasi · paling cermat)`,
                      val: data.dtScore,
                      color: "#A6EF80",
                    },
                  ].map((m) => (
                    <div key={m.name} className="space-y-1">
                      <div className="flex justify-between font-mono-tech text-[11px] text-[#E5E5E0]">
                        <span>{m.name}</span>
                        <span style={{ color: m.color }}>Yakin {m.val.toFixed(1)}%</span>
                      </div>
                      <div className="h-2 rounded-full bg-white/10 overflow-hidden">
                        <motion.div
                          className="h-full rounded-full origin-left"
                          style={{ backgroundColor: m.color }}
                          initial={{ scaleX: 0 }}
                          animate={{ scaleX: m.val / 100 }}
                          transition={{ duration: minimalMotion ? 0.15 : 0.65, ease: [0.16, 1, 0.3, 1] }}
                        />
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            )}

            {/* STAGE 4 VISUAL: LIME TOKENS + 6 CHECKLIST */}
            {activeIdx === 3 && (
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
                <div className="rounded-[12px] bg-black/70 border border-white/10 p-3 space-y-2">
                  <div className="font-mono-tech text-[10px] text-[#FF8FBF]">
                    KATA PENENTU MENURUT LIME
                  </div>
                  <div className="space-y-1.5">
                    {data.limeTokens.map((tk) => (
                      <div
                        key={tk.word}
                        className="flex items-center justify-between gap-2 font-mono-tech text-[11px]"
                      >
                        <span
                          className={`px-1.5 py-0.5 rounded-[4px] ${
                            tk.positive
                              ? "bg-[#A6EF80]/15 text-[#A6EF80] border-b border-solid border-[#A6EF80]"
                              : "bg-[#FF5C3E]/18 text-[#FF8C73] border-b border-dashed border-[#FF5C3E]"
                          }`}
                        >
                          {tk.weight} {tk.word}
                        </span>
                        <span className="text-[10.5px] text-[#B5B5B0] truncate">{tk.note}</span>
                      </div>
                    ))}
                  </div>
                </div>

                <div className="rounded-[12px] bg-black/70 border border-white/10 p-3 space-y-2">
                  <div className="flex items-center justify-between font-mono-tech text-[10px]">
                    <span className="text-[#FFCF9C]">6 SYARAT KELENGKAPAN</span>
                    <span className="text-white font-medium">{data.mcveScore}/100</span>
                  </div>
                  <div className="grid grid-cols-2 gap-1.5 text-[11.5px]">
                    {data.mcveChecks.map((c) => (
                      <div key={c.name} className="flex items-center gap-1.5 text-[#E5E5E0]">
                        {c.ok ? (
                          <CheckCircle2 className="w-3.5 h-3.5 text-[#A6EF80] shrink-0" />
                        ) : (
                          <XCircle className="w-3.5 h-3.5 text-[#FF7A59] shrink-0" />
                        )}
                        <span className="truncate">{c.name}</span>
                      </div>
                    ))}
                  </div>
                </div>
              </div>
            )}
          </motion.div>
        </AnimatePresence>

        {/* Bottom Stepper Navigation */}
        <div className="pt-4 mt-4 border-t border-white/[0.08] flex items-center justify-between gap-3 flex-wrap">
          <div className="flex items-center gap-2">
            <button
              type="button"
              disabled={activeIdx === 0}
              onClick={() => handleSelectStage(activeIdx - 1)}
              aria-label="Tahap sebelumnya"
              className="inline-flex items-center gap-1 h-[36px] px-3 rounded-[10px] border border-white/15 bg-black/50 hover:bg-white/10 text-[12px] text-white cursor-pointer disabled:opacity-35 disabled:cursor-not-allowed focus-ring-dark"
            >
              <ChevronLeft className="w-3.5 h-3.5" />
              <span>Sebelumnya</span>
            </button>
            <button
              type="button"
              onClick={() => handleSelectStage((activeIdx + 1) % STAGES.length)}
              aria-label="Tahap berikutnya"
              className="inline-flex items-center gap-1 h-[36px] px-3 rounded-[10px] bg-white text-black hover:bg-white/90 text-[12px] font-medium cursor-pointer focus-ring-dark"
            >
              <span>{activeIdx === STAGES.length - 1 ? "Ulangi dari 01" : "Tahap Berikutnya"}</span>
              <ChevronRight className="w-3.5 h-3.5" />
            </button>
          </div>

          <button
            type="button"
            onClick={() => scrollToSection("live-lab")}
            className="font-mono-tech text-[11px] text-[#A6EF80] hover:underline underline-offset-4 cursor-pointer"
          >
            Coba langsung dengan soalmu ↑
          </button>
        </div>
      </div>
    </div>
  );
};
