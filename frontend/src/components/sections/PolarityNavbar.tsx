import React, { useState } from "react";
import { Menu, SlidersHorizontal, X } from "lucide-react";
import type { EngineStatus } from "../../types/eduask";
import type { NavPolarity } from "../../hooks/usePolarityNav";
import { scrollToSection } from "../../hooks/useSmoothScroll";
import { EduAskPixelMark } from "../primitives/JockeyLogo";
import { JockeyButton } from "../primitives/JockeyButton";

interface PolarityNavbarProps {
  polarity: NavPolarity;
  scrolled: boolean;
  engineStatus: EngineStatus;
  onOpenSettings: () => void;
  onOpenExplorer: () => void;
}

const NAV_ITEMS = [
  { id: "live-lab", label: "Cek Pertanyaan" },
  { id: "integration", label: "Penjelasan LIME" },
  { id: "models", label: "2 Model AI" },
  { id: "benchmark", label: "Perbandingan" },
  { id: "faq", label: "Tanya Jawab" },
];

/**
 * Zona 00 — Sticky Polarity-Aware Top Navbar (otomatis berubah gelap/terang mengikuti layar).
 */
export const PolarityNavbar: React.FC<PolarityNavbarProps> = ({
  polarity,
  scrolled,
  engineStatus,
  onOpenSettings,
  onOpenExplorer,
}) => {
  const [mobileOpen, setMobileOpen] = useState(false);
  const isLight = polarity === "light";

  const handleJump = (id: string) => {
    setMobileOpen(false);
    scrollToSection(id);
  };

  return (
    <header
      className={`fixed inset-x-0 top-0 z-[60] transition-[background-color,color,border-color] duration-500 ease-out ${
        isLight
          ? "bg-white/92 text-[#1D1C1B] border-b border-black/[0.08] backdrop-blur-md"
          : scrolled
          ? "bg-black/85 text-white border-b border-white/[0.08] backdrop-blur-md"
          : "bg-transparent text-white border-b border-transparent"
      }`}
    >
      <div className="w-full max-w-[1920px] mx-auto px-5 sm:px-6 md:px-10 py-3.5 flex items-center justify-between gap-4">
        {/* Kiri: Logo EduAsk + Keterangan singkat fungsi */}
        <button
          type="button"
          onClick={() => handleJump("top")}
          className={`flex items-center gap-2.5 cursor-pointer text-left rounded-lg ${
            isLight ? "focus-ring-light" : "focus-ring-dark"
          }`}
        >
          <EduAskPixelMark />
          <div className="leading-none">
            <div className="font-display text-[19px] font-medium tracking-[-0.02em]">
              EduAsk
            </div>
            <div
              className={`text-[10.5px] mt-0.5 ${
                isLight ? "text-black/55" : "text-white/60"
              }`}
            >
              Penilai Pertanyaan Ngoding
            </div>
          </div>
        </button>

        {/* Kanan: Menu Navigasi Ramah Awam + Status Model AI + Tombol Utama */}
        <div className="hidden md:flex items-center gap-6 lg:gap-8">
          <nav aria-label="Navigasi utama" className="flex items-center gap-5 lg:gap-7">
            {NAV_ITEMS.map((item) => (
              <button
                key={item.id}
                type="button"
                onClick={() => handleJump(item.id)}
                className={`text-[14.5px] font-normal cursor-pointer transition-colors duration-150 rounded-md py-1 ${
                  isLight
                    ? "text-black/60 hover:text-[#1D1C1B] focus-ring-light"
                    : "text-[#B5B5B0] hover:text-white focus-ring-dark"
                }`}
              >
                {item.label}
              </button>
            ))}
          </nav>

          <div className="flex items-center gap-2.5">
            <button
              type="button"
              onClick={onOpenSettings}
              aria-label="Buka pengaturan model AI dan LIME"
              className={`inline-flex items-center gap-2 h-[44px] px-3.5 rounded-[14px] text-[12.5px] font-mono-tech border transition-colors duration-150 cursor-pointer whitespace-nowrap shrink-0 ${
                isLight
                  ? "border-black/15 text-[#1D1C1B] hover:bg-black/[0.04] focus-ring-light"
                  : "border-white/15 text-white/90 hover:bg-white/[0.06] focus-ring-dark"
              }`}
            >
              <span
                className="w-2 h-2 rounded-full bg-[#A6EF80] animate-live-lime shrink-0"
                aria-hidden="true"
              />
              <span>
                {engineStatus.distilbertReady ? "2 Model Aktif" : "Bi-LSTM Aktif"}
              </span>
              <SlidersHorizontal className="w-3.5 h-3.5 opacity-65" aria-hidden="true" />
            </button>

            <JockeyButton
              variant={isLight ? "primary-light" : "primary-dark"}
              onClick={() => handleJump("live-lab")}
            >
              Coba Sekarang
            </JockeyButton>
          </div>
        </div>

        {/* Tombol Menu Mobile (44x44px) */}
        <button
          type="button"
          onClick={() => setMobileOpen((v) => !v)}
          aria-label={mobileOpen ? "Tutup menu navigasi" : "Buka menu navigasi"}
          aria-expanded={mobileOpen}
          className={`md:hidden w-[44px] h-[44px] rounded-[12px] flex items-center justify-center cursor-pointer transition-colors ${
            isLight
              ? "text-[#1D1C1B] hover:bg-black/5 focus-ring-light"
              : "text-white hover:bg-white/10 focus-ring-dark"
          }`}
        >
          {mobileOpen ? <X className="w-5 h-5" /> : <Menu className="w-5 h-5" />}
        </button>
      </div>

      {/* Menu Dropdown Mobile */}
      {mobileOpen && (
        <div
          className={`md:hidden px-5 pb-5 pt-2 border-t animate-jockey-in ${
            isLight
              ? "bg-white border-black/10 text-[#1D1C1B]"
              : "bg-black border-white/10 text-white"
          }`}
        >
          <div className="flex flex-col gap-1 mb-4">
            {NAV_ITEMS.map((item) => (
              <button
                key={item.id}
                type="button"
                onClick={() => handleJump(item.id)}
                className={`text-left py-2.5 px-3 rounded-[10px] text-[16px] font-normal cursor-pointer ${
                  isLight ? "hover:bg-black/5" : "hover:bg-white/10"
                }`}
              >
                {item.label}
              </button>
            ))}
          </div>
          <div className="grid grid-cols-2 gap-2.5">
            <JockeyButton
              variant={isLight ? "outline-light" : "outline-dark"}
              arrow={false}
              className="w-full"
              onClick={() => {
                setMobileOpen(false);
                onOpenSettings();
              }}
            >
              Pengaturan AI
            </JockeyButton>
            <JockeyButton
              variant={isLight ? "primary-light" : "primary-dark"}
              className="w-full"
              onClick={() => {
                setMobileOpen(false);
                onOpenExplorer();
              }}
            >
              Lihat Grafik
            </JockeyButton>
          </div>
        </div>
      )}
    </header>
  );
};
