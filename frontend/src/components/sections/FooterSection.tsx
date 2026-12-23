import React from "react";
import { scrollToSection } from "../../hooks/useSmoothScroll";
import { FooterTrackingCanvas } from "../canvas/FooterTrackingCanvas";
import { EduAskPixelMark } from "../primitives/JockeyLogo";
import { JockeyButton } from "../primitives/JockeyButton";

interface FooterSectionProps {
  minimalMotion: boolean;
  onOpenExplorerTab: (tab: string) => void;
  onOpenSettings: () => void;
}

/**
 * Zona 10 [DARK #000000] — Ajakan Penutup & Tautan Navigasi Ramah Pengguna Awam.
 */
export const FooterSection: React.FC<FooterSectionProps> = ({
  minimalMotion,
  onOpenExplorerTab,
  onOpenSettings,
}) => {
  return (
    <footer data-polarity="dark" className="relative bg-black text-white overflow-hidden">
      <div className="relative min-h-[460px] md:min-h-[540px] flex items-center justify-center border-t border-white/10">
        <div className="absolute inset-0 z-0 opacity-90">
          <FooterTrackingCanvas minimalMotion={minimalMotion} />
        </div>

        <div className="relative z-10 w-full max-w-[920px] mx-auto px-5 sm:px-6 text-center py-20 space-y-6">
          <h2 className="font-display text-[36px] sm:text-[52px] lg:text-[60px] font-normal leading-[1.08] tracking-[-0.025em] text-white">
            Tulis pertanyaan pemrograman yang lebih jelas, lebih cepat dijawab.
          </h2>
          <p className="text-[16px] text-[#E5E5E0] max-w-[560px] mx-auto leading-[1.58]">
            Coba langsung penilaian kualitas pertanyaan menggunakan Bi-LSTM dan DistilBERT, pahami alasannya lewat LIME, dan perbaiki dengan 6 checklist sederhana.
          </p>
          <div className="flex flex-wrap items-center justify-center gap-3 pt-2">
            <JockeyButton variant="primary-dark" onClick={() => scrollToSection("live-lab")}>
              Coba Cek Pertanyaanmu
            </JockeyButton>
            <JockeyButton
              variant="outline-dark"
              onClick={() => onOpenExplorerTab("figures")}
            >
              Lihat 8 Grafik Laporan
            </JockeyButton>
          </div>
        </div>
      </div>

      <div className="border-t border-white/10">
        <div className="w-full max-w-[1920px] mx-auto px-5 sm:px-6 md:px-10 pt-14 pb-20 md:pb-16">
          <div className="grid grid-cols-1 lg:grid-cols-12 gap-12">
            <div className="lg:col-span-4 space-y-3">
              <div className="flex items-center gap-2.5">
                <EduAskPixelMark />
                <div className="leading-none">
                  <div className="font-display text-[20px] font-medium text-white">EduAsk</div>
                  <div className="text-[11px] text-[#B5B5B0] mt-0.5">
                    Asisten Penilai Kualitas Pertanyaan Ngoding
                  </div>
                </div>
              </div>
              <p className="text-[13.5px] text-[#B5B5B0] leading-relaxed max-w-[330px] m-0">
                Proyek Edukasi Pembelajaran Mesin (Informatika UMM): membandingkan Bi-LSTM dan DistilBERT dengan penjelasan kata LIME untuk membantu pelajar bertanya lebih efektif.
              </p>
            </div>

            <div className="lg:col-span-8 grid grid-cols-2 sm:grid-cols-4 gap-8 text-[14px]">
              <div className="space-y-3">
                <div className="font-mono-tech text-[11px] uppercase tracking-[0.06em] text-[#A3A3A3]">
                  Bagian Halaman
                </div>
                <ul className="space-y-2 list-none p-0 m-0 text-[#B5B5B0]">
                  <li>
                    <button
                      type="button"
                      onClick={() => scrollToSection("use-cases")}
                      className="hover:text-white cursor-pointer"
                    >
                      Fungsi Utama
                    </button>
                  </li>
                  <li>
                    <button
                      type="button"
                      onClick={() => scrollToSection("live-lab")}
                      className="hover:text-white cursor-pointer"
                    >
                      Cek Pertanyaan
                    </button>
                  </li>
                  <li>
                    <button
                      type="button"
                      onClick={() => scrollToSection("integration")}
                      className="hover:text-white cursor-pointer"
                    >
                      Penjelasan LIME
                    </button>
                  </li>
                  <li>
                    <button
                      type="button"
                      onClick={() => scrollToSection("models")}
                      className="hover:text-white cursor-pointer"
                    >
                      Mengenal 2 Model AI
                    </button>
                  </li>
                </ul>
              </div>

              <div className="space-y-3">
                <div className="font-mono-tech text-[11px] uppercase tracking-[0.06em] text-[#A3A3A3]">
                  Data &amp; Grafik
                </div>
                <ul className="space-y-2 list-none p-0 m-0 text-[#B5B5B0]">
                  <li>
                    <button
                      type="button"
                      onClick={() => onOpenExplorerTab("benchmark")}
                      className="hover:text-white cursor-pointer"
                    >
                      Perbandingan &amp; Simulasi
                    </button>
                  </li>
                  <li>
                    <button
                      type="button"
                      onClick={() => onOpenExplorerTab("sankey")}
                      className="hover:text-white cursor-pointer"
                    >
                      Alur Ketepatan 15k
                    </button>
                  </li>
                  <li>
                    <button
                      type="button"
                      onClick={() => onOpenExplorerTab("cloud")}
                      className="hover:text-white cursor-pointer"
                    >
                      Peta 1.000 Contoh Soal
                    </button>
                  </li>
                  <li>
                    <button
                      type="button"
                      onClick={() => onOpenExplorerTab("figures")}
                      className="hover:text-white cursor-pointer"
                    >
                      8 Grafik Laporan
                    </button>
                  </li>
                </ul>
              </div>

              <div className="space-y-3">
                <div className="font-mono-tech text-[11px] uppercase tracking-[0.06em] text-[#A3A3A3]">
                  Pengaturan
                </div>
                <ul className="space-y-2 list-none p-0 m-0 text-[#B5B5B0]">
                  <li>
                    <button
                      type="button"
                      onClick={onOpenSettings}
                      className="hover:text-white cursor-pointer"
                    >
                      Aktifkan DistilBERT
                    </button>
                  </li>
                  <li>
                    <button
                      type="button"
                      onClick={onOpenSettings}
                      className="hover:text-white cursor-pointer"
                    >
                      Atur Detail LIME
                    </button>
                  </li>
                  <li>
                    <button
                      type="button"
                      onClick={() => onOpenExplorerTab("error-batch")}
                      className="hover:text-white cursor-pointer"
                    >
                      Cek Banyak Soal (CSV)
                    </button>
                  </li>
                  <li>
                    <button
                      type="button"
                      onClick={() => scrollToSection("faq")}
                      className="hover:text-white cursor-pointer"
                    >
                      Tanya Jawab (FAQ)
                    </button>
                  </li>
                </ul>
              </div>

              <div className="space-y-3">
                <div className="font-mono-tech text-[11px] uppercase tracking-[0.06em] text-[#A3A3A3]">
                  Referensi
                </div>
                <ul className="space-y-2 list-none p-0 m-0 text-[#B5B5B0]">
                  <li>
                    <a
                      href="https://www.kaggle.com/datasets/imoore/60k-stack-overflow-questions-with-quality-rate"
                      target="_blank"
                      rel="noreferrer"
                      className="hover:text-white"
                    >
                      Data 60k Stack Overflow ↗
                    </a>
                  </li>
                  <li>
                    <a
                      href="https://github.com/fariszakiahnaf/UAP_machinelearning"
                      target="_blank"
                      rel="noreferrer"
                      className="hover:text-white"
                    >
                      Kode Sumber GitHub ↗
                    </a>
                  </li>
                  <li className="font-mono-tech text-[11.5px] text-[#A3A3A3]">
                    Tema: Edukasi
                  </li>
                  <li className="font-mono-tech text-[11.5px] text-[#A3A3A3]">
                    60.000 Data Asli
                  </li>
                </ul>
              </div>
            </div>
          </div>

          <div className="mt-12 pt-6 border-t border-white/10 flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 text-[12px] text-[#A3A3A3] font-mono-tech pr-0 sm:pr-28">
            <span>© 2026 EduAsk · Laboratorium Informatika UMM</span>
            <span>Bi-LSTM (0,018 dtk) · DistilBERT (75,34% akurat) · LIME</span>
          </div>
        </div>
      </div>
    </footer>
  );
};
