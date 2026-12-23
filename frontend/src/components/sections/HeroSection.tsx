import React, { useEffect, useRef, useState } from "react";
import { ArrowUp, ArrowUpRight, Plus, X } from "lucide-react";
import type { ResultsSummary } from "../../types/eduask";
import { scrollToSection } from "../../hooks/useSmoothScroll";
import { HeroRoom3D } from "../canvas/HeroRoom3D";
import { JockeyButton } from "../primitives/JockeyButton";
import { JockeyPill } from "../primitives/JockeyPill";
import { EduAskPixelMark, StarburstGlyph } from "../primitives/JockeyLogo";

interface HeroSectionProps {
  results: ResultsSummary;
  minimalMotion: boolean;
  onQuickPromptSubmit: (promptTitle: string) => void;
  onOpenExplorer: () => void;
}

const CYCLING_PROMPTS = [
  "Pandas read_html raises ImportError despite html5lib installed",
  "Print list content in a given order",
  "React Native POST via Fetch throws Network Request Failed",
  "How to get child records from 4 SQL Server tables by parent ID",
];

const CHECKLIST_CHIPS = [
  "Judul Jelas",
  "Ada Cuplikan Kode",
  "Ada Pesan Error",
  "Sudah Mencoba Sendiri",
  "Topik / Tag Tepat",
  "Bahasa Sopan & Rapi",
  "Alasan Kata (LIME)",
];

/**
 * Zona 01 & Zona 02 — Hero 3D Room dengan bahasa yang langsung dipahami pengguna awam:
 * Di detik pertama, pengunjung langsung tahu fungsi web:
 * "Cek apakah pertanyaan ngodingmu sudah jelas & mudah dijawab."
 */
