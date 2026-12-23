import React from "react";
import { BarChart3, FileSpreadsheet, GitBranch, Image, Search, ShieldCheck, Sparkles } from "lucide-react";
import { JockeyPill } from "../primitives/JockeyPill";
import { JockeyButton } from "../primitives/JockeyButton";

interface ExplorerBannerSectionProps {
  onOpenExplorerTab: (tab: string) => void;
}

/**
 * Zona 08 [LIGHT #FFFFFF] — Pusat Data & Grafik Lengkap yang langsung dipahami pengguna awam.
 */
export const ExplorerBannerSection: React.FC<ExplorerBannerSectionProps> = ({
  onOpenExplorerTab,
}) => {
  const modules = [
    {
      tab: "benchmark",
      icon: BarChart3,
      title: "Perbandingan & Simulasi",
      sub: "Grafik skor Bi-LSTM vs DistilBERT + simulasi beban kelas",
      highlight: false,
    },
    {
      tab: "sankey",
      icon: GitBranch,
      title: "Alur Ketepatan 15.000 Soal",
      sub: "Lihat berapa soal yang benar & salah tebak",
      highlight: true,
    },
    {
      tab: "cloud",
      icon: Sparkles,
      title: "Peta 1.000 Contoh Soal",
      sub: "Cari soal Python, SQL, Java & lihat keyakinan AI",
      highlight: false,
    },
    {
      tab: "figures",
      icon: Image,
      title: "8 Grafik Laporan",
      sub: "Gambar resolusi tinggi siap diperbesar & diunduh",
      highlight: false,
    },
    {
      tab: "audit",
      icon: ShieldCheck,
      title: "Pembersihan Data & Topik",
      sub: "Bukti HTML 100% → 4,3% & 20 topik terpopuler",
      highlight: false,
    },
    {
      tab: "error-batch",
      icon: FileSpreadsheet,
      title: "Salah Tebak & Uji CSV",
      sub: "Lihat soal sulit & cek hingga 200 soal lewat CSV",
      highlight: false,
    },
  ];

  return (
    <section data-polarity="light" className="light bg-white text-[#1D1C1B] pb-24 md:pb-32">
      <div className="w-full max-w-[1920px] mx-auto px-5 sm:px-6 md:px-10">
        <div className="rounded-[28px] bg-[#FAF9F7] border border-black/[0.08] p-6 sm:p-10 lg:p-12 grid grid-cols-1 lg:grid-cols-12 gap-8 lg:gap-10 items-center">
          <div className="lg:col-span-5 space-y-5">
            <JockeyPill variant="light">DATA &amp; GRAFIK LENGKAP</JockeyPill>
            <h2 className="font-display text-[32px] sm:text-[40px] font-normal leading-[1.1] tracking-[-0.02em] text-[#1D1C1B]">
              Ingin melihat semua grafik dan bukti pengujiannya?
            </h2>
            <p className="text-[15.5px] text-[#525252] leading-[1.58] m-0">
              Kami menaruh semua grafik mendalam, simulasi kecepatan kelas, uji banyak soal lewat file CSV, dan 8 gambar laporan di satu jendela khusus agar halaman utama tetap rapi dan tidak membingungkan.
            </p>
            <div className="pt-1">
              <JockeyButton
                variant="primary-light"
                onClick={() => onOpenExplorerTab("benchmark")}
              >
                Buka Jendela Data &amp; Grafik
              </JockeyButton>
            </div>
          </div>

          <div className="lg:col-span-7">
            <div className="rounded-[20px] bg-white border border-black/10 p-4 sm:p-5 shadow-[0_20px_55px_rgba(0,0,0,0.06)] space-y-4">
              <div className="flex items-center gap-2.5 h-[40px] px-3.5 rounded-[11px] bg-[#FAF9F7] border border-black/[0.08] font-mono-tech text-[12px] text-[#525252]">
                <Search className="w-3.5 h-3.5 text-[#525252] shrink-0" />
                <span className="truncate">Cari grafik: Bi-LSTM, DistilBERT, LIME, 15.000 soal</span>
                <span className="w-[1.5px] h-3.5 bg-[#D97757] animate-caret shrink-0" />
              </div>

              <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-2.5">
                {modules.map((m) => {
                  const Icon = m.icon;
                  return (
                    <button
                      key={m.tab}
                      type="button"
                      onClick={() => onOpenExplorerTab(m.tab)}
                      className={`text-left rounded-[14px] p-3.5 border transition-all duration-150 cursor-pointer hover:-translate-y-0.5 focus-ring-light ${
                        m.highlight
                          ? "bg-[#FFF8F5] border-[#D97757]/55 shadow-[0_6px_18px_rgba(217,119,87,0.12)]"
                          : "bg-[#FAF9F7] border-black/[0.08] hover:border-black/20"
                      }`}
                    >
                      <div className="flex items-center justify-between gap-2 mb-2">
                        <span
                          className={`w-7 h-7 rounded-[8px] flex items-center justify-center ${
                            m.highlight
                              ? "bg-[#D97757] text-white"
                              : "bg-white border border-black/10 text-[#1D1C1B]"
                          }`}
                        >
                          <Icon className="w-3.5 h-3.5" strokeWidth={1.7} />
                        </span>
                        {m.highlight && (
                          <span className="font-mono-tech text-[9.5px] font-medium text-[#C25533] whitespace-nowrap">
                            Populer
                          </span>
                        )}
                      </div>
                      <div className="font-display text-[14.5px] font-medium text-[#1D1C1B] leading-tight">
                        {m.title}
                      </div>
                      <div className="text-[11.5px] text-[#525252] mt-1 leading-snug">
                        {m.sub}
                      </div>
                    </button>
                  );
                })}
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
};
