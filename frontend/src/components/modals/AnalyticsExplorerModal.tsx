import React, { useEffect, useMemo, useRef, useState } from "react";
import {
  Bar,
  BarChart,
  CartesianGrid,
  Cell,
  Legend,
  Line,
  LineChart,
  ResponsiveContainer,
  Scatter,
  ScatterChart,
  Tooltip,
  XAxis,
  YAxis,
  ZAxis,
} from "recharts";
import {
  ArrowUpRight,
  Download,
  FileSpreadsheet,
  UploadCloud,
  X,
  ZoomIn,
} from "lucide-react";
import type {
  BatchResponse,
  EdaStats,
  EngineStatus,
  EpochHistoryRow,
  ErrorAnalysisSample,
  FigureItem,
  PredSampleRow,
  QualityLabel,
  ResultsSummary,
} from "../../types/eduask";
import { LAYMAN_LABELS } from "../../lib/qualityLabels";
import { BipartiteSankeySvg } from "../sections/BipartiteSankeySvg";

export type ExplorerTabKey =
  | "benchmark"
  | "cloud"
  | "audit"
  | "sankey"
  | "error-batch"
  | "figures";

interface AnalyticsExplorerModalProps {
  open: boolean;
  activeTab: ExplorerTabKey;
  onChangeTab: (t: ExplorerTabKey) => void;
  onClose: () => void;
  results: ResultsSummary;
  eda: EdaStats;
  bilstmHistory: EpochHistoryRow[];
  distilbertHistory: EpochHistoryRow[];
  errorSamples: ErrorAnalysisSample[];
  predSample1k: PredSampleRow[];
  figures: FigureItem[];
  engineStatus: EngineStatus;
  batchResponse: BatchResponse | null;
  batchLoading: boolean;
  onRunBatch: (csvContent: string, modelKey: "bilstm" | "distilbert") => void;
  onInspectInLiveLab: (title: string, body: string, tags: string) => void;
}

const TABS: { key: ExplorerTabKey; label: string }[] = [
  { key: "benchmark", label: "01 · Perbandingan & Simulasi" },
  { key: "cloud", label: "02 · Peta 1.000 Contoh Soal" },
  { key: "audit", label: "03 · Pembersihan & Topik" },
  { key: "sankey", label: "04 · Alur Ketepatan 15k" },
  { key: "error-batch", label: "05 · Salah Tebak & Uji CSV" },
  { key: "figures", label: "06 · 8 Grafik Laporan" },
];

const SAMPLE_CSV = `Title,Tags,Body
"Pandas read_html raises ImportError despite html5lib installed","python, pandas","import pandas as pd\npd.read_html('https://example.com')\nRaises ImportError: html5lib not found after pip install."
"Help pls urgent homework python","python","plz give me code for sorting list urgent assignment"
"SQL Server join 4 tables by parent ID","sql, sql-server","I have 4 tables System, Set, Item, Versions and need all child records for given SystemId in one query."`;

/**
 * Jendela Penuh Data & Grafik EduAsk — setiap grafik diberi penjelasan singkat
 * agar orang awam langsung paham apa yang sedang dilihat.
 */
