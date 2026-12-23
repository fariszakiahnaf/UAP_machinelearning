import React, { useMemo, useRef, useState } from "react";
import { ArrowUpRight, Check, ChevronRight, Copy, Sparkles } from "lucide-react";
import type { EdaStats, LimeFeature, LimeSample, QualityLabel } from "../../types/eduask";
import { LAYMAN_LABELS } from "../../lib/qualityLabels";
import { scrollToSection } from "../../hooks/useSmoothScroll";
import { JockeyPill } from "../primitives/JockeyPill";
import { JockeyButton } from "../primitives/JockeyButton";
import { StarburstGlyph } from "../primitives/JockeyLogo";

interface IntegrationSectionProps {
  eda: EdaStats;
  limeSamples: LimeSample[];
  onLoadSampleToLab: (sample: LimeSample) => void;
  onOpenExplorerTab: (tab: string) => void;
}

const STRUCTURAL_PREFIXES = new Set(["title", "tags", "body"]);

/**
 * Filter out synthetic structural prefixes ('Title', 'Tags', 'Body') from pre-computed
 * Colab LIME samples unless the user's actual question genuinely contains that word.
 */
function filterStructuralFeatures(
  features: LimeFeature[],
  title: string,
  body: string
): LimeFeature[] {
  const userWords = new Set(
    `${title} ${body}`
      .toLowerCase()
      .split(/[^a-z0-9_+#-]+/)
      .filter(Boolean)
  );
  return features.filter((f) => {
    const w = f.word.toLowerCase();
    if (!STRUCTURAL_PREFIXES.has(w)) return true;
    return userWords.has(w);
  });
}

function renderLightLimeSnippet(text: string, features: LimeFeature[]): React.ReactNode {
  const map = new Map<string, number>();
  let maxAbs = 0.01;
  for (const f of features) {
    map.set(f.word.toLowerCase(), f.weight);
    maxAbs = Math.max(maxAbs, Math.abs(f.weight));
  }
  const tokens = text.slice(0, 210).split(/(\s+)/);
  return tokens.map((tok, i) => {
    const clean = tok.replace(/[^a-zA-Z0-9_+#-]/g, "").toLowerCase();
    const w = clean ? map.get(clean) : undefined;
    if (w === undefined) return <React.Fragment key={i}>{tok}</React.Fragment>;
    const pos = w >= 0;
    const alpha = 0.2 + Math.min(1, Math.abs(w) / maxAbs) * 0.28;
    return (
      <mark
        key={i}
        className={`rounded-[3px] px-0.5 text-[#1D1C1B] ${
          pos
            ? "border-b-2 border-solid border-[#2D8A2D]"
            : "border-b-2 border-dashed border-[#D9381E]"
        }`}
        style={{
          backgroundColor: pos
            ? `rgba(166, 239, 128, ${alpha})`
            : `rgba(255, 92, 62, ${alpha * 0.7})`,
        }}
      >
        {tok}
      </mark>
    );
  });
}

function statusPillLight(pred: QualityLabel, trueLbl: QualityLabel) {
  const ok = pred === trueLbl;
  return ok
    ? "bg-[#E9FBE0] text-[#1C6B1C] border-[#B9EFA0]"
    : "bg-[#FFEBE7] text-[#B92D14] border-[#FFBFB2]";
}

/**
 * Zona 04 [LIGHT #FFFFFF] — Penjelasan LIME Ramah Orang Awam:
 * Membandingkan kata-kata yang dilihat Bi-LSTM vs DistilBERT pada 6 contoh nyata Stack Overflow.
 */
export const IntegrationSection: React.FC<IntegrationSectionProps> = ({
  eda,
  limeSamples,
  onLoadSampleToLab,
  onOpenExplorerTab,
}) => {
  const [selectedIdx, setSelectedIdx] = useState<number>(3);
  const [copied, setCopied] = useState(false);
  const carouselRef = useRef<HTMLDivElement>(null);

  const safeIdx = Math.min(selectedIdx, Math.max(0, limeSamples.length - 1));
  const activeSample = limeSamples[safeIdx] || null;

  const biFeatures = useMemo(
    () =>
      activeSample
        ? filterStructuralFeatures(
            activeSample.bilstm.top_features_for_predicted,
            activeSample.title,
            activeSample.body
          )
        : [],
    [activeSample]
  );

  const dtFeatures = useMemo(
    () =>
      activeSample
        ? filterStructuralFeatures(
            activeSample.distilbert.top_features_for_predicted,
            activeSample.title,
            activeSample.body
          )
        : [],
    [activeSample]
  );

  const displaySnippet = activeSample
    ? `${activeSample.title}${activeSample.body ? ` — ${activeSample.body}` : ""}`
    : "";

  const isRescue = useMemo(() => {
    if (!activeSample) return false;
    return (
      activeSample.distilbert.predicted_label === activeSample.true_label &&
      activeSample.bilstm.predicted_label !== activeSample.true_label
    );
  }, [activeSample]);

  const handleCopySlug = () => {
    try {
      navigator.clipboard?.writeText(eda.kaggle_slug);
      setCopied(true);
      window.setTimeout(() => setCopied(false), 1800);
    } catch {
      setCopied(false);
    }
  };

  const scrollCarouselNext = () => {
    const el = carouselRef.current;
    if (!el) return;
    if (el.scrollLeft + el.clientWidth >= el.scrollWidth - 12) {
      el.scrollTo({ left: 0, behavior: "smooth" });
    } else {
      el.scrollBy({ left: 260, behavior: "smooth" });
    }
  };

  const biConf = activeSample
    ? ((activeSample.bilstm.probabilities[activeSample.bilstm.predicted_label] || 0) * 100).toFixed(1)
    : "0.0";
  const dtConf = activeSample
    ? (
        (activeSample.distilbert.probabilities[activeSample.distilbert.predicted_label] || 0) * 100
      ).toFixed(1)
    : "0.0";

  return (
    <section id="integration" data-polarity="light" className="light bg-white text-[#1D1C1B]">
      {/* ================================================================
          BAGIAN 1: BAGAIMANA LIME MENJELASKAN KEPUTUSAN AI?
         ================================================================ */}
      <div className="w-full max-w-[1920px] mx-auto px-5 sm:px-6 md:px-10 pt-24 md:pt-32 pb-20">
        <div className="text-center max-w-[780px] mx-auto space-y-5">
          <div className="flex justify-center">
            <JockeyPill variant="light">KENAPA AI MEMILIH HASIL ITU? · LIME</JockeyPill>
          </div>
          <h2 className="font-display text-[36px] sm:text-[50px] lg:text-[60px] font-normal leading-[1.06] tracking-[-0.025em] text-[#1D1C1B]">
            Lihat kata apa saja yang memengaruhi penilaian AI
          </h2>
          <p className="text-[16px] text-[#525252] leading-[1.58] max-w-[600px] mx-auto">
            Metode <strong className="font-medium text-[#1D1C1B]">LIME</strong> membuka isi &ldquo;pikiran&rdquo; model{" "}
            <strong className="font-medium text-[#1D1C1B]">Bi-LSTM</strong> dan{" "}
            <strong className="font-medium text-[#1D1C1B]">DistilBERT</strong> — sehingga kamu bisa melihat langsung kata mana yang membuat pertanyaan dinilai bagus atau kurang jelas.
          </p>

          {/* Tombol Salin Sumber Dataset Kaggle */}
          <div className="flex justify-center pt-1">
            <button
              type="button"
              onClick={handleCopySlug}
              className="inline-flex items-center gap-2.5 h-[44px] px-4 rounded-[14px] bg-[#F5F5F4] hover:bg-[#EDEDEC] border border-black/10 text-[13px] font-mono-tech text-[#1D1C1B] transition-colors cursor-pointer max-w-full focus-ring-light"
            >
              <span className="truncate">Sumber Data Kaggle: {eda.kaggle_slug}</span>
              {copied ? (
                <Check className="w-4 h-4 text-[#1C6B1C] shrink-0" />
              ) : (
                <Copy className="w-4 h-4 text-[#525252] shrink-0" />
              )}
            </button>
          </div>
        </div>

        {/* Kartu Utama Tengah + Dekorasi Ambient Halo di Kiri & Kanan */}
        <div className="relative mt-14 md:mt-16 flex items-center justify-center">
          <div
            aria-hidden="true"
            className="hidden xl:flex flex-col gap-5 absolute left-2 2xl:left-10 top-1/2 -translate-y-1/2 w-[210px] pointer-events-none select-none opacity-45"
          >
            <div className="rounded-[12px] bg-[#F5F5F4] border border-black/10 p-3 -rotate-2">
              <div className="font-mono-tech text-[9px] text-black/50 uppercase">PEMBERSIHAN HTML</div>
              <div className="font-display text-[18px] text-black/80 mt-0.5">100% → 4,3%</div>
              <div className="mt-2 h-1.5 w-3/4 rounded-full bg-black/10" />
            </div>

            <div className="rounded-[10px] bg-black/[0.035] border border-black/10 p-2.5 rotate-1">
              <div className="flex justify-between font-mono-tech text-[8.5px] text-black/50">
                <span>CONTOH BAGUS</span>
                <span>#34555135</span>
              </div>
              <div className="mt-1.5 space-y-1">
                <div className="h-1.5 w-full rounded bg-black/15" />
                <div className="h-1.5 w-4/5 rounded bg-black/10" />
              </div>
              <div className="mt-2 inline-block px-1.5 py-0.5 rounded bg-black/10 font-mono-tech text-[8px] text-black/65">
                96,7% Akurat
              </div>
            </div>

            <div className="rounded-[12px] bg-[#FAF9F7] border border-black/10 px-3 py-2 font-mono-tech text-[10px] text-black/60">
              Teruji pada 15.000 soal nyata
            </div>
          </div>

          <div
            aria-hidden="true"
            className="hidden xl:grid grid-cols-2 gap-2.5 absolute right-2 2xl:right-10 top-1/2 -translate-y-1/2 w-[235px] pointer-events-none select-none opacity-45"
          >
            {[
              { code: "BAGUS", meta: "SKOR 100", tag: "python" },
              { code: "PERLU EDIT", meta: "TAMBAH KODE", tag: "sql" },
              { code: "KURANG JELAS", meta: "SINGKAT", tag: "list" },
              { code: "DATA ASLI", meta: "60.000", tag: "asli" },
            ].map((g, i) => (
              <div
                key={g.code}
                className="rounded-[10px] bg-black/[0.035] border border-black/10 p-2.5"
                style={{ transform: `rotate(${i % 2 === 0 ? 1.5 : -1.5}deg)` }}
              >
                <div className="font-mono-tech text-[8.5px] text-black/55">{g.code}</div>
                <div className="mt-1.5 space-y-1">
                  <div className="h-1.5 w-full rounded bg-black/15" />
                  <div className="h-1.5 w-2/3 rounded bg-black/10" />
                </div>
                <div className="mt-2 flex items-center justify-between font-mono-tech text-[8px] text-black/55">
                  <span>#{g.tag}</span>
                  <span>{g.meta}</span>
                </div>
              </div>
            ))}
          </div>

          {/* KARTU INSPEKSI LIME TENGAH */}
          {activeSample && (
            <div className="relative z-10 w-full max-w-[820px] rounded-[28px] bg-[#FAF9F7] border border-black/10 p-5 sm:p-7 shadow-[0_24px_70px_rgba(0,0,0,0.06)] space-y-5">
              {/* Pilihan Contoh Pertanyaan */}
              <div className="flex flex-col sm:flex-row sm:items-end justify-between gap-3 pb-4 border-b border-black/[0.08]">
                <div className="flex-1 min-w-0">
                  <label
                    htmlFor="lime-sample-select"
                    className="block font-mono-tech text-[10.5px] uppercase tracking-[0.06em] text-[#525252] mb-1.5"
                  >
                    PILIH CONTOH PERTANYAAN NYATA (6 KASUS PERBANDINGAN)
                  </label>
                  <select
                    id="lime-sample-select"
                    value={safeIdx}
                    onChange={(e) => setSelectedIdx(Number(e.target.value))}
                    className="w-full h-[42px] px-3 rounded-[12px] bg-white border border-black/12 text-[13.5px] text-[#1D1C1B] font-medium focus:outline-none focus:border-[#1D1C1B] cursor-pointer"
                  >
                    {limeSamples.map((s, idx) => (
                      <option key={s.id} value={idx}>
                        [{LAYMAN_LABELS[s.true_label].short}] {s.title.slice(0, 60)}
                        {s.distilbert.predicted_label === s.true_label &&
                        s.bilstm.predicted_label !== s.true_label
                          ? " ★ DistilBERT Lebih Tepat"
                          : ""}
                      </option>
                    ))}
                  </select>
                </div>

                <div className="flex items-center gap-2 shrink-0">
                  <span className="px-2.5 py-1.5 rounded-[9px] bg-white border border-black/10 font-mono-tech text-[11px] text-[#1D1C1B] whitespace-nowrap">
                    Nilai Asli: <strong>{LAYMAN_LABELS[activeSample.true_label].short}</strong>
                  </span>
                  {isRescue && (
                    <span className="inline-flex items-center gap-1 px-2.5 py-1.5 rounded-[9px] bg-[#1D1C1B] text-[#A6EF80] font-mono-tech text-[11px] whitespace-nowrap">
                      <Sparkles className="w-3 h-3" />
                      DistilBERT Menang
                    </span>
                  )}
                </div>
              </div>

              {/* Cerita Singkat Hasil Perbandingan dalam Bahasa Sehari-hari */}
              <div className="flex items-start gap-3">
                <StarburstGlyph size={20} className="text-[#D97757] mt-1 shrink-0" />
                <div className="space-y-1.5 min-w-0">
                  <p className="font-serif-claude text-[17px] sm:text-[18px] leading-[1.55] text-[#1D1C1B] m-0">
                    {isRescue
                      ? `Pada pertanyaan "${activeSample.title}", Bi-LSTM sempat keliru menebak "${LAYMAN_LABELS[activeSample.bilstm.predicted_label].short}" (${biConf}%). Sebaliknya, DistilBERT berhasil menangkap konteks teknisnya dengan benar sebagai "${LAYMAN_LABELS[activeSample.distilbert.predicted_label].short}" (${dtConf}%).`
                      : `Kedua AI sepakat dengan penilaian aslinya ("${LAYMAN_LABELS[activeSample.true_label].short}"): Bi-LSTM yakin ${biConf}% dan DistilBERT yakin ${dtConf}% berdasarkan kata-kata yang disorot di bawah ini.`}
                  </p>
                  <div className="font-mono-tech text-[11px] text-[#525252]">
                    <span className="border-b-2 border-solid border-[#2D8A2D] mr-3 pb-0.5">
                      Hijau (+) = mendukung tebakan AI
                    </span>
                    <span className="border-b-2 border-dashed border-[#D9381E] pb-0.5">
                      Merah (−) = berlawanan dengan tebakan
                    </span>
                  </div>
                </div>
              </div>

              {/* 3 Kartu Sorotan LIME Side-by-Side */}
              <div className="relative">
                <div
                  ref={carouselRef}
                  className="grid grid-cols-1 md:grid-cols-3 gap-3.5 overflow-x-auto pb-1"
                >
                  {/* Kartu 1: Cara Baca Bi-LSTM */}
                  <div className="rounded-[14px] bg-white border border-black/10 p-3.5 flex flex-col justify-between min-h-[210px]">
                    <div className="flex items-center justify-between gap-2 mb-2">
                      <span className="font-mono-tech text-[10px] uppercase tracking-[0.05em] text-[#525252]">
                        Tebakan Bi-LSTM
                      </span>
                      <span
                        className={`px-2 py-0.5 rounded-[6px] border font-mono-tech text-[10px] font-medium whitespace-nowrap ${statusPillLight(
                          activeSample.bilstm.predicted_label,
                          activeSample.true_label
                        )}`}
                      >
                        {LAYMAN_LABELS[activeSample.bilstm.predicted_label].short} · {biConf}%
                      </span>
                    </div>
                    <div className="font-mono-tech text-[11.5px] leading-[1.65] text-[#1D1C1B] bg-[#FAF9F7] rounded-[10px] p-2.5 border border-black/[0.06] flex-1 overflow-hidden">
                      {renderLightLimeSnippet(displaySnippet, biFeatures)}
                    </div>
                    <div className="mt-2.5 flex items-center justify-between font-mono-tech text-[10px] text-[#525252]">
                      <span>Membaca per kata</span>
                      <span>
                        {activeSample.bilstm.predicted_label === activeSample.true_label
                          ? "✓ Tebakan Tepat"
                          : "✕ Kurang Tepat"}
                      </span>
                    </div>
                  </div>

                  {/* Kartu 2: Cara Baca DistilBERT */}
                  <div className="rounded-[14px] bg-white border border-black/15 p-3.5 flex flex-col justify-between min-h-[210px] shadow-[0_6px_20px_rgba(0,0,0,0.04)]">
                    <div className="flex items-center justify-between gap-2 mb-2">
                      <span className="font-mono-tech text-[10px] uppercase tracking-[0.05em] text-[#1D1C1B] font-semibold">
                        Tebakan DistilBERT
                      </span>
                      <span
                        className={`px-2 py-0.5 rounded-[6px] border font-mono-tech text-[10px] font-medium whitespace-nowrap ${statusPillLight(
                          activeSample.distilbert.predicted_label,
                          activeSample.true_label
                        )}`}
                      >
                        {LAYMAN_LABELS[activeSample.distilbert.predicted_label].short} · {dtConf}%
                      </span>
                    </div>
                    <div className="font-mono-tech text-[11.5px] leading-[1.65] text-[#1D1C1B] bg-[#FAF9F7] rounded-[10px] p-2.5 border border-black/[0.06] flex-1 overflow-hidden">
                      {renderLightLimeSnippet(displaySnippet, dtFeatures)}
                    </div>
                    <div className="mt-2.5 flex items-center justify-between font-mono-tech text-[10px] text-[#525252]">
                      <span>Membaca konteks kalimat</span>
                      <span className="text-[#1C6B1C] font-medium">
                        {activeSample.distilbert.predicted_label === activeSample.true_label
                          ? "✓ Tebakan Tepat"
                          : "✕ Kurang Tepat"}
                      </span>
                    </div>
                  </div>

                  {/* Kartu 3: 5 Kata Paling Berpengaruh */}
                  <div className="rounded-[14px] bg-white border border-black/10 p-3.5 flex flex-col justify-between min-h-[210px]">
                    <div className="flex items-center justify-between gap-2 mb-2">
                      <span className="font-mono-tech text-[10px] uppercase tracking-[0.05em] text-[#525252]">
                        5 Kata Paling Berpengaruh
                      </span>
                      <span className="font-mono-tech text-[10px] text-[#525252]">DistilBERT</span>
                    </div>
                    <div className="space-y-1.5 my-auto">
                      {(() => {
                        const feats = dtFeatures.slice(0, 5);
                        const maxW = Math.max(0.01, ...feats.map((f) => Math.abs(f.weight)));
                        return feats.map((f) => {
                          const pos = f.weight >= 0;
                          const pct = Math.max(8, (Math.abs(f.weight) / maxW) * 100);
                          return (
                            <div key={f.word} className="space-y-0.5">
                              <div className="flex justify-between font-mono-tech text-[10px] text-[#1D1C1B]">
                                <span className="truncate max-w-[110px]">{f.word}</span>
                                <span className={pos ? "text-[#1C6B1C]" : "text-[#B92D14]"}>
                                  {pos ? "+" : ""}
                                  {f.weight.toFixed(3)}
                                </span>
                              </div>
                              <div className="h-1.5 rounded-full bg-black/[0.06] overflow-hidden">
                                <div
                                  className="h-full rounded-full"
                                  style={{
                                    width: `${pct}%`,
                                    backgroundColor: pos ? "#4CAF50" : "#E5533D",
                                  }}
                                />
                              </div>
                            </div>
                          );
                        });
                      })()}
                    </div>
                    <div className="mt-2.5 flex items-center justify-between font-mono-tech text-[10px] text-[#525252]">
                      <span>Skor Pengaruh LIME</span>
                      <span>5 Teratas</span>
                    </div>
                  </div>
                </div>

                <button
                  type="button"
                  onClick={scrollCarouselNext}
                  aria-label="Geser kartu LIME"
                  className="md:hidden absolute right-2 top-1/2 -translate-y-1/2 w-9 h-9 rounded-full bg-white border border-black/15 shadow-md flex items-center justify-center text-[#1D1C1B]"
                >
                  <ChevronRight className="w-4 h-4" />
                </button>
              </div>

              {/* Baris Bawah: Muat Contoh Ini ke Form Uji */}
              <div className="rounded-[16px] bg-white border border-black/10 px-4 py-2.5 flex items-center justify-between flex-wrap gap-3">
                <div className="text-[13px] text-[#525252] truncate min-w-0">
                  <span className="font-mono-tech text-[11px] text-[#1D1C1B] mr-2">
                    Topik: {activeSample.tags}
                  </span>
                  <span>· Ingin coba mengedit dan menilai ulang soal ini?</span>
                </div>
                <button
                  type="button"
                  onClick={() => {
                    onLoadSampleToLab(activeSample);
                    scrollToSection("live-lab");
                  }}
                  className="inline-flex items-center gap-1.5 h-[38px] px-3.5 rounded-[11px] bg-[#141414] hover:bg-black/85 text-white text-[13px] cursor-pointer transition-colors whitespace-nowrap shrink-0 focus-ring-light"
                >
                  <span>Coba di Form Uji</span>
                  <ArrowUpRight className="w-3.5 h-3.5" />
                </button>
              </div>
            </div>
          )}
        </div>
      </div>

      {/* ================================================================
          BAGIAN 2: TRANSPARANSI SISTEM (UNTUK YANG INGIN TAHU CARA KERJANYA)
         ================================================================ */}
      <div className="bg-light-dotgrid border-y border-black/[0.08] py-16 md:py-22">
        <div className="w-full max-w-[1100px] mx-auto px-5 sm:px-6 md:px-10">
          <div className="rounded-[24px] bg-white border border-black/10 p-6 sm:p-8 shadow-[0_18px_50px_rgba(0,0,0,0.05)] grid grid-cols-1 lg:grid-cols-12 gap-8 items-center">
            <div className="lg:col-span-5 space-y-4">
              <JockeyPill variant="light">LANGKAH OTOMATIS</JockeyPill>
              <h3 className="font-display text-[28px] sm:text-[32px] font-normal leading-[1.14] text-[#1D1C1B]">
                3 tahap cepat dari pertanyaanmu hingga saran perbaikan.
              </h3>
              <p className="text-[15px] text-[#525252] leading-relaxed m-0">
                Setiap pertanyaan yang kamu kirim melewati 3 tahap otomatis: dibersihkan formatnya, dinilai oleh{" "}
                <strong className="font-medium text-[#1D1C1B]">Bi-LSTM</strong> /{" "}
                <strong className="font-medium text-[#1D1C1B]">DistilBERT</strong>, lalu dijelaskan oleh{" "}
                <strong className="font-medium text-[#1D1C1B]">LIME</strong> beserta 6 checklist kelengkapan.
              </p>
              <div className="pt-1">
                <JockeyButton
                  variant="primary-light"
                  onClick={() => onOpenExplorerTab("figures")}
                >
                  Lihat 8 Grafik Laporan Riset
                </JockeyButton>
              </div>
            </div>

            <div className="lg:col-span-7">
              <div className="rounded-[16px] bg-[#FAF9F7] border border-black/10 p-5 font-mono-tech text-[12px] sm:text-[12.5px] leading-[1.75] text-[#1D1C1B] overflow-x-auto">
                <div className="flex items-center justify-between text-[10.5px] text-[#525252] pb-3 mb-3 border-b border-black/[0.08]">
                  <span>Ringkasan Alur Program EduAsk</span>
                  <span>Berjalan Otomatis di Streamlit</span>
                </div>
                <pre className="m-0">
                  <code>
                    <span className="text-[#525252]"># 1. Nilai kualitas pertanyaanmu</span>
                    {"\n"}
                    <span>nilai = </span>
                    <span className="text-[#B8286B]">BiLSTM_atau_DistilBERT</span>
                    <span>(judul, isi, topik)</span>
                    {"\n\n"}
                    <span className="text-[#525252]"># 2. Cari kata yang paling berpengaruh</span>
                    {"\n"}
                    <span>alasan = </span>
                    <span className="text-[#B8286B]">LIME</span>
                    <span>(teks_pertanyaan, jumlah_kata=</span>
                    <span className="text-[#1C6B1C]">10</span>
                    <span>)</span>
                    {"\n\n"}
                    <span className="text-[#525252]"># 3. Buat 6 saran perbaikan praktis</span>
                    {"\n"}
                    <span>saran = </span>
                    <span className="text-[#B8286B]">cek_kelengkapan_pertanyaan</span>
                    <span>(judul, isi, topik)</span>
                  </code>
                </pre>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
};
