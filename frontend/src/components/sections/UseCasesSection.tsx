import React, { useMemo, useState } from "react";
import { AnimatePresence, motion } from "framer-motion";
import {
  ArrowUp,
  ChevronLeft,
  ChevronRight,
  Code2,
  Cpu,
  FileSpreadsheet,
  Languages,
  Layers,
  Plus,
  RefreshCw,
  ShieldCheck,
  Sparkles,
  Target,
  Terminal,
  Wand2,
  CheckCircle2,
  XCircle,
  AlertTriangle,
} from "lucide-react";
import type {
  EdaStats,
  EngineStatus,
  LimeResponse,
  PredSampleRow,
  PredictResponse,
  PresetQuestion,
  QualityLabel,
  ResultsSummary,
} from "../../types/eduask";
import {
  LAYMAN_LABELS,
  buildPlainVerdictSummary,
  cleanMarkdownInline,
} from "../../lib/qualityLabels";
import { scrollToSection } from "../../hooks/useSmoothScroll";
import { JockeyPill } from "../primitives/JockeyPill";
import { JockeyButton } from "../primitives/JockeyButton";
import { ArBracketHighlight } from "../primitives/ArBracketHighlight";
import { StarburstGlyph } from "../primitives/JockeyLogo";

interface UseCasesSectionProps {
  results: ResultsSummary;
  eda: EdaStats;
  presets: PresetQuestion[];
  predSample1k: PredSampleRow[];
  engineStatus: EngineStatus;
  minimalMotion: boolean;
  title: string;
  tags: string;
  body: string;
  modelMode: "bilstm" | "distilbert" | "both";
  autoTranslate: boolean;
  onChangeTitle: (v: string) => void;
  onChangeTags: (v: string) => void;
  onChangeBody: (v: string) => void;
  onChangeModelMode: (m: "bilstm" | "distilbert" | "both") => void;
  onToggleAutoTranslate: (v: boolean) => void;
  onSelectPreset: (preset: PresetQuestion) => void;
  onRunPredict: () => void;
  onRunLime: (modelKey: "bilstm" | "distilbert", targetLabelId?: number) => void;
  onAutoReviseHq: () => void;
  onInspectWallCard: (title: string, body: string, tags: string) => void;
  onOpenSettings: () => void;
  onOpenExplorerTab: (tab: string) => void;
  predictResponse: PredictResponse | null;
  limeResponse: LimeResponse | null;
  predictLoading: boolean;
  limeLoading: boolean;
}

interface SpotlightItem {
  presetIndex: number;
  label: QualityLabel;
  pillText: string;
  title: string;
  tags: string;
  codeLines: string[];
  arLabel: string;
  arLine: string;
  stamp: string;
  accentText: string;
  haloColor: string;
  glow: string;
}

const SPOTLIGHT_ITEMS: SpotlightItem[] = [
  {
    presetIndex: 2,
    label: "LQ_CLOSE",
    pillText: "KURANG JELAS (LQ_CLOSE)",
    title: "Print list content in a given order",
    tags: "python · list",
    codeLines: ["lt = ['7,777.7', '777.7']", "Gimana cara nge-print begini?", "# tidak ada kode usaha & error"],
    arLabel: "LIME −0.21 · TERLALU SINGKAT",
    arLine: "How to print like this?",
    stamp: "✕ BELUM ADA ERROR",
    accentText: "text-[#FF7A59]",
    haloColor: "rgba(255, 92, 62, 0.22)",
    glow: "radial-gradient(120% 80% at 50% 0%, rgba(255,92,62,0.22) 0%, rgba(17,17,16,0) 70%)",
  },
  {
    presetIndex: 0,
    label: "HQ",
    pillText: "BAGUS & SIAP DIJAWAB (HQ)",
    title: "Pandas read_html raises ImportError despite html5lib installed",
    tags: "python · pandas · html5lib",
    codeLines: ["import pandas as pd", "df = pd.read_html(url)", "# pip list -> html5lib 1.1"],
    arLabel: "LIME +0.24 · KATA KUNCI KUAT",
    arLine: "ImportError: html5lib not found",
    stamp: "✓ KELENGKAPAN 100/100",
    accentText: "text-[#A6EF80]",
    haloColor: "rgba(166, 239, 128, 0.22)",
    glow: "radial-gradient(120% 80% at 50% 0%, rgba(166,239,128,0.22) 0%, rgba(17,17,16,0) 70%)",
  },
  {
    presetIndex: 1,
    label: "LQ_EDIT",
    pillText: "PERLU PERBAIKAN (LQ_EDIT)",
    title: "Get all child records from 4 tables by parent SystemId",
    tags: "sql · sql-server",
    codeLines: ["select * from System, Set", "select * from Item, Versions", "-- contoh query JOIN belum ditulis"],
    arLabel: "LIME −0.16 · PERLU DETAIL",
    arLine: "select * from System, Set",
    stamp: "△ TAMBAH CONTOH DATA",
    accentText: "text-[#FFCF9C]",
    haloColor: "rgba(255, 207, 156, 0.22)",
    glow: "radial-gradient(120% 80% at 50% 0%, rgba(255,207,156,0.22) 0%, rgba(17,17,16,0) 70%)",
  },
];

const TAXONOMY_FEATURES = [
  {
    icon: Target,
    title: "3 Kategori Hasil yang Jelas",
    desc: "Setiap pertanyaan langsung dikelompokkan jadi Bagus (HQ), Perlu Perbaikan (LQ_EDIT), atau Kurang Jelas (LQ_CLOSE).",
  },
  {
    icon: Code2,
    title: "Mendeteksi Kode & Pesan Error",
    desc: "AI memeriksa apakah pertanyaanmu sudah menyertakan contoh kode yang gagal beserta pesan error aslinya.",
  },
  {
    icon: Sparkles,
    title: "Alasan Transparan Lewat LIME",
    desc: "Bukan tebakan buta — LIME menandai kata mana yang membuat nilaimu naik (hijau) dan mana yang menurunkannya (merah).",
  },
  {
    icon: ShieldCheck,
    title: "6 Checklist Saran Perbaikan",
    desc: "Selain nilai AI, kamu mendapat skor kelengkapan 0–100 beserta langkah perbaikan praktis berbahasa Indonesia.",
  },
];

const PIPELINE_FEATURES = [
  {
    icon: ShieldCheck,
    title: "AI Dilarang 'Menyontek' Format",
    desc: "Tag HTML bawaan data mentah dibersihkan (100% → 4,3%) agar Bi-LSTM & DistilBERT benar-benar menilai isi kalimat.",
  },
  {
    icon: Code2,
    title: "Kode Program Tetap Utuh",
    desc: "Pembersih teks hanya membuang tag HTML halaman web, sementara kode seperti std::vector<int> tetap dijaga agar terbaca.",
  },
  {
    icon: Cpu,
    title: "Cepat di Laptop Biasa",
    desc: "Model Bi-LSTM memproses 1 pertanyaan hanya dalam 0,018 detik tanpa perlu kartu grafis (GPU) mahal.",
  },
  {
    icon: Layers,
    title: "Siap Dipakai Langsung di Web",
    desc: "Semua fitur klasifikasi, LIME, dan panduan perbaikan berjalan langsung di browser melalui Streamlit.",
  },
];