export const AnalyticsExplorerModal: React.FC<AnalyticsExplorerModalProps> = ({
  open,
  activeTab,
  onChangeTab,
  onClose,
  results,
  eda,
  bilstmHistory,
  distilbertHistory,
  errorSamples,
  predSample1k,
  figures,
  engineStatus,
  batchResponse,
  batchLoading,
  onRunBatch,
  onInspectInLiveLab,
}) => {
  const dialogRef = useRef<HTMLDivElement>(null);
  const openerRef = useRef<HTMLElement | null>(null);
  const csvInputRef = useRef<HTMLInputElement>(null);

  const [curveMetric, setCurveMetric] = useState<"f1" | "loss">("f1");
  const [burstCount, setBurstCount] = useState<number>(120);
  const [cloudSearch, setCloudSearch] = useState<string>("");
  const [cloudClass, setCloudClass] = useState<"ALL" | QualityLabel>("ALL");
  const [cloudDriftOnly, setCloudDriftOnly] = useState<boolean>(false);
  const [focusFilter, setFocusFilter] = useState<boolean>(false);
  const [topN, setTopN] = useState<number>(12);
  const [sankeyModel, setSankeyModel] = useState<"distilbert" | "bilstm">("distilbert");
  const [errorCat, setErrorCat] = useState<
    "distilbert_fixes_bilstm" | "bilstm_fixes_distilbert" | "both_misclassified"
  >("distilbert_fixes_bilstm");
  const [batchModel, setBatchModel] = useState<"bilstm" | "distilbert">("bilstm");
  const [csvName, setCsvName] = useState<string>("");
  const [csvText, setCsvText] = useState<string>("");
  const [zoomFig, setZoomFig] = useState<FigureItem | null>(null);

  useEffect(() => {
    if (!open) return;
    openerRef.current = document.activeElement as HTMLElement | null;
    const prevOverflow = document.body.style.overflow;
    document.body.style.overflow = "hidden";

    const focusFirst = window.setTimeout(() => {
      const firstBtn = dialogRef.current?.querySelector<HTMLElement>("button, [tabindex]");
      firstBtn?.focus();
    }, 30);

    const onKeyDown = (e: KeyboardEvent) => {
      if (e.key === "Escape") {
        if (zoomFig) setZoomFig(null);
        else onClose();
        return;
      }
      if (e.key === "Tab" && dialogRef.current) {
        const focusables = dialogRef.current.querySelectorAll<HTMLElement>(
          'button:not([disabled]), [href], input:not([disabled]), select:not([disabled]), textarea:not([disabled]), [tabindex]:not([tabindex="-1"])'
        );
        if (!focusables.length) return;
        const first = focusables[0];
        const last = focusables[focusables.length - 1];
        if (e.shiftKey && document.activeElement === first) {
          e.preventDefault();
          last.focus();
        } else if (!e.shiftKey && document.activeElement === last) {
          e.preventDefault();
          first.focus();
        }
      }
    };

    window.addEventListener("keydown", onKeyDown);
    return () => {
      window.clearTimeout(focusFirst);
      window.removeEventListener("keydown", onKeyDown);
      document.body.style.overflow = prevOverflow;
      openerRef.current?.focus();
    };
  }, [open, onClose, zoomFig]);

  const metricBarData = useMemo(
    () => [
      {
        metric: "Ketepatan Total",
        BiLSTM: Number((results.bilstm.accuracy * 100).toFixed(2)),
        DistilBERT: Number((results.distilbert.accuracy * 100).toFixed(2)),
      },
      {
        metric: "Rata-rata 3 Kelas",
        BiLSTM: Number((results.bilstm.f1_macro * 100).toFixed(2)),
        DistilBERT: Number((results.distilbert.f1_macro * 100).toFixed(2)),
      },
      {
        metric: "Skor Pemisahan",
        BiLSTM: Number((results.bilstm.roc_auc_macro * 100).toFixed(2)),
        DistilBERT: Number((results.distilbert.roc_auc_macro * 100).toFixed(2)),
      },
      {
        metric: "Tepat Soal Bagus",
        BiLSTM: Number((results.bilstm.classification_report.HQ["f1-score"] * 100).toFixed(2)),
        DistilBERT: Number(
          (results.distilbert.classification_report.HQ["f1-score"] * 100).toFixed(2)
        ),
      },
      {
        metric: "Deteksi Soal Bagus",
        BiLSTM: Number((results.bilstm.roc_auc_per_class.HQ * 100).toFixed(2)),
        DistilBERT: Number((results.distilbert.roc_auc_per_class.HQ * 100).toFixed(2)),
      },
    ],
    [results]
  );

  const cloudFiltered = useMemo(() => {
    const q = cloudSearch.trim().toLowerCase();
    return predSample1k
      .filter((r) => {
        if (cloudClass !== "ALL" && r.True_Label !== cloudClass) return false;
        if (cloudDriftOnly && r.BiLSTM_Pred === r.DistilBERT_Pred) return false;
        if (q) {
          const hay = `${r.Title || ""} ${r.Tags || ""}`.toLowerCase();
          if (!hay.includes(q)) return false;
        }
        return true;
      })
      .slice(0, 350)
      .map((r, i) => ({
        idx: i,
        title: r.Title || "",
        tags: r.Tags || "",
        trueLabel: r.True_Label,
        biPred: r.BiLSTM_Pred,
        dtPred: r.DistilBERT_Pred,
        x: Number((((r.BiLSTM_Conf as number) || 0.7) * 100).toFixed(1)),
        y: Number((((r.DistilBERT_Conf as number) || 0.78) * 100).toFixed(1)),
      }));
  }, [predSample1k, cloudSearch, cloudClass, cloudDriftOnly]);

  const htmlAuditData = useMemo(
    () =>
      (["HQ", "LQ_EDIT", "LQ_CLOSE"] as QualityLabel[]).map((lbl) => ({
        kelas: LAYMAN_LABELS[lbl].short,
        "Sebelum Dibersihkan": Number((eda.html_leakage_audit_pct.before_cleaning[lbl] || 0).toFixed(2)),
        "Sesudah Dibersihkan": Number((eda.html_leakage_audit_pct.after_cleaning[lbl] || 0).toFixed(2)),
      })),
    [eda]
  );

  const filteredErrors = useMemo(
    () => errorSamples.filter((e) => e.category === errorCat),
    [errorSamples, errorCat]
  );

  if (!open) return null;

  const handleCsvFile = (file: File) => {
    setCsvName(file.name);
    const reader = new FileReader();
    reader.onload = () => setCsvText(String(reader.result || ""));
    reader.readAsText(file, "utf-8");
  };

  const handleDownloadBatch = () => {
    if (!batchResponse?.csvText) return;
    const blob = new Blob([batchResponse.csvText], { type: "text/csv;charset=utf-8;" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = "hasil_penilaian_pertanyaan.csv";
    a.click();
    URL.revokeObjectURL(url);
  };

  return (
    <div
      className="fixed inset-0 z-[110] bg-black/90 backdrop-blur-md flex items-center justify-center p-3 sm:p-6"
      role="dialog"
      aria-modal="true"
      aria-labelledby="explorer-modal-title"
      onClick={(e) => {
        if (e.target === e.currentTarget) onClose();
      }}
    >
      <div
        ref={dialogRef}
        className="w-full max-w-[1320px] max-h-[92dvh] rounded-[24px] bg-[#0B0B0A] border border-white/15 text-[#F5F5F4] shadow-[0_32px_100px_rgba(0,0,0,0.9)] flex flex-col overflow-hidden"
      >
        {/* Header Modal */}
        <div className="px-5 sm:px-7 py-4 border-b border-white/10 flex items-center justify-between gap-4 shrink-0">
          <div className="min-w-0">
            <div className="font-mono-tech text-[10.5px] uppercase tracking-[0.07em] text-[#A6EF80]">
              EDUASK · PUSAT DATA &amp; GRAFIK RISET
            </div>
            <h2
              id="explorer-modal-title"
              className="font-display text-[20px] sm:text-[24px] font-normal text-white m-0 truncate"
            >
              Bukti Pengujian Bi-LSTM vs DistilBERT + LIME (60.000 Soal)
            </h2>
          </div>
          <button
            type="button"
            onClick={onClose}
            aria-label="Tutup jendela data"
            className="w-[44px] h-[44px] rounded-[12px] border border-white/15 bg-white/[0.04] hover:bg-white/15 text-white flex items-center justify-center cursor-pointer shrink-0 focus-ring-dark"
          >
            <X className="w-5 h-5" />
          </button>
        </div>

        {/* Pilihan Tab */}
        <div
          role="tablist"
          aria-label="Pilih bagian grafik"
          className="px-5 sm:px-7 py-2.5 border-b border-white/10 flex items-center gap-2 overflow-x-auto shrink-0 bg-[#111110]"
        >
          {TABS.map((t) => {
            const active = activeTab === t.key;
            return (
              <button
                key={t.key}
                role="tab"
                type="button"
                aria-selected={active}
                onClick={() => onChangeTab(t.key)}
                className={`h-[38px] px-3.5 rounded-[10px] font-mono-tech text-[11.5px] transition-colors cursor-pointer whitespace-nowrap shrink-0 focus-ring-dark ${
                  active
                    ? "bg-white text-black font-medium"
                    : "text-[#B5B5B0] hover:text-white hover:bg-white/[0.07]"
                }`}
              >
                {t.label}
              </button>
            );
          })}
        </div>

        {/* Isi Modal */}
        <div className="flex-1 overflow-y-auto p-5 sm:p-7 space-y-6">
          {/* === TAB 01: PERBANDINGAN & SIMULASI KECEPATAN === */}
          {activeTab === "benchmark" && (
            <div className="space-y-6">
              <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                <div className="rounded-[18px] bg-[#141413] border border-white/10 p-5">
                  <div className="font-mono-tech text-[11px] uppercase text-[#A6EF80] mb-1">
                    SKOR KETEPATAN DI 15.000 SOAL UJIAN (SEMAKIN TINGGI SEMAKIN BAIK)
                  </div>
                  <p className="text-[12.5px] text-[#B5B5B0] mb-3 mt-0">
                    DistilBERT (hijau) konsisten lebih akurat di seluruh indikator dibanding Bi-LSTM (kuning).
                  </p>
                  <div className="h-[250px]">
                    <ResponsiveContainer width="100%" height="100%">
                      <BarChart data={metricBarData}>
                        <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.08)" />
                        <XAxis dataKey="metric" stroke="#B5B5B0" fontSize={10.5} />
                        <YAxis domain={[55, 100]} stroke="#B5B5B0" fontSize={11} unit="%" />
                        <Tooltip
                          contentStyle={{
                            backgroundColor: "#141414",
                            border: "1px solid rgba(255,255,255,0.15)",
                            borderRadius: 10,
                            color: "#fff",
                            fontSize: 12,
                          }}
                        />
                        <Legend wrapperStyle={{ fontSize: 12 }} />
                        <Bar dataKey="BiLSTM" name="Bi-LSTM" fill="#FFCF9C" radius={[4, 4, 0, 0]} />
                        <Bar dataKey="DistilBERT" name="DistilBERT" fill="#A6EF80" radius={[4, 4, 0, 0]} />
                      </BarChart>
                    </ResponsiveContainer>
                  </div>
                </div>

                <div className="rounded-[18px] bg-[#141413] border border-white/10 p-5">
                  <div className="flex items-center justify-between gap-2 mb-1 flex-wrap">
                    <div className="font-mono-tech text-[11px] uppercase text-[#FFCF9C]">
                      PERKEMBANGAN BELAJAR MODEL PER PUTARAN (EPOCH)
                    </div>
                    <div className="inline-flex p-0.5 rounded-[8px] bg-black border border-white/10">
                      <button
                        type="button"
                        onClick={() => setCurveMetric("f1")}
                        className={`px-2.5 py-1 rounded-[6px] font-mono-tech text-[10.5px] cursor-pointer ${
                          curveMetric === "f1" ? "bg-white text-black" : "text-[#B5B5B0]"
                        }`}
                      >
                        Skor Ketepatan
                      </button>
                      <button
                        type="button"
                        onClick={() => setCurveMetric("loss")}
                        className={`px-2.5 py-1 rounded-[6px] font-mono-tech text-[10.5px] cursor-pointer ${
                          curveMetric === "loss" ? "bg-white text-black" : "text-[#B5B5B0]"
                        }`}
                      >
                        Tingkat Kesalahan
                      </button>
                    </div>
                  </div>
                  <p className="text-[12.5px] text-[#B5B5B0] mb-3 mt-0">
                    DistilBERT langsung pintar hanya dalam 3–4 putaran belajar, sedangkan Bi-LSTM perlu 7 putaran.
                  </p>
                  <div className="h-[250px]">
                    <ResponsiveContainer width="100%" height="100%">
                      <LineChart
                        data={bilstmHistory.map((row, idx) => ({
                          epoch: `Putaran ${row.epoch}`,
                          BiLSTM:
                            curveMetric === "f1"
                              ? Number((row.val_f1_macro * 100).toFixed(2))
                              : Number(row.val_loss.toFixed(3)),
                          DistilBERT: distilbertHistory[idx]
                            ? curveMetric === "f1"
                              ? Number((distilbertHistory[idx].val_f1_macro * 100).toFixed(2))
                              : Number(distilbertHistory[idx].val_loss.toFixed(3))
                            : null,
                        }))}
                      >
                        <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.08)" />
                        <XAxis dataKey="epoch" stroke="#B5B5B0" fontSize={10.5} />
                        <YAxis stroke="#B5B5B0" fontSize={11} />
                        <Tooltip
                          contentStyle={{
                            backgroundColor: "#141414",
                            border: "1px solid rgba(255,255,255,0.15)",
                            borderRadius: 10,
                            color: "#fff",
                            fontSize: 12,
                          }}
                        />
                        <Legend wrapperStyle={{ fontSize: 12 }} />
                        <Line type="monotone" dataKey="BiLSTM" name="Bi-LSTM" stroke="#FFCF9C" strokeWidth={2.2} dot={{ r: 3 }} />
                        <Line type="monotone" dataKey="DistilBERT" name="DistilBERT" stroke="#A6EF80" strokeWidth={2.2} connectNulls={false} dot={{ r: 4 }} />
                      </LineChart>
                    </ResponsiveContainer>
                  </div>
                </div>
              </div>

              {/* Simulasi Beban Kelas Ramah Awam */}
              <div className="rounded-[18px] bg-[#141413] border border-white/10 p-5 space-y-4">
                <div className="flex items-center justify-between flex-wrap gap-3">
                  <div>
                    <label
                      htmlFor="cpu-burst-slider"
                      className="font-mono-tech text-[11px] uppercase text-[#FFCF9C]"
                    >
                      SIMULASI KECEPATAN DI KELAS — JIKA {burstCount} SISWA BERTANYA BERSAMAAN
                    </label>
                    <p className="text-[13px] text-[#B5B5B0] m-0 mt-1">
                      Geser pengatur di kanan untuk melihat berapa detik waktu tunggu komputer biasa (CPU) saat menilai ratusan soal sekaligus.
                    </p>
                  </div>
                  <input
                    id="cpu-burst-slider"
                    type="range"
                    min={10}
                    max={1000}
                    step={10}
                    value={burstCount}
                    onChange={(e) => setBurstCount(Number(e.target.value))}
                    className="w-full sm:w-[260px] accent-[#A6EF80] cursor-pointer"
                  />
                </div>
                <div className="grid grid-cols-1 sm:grid-cols-3 gap-4 font-mono-tech">
                  <div className="rounded-[12px] bg-black/60 border border-white/10 p-4">
                    <div className="text-[10.5px] text-[#B5B5B0]">WAKTU TUNGGU BI-LSTM</div>
                    <div className="text-[26px] text-[#A6EF80] mt-1">
                      {((burstCount * results.bilstm.cpu_latency_ms) / 1000).toFixed(2)} detik
                    </div>
                  </div>
                  <div className="rounded-[12px] bg-black/60 border border-white/10 p-4">
                    <div className="text-[10.5px] text-[#B5B5B0]">WAKTU TUNGGU DISTILBERT</div>
                    <div className="text-[26px] text-[#FFCF9C] mt-1">
                      {((burstCount * results.distilbert.cpu_latency_ms) / 1000).toFixed(2)} detik
                    </div>
                  </div>
                  <div className="rounded-[12px] bg-black/60 border border-white/10 p-4">
                    <div className="text-[10.5px] text-[#B5B5B0]">TINGKAT KESEPAKATAN 2 AI</div>
                    <div className="text-[14px] text-white mt-1.5 leading-snug">
                      {(results.comparison.prediction_agreement_rate * 100).toFixed(1)}% sama · +{results.comparison.contingency.distilbert_only_correct.toLocaleString()} soal diselamatkan DistilBERT
                    </div>
                  </div>
                </div>
              </div>
            </div>
          )}

          {/* === TAB 02: PETA 1.000 CONTOH SOAL === */}
          {activeTab === "cloud" && (
            <div className="space-y-4">
              <div className="grid grid-cols-1 sm:grid-cols-4 gap-3 items-end">
                <div className="sm:col-span-2">
                  <label
                    htmlFor="cloud-search"
                    className="block font-mono-tech text-[10.5px] uppercase text-[#B5B5B0] mb-1"
                  >
                    Cari Judul atau Bahasa Pemrograman (1.000 Contoh)
                  </label>
                  <input
                    id="cloud-search"
                    type="text"
                    value={cloudSearch}
                    onChange={(e) => setCloudSearch(e.target.value)}
                    placeholder="Ketik: python, pandas, sql, react..."
                    className="w-full h-[40px] px-3 rounded-[10px] bg-[#141413] border border-white/15 text-[13px] text-white placeholder:text-white/40"
                  />
                </div>
                <div>
                  <label
                    htmlFor="cloud-class"
                    className="block font-mono-tech text-[10.5px] uppercase text-[#B5B5B0] mb-1"
                  >
                    Saring Kategori
                  </label>
                  <select
                    id="cloud-class"
                    value={cloudClass}
                    onChange={(e) => setCloudClass(e.target.value as "ALL" | QualityLabel)}
                    className="w-full h-[40px] px-3 rounded-[10px] bg-[#141413] border border-white/15 text-[13px] text-white"
                  >
                    <option value="ALL">Semua Kategori</option>
                    <option value="HQ">Bagus (HQ)</option>
                    <option value="LQ_EDIT">Perlu Edit (LQ_EDIT)</option>
                    <option value="LQ_CLOSE">Kurang Jelas (LQ_CLOSE)</option>
                  </select>
                </div>
                <div className="flex items-center gap-2">
                  <button
                    type="button"
                    onClick={() => setCloudDriftOnly((v) => !v)}
                    className={`h-[40px] px-3 rounded-[10px] font-mono-tech text-[11px] border cursor-pointer whitespace-nowrap ${
                      cloudDriftOnly
                        ? "bg-[#FFCF9C] text-black border-[#FFCF9C]"
                        : "border-white/15 text-[#B5B5B0]"
                    }`}
                  >
                    Beda Tebakan
                  </button>
                  <button
                    type="button"
                    onClick={() => setFocusFilter((v) => !v)}
                    className={`h-[40px] px-3 rounded-[10px] font-mono-tech text-[11px] border cursor-pointer whitespace-nowrap ${
                      focusFilter
                        ? "bg-[#A6EF80] text-black border-[#A6EF80]"
                        : "border-white/15 text-[#B5B5B0]"
                    }`}
                  >
                    Fokus Bermasalah
                  </button>
                </div>
              </div>

              <div className="rounded-[18px] bg-[#141413] border border-white/10 p-5">
                <div className="font-mono-tech text-[11px] text-[#B5B5B0] mb-2">
                  MENAMPILKAN {cloudFiltered.length} CONTOH SOAL · ARAHKAN KURSOR KE TITIK UNTUK MEMBACA PERTANYAAN (HIJAU = BAGUS, KUNING = PERLU EDIT, MERAH = KURANG JELAS)
                </div>
                <div className="h-[340px]">
                  <ResponsiveContainer width="100%" height="100%">
                    <ScatterChart>
                      <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.08)" />
                      <XAxis type="number" dataKey="x" name="Keyakinan Bi-LSTM" domain={[30, 100]} unit="%" stroke="#B5B5B0" fontSize={11} />
                      <YAxis type="number" dataKey="y" name="Keyakinan DistilBERT" domain={[30, 100]} unit="%" stroke="#B5B5B0" fontSize={11} />
                      <ZAxis range={[36, 36]} />
                      <Tooltip
                        cursor={{ strokeDasharray: "3 3" }}
                        content={({ active, payload }) => {
                          if (!active || !payload?.length) return null;
                          const d = payload[0].payload as (typeof cloudFiltered)[number];
                          return (
                            <div className="max-w-[290px] rounded-[10px] bg-[#111110] border border-white/20 p-3 text-[12px] text-white space-y-1">
                              <div className="font-medium leading-snug">{d.title}</div>
                              <div className="font-mono-tech text-[10.5px] text-[#B5B5B0]">
                                Asli: {LAYMAN_LABELS[d.trueLabel].short} · Bi-LSTM: {LAYMAN_LABELS[d.biPred].short} ({d.x}%) · DistilBERT: {LAYMAN_LABELS[d.dtPred].short} ({d.y}%)
                              </div>
                            </div>
                          );
                        }}
                      />
                      <Scatter data={cloudFiltered}>
                        {cloudFiltered.map((entry) => {
                          const col = LAYMAN_LABELS[entry.trueLabel].barColor;
                          const op = focusFilter && entry.trueLabel === "HQ" ? 0.14 : 0.85;
                          return <Cell key={entry.idx} fill={col} fillOpacity={op} />;
                        })}
                      </Scatter>
                    </ScatterChart>
                  </ResponsiveContainer>
                </div>
              </div>
            </div>
          )}

          {/* === TAB 03: PEMBERSIHAN DATA & TOPIK POPULER === */}
          {activeTab === "audit" && (
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
              <div className="rounded-[18px] bg-[#141413] border border-white/10 p-5 space-y-3">
                <div className="font-mono-tech text-[11px] uppercase text-[#A6EF80]">
                  BUKTI PEMBERSIHAN TAG HTML SEBELUM VS SESUDAH (%)
                </div>
                <p className="text-[12.5px] text-[#B5B5B0] m-0">
                  Sebelum dibersihkan (merah), hanya soal Bagus &amp; Kurang Jelas yang punya tag HTML. Sesudah dibersihkan (hijau), semua kelas jadi setara dan adil.
                </p>
                <div className="h-[245px]">
                  <ResponsiveContainer width="100%" height="100%">
                    <BarChart data={htmlAuditData}>
                      <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.08)" />
                      <XAxis dataKey="kelas" stroke="#B5B5B0" fontSize={11} />
                      <YAxis domain={[0, 100]} stroke="#B5B5B0" fontSize={11} unit="%" />
                      <Tooltip
                        contentStyle={{
                          backgroundColor: "#141414",
                          border: "1px solid rgba(255,255,255,0.15)",
                          borderRadius: 10,
                          color: "#fff",
                        }}
                      />
                      <Legend wrapperStyle={{ fontSize: 12 }} />
                      <Bar dataKey="Sebelum Dibersihkan" fill="#FF5C3E" radius={[4, 4, 0, 0]} />
                      <Bar dataKey="Sesudah Dibersihkan" fill="#A6EF80" radius={[4, 4, 0, 0]} />
                    </BarChart>
                  </ResponsiveContainer>
                </div>

                <div className="grid grid-cols-3 gap-2 pt-2 font-mono-tech text-[11px]">
                  {(["HQ", "LQ_EDIT", "LQ_CLOSE"] as QualityLabel[]).map((lbl) => (
                    <div key={lbl} className="rounded-[10px] bg-black/60 border border-white/10 p-2.5">
                      <div className="text-[#B5B5B0]">{LAYMAN_LABELS[lbl].short}</div>
                      <div className="text-[16px] text-white mt-0.5">
                        ±{eda.word_count_stats[lbl].median} kata
                      </div>
                      <div className="text-[10px] text-[#A3A3A3]">
                        rata-rata panjang
                      </div>
                    </div>
                  ))}
                </div>
              </div>

              <div className="rounded-[18px] bg-[#141413] border border-white/10 p-5 space-y-3">
                <div className="flex items-center justify-between gap-2">
                  <label htmlFor="topn-tags" className="font-mono-tech text-[11px] uppercase text-[#FFCF9C]">
                    {topN} TOPIK / BAHASA PEMROGRAMAN TERPOPULER
                  </label>
                  <input
                    id="topn-tags"
                    type="range"
                    min={5}
                    max={20}
                    value={topN}
                    onChange={(e) => setTopN(Number(e.target.value))}
                    className="w-[140px] accent-[#FFCF9C]"
                  />
                </div>
                <div className="h-[310px]">
                  <ResponsiveContainer width="100%" height="100%">
                    <BarChart
                      data={eda.top_20_tags.slice(0, topN)}
                      layout="vertical"
                      margin={{ left: 20 }}
                    >
                      <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.08)" />
                      <XAxis type="number" stroke="#B5B5B0" fontSize={11} />
                      <YAxis type="category" dataKey="tag" stroke="#F5F5F4" fontSize={11} width={76} />
                      <Tooltip
                        contentStyle={{
                          backgroundColor: "#141414",
                          border: "1px solid rgba(255,255,255,0.15)",
                          borderRadius: 10,
                          color: "#fff",
                        }}
                      />
                      <Bar dataKey="count" name="Jumlah Pertanyaan" fill="#FF8FBF" radius={[0, 4, 4, 0]} />
                    </BarChart>
                  </ResponsiveContainer>
                </div>
              </div>
            </div>
          )}

          {/* === TAB 04: ALUR KETEPATAN 15.000 SOAL === */}
          {activeTab === "sankey" && (
            <div className="space-y-4">
              <div className="flex items-center justify-between flex-wrap gap-3">
                <div className="text-[13px] text-[#D4D4D0]">
                  Pita sebelah kiri adalah <strong className="text-white">nilai asli soal</strong>, sedangkan kanan adalah{" "}
                  <strong className="text-white">hasil tebakan AI</strong>. Arahkan kursor ke pita untuk melihat jumlah soalnya.
                </div>
                <div className="inline-flex p-1 rounded-[10px] bg-[#141413] border border-white/10">
                  <button
                    type="button"
                    onClick={() => setSankeyModel("distilbert")}
                    className={`h-[34px] px-3 rounded-[8px] font-mono-tech text-[11px] cursor-pointer ${
                      sankeyModel === "distilbert" ? "bg-white text-black font-medium" : "text-[#B5B5B0]"
                    }`}
                  >
                    DistilBERT (75,34%)
                  </button>
                  <button
                    type="button"
                    onClick={() => setSankeyModel("bilstm")}
                    className={`h-[34px] px-3 rounded-[8px] font-mono-tech text-[11px] cursor-pointer ${
                      sankeyModel === "bilstm" ? "bg-white text-black font-medium" : "text-[#B5B5B0]"
                    }`}
                  >
                    Bi-LSTM (71,54%)
                  </button>
                </div>
              </div>

              <div className="rounded-[18px] bg-white p-3">
                <BipartiteSankeySvg
                  confusionMatrix={
                    sankeyModel === "distilbert"
                      ? results.distilbert.confusion_matrix
                      : results.bilstm.confusion_matrix
                  }
                  modelTitle={sankeyModel === "distilbert" ? "DistilBERT" : "Bi-LSTM"}
                />
              </div>
            </div>
          )}

          {/* === TAB 05: CONTOH SALAH TEBAK & UJI BANYAK SOAL (CSV) === */}
          {activeTab === "error-batch" && (
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
              <div className="rounded-[18px] bg-[#141413] border border-white/10 p-5 space-y-4">
                <div className="font-mono-tech text-[11px] uppercase text-[#FFCF9C]">
                  CONTOH SOAL YANG SULIT ATAU BERBEDA TEBAKAN
                </div>
                <div className="flex flex-wrap gap-1.5">
                  {(
                    [
                      ["distilbert_fixes_bilstm", "DistilBERT Benar (+1.782)"],
                      ["bilstm_fixes_distilbert", "Bi-LSTM Benar (+1.212)"],
                      ["both_misclassified", "Keduanya Keliru (2.487)"],
                    ] as const
                  ).map(([k, lbl]) => (
                    <button
                      key={k}
                      type="button"
                      onClick={() => setErrorCat(k)}
                      className={`h-[34px] px-3 rounded-[9px] font-mono-tech text-[11px] border cursor-pointer ${
                        errorCat === k
                          ? "bg-white text-black border-white font-medium"
                          : "border-white/15 text-[#B5B5B0] hover:text-white"
                      }`}
                    >
                      {lbl}
                    </button>
                  ))}
                </div>
                <div className="space-y-2.5 max-h-[380px] overflow-y-auto pr-1">
                  {filteredErrors.slice(0, 8).map((err) => (
                    <div
                      key={err.id}
                      className="rounded-[12px] bg-black/60 border border-white/10 p-3.5 space-y-2"
                    >
                      <div className="flex items-start justify-between gap-2">
                        <div className="text-[13.5px] font-medium text-white leading-snug">
                          {err.title}
                        </div>
                        <button
                          type="button"
                          onClick={() => {
                            onInspectInLiveLab(err.title, err.body_excerpt, err.tags);
                            onClose();
                          }}
                          className="inline-flex items-center gap-1 px-2.5 py-1 rounded-[7px] bg-white text-black font-mono-tech text-[10px] shrink-0 cursor-pointer"
                        >
                          Coba Uji <ArrowUpRight className="w-3 h-3" />
                        </button>
                      </div>
                      <div className="font-mono-tech text-[10.5px] text-[#B5B5B0]">
                        Asli: <span className="text-white">{LAYMAN_LABELS[err.true_label].short}</span> · Bi-LSTM:{" "}
                        <span className="text-[#FFCF9C]">{LAYMAN_LABELS[err.bilstm_pred].short}</span> · DistilBERT:{" "}
                        <span className="text-[#A6EF80]">{LAYMAN_LABELS[err.distilbert_pred].short}</span>
                      </div>
                    </div>
                  ))}
                </div>
              </div>

              <div className="rounded-[18px] bg-[#141413] border border-white/10 p-5 space-y-4">
                <div className="flex items-center justify-between gap-2 flex-wrap">
                  <div className="font-mono-tech text-[11px] uppercase text-[#A6EF80]">
                    CEK BANYAK PERTANYAAN SEKALIGUS (FILE CSV)
                  </div>
                  <div className="inline-flex p-0.5 rounded-[8px] bg-black border border-white/10">
                    <button
                      type="button"
                      onClick={() => setBatchModel("bilstm")}
                      className={`px-2.5 py-1 rounded-[6px] font-mono-tech text-[10.5px] cursor-pointer ${
                        batchModel === "bilstm" ? "bg-white text-black" : "text-[#B5B5B0]"
                      }`}
                    >
                      Bi-LSTM
                    </button>
                    {engineStatus.distilbertReady && (
                      <button
                        type="button"
                        onClick={() => setBatchModel("distilbert")}
                        className={`px-2.5 py-1 rounded-[6px] font-mono-tech text-[10.5px] cursor-pointer ${
                          batchModel === "distilbert" ? "bg-white text-black" : "text-[#B5B5B0]"
                        }`}
                      >
                        DistilBERT
                      </button>
                    )}
                  </div>
                </div>

                <div
                  onClick={() => csvInputRef.current?.click()}
                  onDragOver={(e) => e.preventDefault()}
                  onDrop={(e) => {
                    e.preventDefault();
                    const f = e.dataTransfer.files?.[0];
                    if (f) handleCsvFile(f);
                  }}
                  className="rounded-[14px] border border-dashed border-white/25 hover:border-white/55 bg-black/50 p-5 text-center cursor-pointer transition-colors"
                >
                  <input
                    ref={csvInputRef}
                    type="file"
                    accept=".csv,text/csv"
                    className="hidden"
                    onChange={(e) => {
                      const f = e.target.files?.[0];
                      if (f) handleCsvFile(f);
                    }}
                  />
                  <UploadCloud className="w-6 h-6 mx-auto text-[#A6EF80] mb-1.5" />
                  <div className="text-[13.5px] text-white">
                    {csvName
                      ? `File dipilih: ${csvName}`
                      : "Klik atau tarik file CSV ke sini (kolom Title, Tags, Body)"}
                  </div>
                </div>

                <div className="flex flex-wrap gap-2">
                  <button
                    type="button"
                    disabled={!csvText || batchLoading}
                    onClick={() => onRunBatch(csvText, batchModel)}
                    className="h-[40px] px-4 rounded-[11px] bg-white text-black font-medium text-[13px] disabled:opacity-45 cursor-pointer"
                  >
                    {batchLoading ? "Menilai CSV..." : "Nilai Semua Soal"}
                  </button>
                  <button
                    type="button"
                    onClick={() => {
                      setCsvName("contoh_3_pertanyaan.csv");
                      setCsvText(SAMPLE_CSV);
                    }}
                    className="inline-flex items-center gap-1.5 h-[40px] px-3.5 rounded-[11px] border border-white/15 text-[13px] text-[#F5F5F4] hover:bg-white/10 cursor-pointer"
                  >
                    <FileSpreadsheet className="w-4 h-4" />
                    Pakai 3 Contoh CSV
                  </button>
                  {batchResponse && !batchResponse.error && (
                    <button
                      type="button"
                      onClick={handleDownloadBatch}
                      className="inline-flex items-center gap-1.5 h-[40px] px-3.5 rounded-[11px] border border-[#A6EF80]/40 text-[#A6EF80] text-[13px] cursor-pointer"
                    >
                      <Download className="w-4 h-4" /> Unduh Hasil CSV
                    </button>
                  )}
                </div>

                {batchResponse && (
                  <div className="rounded-[12px] bg-black/60 border border-white/10 p-3.5 space-y-2 text-[12px]">
                    {batchResponse.error ? (
                      <div className="text-[#FF7A59]">{batchResponse.error}</div>
                    ) : (
                      <>
                        <div className="font-mono-tech text-[#A6EF80]">
                          SELESAI: {batchResponse.totalRows} SOAL ({batchResponse.latencyMs.toFixed(1)} ms) — Bagus:{" "}
                          {batchResponse.distribution.HQ || 0} · Perlu Edit:{" "}
                          {batchResponse.distribution.LQ_EDIT || 0} · Kurang Jelas:{" "}
                          {batchResponse.distribution.LQ_CLOSE || 0}
                        </div>
                        <div className="max-h-[170px] overflow-y-auto divide-y divide-white/10">
                          {batchResponse.rows.slice(0, 20).map((r) => (
                            <div key={r.index} className="py-1.5 flex items-center justify-between gap-2">
                              <span className="truncate text-[#F5F5F4]">{r.title}</span>
                              <span className="font-mono-tech text-[10.5px] text-[#FFCF9C] shrink-0">
                                {LAYMAN_LABELS[r.predicted_label].short} ({(r.confidence * 100).toFixed(0)}%)
                              </span>
                            </div>
                          ))}
                        </div>
                      </>
                    )}
                  </div>
                )}
              </div>
            </div>
          )}

          {/* === TAB 06: 8 GRAFIK LAPORAN RESOLUSI TINGGI === */}
          {activeTab === "figures" && (
            <div className="space-y-4">
              <p className="text-[13.5px] text-[#B5B5B0] m-0">
                Klik gambar mana saja untuk memperbesar, atau klik tombol panah bawah untuk menyimpannya ke perangkatmu.
              </p>
              <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
                {figures.map((fig) => (
                  <div
                    key={fig.filename}
                    className="rounded-[16px] bg-[#141413] border border-white/10 overflow-hidden flex flex-col justify-between group"
                  >
                    <button
                      type="button"
                      onClick={() => setZoomFig(fig)}
                      className="relative aspect-[16/11] bg-white overflow-hidden cursor-pointer focus-ring-dark"
                    >
                      <img
                        src={fig.src}
                        alt={fig.title}
                        loading="lazy"
                        className="w-full h-full object-contain p-1 transition-transform duration-200 group-hover:scale-[1.03]"
                      />
                      <span className="absolute bottom-2 right-2 w-8 h-8 rounded-[8px] bg-black/75 text-white flex items-center justify-center opacity-0 group-hover:opacity-100 transition-opacity">
                        <ZoomIn className="w-4 h-4" />
                      </span>
                    </button>
                    <div className="p-3.5 flex items-center justify-between gap-2">
                      <div className="min-w-0">
                        <div className="font-mono-tech text-[9.5px] uppercase text-[#A6EF80]">
                          GRAFIK LAPORAN · 300 DPI
                        </div>
                        <div className="text-[12.5px] text-[#F5F5F4] truncate mt-0.5">
                          {fig.title}
                        </div>
                      </div>
                      <a
                        href={fig.src}
                        download={fig.filename}
                        aria-label={`Unduh ${fig.title}`}
                        className="w-8 h-8 rounded-[8px] border border-white/15 flex items-center justify-center text-white/80 hover:bg-white/10 shrink-0"
                      >
                        <Download className="w-3.5 h-3.5" />
                      </a>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>
      </div>

      {/* Pratinjau Gambar Diperbesar */}
      {zoomFig && (
        <div
          className="fixed inset-0 z-[120] bg-black/95 flex flex-col items-center justify-center p-4 sm:p-8"
          onClick={() => setZoomFig(null)}
        >
          <div className="max-w-[1120px] w-full space-y-3" onClick={(e) => e.stopPropagation()}>
            <div className="flex items-center justify-between gap-3">
              <div className="text-[15px] font-medium text-white">{zoomFig.title}</div>
              <div className="flex items-center gap-2">
                <a
                  href={zoomFig.src}
                  download={zoomFig.filename}
                  className="inline-flex items-center gap-1.5 h-[38px] px-3.5 rounded-[10px] bg-white text-black text-[12.5px] font-medium"
                >
                  <Download className="w-3.5 h-3.5" /> Unduh Gambar
                </a>
                <button
                  type="button"
                  onClick={() => setZoomFig(null)}
                  aria-label="Tutup pratinjau gambar"
                  className="w-[38px] h-[38px] rounded-[10px] border border-white/20 text-white flex items-center justify-center cursor-pointer"
                >
                  <X className="w-4 h-4" />
                </button>
              </div>
            </div>
            <div className="rounded-[16px] bg-white p-2 max-h-[78dvh] overflow-auto">
              <img src={zoomFig.src} alt={zoomFig.title} className="w-full h-auto" />
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
