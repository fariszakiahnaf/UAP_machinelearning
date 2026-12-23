import React, { useState } from "react";
import { Check } from "lucide-react";
import type { EdaStats, ResultsSummary } from "../../types/eduask";
import { scrollToSection } from "../../hooks/useSmoothScroll";
import { JockeyPill } from "../primitives/JockeyPill";
import { JockeyButton } from "../primitives/JockeyButton";

interface BenchmarkCardsSectionProps {
  results: ResultsSummary;
  eda: EdaStats;
  onOpenExplorerTab: (tab: string) => void;
}

/**
 * Zona 07 [LIGHT #FFFFFF] — Perbandingan Bi-LSTM vs DistilBERT dalam Bahasa Awam
 * (tetap mempertahankan sliding toggle & tri-color gradient border khas Jockey).
 */
export const BenchmarkCardsSection: React.FC<BenchmarkCardsSectionProps> = ({
  results,
  eda,
  onOpenExplorerTab,
}) => {
  const [mode, setMode] = useState<"accuracy" | "efficiency">("accuracy");

  const biAcc = (results.bilstm.accuracy * 100).toFixed(2);
  const biF1 = (results.bilstm.f1_macro * 100).toFixed(2);
  const biMs = results.bilstm.cpu_latency_ms.toFixed(1);
  const biMb = results.bilstm.model_size_mb.toFixed(1);

  const dtAcc = (results.distilbert.accuracy * 100).toFixed(2);
  const dtF1 = (results.distilbert.f1_macro * 100).toFixed(2);
  const dtHqAuc = (results.distilbert.roc_auc_per_class.HQ * 100).toFixed(1);
  const dtMs = results.distilbert.cpu_latency_ms.toFixed(0);
  const dtMb = results.distilbert.model_size_mb.toFixed(1);

  const speedup = (results.distilbert.cpu_latency_ms / results.bilstm.cpu_latency_ms).toFixed(1);

  return (
    <section
      id="benchmark"
      data-polarity="light"
      className="light bg-white text-[#1D1C1B] border-t border-black/10 scroll-mt-16"
    >
      <div className="w-full max-w-[1920px] mx-auto px-5 sm:px-6 md:px-10 py-20 md:py-28">
        <div className="text-center max-w-[780px] mx-auto space-y-5">
          <div className="flex justify-center">
            <JockeyPill variant="light">PERBANDINGAN HASIL UJI</JockeyPill>
          </div>
          <h2 className="font-display text-[36px] sm:text-[50px] lg:text-[60px] font-normal leading-[1.06] tracking-[-0.025em] text-[#1D1C1B]">
            Mana yang lebih cocok: Bi-LSTM atau DistilBERT?
          </h2>
          <p className="text-[16px] text-[#525252] leading-[1.58] max-w-[580px] mx-auto">
            Keduanya diuji pada <strong className="font-medium text-[#1D1C1B]">15.000 pertanyaan yang belum pernah dilihat saat belajar</strong>. Pilih tombol di bawah untuk melihat perbandingan ketepatan atau kecepatannya.
          </p>

          {/* Toggle Ketepatan vs Kecepatan */}
          <div className="flex justify-center pt-2">
            <div
              role="group"
              aria-label="Pilih cara membandingkan model"
              className="inline-flex items-center p-1.5 rounded-[16px] bg-[#F5F5F4] border border-black/[0.08] gap-1"
            >
              <button
                type="button"
                aria-pressed={mode === "accuracy"}
                onClick={() => setMode("accuracy")}
                className={`h-[40px] px-4 rounded-[12px] text-[14px] transition-all duration-150 cursor-pointer whitespace-nowrap focus-ring-light ${
                  mode === "accuracy"
                    ? "bg-white text-[#1D1C1B] font-medium shadow-[0_2px_8px_rgba(0,0,0,0.06)]"
                    : "text-[#525252] hover:text-[#1D1C1B]"
                }`}
              >
                Tingkat Ketepatan
              </button>
              <button
                type="button"
                aria-pressed={mode === "efficiency"}
                onClick={() => setMode("efficiency")}
                className={`inline-flex items-center gap-2 h-[40px] px-4 rounded-[12px] text-[14px] transition-all duration-150 cursor-pointer whitespace-nowrap focus-ring-light ${
                  mode === "efficiency"
                    ? "bg-white text-[#1D1C1B] font-medium shadow-[0_2px_8px_rgba(0,0,0,0.06)]"
                    : "text-[#525252] hover:text-[#1D1C1B]"
                }`}
              >
                <span>Kecepatan Proses</span>
                <span className="px-2 py-0.5 rounded-[7px] bg-[#A6EF80] text-[#1D1C1B] font-mono-tech text-[11px] font-medium whitespace-nowrap">
                  {speedup}× cepat
                </span>
              </button>
            </div>
          </div>
        </div>

        {/* 3 Kartu Perbandingan */}
        <div className="mt-12 md:mt-16 grid grid-cols-1 lg:grid-cols-3 gap-6 max-w-[1360px] mx-auto items-stretch">
          {/* KARTU 1: Bi-LSTM */}
          <div className="rounded-[32px] bg-white border border-black/12 p-7 sm:p-8 flex flex-col justify-between gap-8">
            <div className="space-y-6">
              <div className="flex items-center justify-between gap-2">
                <h3 className="font-display text-[22px] font-normal text-[#1D1C1B] m-0">
                  Bi-LSTM
                </h3>
                <span className="px-2.5 py-1 rounded-[8px] bg-[#F5F5F4] font-mono-tech text-[10.5px] uppercase text-[#525252] whitespace-nowrap">
                  CEPAT &amp; RINGAN
                </span>
              </div>

              <div>
                <div className="font-display text-[48px] font-normal leading-none tracking-[-0.03em] text-[#1D1C1B]">
                  {mode === "accuracy" ? `${biAcc}%` : `${biMs} ms`}
                </div>
                <div className="font-mono-tech text-[12px] text-[#525252] mt-2">
                  {mode === "accuracy"
                    ? `Rata-rata ketepatan 3 kelas: ${biF1}%`
                    : `Sekitar 0,018 detik/soal · Ukuran file hanya ${biMb} MB`}
                </div>
              </div>

              <ul className="space-y-3 pt-4 border-t border-black/[0.08] text-[14.5px] text-[#1D1C1B] list-none p-0 m-0">
                {[
                  `Memproses soal ${speedup}× lebih cepat dibanding DistilBERT di komputer biasa`,
                  `Ukuran model ringkas (${biMb} MB), langsung aktif saat web dibuka`,
                  "Cocok untuk mengecek banyak pertanyaan praktikum kelas secara instan",
                  `Masih bisa menebak benar ${results.comparison.contingency.bilstm_only_correct.toLocaleString()} soal unik yang meleset di DistilBERT`,
                  "Terhubung langsung dengan penjelasan kata LIME di halaman ini",
                ].map((pt) => (
                  <li key={pt} className="flex items-start gap-2.5 leading-[1.45]">
                    <Check className="w-4 h-4 text-[#1D1C1B] mt-0.5 shrink-0" strokeWidth={2} />
                    <span>{pt}</span>
                  </li>
                ))}
              </ul>
            </div>

            <JockeyButton
              variant="outline-light"
              className="w-full"
              onClick={() => scrollToSection("live-lab")}
            >
              Coba Bi-LSTM Sekarang
            </JockeyButton>
          </div>

          {/* KARTU 2: Data Latih 60.000 Pertanyaan */}
          <div className="rounded-[32px] bg-[#F1F2F4] border border-transparent p-7 sm:p-8 flex flex-col justify-between gap-8">
            <div className="space-y-6">
              <div className="flex items-center justify-between gap-2">
                <h3 className="font-display text-[22px] font-normal text-[#1D1C1B] m-0">
                  Data 60.000 Soal
                </h3>
                <span className="px-2.5 py-1 rounded-[8px] bg-white font-mono-tech text-[10.5px] uppercase text-[#525252] whitespace-nowrap">
                  100% DATA ASLI
                </span>
              </div>

              <div>
                <div className="font-display text-[48px] font-normal leading-none tracking-[-0.03em] text-[#1D1C1B]">
                  {mode === "accuracy"
                    ? `${(eda.total_rows / 1000).toFixed(0)}.000`
                    : "4,32%"}
                </div>
                <div className="font-mono-tech text-[12px] text-[#525252] mt-2">
                  {mode === "accuracy"
                    ? "40.500 belajar · 4.500 validasi · 15.000 ujian akhir"
                    : "Sisa tag HTML setelah dibersihkan (awalnya 100%)"}
                </div>
              </div>

              <ul className="space-y-3 pt-4 border-t border-black/[0.08] text-[14.5px] text-[#1D1C1B] list-none p-0 m-0">
                {[
                  "Diambil dari kumpulan pertanyaan asli pemrograman di Stack Overflow",
                  "Jumlah seimbang: 20.000 Bagus · 20.000 Perlu Edit · 20.000 Kurang Jelas",
                  "Tanpa data buatan/tiruan — semua murni tulisan pelajar & programmer",
                  "Dilengkapi 6 syarat kelengkapan agar pengguna tahu cara memperbaiki soal",
                  "Tersedia 8 grafik laporan lengkap beresolusi tinggi siap diunduh",
                ].map((pt) => (
                  <li key={pt} className="flex items-start gap-2.5 leading-[1.45]">
                    <Check className="w-4 h-4 text-[#1D1C1B] mt-0.5 shrink-0" strokeWidth={2} />
                    <span>{pt}</span>
                  </li>
                ))}
              </ul>
            </div>

            <JockeyButton
              variant="outline-light"
              className="w-full"
              onClick={() => onOpenExplorerTab("cloud")}
            >
              Jelajahi 1.000 Contoh Soal
            </JockeyButton>
          </div>

          {/* KARTU 3: DistilBERT (Tri-Color Border Khas Jockey!) */}
          <div className="jockey-tricolor-border rounded-[32px] p-7 sm:p-8 flex flex-col justify-between gap-8 shadow-[0_24px_60px_rgba(0,0,0,0.06)]">
            <div className="space-y-6">
              <div className="flex items-center justify-between gap-2">
                <h3 className="font-display text-[22px] font-normal text-[#1D1C1B] m-0">
                  DistilBERT
                </h3>
                <span className="px-2.5 py-1 rounded-[8px] bg-[#141414] text-[#A6EF80] font-mono-tech text-[10.5px] uppercase tracking-[0.04em] whitespace-nowrap">
                  PALING AKURAT
                </span>
              </div>

              <div>
                <div className="font-display text-[48px] font-normal leading-none tracking-[-0.03em] text-[#1D1C1B]">
                  {mode === "accuracy" ? `${dtAcc}%` : `${dtMs} ms`}
                </div>
                <div className="font-mono-tech text-[12px] text-[#525252] mt-2">
                  {mode === "accuracy"
                    ? `Rata-rata ketepatan 3 kelas: ${dtF1}% (+3,45% lebih tinggi)`
                    : `Sekitar 0,21 detik/soal · Ukuran file ${dtMb} MB`}
                </div>
              </div>

              <ul className="space-y-3 pt-4 border-t border-black/[0.08] text-[14.5px] text-[#1D1C1B] list-none p-0 m-0">
                {[
                  "Pemenang utama pada pengujian 15.000 soal nyata (terbukti secara statistik)",
                  `Sangat kuat mengenali pertanyaan Bagus dengan skor deteksi ${dtHqAuc}%`,
                  `Menyelamatkan +${results.comparison.contingency.distilbert_only_correct.toLocaleString()} soal yang sempat salah ditebak Bi-LSTM`,
                  "Lebih paham istilah library baru, potongan kode, dan konteks kalimat panjang",
                  "Bisa diaktifkan kapan saja di menu Pengaturan AI di bagian atas",
                ].map((pt) => (
                  <li key={pt} className="flex items-start gap-2.5 leading-[1.45]">
                    <Check className="w-4 h-4 text-[#1D1C1B] mt-0.5 shrink-0" strokeWidth={2} />
                    <span>{pt}</span>
                  </li>
                ))}
              </ul>
            </div>

            <JockeyButton
              variant="primary-light"
              className="w-full"
              onClick={() => onOpenExplorerTab("benchmark")}
            >
              Lihat Grafik &amp; Simulasi Lengkap
            </JockeyButton>
          </div>
        </div>
      </div>
    </section>
  );
};