export const HeroSection: React.FC<HeroSectionProps> = ({
  results,
  minimalMotion,
  onQuickPromptSubmit,
  onOpenExplorer,
}) => {
  const trackRef = useRef<HTMLDivElement>(null);
  const progressRef = useRef(0);
  const [phase, setPhase] = useState<"room" | "pullback" | "unfold" | "diagnose">("room");

  const [userInput, setUserInput] = useState("");
  const [isFocused, setIsFocused] = useState(false);
  const [typedText, setTypedText] = useState("");
  const [mobileBannerDismissed, setMobileBannerDismissed] = useState(false);

  useEffect(() => {
    if (isFocused || userInput.length > 0 || minimalMotion) return;
    let promptIdx = 0;
    let charIdx = 0;
    let deleting = false;
    let timer = 0;

    const tick = () => {
      const full = CYCLING_PROMPTS[promptIdx];
      if (!deleting) {
        charIdx++;
        setTypedText(full.slice(0, charIdx));
        if (charIdx >= full.length) {
          deleting = true;
          timer = window.setTimeout(tick, 1800);
          return;
        }
        timer = window.setTimeout(tick, 38);
      } else {
        charIdx--;
        setTypedText(full.slice(0, charIdx));
        if (charIdx <= 0) {
          deleting = false;
          promptIdx = (promptIdx + 1) % CYCLING_PROMPTS.length;
          timer = window.setTimeout(tick, 320);
          return;
        }
        timer = window.setTimeout(tick, 20);
      }
    };

    timer = window.setTimeout(tick, 350);
    return () => clearTimeout(timer);
  }, [isFocused, userInput, minimalMotion]);

  useEffect(() => {
    let raf = 0;
    const measure = () => {
      raf = 0;
      const el = trackRef.current;
      if (!el) return;
      const rect = el.getBoundingClientRect();
      const maxScroll = Math.max(1, el.offsetHeight - window.innerHeight);
      const raw = Math.max(0, Math.min(1, -rect.top / maxScroll));
      progressRef.current = raw;

      const nextPhase =
        raw < 0.28
          ? "room"
          : raw < 0.54
          ? "pullback"
          : raw < 0.78
          ? "unfold"
          : "diagnose";
      setPhase((prev) => (prev === nextPhase ? prev : nextPhase));
    };

    const onScroll = () => {
      if (!raf) raf = requestAnimationFrame(measure);
    };
    measure();
    window.addEventListener("scroll", onScroll, { passive: true });
    window.addEventListener("resize", onScroll, { passive: true });
    return () => {
      if (raf) cancelAnimationFrame(raf);
      window.removeEventListener("scroll", onScroll);
      window.removeEventListener("resize", onScroll);
    };
  }, []);

  const handleSubmitPrompt = (e: React.FormEvent) => {
    e.preventDefault();
    const chosen = userInput.trim() || typedText.trim() || CYCLING_PROMPTS[0];
    onQuickPromptSubmit(chosen);
  };

  const dtAcc = (results.distilbert.accuracy * 100).toFixed(1).replace(".", ",");
  const biSec = (results.bilstm.cpu_latency_ms / 1000).toFixed(3).replace(".", ",");

  return (
    <section id="top" data-polarity="dark" className="relative bg-black text-white">
      {/* === DESKTOP STICKY 3D CHOREOGRAPHY TRACK (>= 768px) === */}
      <div ref={trackRef} className="hidden md:block relative h-[340vh]">
        <div className="sticky top-0 h-[100dvh] w-full overflow-hidden">
          {/* Latar Ruang 3D Kartu Contoh Pertanyaan */}
          <div className="absolute inset-0 z-0">
            <HeroRoom3D progressRef={progressRef} minimalMotion={minimalMotion} />
          </div>

          <div
            aria-hidden="true"
            className="pointer-events-none absolute inset-0 z-[2] bg-gradient-to-t from-black/85 via-black/15 to-black/40"
          />

          {/* KOLOM KETIK CEPAT DI TENGAH */}
          <div
            className={`absolute left-1/2 -translate-x-1/2 z-20 w-full max-w-[590px] px-4 transition-all duration-500 ease-out ${
              phase === "room" ? "top-[34%] opacity-100" : "top-[75%] opacity-100"
            }`}
          >
            <div
              className={`flex justify-center mb-3 transition-opacity duration-300 ${
                phase === "room" ? "opacity-100" : "opacity-0 pointer-events-none"
              }`}
            >
              <span className="jockey-rim-glow inline-flex items-center px-3 py-1 rounded-[8px] font-mono-tech text-[10.5px] uppercase tracking-[0.08em] text-[#FFCF9C] whitespace-nowrap">
                ASISTEN PENILAI PERTANYAAN NGODING · 60.000 DATA ASLI
              </span>
            </div>

            <form
              onSubmit={handleSubmitPrompt}
              className="flex items-center gap-2.5 h-[56px] pl-3.5 pr-2 rounded-[18px] bg-black/82 backdrop-blur-xl border border-white/15 shadow-[0_14px_40px_rgba(0,0,0,0.8)]"
            >
              <button
                type="button"
                onClick={() => scrollToSection("live-lab")}
                aria-label="Buka form pertanyaan lengkap"
                className="w-8 h-8 rounded-[10px] flex items-center justify-center text-white/75 hover:text-white hover:bg-white/10 transition-colors cursor-pointer shrink-0 focus-ring-dark"
              >
                <Plus className="w-4 h-4" />
              </button>

              <label htmlFor="hero-prompt-input" className="sr-only">
                Ketik judul pertanyaan pemrogramanmu di sini untuk langsung dicek
              </label>
              <div className="relative flex-1 min-w-0">
                <input
                  id="hero-prompt-input"
                  name="heroPrompt"
                  type="text"
                  value={userInput}
                  onFocus={() => setIsFocused(true)}
                  onBlur={() => setIsFocused(false)}
                  onChange={(e) => setUserInput(e.target.value)}
                  className="w-full bg-transparent text-[14.5px] text-white placeholder-transparent focus:outline-none truncate"
                  placeholder="Ketik pertanyaan pemrogramanmu..."
                />
                {!userInput && !isFocused && (
                  <div className="pointer-events-none absolute inset-0 flex items-center text-[14.5px] text-white/85 truncate">
                    <span className="truncate">{typedText || CYCLING_PROMPTS[0]}</span>
                    <span className="inline-block w-[1.5px] h-4 bg-[#FFCF9C] ml-0.5 animate-caret" />
                  </div>
                )}
                {!userInput && isFocused && (
                  <div className="pointer-events-none absolute inset-0 flex items-center text-[14.5px] text-white/45 truncate">
                    Ketik pertanyaan (Inggris paling akurat, atau Bahasa Indonesia otomatis diterjemahkan)...
                  </div>
                )}
              </div>

              <button
                type="submit"
                aria-label="Cek kualitas pertanyaan ini"
                className="w-10 h-10 rounded-[11px] border border-white/65 bg-white/[0.08] hover:bg-white hover:text-black text-white flex items-center justify-center transition-all duration-150 active:scale-[0.95] cursor-pointer shrink-0 focus-ring-dark"
              >
                <ArrowUp className="w-4 h-4" strokeWidth={1.8} />
              </button>
            </form>
          </div>

          {/* FASE A: JUDUL UTAMA KIRI-BAWAH + KARTU RINGKAS KANAN-BAWAH */}
          <div
            className={`pointer-events-none absolute inset-x-0 bottom-8 z-20 max-w-[1920px] mx-auto px-6 md:px-10 flex items-end justify-between gap-6 transition-all duration-500 ease-out ${
              phase === "room"
                ? "opacity-100 translate-y-0"
                : "opacity-0 translate-y-6"
            }`}
          >
            <div className="pointer-events-auto max-w-[740px]">
              <h1 className="font-display text-[46px] lg:text-[64px] font-semibold leading-[1.06] tracking-[-0.03em] text-white mb-4">
                Cek apakah pertanyaan
                <br />
                ngodingmu sudah jelas.
              </h1>
              <p className="text-[16px] text-[#D4D4D0] leading-[1.55] max-w-[560px] mb-5">
                Tulis pertanyaan pemrogramanmu — AI <strong className="text-white font-medium">Bi-LSTM</strong> &amp;{" "}
                <strong className="text-white font-medium">DistilBERT</strong> akan menilai apakah sudah siap dijawab, menunjukkan kata penyebabnya lewat{" "}
                <strong className="text-white font-medium">LIME</strong>, lalu memberi saran perbaikan.
              </p>
              <div className="flex flex-wrap items-center gap-3">
                <JockeyButton variant="primary-dark" onClick={() => scrollToSection("live-lab")}>
                  Coba Cek Pertanyaanmu
                </JockeyButton>
                <JockeyButton variant="outline-dark" onClick={onOpenExplorer}>
                  Lihat Hasil &amp; Grafik Riset
                </JockeyButton>
              </div>
            </div>

            {/* Kartu Kanan-Bawah: Ringkasan Cepat Manfaat */}
            <button
              type="button"
              onClick={() => scrollToSection("live-lab")}
              className="pointer-events-auto jockey-coral-card group w-[340px] rounded-[20px] p-4 text-left cursor-pointer transition-transform duration-200 hover:-translate-y-1 focus-ring-dark"
            >
              <div className="relative pt-4 pb-3 mb-2">
                <div className="mx-6 h-3 rounded-t-[10px] bg-white/[0.04] border-t border-x border-white/[0.08]" />
                <div className="mx-3 h-3 rounded-t-[10px] bg-white/[0.06] border-t border-x border-white/[0.1]" />
                <div className="rounded-[12px] bg-black/90 border border-white/15 px-3.5 py-2.5 flex items-center justify-between gap-2">
                  <div className="flex items-center gap-2.5 min-w-0">
                    <span className="w-6 h-6 rounded-[7px] bg-white text-black flex items-center justify-center shrink-0">
                      <EduAskPixelMark className="h-[13px] w-auto" />
                    </span>
                    <span className="text-[13px] font-medium text-white truncate">
                      Bi-LSTM × DistilBERT + LIME
                    </span>
                  </div>
                  <span className="text-[11px] font-medium text-[#A6EF80] whitespace-nowrap shrink-0">
                    Siap Pakai
                  </span>
                </div>
              </div>
              <div className="flex items-center justify-between text-[13px] text-white/90 pt-1">
                <span>Dilatih 60.000 soal · Akurasi {dtAcc}%</span>
                <ArrowUpRight className="w-4 h-4 text-white/70 transition-transform group-hover:translate-x-0.5 group-hover:-translate-y-0.5" />
              </div>
            </button>
          </div>

          {/* FASE C: PERNYATAAN SINGKAT SAAT KUBUS TERBUKA */}
          <div
            className={`pointer-events-none absolute inset-0 z-10 flex flex-col items-center justify-center text-center px-6 transition-all duration-500 ${
              phase === "unfold" ? "opacity-100 scale-100" : "opacity-0 scale-95"
            }`}
          >
            <StarburstGlyph
              size={44}
              spinning={!minimalMotion}
              className="text-[#FFCF9C] mb-5 drop-shadow-[0_0_24px_rgba(255,122,60,0.65)]"
            />
            <h2 className="font-display text-[32px] lg:text-[42px] font-medium leading-[1.15] tracking-[-0.02em] text-white max-w-[700px]">
              Belajar dari 60.000 pertanyaan pemrograman nyata di Stack Overflow
            </h2>
          </div>

          {/* FASE D (ZONA 02): 3 KOLOM PENJELASAN KENAPA PERTANYAAN SERING DIABAIKAN */}
          <div
            className={`pointer-events-none absolute inset-0 z-10 grid grid-cols-12 max-w-[1920px] mx-auto transition-opacity duration-500 ${
              phase === "diagnose" ? "opacity-100" : "opacity-0"
            }`}
          >
            <div className="col-span-4 border-r border-white/10 px-6 md:px-10 flex flex-col justify-center">
              <div className="mb-4">
                <JockeyPill variant="dark">01 · KENAPA PENTING?</JockeyPill>
              </div>
              <h2 className="font-display text-[36px] lg:text-[48px] font-medium leading-[1.08] tracking-[-0.025em] text-white">
                Bukan soal panjang
                <br />
                teks, tapi seberapa
                <br />
                mudah dipahami.
              </h2>
            </div>

            <div className="col-span-4 border-r border-white/10" />

            <div className="col-span-4 px-6 md:px-10 flex flex-col justify-center">
              <p className="text-[16px] text-[#B5B5B0] leading-[1.58] max-w-[350px] mb-6">
                Banyak pelajar bingung kenapa pertanyaan mereka di forum atau kelas sulit dijawab. Web ini memeriksa 7 hal penting agar kamu langsung tahu bagian mana yang harus dilengkapi.
              </p>
              <div className="font-mono-tech text-[11px] uppercase tracking-[0.08em] text-[#A3A3A3] mb-3">
                YANG DICEK OLEH EDUASK
              </div>
              <div className="flex flex-wrap gap-2 max-w-[350px]">
                {CHECKLIST_CHIPS.map((tag) => (
                  <span
                    key={tag}
                    className="px-2.5 py-1 rounded-[7px] border border-white/15 bg-white/[0.04] text-[12.5px] text-white/85 whitespace-nowrap"
                  >
                    {tag}
                  </span>
                ))}
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* === TAMPILAN MOBILE (< 768px) === */}
      <div className="md:hidden pt-[84px] pb-10 px-5 space-y-6">
        <div className="space-y-4">
          <span className="jockey-rim-glow inline-flex items-center px-3 py-1 rounded-[8px] font-mono-tech text-[10.5px] uppercase tracking-[0.08em] text-[#FFCF9C] whitespace-nowrap">
            PENILAI PERTANYAAN NGODING · AI
          </span>
          <h1 className="font-display text-[36px] font-semibold leading-[1.08] tracking-[-0.03em] text-white">
            Cek apakah pertanyaan ngodingmu sudah jelas.
          </h1>
          <p className="text-[15px] text-[#D4D4D0] leading-relaxed m-0">
            AI <strong className="text-white font-medium">Bi-LSTM</strong> &amp;{" "}
            <strong className="text-white font-medium">DistilBERT</strong> menilai pertanyaanmu, menyorot kata penentu lewat{" "}
            <strong className="text-white font-medium">LIME</strong>, lalu memberi saran perbaikan.
          </p>
          <div className="flex flex-wrap gap-2.5">
            <JockeyButton variant="primary-dark" onClick={() => scrollToSection("live-lab")}>
              Coba Sekarang
            </JockeyButton>
            <JockeyButton variant="outline-dark" onClick={onOpenExplorer}>
              Lihat Grafik Riset
            </JockeyButton>
          </div>
        </div>

        <div className="relative h-[320px] rounded-[20px] overflow-hidden border border-white/10">
          <HeroRoom3D progressRef={progressRef} minimalMotion={minimalMotion} />
          <div className="absolute inset-x-3 top-1/2 -translate-y-1/2 z-10">
            <form
              onSubmit={handleSubmitPrompt}
              className="flex items-center gap-2 h-[50px] pl-3 pr-1.5 rounded-[16px] bg-black/85 backdrop-blur-md border border-white/15"
            >
              <Plus className="w-4 h-4 text-white/70 shrink-0" />
              <label htmlFor="hero-prompt-mobile" className="sr-only">
                Ketik judul pertanyaan pemrograman
              </label>
              <input
                id="hero-prompt-mobile"
                name="heroPromptMobile"
                type="text"
                value={userInput}
                onChange={(e) => setUserInput(e.target.value)}
                placeholder="Ketik judul pertanyaanmu..."
                className="flex-1 min-w-0 bg-transparent text-[14px] text-white placeholder:text-white/55 focus:outline-none"
              />
              <button
                type="submit"
                aria-label="Cek pertanyaan"
                className="w-9 h-9 rounded-[10px] bg-white text-black flex items-center justify-center shrink-0"
              >
                <ArrowUp className="w-4 h-4" />
              </button>
            </form>
          </div>
        </div>

        {!mobileBannerDismissed && (
          <div className="jockey-coral-card rounded-[14px] px-3.5 py-2.5 flex items-center justify-between gap-2">
            <button
              type="button"
              onClick={() => scrollToSection("live-lab")}
              className="flex items-center gap-2.5 min-w-0 text-left"
            >
              <span className="w-6 h-6 rounded-[6px] bg-white text-black flex items-center justify-center shrink-0">
                <EduAskPixelMark className="h-[12px] w-auto" />
              </span>
              <span className="text-[12.5px] text-white truncate">
                Bi-LSTM ({biSec} dtk) · DistilBERT ({dtAcc}%)
              </span>
            </button>
            <button
              type="button"
              onClick={() => setMobileBannerDismissed(true)}
              aria-label="Tutup banner"
              className="p-1 text-white/60 hover:text-white shrink-0"
            >
              <X className="w-4 h-4" />
            </button>
          </div>
        )}

        <div className="pt-6 border-t border-white/10 space-y-4">
          <JockeyPill variant="dark">01 · KENAPA PENTING?</JockeyPill>
          <h2 className="font-display text-[30px] font-normal leading-[1.12] text-white">
            Bukan soal panjang teks, tapi seberapa mudah dipahami.
          </h2>
          <p className="text-[15px] text-[#B5B5B0] leading-relaxed">
            EduAsk memeriksa 7 kelengkapan penting agar kamu tahu apa yang perlu ditambah sebelum bertanya.
          </p>
          <div className="flex flex-wrap gap-1.5">
            {CHECKLIST_CHIPS.map((tag) => (
              <span
                key={tag}
                className="px-2.5 py-1 rounded-[7px] border border-white/15 text-[12px] text-white/85 whitespace-nowrap"
              >
                {tag}
              </span>
            ))}
          </div>
        </div>
      </div>
    </section>
  );
};