function renderLimeHighlightedText(
  text: string,
  features: { word: string; weight: number }[]
): React.ReactNode {
  if (!features.length) return text.slice(0, 320);
  const map = new Map<string, number>();
  let maxAbs = 0.01;
  for (const f of features) {
    const key = f.word.toLowerCase();
    map.set(key, f.weight);
    maxAbs = Math.max(maxAbs, Math.abs(f.weight));
  }
  const tokens = text.slice(0, 420).split(/(\s+)/);
  return tokens.map((tok, i) => {
    const clean = tok.replace(/[^a-zA-Z0-9_+#-]/g, "").toLowerCase();
    const w = clean ? map.get(clean) : undefined;
    if (w === undefined) return <React.Fragment key={i}>{tok}</React.Fragment>;
    const intensity = Math.min(1, Math.abs(w) / maxAbs);
    const positive = w >= 0;
    return (
      <mark
        key={i}
        title={`Pengaruh kata "${tok.trim()}": ${positive ? "+" : ""}${w.toFixed(3)}`}
        className={`rounded-[3px] px-0.5 text-[#F5F5F4] ${
          positive
            ? "border-b-2 border-solid border-[#A6EF80]"
            : "border-b-2 border-dashed border-[#FF5C3E]"
        }`}
        style={{
          backgroundColor: positive
            ? `rgba(166, 239, 128, ${0.14 + intensity * 0.24})`
            : `rgba(255, 92, 62, ${0.16 + intensity * 0.26})`,
        }}
      >
        {tok}
      </mark>
    );
  });
}

const FeatureGridOrCarousel: React.FC<{
  items: { icon: React.ComponentType<{ className?: string; strokeWidth?: number }>; title: string; desc: string }[];
}> = ({ items }) => {
  const [mobileIdx, setMobileIdx] = useState(0);
  const current = items[mobileIdx];
  const CurrentIcon = current.icon;

  return (
    <div className="mt-10 lg:mt-12 lg:grid lg:grid-cols-12">
      <div className="lg:col-start-6 lg:col-span-7">
        <div className="hidden sm:grid sm:grid-cols-2 gap-x-10 gap-y-8 pt-6 border-t border-white/10">
          {items.map((item) => {
            const Icon = item.icon;
            return (
              <div key={item.title} className="space-y-2.5">
                <Icon className="w-5 h-5 text-white/90" strokeWidth={1.5} />
                <h3 className="font-display text-[17px] font-normal text-white leading-[1.3]">
                  {item.title}
                </h3>
                <p className="text-[14.5px] text-[#B5B5B0] leading-[1.55] m-0">
                  {item.desc}
                </p>
              </div>
            );
          })}
        </div>

        <div className="sm:hidden pt-5 border-t border-white/10 space-y-4">
          <div className="min-h-[116px] space-y-2">
            <CurrentIcon className="w-5 h-5 text-white" strokeWidth={1.5} />
            <h3 className="font-display text-[17px] font-normal text-white">
              {current.title}
            </h3>
            <p className="text-[14px] text-[#B5B5B0] leading-relaxed m-0">
              {current.desc}
            </p>
          </div>
          <div className="flex items-center justify-between">
            <span className="font-mono-tech text-[11px] text-[#A3A3A3]">
              0{mobileIdx + 1} / 0{items.length}
            </span>
            <div className="flex items-center gap-2">
              <button
                type="button"
                aria-label="Fitur sebelumnya"
                onClick={() => setMobileIdx((i) => (i - 1 + items.length) % items.length)}
                className="w-[44px] h-[44px] rounded-[12px] border border-white/15 flex items-center justify-center text-white/80 hover:bg-white/10 cursor-pointer focus-ring-dark"
              >
                <ChevronLeft className="w-4 h-4" />
              </button>
              <button
                type="button"
                aria-label="Fitur berikutnya"
                onClick={() => setMobileIdx((i) => (i + 1) % items.length)}
                className="w-[44px] h-[44px] rounded-[12px] border border-white/15 flex items-center justify-center text-white/80 hover:bg-white/10 cursor-pointer focus-ring-dark"
              >
                <ChevronRight className="w-4 h-4" />
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

/**
 * Zona 03 [DARK #000000] — Alur ramah pengguna awam:
 * - Intro: Cara kerja web secara ringkas + dinding contoh 60.000 pertanyaan nyata
 * - 3.1: 3 Tingkat Kualitas Pertanyaan (Bagus · Perlu Edit · Kurang Jelas)
 * - 3.2: Uji Pertanyaan Langsung (Live Bi-LSTM / DistilBERT + LIME + Skor Kelengkapan + Contoh Perbaikan)
 * - 3.3: Bagaimana AI Memproses Teks Secara Adil (Pembersihan HTML -> Analisis -> Hasil)
 */
export const UseCasesSection: React.FC<UseCasesSectionProps> = ({
  results,
  eda,
  presets,
  predSample1k,
  engineStatus,
  minimalMotion,
  title,
  tags,
  body,
  modelMode,
  autoTranslate,
  onChangeTitle,
  onChangeTags,
  onChangeBody,
  onChangeModelMode,
  onToggleAutoTranslate,
  onSelectPreset,
  onRunPredict,
  onRunLime,
  onAutoReviseHq,
  onInspectWallCard,
  onOpenSettings,
  onOpenExplorerTab,
  predictResponse,
  limeResponse,
  predictLoading,
  limeLoading,
}) => {
  const [spotlightIdx, setSpotlightIdx] = useState<number>(1);
  const [expandedDetail, setExpandedDetail] = useState<"none" | "lime" | "mcve">("none");
  const [showPresetMenu, setShowPresetMenu] = useState(false);
  const [showTranslatedText, setShowTranslatedText] = useState(false);

  const perspectiveColumns = useMemo(() => {
    const topTags = eda.top_20_tags.slice(0, 6).map((t) => t.tag);
    const cols: {
      tag: string;
      rows: { title: string; rawTags: string; label: QualityLabel; id: string }[];
    }[] = [];
    for (let c = 0; c < 6; c++) {
      const colTag = topTags[c] || ["python", "java", "javascript", "c#", "android", "php"][c];
      const sliceRows = predSample1k
        .slice(c * 4, c * 4 + 4)
        .map((r, idx) => ({
          title: r.Title || `Contoh pertanyaan #${c * 4 + idx + 1}`,
          rawTags: r.Tags || colTag,
          label: (r.True_Label || "HQ") as QualityLabel,
          id: `#${r.Id || 34550000 + c * 100 + idx}`,
        }));
      cols.push({
        tag: colTag,
        rows:
          sliceRows.length > 0
            ? sliceRows
            : [
                {
                  title: "Pandas read_html ImportError despite html5lib",
                  rawTags: "python, pandas",
                  label: "HQ",
                  id: "#34555135",
                },
                {
                  title: "SQL Server join 4 tables by parent ID",
                  rawTags: "sql, sql-server",
                  label: "LQ_EDIT",
                  id: "#34552974",
                },
                {
                  title: "Print list content in a given order",
                  rawTags: "python, list",
                  label: "LQ_CLOSE",
                  id: "#34559136",
                },
                {
                  title: "React Native fetch Network Request Failed",
                  rawTags: "react-native, fetch",
                  label: "HQ",
                  id: "#34570193",
                },
              ],
      });
    }
    return cols;
  }, [eda.top_20_tags, predSample1k]);

  const handleWallCardMove = (e: React.PointerEvent<HTMLButtonElement>) => {
    const el = e.currentTarget;
    const rect = el.getBoundingClientRect();
    if (rect.width <= 0 || rect.height <= 0) return;
    const px = (e.clientX - rect.left) / rect.width;
    const py = (e.clientY - rect.top) / rect.height;
    el.style.setProperty("--mx", `${(px * 100).toFixed(1)}%`);
    el.style.setProperty("--my", `${(py * 100).toFixed(1)}%`);
    if (!minimalMotion) {
      el.style.setProperty("--rx", `${((0.5 - py) * 12).toFixed(2)}deg`);
      el.style.setProperty("--ry", `${((px - 0.5) * 14).toFixed(2)}deg`);
    }
  };

  const handleWallCardLeave = (e: React.PointerEvent<HTMLButtonElement>) => {
    const el = e.currentTarget;
    el.style.setProperty("--rx", "0deg");
    el.style.setProperty("--ry", "0deg");
  };

  const primaryPred = predictResponse?.predictions?.[0] || null;
  const secondaryPred = predictResponse?.predictions?.[1] || null;
  const rubric = predictResponse?.rubric || null;
  const primaryMeta = primaryPred ? LAYMAN_LABELS[primaryPred.predicted_label] : null;
  const plainSummary = primaryPred ? buildPlainVerdictSummary(primaryPred, rubric) : null;

  const activeSpotlight = SPOTLIGHT_ITEMS[spotlightIdx];

  const handleLoadSpotlightToLab = (presetIndex: number) => {
    const p = presets[presetIndex];
    if (p) onSelectPreset(p);
    scrollToSection("live-lab");
  };

  const liveStatusAnnouncement = predictLoading
    ? "AI sedang memeriksa kualitas pertanyaan kamu..."
    : limeLoading
    ? "LIME sedang mencari kata-kata yang paling memengaruhi penilaian..."
    : plainSummary || "Alat cek pertanyaan siap digunakan.";

  const presetFriendlyLabels: Record<string, string> = {
    "01 · HQ": "Contoh Bagus (Python Pandas)",
    "02 · EDIT": "Contoh Perlu Edit (SQL)",
    "03 · CLOSE": "Contoh Kurang Jelas (List)",
  };

  return (
    <section id="use-cases" data-polarity="dark" className="bg-black text-white">
      <div className="w-full max-w-[1920px] mx-auto px-5 sm:px-6 md:px-10">
        {/* ================================================================
            INTRO: APA YANG BISA DILAKUKAN WEB INI?
           ================================================================ */}
        <div className="pt-20 md:pt-28 pb-16 md:pb-24 text-center">
          <div className="flex justify-center mb-5">
            <JockeyPill variant="dark">APA FUNGSI WEB INI?</JockeyPill>
          </div>
          <h2 className="font-display text-[36px] sm:text-[50px] lg:text-[60px] font-normal leading-[1.06] tracking-[-0.025em] text-white max-w-[820px] mx-auto mb-5">
            Bantu pelajar menulis pertanyaan ngoding yang cepat dijawab
          </h2>
          <p className="text-[16px] text-[#B5B5B0] max-w-[580px] mx-auto leading-[1.58]">
            Cukup tempel pertanyaan pemrogramanmu. AI <strong className="text-white font-normal">Bi-LSTM</strong> &amp;{" "}
            <strong className="text-white font-normal">DistilBERT</strong> akan langsung menilainya dari contoh 60.000 pertanyaan nyata di Stack Overflow.
          </p>

          {/* 6 Kolom Perspektif Interaktif — Bereaksi terhadap Kursor (Spotlight + 3D Tilt + Text Highlight + Click-to-Test!) */}
          <div className="relative mt-10 md:mt-14 overflow-x-clip">
            <div className="font-mono-tech text-[11px] text-[#A3A3A3] mb-4">
              Arahkan kursor ke kartu untuk melihat reaksi · Klik kartu mana saja untuk langsung mengujinya di AI ↓
            </div>

            <div
              className="wall-grid grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-3.5 max-w-[1440px] mx-auto px-3 sm:px-6 pt-3 pb-16"
              style={{
                transform: "perspective(1200px) rotateX(14deg) scale(0.97)",
                transformOrigin: "center top",
              }}
            >
              {perspectiveColumns.map((col, colIdx) => (
                <div
                  key={col.tag}
                  className="space-y-3.5"
                  style={{ transform: `translateY(${colIdx % 2 === 0 ? 0 : 18}px)` }}
                >
                  {col.rows.map((row, rowIdx) => {
                    const meta = LAYMAN_LABELS[row.label];
                    const accentRgba =
                      row.label === "HQ"
                        ? "rgba(166, 239, 128, 0.28)"
                        : row.label === "LQ_EDIT"
                        ? "rgba(255, 207, 156, 0.28)"
                        : "rgba(255, 92, 62, 0.30)";
                    const borderRgba =
                      row.label === "HQ"
                        ? "rgba(166, 239, 128, 0.65)"
                        : row.label === "LQ_EDIT"
                        ? "rgba(255, 207, 156, 0.65)"
                        : "rgba(255, 92, 62, 0.65)";

                    return (
                      <button
                        key={`${col.tag}-${rowIdx}`}
                        type="button"
                        onPointerMove={handleWallCardMove}
                        onPointerLeave={handleWallCardLeave}
                        onClick={() => {
                          const cleanTags = row.rawTags
                            .replace(/[<>]+/g, " ")
                            .replace(/,/g, " ")
                            .trim()
                            .split(/\s+/)
                            .filter(Boolean)
                            .join(", ");
                          onInspectWallCard(
                            row.title,
                            `I am working on a ${cleanTags || col.tag} issue regarding: "${row.title}". Below is the context from Stack Overflow sample ${row.id}.`,
                            cleanTags || col.tag
                          );
                        }}
                        aria-label={`Uji pertanyaan ${row.title} kategori ${meta.short}`}
                        className="wall-card group w-full aspect-[16/10] rounded-[12px] bg-[#121211] border border-white/[0.11] p-3 text-left flex flex-col justify-between overflow-hidden cursor-pointer focus-ring-dark"
                        style={
                          {
                            opacity: Math.max(0.36, 1 - rowIdx * 0.2),
                            "--card-accent": accentRgba,
                            "--card-border": borderRgba,
                          } as React.CSSProperties
                        }
                      >
                        <div className="relative z-10 flex items-center justify-between gap-1.5">
                          <span className="wall-card-tag font-mono-tech text-[9.5px] text-[#B5B5B0] truncate">
                            #{col.tag}
                          </span>
                          <span
                            className="wall-card-dot w-1.5 h-1.5 rounded-full shrink-0"
                            style={{ backgroundColor: meta.barColor }}
                          />
                        </div>

                        <p className="wall-card-title relative z-10 text-[11.5px] text-[#F5F5F4]/90 leading-[1.32] line-clamp-2 m-0">
                          {row.title}
                        </p>

                        <div className="relative z-10 flex items-center justify-between gap-1 font-mono-tech text-[9px] text-[#A3A3A3]">
                          <span className="group-hover:hidden group-focus-visible:hidden">
                            {row.id}
                          </span>
                          <span className="hidden group-hover:inline group-focus-visible:inline text-white font-medium">
                            Coba uji ↗
                          </span>
                          <span
                            className={`wall-card-badge px-1.5 py-[1px] rounded-[4px] whitespace-nowrap ${meta.textColorDark}`}
                          >
                            {meta.short}
                          </span>
                        </div>
                      </button>
                    );
                  })}
                </div>
              ))}
            </div>

            <div
              aria-hidden="true"
              className="pointer-events-none absolute inset-x-0 bottom-0 h-24 bg-gradient-to-t from-black via-black/75 to-transparent"
            />
          </div>
        </div>

        {/* ================================================================
            3.1 MENGENAL 3 TINGKAT KUALITAS PERTANYAAN
           ================================================================ */}
        <div className="py-16 md:py-24 border-t border-white/10">
          <div className="grid grid-cols-1 lg:grid-cols-12 gap-10 lg:gap-8 items-center">
            <div className="lg:col-span-5 space-y-5">
              <JockeyPill variant="dark">3 TINGKAT KUALITAS</JockeyPill>
              <h2 className="font-display text-[34px] sm:text-[44px] lg:text-[48px] font-normal leading-[1.08] tracking-[-0.02em] text-white">
                Pahami bedanya pertanyaan Bagus, Perlu Edit, dan Kurang Jelas.
              </h2>
              <p className="text-[16px] text-[#B5B5B0] leading-[1.58] max-w-[460px]">
                Klik kartu di samping untuk melihat contoh nyata perbedaan antara pertanyaan{" "}
                <span className="text-[#A6EF80]">Bagus (HQ)</span>,{" "}
                <span className="text-[#FFCF9C]">Perlu Perbaikan (LQ_EDIT)</span>, dan{" "}
                <span className="text-[#FF7A59]">Kurang Jelas (LQ_CLOSE)</span>.
              </p>
              <div className="pt-2 flex flex-wrap items-center gap-3">
                <JockeyButton
                  variant="outline-dark"
                  onClick={() => handleLoadSpotlightToLab(SPOTLIGHT_ITEMS[spotlightIdx].presetIndex)}
                >
                  Coba Contoh &ldquo;{LAYMAN_LABELS[SPOTLIGHT_ITEMS[spotlightIdx].label].short}&rdquo; di Bawah
                </JockeyButton>
              </div>
            </div>

            <div className="lg:col-span-7">
              <div className="rounded-[28px] bg-[#060606] border border-white/10 p-5 sm:p-7 overflow-hidden relative">
                {/* Ambient Spotlight Halo yang berubah warna halus mengikuti kartu terpilih */}
                <motion.div
                  aria-hidden="true"
                  className="pointer-events-none absolute left-1/2 top-[44%] -translate-x-1/2 -translate-y-1/2 w-[360px] h-[360px] rounded-full blur-[80px]"
                  animate={{ backgroundColor: activeSpotlight.haloColor }}
                  transition={{ duration: minimalMotion ? 0.15 : 0.55, ease: "easeOut" }}
                />

                {/* 3D Interactive Coverflow / Spotlight Orbit Stage */}
                <div
                  className="relative flex items-center justify-center h-[395px] sm:h-[420px] select-none"
                  style={{ perspective: "1200px" }}
                >
                  {SPOTLIGHT_ITEMS.map((item, idx) => {
                    let rel = idx - spotlightIdx;
                    if (rel > 1) rel -= 3;
                    if (rel < -1) rel += 3;
                    const isCenter = rel === 0;

                    return (
                      <motion.button
                        key={item.label}
                        type="button"
                        onClick={() => setSpotlightIdx(idx)}
                        aria-pressed={isCenter}
                        aria-label={`Pilih contoh kartu ${LAYMAN_LABELS[item.label].title}`}
                        initial={false}
                        animate={{
                          x: rel === 0 ? 0 : rel * 224,
                          y: isCenter ? 0 : 10,
                          scale: isCenter ? 1 : 0.75,
                          rotateY: isCenter ? 0 : rel * -16,
                          opacity: isCenter ? 1 : 0.56,
                          zIndex: isCenter ? 20 : 6,
                        }}
                        whileHover={
                          isCenter
                            ? { y: -3, scale: 1.015 }
                            : {
                                scale: 0.81,
                                y: 2,
                                rotateY: rel * -8,
                                opacity: 0.88,
                              }
                        }
                        whileTap={isCenter ? { scale: 0.99 } : { scale: 0.72 }}
                        transition={
                          minimalMotion
                            ? { duration: 0.18, ease: "easeOut" }
                            : {
                                type: "spring",
                                stiffness: 250,
                                damping: 26,
                                mass: 0.85,
                              }
                        }
                        className={`group absolute w-[256px] sm:w-[272px] h-[372px] sm:h-[388px] rounded-[20px] text-left flex flex-col justify-between p-4 sm:p-5 cursor-pointer focus-ring-dark overflow-hidden ${
                          isCenter
                            ? "bg-[#111110] border border-white/25 shadow-[0_28px_72px_rgba(0,0,0,0.9)]"
                            : "bg-[#0D0D0C] border border-white/12 shadow-[0_14px_38px_rgba(0,0,0,0.7)]"
                        }`}
                        style={{
                          backgroundImage: item.glow,
                          transformStyle: "preserve-3d",
                          willChange: "transform, opacity",
                        }}
                      >
                        {/* Top Class Badge (Full width base card => ZERO text clipping when scaled!) */}
                        <div className="flex items-center justify-between gap-2">
                          <span
                            className={`inline-flex items-center px-2.5 py-1 rounded-[6px] bg-black/70 border border-white/15 font-mono-tech text-[9.5px] uppercase tracking-[0.04em] whitespace-nowrap ${item.accentText}`}
                          >
                            {item.pillText}
                          </span>
                        </div>

                        {/* Middle Content */}
                        <div className="space-y-3 my-auto py-2">
                          <div className="font-mono-tech text-[10.5px] text-[#B5B5B0] truncate">
                            Topik: {item.tags}
                          </div>
                          <div className="font-display text-[16px] font-medium leading-[1.24] text-[#F5F5F4]">
                            {item.title}
                          </div>

                          <AnimatePresence mode="wait" initial={false}>
                            {isCenter ? (
                              <motion.div
                                key={`center-${item.label}`}
                                initial={
                                  minimalMotion
                                    ? { opacity: 0 }
                                    : { opacity: 0, scale: 1.06, y: 6 }
                                }
                                animate={{ opacity: 1, scale: 1, y: 0 }}
                                exit={{ opacity: 0, scale: 0.96 }}
                                transition={{
                                  duration: minimalMotion ? 0.14 : 0.28,
                                  delay: minimalMotion ? 0 : 0.06,
                                  ease: [0.16, 1, 0.3, 1],
                                }}
                                className="pt-5"
                              >
                                <ArBracketHighlight label={item.arLabel}>
                                  <div className="rounded-[8px] bg-black/80 border border-white/10 px-2.5 py-2 font-mono-tech text-[11px] text-[#FFCF9C] leading-[1.45]">
                                    {item.arLine}
                                  </div>
                                </ArBracketHighlight>
                                <div className="mt-2.5 space-y-1 font-mono-tech text-[10.5px] text-[#B5B5B0]">
                                  {item.codeLines.slice(0, 2).map((ln) => (
                                    <div key={ln} className="truncate">
                                      {ln}
                                    </div>
                                  ))}
                                </div>
                              </motion.div>
                            ) : (
                              <motion.div
                                key={`side-${item.label}`}
                                initial={{ opacity: 0 }}
                                animate={{ opacity: 1 }}
                                exit={{ opacity: 0 }}
                                transition={{ duration: 0.18 }}
                                className="rounded-[10px] bg-black/65 border border-white/10 p-2.5 font-mono-tech text-[10.5px] text-[#B5B5B0] space-y-1.5"
                              >
                                {item.codeLines.slice(0, 2).map((ln) => (
                                  <div key={ln} className="truncate">
                                    {ln}
                                  </div>
                                ))}
                              </motion.div>
                            )}
                          </AnimatePresence>
                        </div>

                        {/* Bottom Glass Stamp + Hover Prompt on Side Cards */}
                        <div className="flex items-center justify-between pt-2.5 border-t border-white/10">
                          <span className="px-2 py-0.5 rounded-[5px] bg-black/60 border border-white/15 font-mono-tech text-[9.5px] text-white/90 whitespace-nowrap">
                            {item.stamp}
                          </span>
                          {isCenter ? (
                            <span className="font-mono-tech text-[9.5px] text-[#A6EF80]">
                              ● DIPILIH
                            </span>
                          ) : (
                            <span className="font-mono-tech text-[9.5px] text-white/55 group-hover:text-white transition-colors whitespace-nowrap">
                              Klik fokus →
                            </span>
                          )}
                        </div>
                      </motion.button>
                    );
                  })}
                </div>

                {/* Navigasi Halus dengan Sliding Pill Indicator (Desktop & Mobile) */}
                <div className="relative z-30 mt-3 flex items-center justify-center gap-2">
                  <button
                    type="button"
                    aria-label="Kartu sebelumnya"
                    onClick={() => setSpotlightIdx((i) => (i + 2) % 3)}
                    className="w-[38px] h-[38px] rounded-[11px] border border-white/15 bg-black/60 hover:bg-white/10 text-white/85 flex items-center justify-center cursor-pointer transition-colors active:scale-95 focus-ring-dark shrink-0"
                  >
                    <ChevronLeft className="w-4 h-4" />
                  </button>

                  <div className="inline-flex items-center p-1 rounded-[12px] bg-[#121211] border border-white/10 gap-1">
                    {SPOTLIGHT_ITEMS.map((it, i) => {
                      const active = spotlightIdx === i;
                      return (
                        <button
                          key={it.label}
                          type="button"
                          onClick={() => setSpotlightIdx(i)}
                          className={`relative h-[32px] px-3 rounded-[9px] font-mono-tech text-[11px] whitespace-nowrap cursor-pointer transition-colors focus-ring-dark ${
                            active ? "text-black font-medium" : "text-white/70 hover:text-white"
                          }`}
                        >
                          {active && (
                            <motion.span
                              layoutId="spotlight-active-pill"
                              transition={
                                minimalMotion
                                  ? { duration: 0.15 }
                                  : { type: "spring", stiffness: 360, damping: 30 }
                              }
                              className="absolute inset-0 rounded-[9px] bg-white"
                            />
                          )}
                          <span className="relative z-10">
                            {LAYMAN_LABELS[it.label].short}
                          </span>
                        </button>
                      );
                    })}
                  </div>

                  <button
                    type="button"
                    aria-label="Kartu berikutnya"
                    onClick={() => setSpotlightIdx((i) => (i + 1) % 3)}
                    className="w-[38px] h-[38px] rounded-[11px] border border-white/15 bg-black/60 hover:bg-white/10 text-white/85 flex items-center justify-center cursor-pointer transition-colors active:scale-95 focus-ring-dark shrink-0"
                  >
                    <ChevronRight className="w-4 h-4" />
                  </button>
                </div>
              </div>
            </div>
          </div>

          <FeatureGridOrCarousel items={TAXONOMY_FEATURES} />
        </div>

        {/* ================================================================
            3.2 ALAT CEK LANGSUNG: UJI PERTANYAAN + ALASAN LIME + SARAN PERBAIKAN
           ================================================================ */}
        <div id="live-lab" className="py-16 md:py-24 border-t border-white/10 scroll-mt-20">
          <div className="grid grid-cols-1 lg:grid-cols-12 gap-10 lg:gap-8 items-start">
            {/* Kiri: Panduan 3 Langkah Singkat + Contoh Siap Klik */}
            <div className="lg:col-span-5 space-y-5 lg:sticky lg:top-28">
              <JockeyPill variant="dark">COBA LANGSUNG</JockeyPill>
              <h2 className="font-display text-[34px] sm:text-[44px] lg:text-[48px] font-normal leading-[1.08] tracking-[-0.02em] text-white">
                Tulis pertanyaanmu, lihat nilai dan saran perbaikannya.
              </h2>
              <p className="text-[16px] text-[#B5B5B0] leading-[1.58]">
                Tidak punya contoh pertanyaan sekarang? Klik salah satu contoh di bawah untuk langsung melihat cara kerja AI{" "}
                <strong className="text-white font-normal">Bi-LSTM</strong> &amp;{" "}
                <strong className="text-white font-normal">LIME</strong> dalam hitungan milidetik.
              </p>

              {/* Tombol Contoh Cepat */}
              <div className="space-y-2 pt-1">
                <div className="font-mono-tech text-[10.5px] uppercase tracking-[0.07em] text-[#A3A3A3]">
                  KLIK CONTOH PERTANYAAN UNTUK MENCOBA:
                </div>
                <div className="flex flex-wrap gap-2">
                  {presets.map((p) => (
                    <button
                      key={p.key}
                      type="button"
                      onClick={() => onSelectPreset(p)}
                      className="h-[40px] px-3.5 rounded-[10px] border border-white/15 bg-white/[0.04] hover:bg-white/[0.11] hover:border-white/35 text-[13px] text-[#F5F5F4] transition-colors cursor-pointer whitespace-nowrap shrink-0 focus-ring-dark"
                    >
                      {presetFriendlyLabels[p.pin_code] || p.short_label}
                    </button>
                  ))}
                </div>
              </div>

              <div className="pt-2 flex flex-wrap items-center gap-2.5">
                <button
                  type="button"
                  onClick={() => onOpenExplorerTab("error-batch")}
                  className="inline-flex items-center gap-2 h-[44px] px-4 rounded-[14px] border border-white/20 text-[13.5px] text-white/90 hover:bg-white/[0.07] transition-colors cursor-pointer whitespace-nowrap shrink-0 focus-ring-dark"
                >
                  <FileSpreadsheet className="w-4 h-4 text-[#A6EF80]" />
                  <span>Cek Banyak Soal Sekaligus (CSV)</span>
                </button>
                <button
                  type="button"
                  onClick={onOpenSettings}
                  className="inline-flex items-center gap-2 h-[44px] px-4 rounded-[14px] border border-white/15 text-[13.5px] text-[#B5B5B0] hover:text-white hover:border-white/30 transition-colors cursor-pointer whitespace-nowrap shrink-0 focus-ring-dark"
                >
                  <span>Aktifkan DistilBERT / Atur LIME</span>
                </button>
              </div>
            </div>

            {/* Kanan: Kotak Analisis Interaktif */}
            <div className="lg:col-span-7">
              <div className="rounded-[28px] bg-[#070707] border border-white/10 p-4 sm:p-6 shadow-[0_24px_80px_rgba(0,0,0,0.85)] space-y-5">
                <div role="status" aria-atomic="true" className="sr-only">
                  {liveStatusAnnouncement}
                </div>

                {/* Pratinjau Pertanyaan yang Sedang Dicek */}
                <div className="flex justify-end">
                  <div className="max-w-[92%] rounded-[16px] bg-[#242422] border border-white/[0.08] px-4 py-2.5 text-[13.5px] text-[#F5F5F4] leading-[1.45]">
                    <div className="font-mono-tech text-[10px] uppercase tracking-[0.06em] text-[#A3A3A3] mb-0.5">
                      Pertanyaan yang sedang dicek:
                    </div>
                    <div className="font-medium truncate">
                      {title || "Ketik judul pertanyaanmu di form bawah..."}
                    </div>
                    {tags && (
                      <div className="font-mono-tech text-[10.5px] text-[#B5B5B0] mt-1 truncate">
                        Topik: {tags}
                      </div>
                    )}
                  </div>
                </div>

                {/* Hasil Analisis AI */}
                <div className="space-y-4">
                  {/* Status Proses + Kalimat Kesimpulan Instan Bahasa Awam */}
                  <div className="rounded-[14px] bg-[#121211] border border-white/10 p-3.5 space-y-2">
                    <div className="flex items-center justify-between flex-wrap gap-2">
                      <div className="flex items-center gap-2.5 text-[13.5px] font-medium text-white">
                        <StarburstGlyph
                          size={18}
                          spinning={!minimalMotion && (predictLoading || limeLoading)}
                          className="text-[#D97757] shrink-0"
                        />
                        <span>
                          {predictLoading
                            ? "AI sedang membaca dan menilai pertanyaanmu..."
                            : limeLoading
                            ? "LIME sedang mencari kata-kata penentu penilaian..."
                            : primaryPred
                            ? `Hasil Penilaian AI (${primaryPred.model_name} · ${(
                                primaryPred.latency_ms / 1000
                              ).toFixed(3)} detik)`
                            : "Siap menilai pertanyaan pemrogramanmu."}
                        </span>
                      </div>

                      {secondaryPred && (
                        <span className="px-2.5 py-1 rounded-[7px] bg-[#1B1B1A] border border-white/10 font-mono-tech text-[10.5px] text-[#FFCF9C] whitespace-nowrap shrink-0">
                          {secondaryPred.model_name}:{" "}
                          {LAYMAN_LABELS[secondaryPred.predicted_label].short} (
                          {(secondaryPred.confidence * 100).toFixed(1)}%)
                        </span>
                      )}
                    </div>

                    {plainSummary && !predictLoading && (
                      <p className="text-[14px] text-[#E5E5E0] leading-[1.55] m-0">
                        {plainSummary}
                      </p>
                    )}

                    {/* Transparansi Auto-Translate ID -> EN (Opsi 2) */}
                    {predictResponse?.translationNote && !predictLoading && (
                      <div
                        className={`rounded-[10px] px-3 py-2 text-[12px] leading-snug border space-y-1.5 ${
                          predictResponse.translatedUsed
                            ? "bg-[#A6EF80]/[0.07] border-[#A6EF80]/30 text-[#D9F8C7]"
                            : "bg-[#FFCF9C]/[0.08] border-[#FFCF9C]/35 text-[#FFE5C8]"
                        }`}
                      >
                        <div className="flex items-center justify-between gap-2 flex-wrap">
                          <span className="inline-flex items-center gap-1.5 font-medium">
                            <Languages className="w-3.5 h-3.5 shrink-0" />
                            <span>{predictResponse.translationNote}</span>
                          </span>
                          {predictResponse.translatedUsed && (
                            <button
                              type="button"
                              onClick={() => setShowTranslatedText((v) => !v)}
                              className="font-mono-tech text-[10.5px] underline underline-offset-2 text-white cursor-pointer shrink-0"
                            >
                              {showTranslatedText ? "Sembunyikan terjemahan" : "Lihat versi Inggris ▾"}
                            </button>
                          )}
                        </div>
                        {showTranslatedText && predictResponse.translatedUsed && (
                          <div className="rounded-[8px] bg-black/60 border border-white/10 p-2.5 font-mono-tech text-[11px] text-[#E5E5E0] space-y-1">
                            <div>
                              <span className="text-[#A3A3A3]">Title (EN): </span>
                              {predictResponse.translatedTitle}
                            </div>
                            {predictResponse.translatedBody && (
                              <div className="whitespace-pre-wrap break-words">
                                <span className="text-[#A3A3A3]">Body (EN): </span>
                                {predictResponse.translatedBody.slice(0, 320)}
                              </div>
                            )}
                          </div>
                        )}
                      </div>
                    )}
                  </div>

                  {predictResponse?.error && (
                    <div className="rounded-[12px] bg-[#2B1410] border border-[#FF5C3E]/40 px-4 py-3 text-[13px] text-[#FFCF9C]">
                      {predictResponse.error}
                    </div>
                  )}

                  {/* === 3 KARTU RINGKASAN HASIL YANG MUDAH DIBACA ORANG AWAM === */}
                  <div className="grid grid-cols-1 sm:grid-cols-3 gap-3">
                    {/* KARTU 1: Hasil Penilaian AI */}
                    <div className="rounded-[12px] bg-[#141413] border border-white/10 p-3.5 flex flex-col justify-between min-h-[172px]">
                      <div className="flex items-center justify-between gap-1">
                        <span className="font-mono-tech text-[9.5px] uppercase tracking-[0.06em] text-[#B5B5B0]">
                          1. HASIL PENILAIAN
                        </span>
                        <span className="font-mono-tech text-[9px] text-[#A3A3A3]">
                          {primaryPred?.predicted_label || "—"}
                        </span>
                      </div>

                      {primaryPred && primaryMeta ? (
                        <div className="my-2.5 space-y-2.5">
                          <div
                            className={`font-display text-[17.5px] font-medium leading-tight ${primaryMeta.textColorDark}`}
                          >
                            {primaryMeta.symbol} {primaryMeta.title}
                          </div>
                          <div className="space-y-1.5">
                            {(["HQ", "LQ_EDIT", "LQ_CLOSE"] as QualityLabel[]).map((lbl) => {
                              const p = (primaryPred.probabilities[lbl] || 0) * 100;
                              const info = LAYMAN_LABELS[lbl];
                              return (
                                <div key={lbl} className="space-y-0.5">
                                  <div className="flex justify-between font-mono-tech text-[9.5px] text-[#B5B5B0]">
                                    <span>{info.short}</span>
                                    <span>{p.toFixed(1)}%</span>
                                  </div>
                                  <div className="h-1 rounded-full bg-white/10 overflow-hidden">
                                    <div
                                      className="h-full rounded-full transition-all duration-300"
                                      style={{
                                        width: `${Math.max(2, p)}%`,
                                        backgroundColor: info.barColor,
                                      }}
                                    />
                                  </div>
                                </div>
                              );
                            })}
                          </div>
                        </div>
                      ) : (
                        <div className="my-4 space-y-2 animate-shimmer rounded-[8px] h-16" />
                      )}

                      <div className="flex items-center justify-between">
                        <span className="inline-flex items-center px-1.5 py-[2px] rounded-[3.4px] border border-white/15 bg-black/55 backdrop-blur-[2px] font-mono-tech text-[9px] text-white whitespace-nowrap">
                          KEYAKINAN ·{" "}
                          {primaryPred ? `${(primaryPred.confidence * 100).toFixed(1)}%` : "—"}
                        </span>
                      </div>
                    </div>

                    {/* KARTU 2: Kata Penentu (LIME) */}
                    <button
                      type="button"
                      onClick={() =>
                        setExpandedDetail((prev) => (prev === "lime" ? "none" : "lime"))
                      }
                      className={`text-left rounded-[12px] bg-[#141413] border p-3.5 flex flex-col justify-between min-h-[172px] transition-colors cursor-pointer focus-ring-dark ${
                        expandedDetail === "lime"
                          ? "border-[#A6EF80]/60 bg-[#181A16]"
                          : "border-white/10 hover:border-white/25"
                      }`}
                    >
                      <div className="flex items-center justify-between gap-1">
                        <span className="font-mono-tech text-[9.5px] uppercase tracking-[0.06em] text-[#B5B5B0]">
                          2. KATA PENENTU (LIME)
                        </span>
                        <span className="font-mono-tech text-[9.5px] text-[#A6EF80]">
                          {expandedDetail === "lime" ? "TUTUP" : "BUKA ▾"}
                        </span>
                      </div>

                      <div className="my-2.5 flex-1 flex flex-col justify-center">
                        {limeLoading ? (
                          <div className="space-y-1.5">
                            <div className="h-3 rounded animate-shimmer w-4/5" />
                            <div className="h-3 rounded animate-shimmer w-3/5" />
                            <div className="h-3 rounded animate-shimmer w-2/3" />
                          </div>
                        ) : limeResponse && limeResponse.features.length > 0 ? (
                          <div className="flex flex-wrap gap-1.5">
                            {limeResponse.features.slice(0, 5).map((f) => {
                              const pos = f.weight >= 0;
                              return (
                                <span
                                  key={f.word}
                                  className={`px-1.5 py-0.5 rounded-[4px] font-mono-tech text-[10px] whitespace-nowrap ${
                                    pos
                                      ? "bg-[#A6EF80]/15 text-[#A6EF80] border-b border-solid border-[#A6EF80]"
                                      : "bg-[#FF5C3E]/18 text-[#FF8C73] border-b border-dashed border-[#FF5C3E]"
                                  }`}
                                >
                                  {pos ? "+" : "−"} {f.word}
                                </span>
                              );
                            })}
                          </div>
                        ) : (
                          <p className="text-[12px] text-[#B5B5B0] leading-snug m-0">
                            Klik tombol <strong className="text-white font-normal">Lihat Alasan Kata (LIME)</strong> di bawah untuk tahu kata mana yang bikin nilaimu naik/turun.
                          </p>
                        )}
                      </div>

                      <div className="flex items-center justify-between">
                        <span className="inline-flex items-center px-1.5 py-[2px] rounded-[3.4px] border border-white/15 bg-black/55 backdrop-blur-[2px] font-mono-tech text-[9px] text-white whitespace-nowrap">
                          LIME · {limeResponse ? `${limeResponse.features.length} KATA` : "SIAP DICEK"}
                        </span>
                      </div>
                    </button>

                    {/* KARTU 3: Skor Kelengkapan Pertanyaan */}
                    <button
                      type="button"
                      onClick={() =>
                        setExpandedDetail((prev) => (prev === "mcve" ? "none" : "mcve"))
                      }
                      className={`text-left rounded-[12px] bg-[#141413] border p-3.5 flex flex-col justify-between min-h-[172px] transition-colors cursor-pointer focus-ring-dark ${
                        expandedDetail === "mcve"
                          ? "border-[#FFCF9C]/60 bg-[#1B1815]"
                          : "border-white/10 hover:border-white/25"
                      }`}
                    >
                      <div className="flex items-center justify-between gap-1">
                        <span className="font-mono-tech text-[9.5px] uppercase tracking-[0.06em] text-[#B5B5B0]">
                          3. KELENGKAPAN
                        </span>
                        <span className="font-mono-tech text-[9.5px] text-[#FFCF9C]">
                          {expandedDetail === "mcve" ? "TUTUP" : "6 SARAN ▾"}
                        </span>
                      </div>

                      {rubric ? (
                        <div className="my-2.5 space-y-2.5">
                          <div className="flex items-baseline gap-1.5">
                            <span className="font-display text-[28px] font-medium leading-none text-white">
                              {rubric.score}
                            </span>
                            <span className="font-mono-tech text-[11px] text-[#B5B5B0]">/100</span>
                          </div>
                          <div className="grid grid-cols-6 gap-1">
                            {rubric.checks.map((c) => (
                              <span
                                key={c.code}
                                title={`${c.criterion}: ${c.passed ? "Sudah ada" : "Masih kurang"}`}
                                className={`h-2 rounded-full ${
                                  c.passed ? "bg-[#A6EF80]" : "bg-[#FF5C3E]/70"
                                }`}
                              />
                            ))}
                          </div>
                          <div className="text-[11.5px] text-[#B5B5B0] truncate">
                            {rubric.passed_count} dari {rubric.total_checks} syarat terpenuhi
                          </div>
                        </div>
                      ) : (
                        <div className="my-4 h-16 rounded-[8px] animate-shimmer" />
                      )}

                      <div className="flex items-center justify-between">
                        <span className="inline-flex items-center px-1.5 py-[2px] rounded-[3.4px] border border-white/15 bg-black/55 backdrop-blur-[2px] font-mono-tech text-[9px] text-white whitespace-nowrap">
                          SKOR · {rubric ? `${rubric.score}/100` : "—"}
                        </span>
                      </div>
                    </button>
                  </div>

                  {/* Baris Tombol Aksi Ramah Pengguna */}
                  <div className="flex flex-wrap items-center gap-2">
                    {primaryPred && primaryPred.predicted_label !== "HQ" && (
                      <button
                        type="button"
                        onClick={onAutoReviseHq}
                        className="jockey-rim-glow inline-flex items-center gap-2 h-[40px] px-3.5 rounded-[11px] text-[12.5px] font-medium text-[#A6EF80] cursor-pointer transition-transform active:scale-[0.97] whitespace-nowrap shrink-0 focus-ring-dark"
                      >
                        <Wand2 className="w-3.5 h-3.5 shrink-0" />
                        <span>Lihat Contoh Setelah Diperbaiki (Jadi Bagus)</span>
                      </button>
                    )}

                    <button
                      type="button"
                      disabled={limeLoading || predictLoading}
                      onClick={() => {
                        setExpandedDetail("lime");
                        onRunLime(
                          primaryPred?.model_key || "bilstm",
                          primaryPred?.predicted_id
                        );
                      }}
                      className="inline-flex items-center gap-1.5 h-[40px] px-3.5 rounded-[11px] bg-[#1B1B1A] border border-white/15 hover:border-white/35 text-[12.5px] text-[#F5F5F4] cursor-pointer disabled:opacity-45 whitespace-nowrap shrink-0 focus-ring-dark"
                    >
                      <RefreshCw className={`w-3.5 h-3.5 ${limeLoading ? "animate-spin" : ""}`} />
                      <span>
                        {limeLoading ? "Mencari Kata Kunci..." : "Lihat Alasan Kata (LIME)"}
                      </span>
                    </button>

                    <button
                      type="button"
                      onClick={() =>
                        setExpandedDetail((p) => (p === "mcve" ? "none" : "mcve"))
                      }
                      className="inline-flex items-center gap-1.5 h-[40px] px-3.5 rounded-[11px] bg-[#1B1B1A] border border-white/15 hover:border-white/35 text-[12.5px] text-[#F5F5F4] cursor-pointer whitespace-nowrap shrink-0 focus-ring-dark"
                    >
                      <span>
                        {expandedDetail === "mcve"
                          ? "Tutup Saran Perbaikan"
                          : "Lihat 6 Saran Perbaikan"}
                      </span>
                    </button>
                  </div>

                  {/* PANEL DETAIL LIME */}
                  {expandedDetail === "lime" && (
                    <div className="rounded-[16px] bg-[#111110] border border-white/12 p-4 space-y-4 animate-jockey-in">
                      <div className="flex items-center justify-between flex-wrap gap-2">
                        <div className="font-mono-tech text-[11px] uppercase tracking-[0.06em] text-[#A6EF80]">
                          PENJELASAN KATA KUNCI OLEH LIME
                        </div>
                        <div className="font-mono-tech text-[10.5px] text-[#B5B5B0]">
                          <span className="border-b-2 border-solid border-[#A6EF80] mr-2.5 pb-0.5">
                            + Menguatkan hasil ini
                          </span>
                          <span className="border-b-2 border-dashed border-[#FF5C3E] pb-0.5">
                            − Menarik ke hasil lain
                          </span>
                        </div>
                      </div>

                      {limeResponse?.error && (
                        <div className="text-[12.5px] text-[#FF7A59]">{limeResponse.error}</div>
                      )}

                      {limeResponse && limeResponse.features.length > 0 ? (
                        <>
                          {limeResponse.summaryId && (
                            <p className="text-[13.5px] text-[#F5F5F4] leading-relaxed m-0">
                              {cleanMarkdownInline(limeResponse.summaryId)}
                            </p>
                          )}

                          <div className="rounded-[10px] bg-black/70 border border-white/10 p-3 font-mono-tech text-[12px] text-[#D4D4D0] leading-[1.75] max-h-[145px] overflow-y-auto">
                            {renderLimeHighlightedText(
                              limeResponse.combinedText || predictResponse?.cleanedText || body,
                              limeResponse.features
                            )}
                          </div>

                          <div className="space-y-1.5">
                            <div className="font-mono-tech text-[10px] text-[#A3A3A3] uppercase">
                              Daftar kata paling berpengaruh (semakin panjang batang, semakin besar pengaruhnya):
                            </div>
                            {(() => {
                              const maxW = Math.max(
                                0.01,
                                ...limeResponse.features.map((f) => Math.abs(f.weight))
                              );
                              return limeResponse.features.slice(0, 8).map((f) => {
                                const pos = f.weight >= 0;
                                const pct = Math.max(4, (Math.abs(f.weight) / maxW) * 100);
                                return (
                                  <div
                                    key={f.word}
                                    className="grid grid-cols-12 items-center gap-2 font-mono-tech text-[11px]"
                                  >
                                    <span className="col-span-3 truncate text-[#F5F5F4]">
                                      {f.word}
                                    </span>
                                    <div className="col-span-7 h-2 rounded-full bg-white/10 overflow-hidden">
                                      <div
                                        className="h-full rounded-full"
                                        style={{
                                          width: `${pct}%`,
                                          backgroundColor: pos ? "#A6EF80" : "#FF5C3E",
                                        }}
                                      />
                                    </div>
                                    <span
                                      className={`col-span-2 text-right ${
                                        pos ? "text-[#A6EF80]" : "text-[#FF7A59]"
                                      }`}
                                    >
                                      {pos ? "+" : ""}
                                      {f.weight.toFixed(3)}
                                    </span>
                                  </div>
                                );
                              });
                            })()}
                          </div>
                        </>
                      ) : (
                        <div className="text-[13px] text-[#B5B5B0]">
                          {limeLoading
                            ? "LIME sedang menguji kombinasi kata untuk mencari penyebab penilaian..."
                            : "Belum dihitung untuk teks ini. Klik tombol 'Lihat Alasan Kata (LIME)' di atas."}
                        </div>
                      )}
                    </div>
                  )}

                  {/* PANEL 6 SARAN PERBAIKAN */}
                  {expandedDetail === "mcve" && rubric && (
                    <div className="rounded-[16px] bg-[#111110] border border-white/12 p-4 space-y-3 animate-jockey-in">
                      <div className="flex items-center justify-between flex-wrap gap-2">
                        <div className="font-mono-tech text-[11px] uppercase tracking-[0.06em] text-[#FFCF9C]">
                          6 SYARAT PERTANYAAN BAGUS · STATUS: {rubric.tier.toUpperCase()} ({rubric.score}/100)
                        </div>
                        <span className="font-mono-tech text-[10.5px] text-[#B5B5B0]">
                          {rubric.word_count} kata · {rubric.tag_count} topik
                        </span>
                      </div>
                      <div className="grid grid-cols-1 sm:grid-cols-2 gap-2.5">
                        {rubric.checks.map((chk) => (
                          <div
                            key={chk.code}
                            className={`rounded-[10px] p-3 border text-[12.5px] space-y-1 ${
                              chk.passed
                                ? "bg-[#A6EF80]/[0.05] border-[#A6EF80]/25"
                                : "bg-[#FF5C3E]/[0.06] border-[#FF5C3E]/30"
                            }`}
                          >
                            <div className="flex items-center justify-between gap-2">
                              <span className="flex items-center gap-1.5 font-medium text-[#F5F5F4]">
                                {chk.passed ? (
                                  <CheckCircle2 className="w-3.5 h-3.5 text-[#A6EF80] shrink-0" />
                                ) : (
                                  <XCircle className="w-3.5 h-3.5 text-[#FF7A59] shrink-0" />
                                )}
                                {chk.criterion}
                              </span>
                              <span className="font-mono-tech text-[10.5px] text-[#B5B5B0] whitespace-nowrap">
                                {chk.points}/{chk.max_points}
                              </span>
                            </div>
                            <p className="text-[12px] text-[#D4D4D0] leading-snug m-0">
                              {chk.advice}
                            </p>
                          </div>
                        ))}
                      </div>
                    </div>
                  )}
                </div>

                {/* === FORM TULIS PERTANYAAN (OPSI 1 TIPS BAHASA + OPSI 2 AUTO-TRANSLATE ID -> EN) === */}
                <form
                  onSubmit={(e) => {
                    e.preventDefault();
                    onRunPredict();
                  }}
                  className="rounded-[18px] bg-[#2C2C2A] border border-white/12 p-3.5 space-y-3"
                >
                  {/* Tips Bahasa + Sakelar Terjemahkan Otomatis */}
                  <div className="rounded-[12px] bg-[#1B1B1A] border border-white/[0.08] px-3 py-2.5 flex flex-col sm:flex-row sm:items-center justify-between gap-2.5">
                    <div className="flex items-start gap-2 text-[12px] text-[#D4D4D0] leading-snug">
                      <Languages className="w-4 h-4 text-[#FFCF9C] mt-0.5 shrink-0" />
                      <span>
                        <strong className="text-white font-medium">Tips Bahasa:</strong> Model Bi-LSTM &amp; DistilBERT dilatih dari data Inggris. Tulis dalam{" "}
                        <strong className="text-[#A6EF80] font-normal">Bahasa Inggris</strong> untuk akurasi maksimal, atau ketik{" "}
                        <strong className="text-[#FFCF9C] font-normal">Bahasa Indonesia</strong> dengan terjemahan otomatis aktif.
                      </span>
                    </div>

                    <button
                      type="button"
                      role="switch"
                      aria-checked={autoTranslate}
                      onClick={() => onToggleAutoTranslate(!autoTranslate)}
                      className={`inline-flex items-center gap-2 h-[34px] px-2.5 rounded-[9px] border font-mono-tech text-[10.5px] transition-colors cursor-pointer whitespace-nowrap shrink-0 focus-ring-dark ${
                        autoTranslate
                          ? "bg-[#A6EF80]/15 border-[#A6EF80]/50 text-[#A6EF80]"
                          : "bg-black/40 border-white/15 text-[#B5B5B0]"
                      }`}
                    >
                      <span>ID → EN Otomatis</span>
                      <span
                        className={`w-7 h-4 rounded-full p-0.5 transition-colors flex items-center ${
                          autoTranslate ? "bg-[#A6EF80] justify-end" : "bg-white/25 justify-start"
                        }`}
                      >
                        <span className="w-3 h-3 rounded-full bg-black block" />
                      </span>
                    </button>
                  </div>

                  <div className="grid grid-cols-1 sm:grid-cols-3 gap-2.5">
                    <div className="sm:col-span-2">
                      <label
                        htmlFor="lab-title"
                        className="block font-mono-tech text-[10.5px] uppercase tracking-[0.05em] text-[#D4D4D0] mb-1"
                      >
                        Judul Pertanyaan Kamu (Inggris / Indonesia)
                      </label>
                      <input
                        id="lab-title"
                        name="questionTitle"
                        type="text"
                        value={title}
                        onChange={(e) => onChangeTitle(e.target.value)}
                        placeholder="Contoh: Pandas read_html raises ImportError... atau Kenapa kode Python saya error?"
                        className="w-full h-[40px] px-3 rounded-[10px] bg-[#1B1B1A] border border-white/10 text-[13.5px] text-[#F5F5F4] placeholder:text-white/40 focus:outline-none focus:border-white/40"
                      />
                    </div>
                    <div>
                      <label
                        htmlFor="lab-tags"
                        className="block font-mono-tech text-[10.5px] uppercase tracking-[0.05em] text-[#D4D4D0] mb-1"
                      >
                        Bahasa / Topik
                      </label>
                      <input
                        id="lab-tags"
                        name="questionTags"
                        type="text"
                        value={tags}
                        onChange={(e) => onChangeTags(e.target.value)}
                        placeholder="python, pandas"
                        className="w-full h-[40px] px-3 rounded-[10px] bg-[#1B1B1A] border border-white/10 font-mono-tech text-[12.5px] text-[#F5F5F4] placeholder:text-white/40 focus:outline-none focus:border-white/40"
                      />
                    </div>
                  </div>

                  <div>
                    <label
                      htmlFor="lab-body"
                      className="block font-mono-tech text-[10.5px] uppercase tracking-[0.05em] text-[#D4D4D0] mb-1"
                    >
                      Ceritakan Masalah, Cuplikan Kode, &amp; Pesan Errornya
                    </label>
                    <textarea
                      id="lab-body"
                      name="questionBody"
                      rows={3}
                      value={body}
                      onChange={(e) => onChangeBody(e.target.value)}
                      placeholder="Tuliskan apa yang sedang dikerjakan, tempel kode singkatnya, dan tulis pesan error yang muncul..."
                      className="w-full px-3 py-2 rounded-[10px] bg-[#1B1B1A] border border-white/10 text-[13.5px] text-[#F5F5F4] placeholder:text-white/40 focus:outline-none focus:border-white/40 resize-y leading-relaxed"
                    />
                  </div>

                  {/* Baris Bawah Form: Pilihan Contoh, Pilihan Model AI, & Tombol Cek */}
                  <div className="flex items-center justify-between flex-wrap gap-2 pt-1">
                    <div className="relative flex items-center gap-2 flex-wrap">
                      <button
                        type="button"
                        onClick={() => setShowPresetMenu((v) => !v)}
                        aria-label="Pilih contoh pertanyaan siap pakai"
                        className="w-[40px] h-[40px] rounded-[11px] bg-[#1B1B1A] border border-white/10 hover:border-white/30 text-white/85 flex items-center justify-center cursor-pointer focus-ring-dark shrink-0"
                      >
                        <Plus className="w-4 h-4" />
                      </button>

                      {showPresetMenu && (
                        <div className="absolute bottom-12 left-0 z-30 w-[280px] rounded-[14px] bg-[#141414] border border-white/15 p-1.5 shadow-2xl space-y-1">
                          {presets.map((p) => (
                            <button
                              key={p.key}
                              type="button"
                              onClick={() => {
                                onSelectPreset(p);
                                setShowPresetMenu(false);
                              }}
                              className="w-full text-left px-3 py-2 rounded-[9px] text-[12.5px] text-[#F5F5F4] hover:bg-white/10 cursor-pointer truncate"
                            >
                              {presetFriendlyLabels[p.pin_code] || p.short_label}
                            </button>
                          ))}
                          <button
                            type="button"
                            onClick={() => {
                              setShowPresetMenu(false);
                              onAutoReviseHq();
                            }}
                            className="w-full text-left px-3 py-2 rounded-[9px] text-[12.5px] text-[#A6EF80] hover:bg-white/10 cursor-pointer"
                          >
                            ✦ Contoh Versi Bagus (Skor 100/100)
                          </button>
                        </div>
                      )}

                      {/* Pemilih Model AI (tetap gunakan nama asli Bi-LSTM & DistilBERT) */}
                      <div className="inline-flex items-center p-1 rounded-[11px] bg-[#1B1B1A] border border-white/10">
                        <button
                          type="button"
                          onClick={() => onChangeModelMode("bilstm")}
                          className={`h-[32px] px-2.5 rounded-[8px] font-mono-tech text-[11px] transition-colors cursor-pointer whitespace-nowrap ${
                            modelMode === "bilstm"
                              ? "bg-white text-black font-medium"
                              : "text-[#B5B5B0] hover:text-white"
                          }`}
                        >
                          Bi-LSTM (Cepat)
                        </button>
                        {engineStatus.distilbertReady ? (
                          <>
                            <button
                              type="button"
                              onClick={() => onChangeModelMode("distilbert")}
                              className={`h-[32px] px-2.5 rounded-[8px] font-mono-tech text-[11px] transition-colors cursor-pointer whitespace-nowrap ${
                                modelMode === "distilbert"
                                  ? "bg-white text-black font-medium"
                                  : "text-[#B5B5B0] hover:text-white"
                              }`}
                            >
                              DistilBERT
                            </button>
                            <button
                              type="button"
                              onClick={() => onChangeModelMode("both")}
                              className={`h-[32px] px-2.5 rounded-[8px] font-mono-tech text-[11px] transition-colors cursor-pointer whitespace-nowrap ${
                                modelMode === "both"
                                  ? "bg-white text-black font-medium"
                                  : "text-[#B5B5B0] hover:text-white"
                              }`}
                            >
                              Bandingkan 2 Model
                            </button>
                          </>
                        ) : (
                          <button
                            type="button"
                            onClick={onOpenSettings}
                            className="h-[32px] px-2.5 rounded-[8px] font-mono-tech text-[11px] text-[#FFCF9C] hover:bg-white/[0.06] cursor-pointer whitespace-nowrap"
                          >
                            + Aktifkan DistilBERT
                          </button>
                        )}
                      </div>
                    </div>

                    <button
                      type="submit"
                      disabled={predictLoading || (!title.trim() && !body.trim())}
                      aria-label="Cek kualitas pertanyaan sekarang"
                      className="inline-flex items-center justify-center gap-2 h-[44px] px-4 rounded-[12px] bg-white text-black hover:bg-white/90 active:scale-[0.97] text-[14px] font-medium transition-all cursor-pointer disabled:opacity-45 shrink-0 focus-ring-dark"
                    >
                      <span>{predictLoading ? "Menilai..." : "Cek Kualitas"}</span>
                      <ArrowUp className="w-4 h-4" strokeWidth={2} />
                    </button>
                  </div>
                </form>
              </div>
            </div>
          </div>
        </div>

        {/* ================================================================
            3.3 CARA KERJA AI DI BALIK LAYAR (PENJELASAN AWAM PEMBERSIHAN DATA)
           ================================================================ */}
        <div className="py-16 md:py-24 border-t border-white/10">
          <div className="grid grid-cols-1 lg:grid-cols-12 gap-10 lg:gap-8 items-center">
            <div className="lg:col-span-5 space-y-5">
              <JockeyPill variant="dark">CARA KERJA AI</JockeyPill>
              <h2 className="font-display text-[34px] sm:text-[44px] lg:text-[48px] font-normal leading-[1.08] tracking-[-0.02em] text-white">
                AI dibersihkan dari &ldquo;contekan&rdquo; agar menilai dengan adil.
              </h2>
              <p className="text-[16px] text-[#B5B5B0] leading-[1.58] max-w-[450px]">
                Di data mentah, pertanyaan kategori Bagus &amp; Kurang Jelas membawa tag HTML seperti{" "}
                <code className="font-mono-tech text-[#F5F5F4]">&lt;p&gt;</code>, sedangkan kategori Perlu Edit tidak. Kami membersihkan tag HTML itu (dari 100% turun ke{" "}
                <span className="text-[#A6EF80]">4,3%</span>) agar{" "}
                <strong className="text-white font-normal">Bi-LSTM</strong> &amp;{" "}
                <strong className="text-white font-normal">DistilBERT</strong> benar-benar menilai isi pertanyaan, bukan sekadar formatnya.
              </p>
              <div className="pt-2">
                <JockeyButton
                  variant="outline-dark"
                  onClick={() => onOpenExplorerTab("audit")}
                >
                  Lihat Bukti Pembersihan Data
                </JockeyButton>
              </div>
            </div>

            <div className="lg:col-span-7">
              <div className="rounded-[28px] bg-[#060606] border border-white/10 p-5 sm:p-6 space-y-4">
                <div className="rounded-[14px] bg-[#111110] border border-white/10 p-4 font-mono-tech text-[12px] sm:text-[12.5px] leading-[1.65] overflow-x-auto">
                  <div className="flex items-center gap-2 text-[#A3A3A3] text-[10.5px] mb-2">
                    <Terminal className="w-3.5 h-3.5 text-[#FF69A0]" />
                    <span>Alur otomatis setiap kali kamu klik &ldquo;Cek Kualitas&rdquo;</span>
                  </div>
                  <pre className="m-0 text-[#F5F5F4]">
                    <code>
                      <span className="text-[#A3A3A3]">1. teks_bersih = </span>
                      <span className="text-[#FF69A0]">bersihkan_format_html</span>
                      <span>(</span>
                      <span className="text-[#FF7A3C]">judul</span>
                      <span>, </span>
                      <span className="text-[#FF7A3C]">isi</span>
                      <span>, </span>
                      <span className="text-[#FF7A3C]">topik</span>
                      <span>)</span>
                      {"\n"}
                      <span className="text-[#A3A3A3]">2. hasil_ai    = </span>
                      <span className="text-[#FF69A0]">nilai_dengan_model</span>
                      <span>(teks_bersih, model=</span>
                      <span className="text-[#A6EF80]">&quot;Bi-LSTM / DistilBERT&quot;</span>
                      <span>)</span>
                    </code>
                  </pre>
                </div>

                {/* 3 Kartu Tahap Proses */}
                <div className="grid grid-cols-1 sm:grid-cols-3 gap-3">
                  <div className="rounded-[10px] bg-[#141413] border border-[#FF5C3E]/30 p-3 flex flex-col justify-between min-h-[126px]">
                    <div className="flex items-center gap-1.5 font-mono-tech text-[9.5px] text-[#FF7A59]">
                      <AlertTriangle className="w-3 h-3 shrink-0" />
                      <span>1. TEKS MENTAH (100% HTML)</span>
                    </div>
                    <div className="font-mono-tech text-[10.5px] text-[#D4D4D0] leading-snug my-2">
                      <span className="text-[#FF5C3E]">&lt;p&gt;&lt;code&gt;</span>pd.read_html()
                      <span className="text-[#FF5C3E]">&lt;/code&gt;&lt;/p&gt;</span>
                    </div>
                    <span className="self-start px-1.5 py-[2px] rounded-[3.4px] bg-black/60 border border-white/15 font-mono-tech text-[9px] text-[#FF7A59]">
                      RAWAN MENYONTEK
                    </span>
                  </div>

                  <div className="rounded-[10px] bg-[#141413] border border-[#A6EF80]/30 p-3 flex flex-col justify-between min-h-[126px]">
                    <div className="font-mono-tech text-[9.5px] text-[#A6EF80]">
                      2. TEKS BERSIH (4,3% SISA)
                    </div>
                    <div className="font-mono-tech text-[10.5px] text-[#F5F5F4] leading-snug my-2">
                      pd.read_html() ·{" "}
                      <span className="text-[#A6EF80]">vector&lt;int&gt;</span> tetap aman
                    </div>
                    <span className="self-start px-1.5 py-[2px] rounded-[3.4px] bg-black/60 border border-white/15 font-mono-tech text-[9px] text-[#A6EF80]">
                      ADIL &amp; RAPI
                    </span>
                  </div>

                  <div className="rounded-[10px] bg-[#141413] border border-white/12 p-3 flex flex-col justify-between min-h-[126px]">
                    <div className="font-mono-tech text-[9.5px] text-[#FFCF9C]">
                      3. ALASAN KATA (LIME)
                    </div>
                    <div className="font-mono-tech text-[10.5px] space-y-0.5 my-2">
                      <div className="text-[#A6EF80]">+0.24 importerror (bagus)</div>
                      <div className="text-[#A6EF80]">+0.19 html5lib (bagus)</div>
                      <div className="text-[#FF7A59]">−0.18 urgent (kurang baik)</div>
                    </div>
                    <span className="self-start px-1.5 py-[2px] rounded-[3.4px] bg-black/60 border border-white/15 font-mono-tech text-[9px] text-white">
                      MUDAH DIPAHAMI
                    </span>
                  </div>
                </div>

                {/* Ringkasan Hasil Nyata */}
                <div className="rounded-[14px] bg-[#111110] border border-white/10 p-4 font-mono-tech text-[11.5px] sm:text-[12px] leading-[1.6] overflow-x-auto">
                  <pre className="m-0 text-[#D4D4D0]">
                    <code>
                      {"[\n"}
                      {"  { "}
                      <span className="text-[#FF7A3C]">&quot;model&quot;</span>:{" "}
                      <span className="text-[#FFCF9C]">&quot;DistilBERT&quot;</span>,{" "}
                      <span className="text-[#FF7A3C]">&quot;akurasi_uji&quot;</span>:{" "}
                      <span className="text-[#A6EF80]">
                        &quot;{(results.distilbert.accuracy * 100).toFixed(2)}%&quot;
                      </span>
                      , <span className="text-[#FF7A3C]">&quot;deteksi_bagus&quot;</span>:{" "}
                      <span className="text-[#A6EF80]">
                        &quot;{(results.distilbert.roc_auc_per_class.HQ * 100).toFixed(2)}%&quot;
                      </span>{" "}
                      {"},\n"}
                      {"  { "}
                      <span className="text-[#FF7A3C]">&quot;model&quot;</span>:{" "}
                      <span className="text-[#FFCF9C]">&quot;Bi-LSTM&quot;</span>,{" "}
                      <span className="text-[#FF7A3C]">&quot;kecepatan_cpu&quot;</span>:{" "}
                      <span className="text-[#A6EF80]">
                        &quot;{results.bilstm.cpu_latency_ms.toFixed(1)} ms (0,018 dtk)&quot;
                      </span>
                      , <span className="text-[#FF7A3C]">&quot;ukuran&quot;</span>:{" "}
                      <span className="text-[#A6EF80]">
                        &quot;{results.bilstm.model_size_mb.toFixed(1)} MB&quot;
                      </span>{" "}
                      {"}\n]"}
                    </code>
                  </pre>
                </div>
              </div>
            </div>
          </div>

          <FeatureGridOrCarousel items={PIPELINE_FEATURES} />
        </div>
      </div>
    </section>
  );
};
