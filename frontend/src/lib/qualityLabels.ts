import type { QualityLabel, RubricResult, SingleModelPrediction } from "../types/eduask";

export interface LaymanLabelInfo {
  code: QualityLabel;
  short: string;
  title: string;
  symbol: string;
  badgeText: string;
  description: string;
  textColorDark: string;
  barColor: string;
}

/**
 * Penerjemah tunggal untuk 3 kelas kualitas agar orang awam langsung paham
 * tanpa bingung dengan istilah kode dataset (HQ / LQ_EDIT / LQ_CLOSE).
 */
export const LAYMAN_LABELS: Record<QualityLabel, LaymanLabelInfo> = {
  HQ: {
    code: "HQ",
    short: "Bagus",
    title: "Bagus & Siap Dijawab",
    symbol: "✓",
    badgeText: "✓ Bagus (HQ)",
    description: "Pertanyaan sudah jelas, ada konteks kode/error, dan mudah dijawab orang lain.",
    textColorDark: "text-[#A6EF80]",
    barColor: "#A6EF80",
  },
  LQ_EDIT: {
    code: "LQ_EDIT",
    short: "Perlu Edit",
    title: "Perlu Sedikit Perbaikan",
    symbol: "△",
    badgeText: "△ Perlu Edit (LQ_EDIT)",
    description: "Maksud pertanyaan cukup terlihat, tapi masih perlu dirapikan atau ditambah detail.",
    textColorDark: "text-[#FFCF9C]",
    barColor: "#FFCF9C",
  },
  LQ_CLOSE: {
    code: "LQ_CLOSE",
    short: "Kurang Jelas",
    title: "Kurang Jelas / Sulit Dijawab",
    symbol: "✕",
    badgeText: "✕ Kurang Jelas (LQ_CLOSE)",
    description: "Terlalu singkat atau membingungkan — belum ada kode, pesan error, atau usaha mencoba.",
    textColorDark: "text-[#FF7A59]",
    barColor: "#FF5C3E",
  },
};

export function cleanMarkdownInline(text: string): string {
  return (text || "")
    .replace(/\*\*(.*?)\*\*/g, "$1")
    .replace(/`([^`]+)`/g, "“$1”")
    .replace(/_(.*?)_/g, "$1");
}

/**
 * Menghasilkan 1-2 kalimat kesimpulan ramah orang awam berdasarkan hasil prediksi & skor kelengkapan.
 */
export function buildPlainVerdictSummary(
  pred: SingleModelPrediction,
  rubric: RubricResult | null
): string {
  const info = LAYMAN_LABELS[pred.predicted_label];
  const confPct = (pred.confidence * 100).toFixed(1).replace(".", ",");
  const missing = rubric
    ? rubric.checks
        .filter((c) => !c.passed)
        .map((c) => c.criterion.replace(/\s*\(.*?\)/g, ""))
        .slice(0, 2)
    : [];

  if (pred.predicted_label === "HQ") {
    return `Kabar baik! Model ${pred.model_name} menilai pertanyaan ini "${info.title}" (keyakinan ${confPct}%). Penjelasan dan detail teknisnya sudah cukup lengkap untuk langsung ditanyakan ke dosen atau forum pemrograman.`;
  }

  if (pred.predicted_label === "LQ_EDIT") {
    const hint = missing.length
      ? ` Coba lengkapi bagian: ${missing.join(" dan ")}.`
      : " Coba rapikan kalimat dan tambahkan sedikit konteks agar lebih cepat dijawab.";
    return `Model ${pred.model_name} menilai pertanyaan ini "${info.title}" (keyakinan ${confPct}%).${hint}`;
  }

  const missingHint = missing.length
    ? ` Yang masih kurang: ${missing.join(" & ")}.`
    : " Pertanyaan masih terlalu umum sehingga penjawab akan kesulitan menebak penyebab errornya.";
  return `Model ${pred.model_name} menilai pertanyaan ini "${info.title}" (keyakinan ${confPct}%).${missingHint} Klik tombol perbaikan di bawah untuk melihat contoh versi yang bagus.`;
}
