import React, { useEffect, useRef, useState } from "react";
import { Cpu, SlidersHorizontal, Sparkles, X } from "lucide-react";
import type { EngineStatus, MountResponse } from "../../types/eduask";

interface EngineSettingsModalProps {
  open: boolean;
  onClose: () => void;
  engineStatus: EngineStatus;
  mountResponse: MountResponse | null;
  mountLoading: boolean;
  onMountDistilbert: (repoOrPath: string) => void;
  limeNumFeatures: number;
  limeNumSamples: number;
  onChangeLimeFeatures: (n: number) => void;
  onChangeLimeSamples: (n: number) => void;
  minimalMotion: boolean;
  onToggleMinimalMotion: (v: boolean) => void;
}

/**
 * Pengaturan Model AI & LIME dalam bahasa sehari-hari yang mudah dipahami.
 */
export const EngineSettingsModal: React.FC<EngineSettingsModalProps> = ({
  open,
  onClose,
  engineStatus,
  mountResponse,
  mountLoading,
  onMountDistilbert,
  limeNumFeatures,
  limeNumSamples,
  onChangeLimeFeatures,
  onChangeLimeSamples,
  minimalMotion,
  onToggleMinimalMotion,
}) => {
  const dialogRef = useRef<HTMLDivElement>(null);
  const openerRef = useRef<HTMLElement | null>(null);
  const [repoInput, setRepoInput] = useState(
    engineStatus.distilbertSource || engineStatus.defaultHfRepo || ""
  );

  useEffect(() => {
    if (!open) return;
    openerRef.current = document.activeElement as HTMLElement | null;
    const prevOverflow = document.body.style.overflow;
    document.body.style.overflow = "hidden";

    const timer = window.setTimeout(() => {
      dialogRef.current?.querySelector<HTMLElement>("button, input")?.focus();
    }, 30);

    const onKeyDown = (e: KeyboardEvent) => {
      if (e.key === "Escape") {
        onClose();
        return;
      }
      if (e.key === "Tab" && dialogRef.current) {
        const els = dialogRef.current.querySelectorAll<HTMLElement>(
          'button:not([disabled]), input:not([disabled]), [tabindex]:not([tabindex="-1"])'
        );
        if (!els.length) return;
        const first = els[0];
        const last = els[els.length - 1];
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
      window.clearTimeout(timer);
      window.removeEventListener("keydown", onKeyDown);
      document.body.style.overflow = prevOverflow;
      openerRef.current?.focus();
    };
  }, [open, onClose]);

  if (!open) return null;

  return (
    <div
      className="fixed inset-0 z-[115] bg-black/80 backdrop-blur-md flex items-center justify-center p-4"
      role="dialog"
      aria-modal="true"
      aria-labelledby="engine-modal-title"
      onClick={(e) => {
        if (e.target === e.currentTarget) onClose();
      }}
    >
      <div
        ref={dialogRef}
        className="w-full max-w-[540px] rounded-[24px] bg-[#111110] border border-white/15 text-[#F5F5F4] p-6 space-y-6 shadow-[0_32px_90px_rgba(0,0,0,0.9)]"
      >
        <div className="flex items-center justify-between gap-3 pb-4 border-b border-white/10">
          <div className="flex items-center gap-2.5">
            <SlidersHorizontal className="w-4 h-4 text-[#A6EF80]" />
            <h2 id="engine-modal-title" className="font-display text-[20px] font-normal text-white m-0">
              Pengaturan Model AI &amp; LIME
            </h2>
          </div>
          <button
            type="button"
            onClick={onClose}
            aria-label="Tutup pengaturan"
            className="w-[40px] h-[40px] rounded-[10px] border border-white/15 hover:bg-white/10 flex items-center justify-center text-white cursor-pointer focus-ring-dark"
          >
            <X className="w-4 h-4" />
          </button>
        </div>

        {/* Status 2 Model AI */}
        <div className="grid grid-cols-2 gap-3 font-mono-tech text-[11.5px]">
          <div className="rounded-[14px] bg-black/60 border border-white/10 p-3.5">
            <div className="text-[#B5B5B0] flex items-center gap-1.5">
              <Cpu className="w-3.5 h-3.5 text-[#A6EF80]" /> Bi-LSTM
            </div>
            <div className="text-[#A6EF80] text-[13px] mt-1">
              {engineStatus.bilstmReady ? "● Aktif (Siap Pakai)" : "○ Tidak Aktif"}
            </div>
            <div className="text-[10px] text-[#A3A3A3] mt-0.5">
              Berjalan di: {engineStatus.device}
            </div>
          </div>

          <div className="rounded-[14px] bg-black/60 border border-white/10 p-3.5">
            <div className="text-[#B5B5B0] flex items-center gap-1.5">
              <Sparkles className="w-3.5 h-3.5 text-[#FFCF9C]" /> DistilBERT
            </div>
            <div
              className={`text-[13px] mt-1 ${
                engineStatus.distilbertReady ? "text-[#A6EF80]" : "text-[#FFCF9C]"
              }`}
            >
              {engineStatus.distilbertReady ? "● Aktif (Siap Pakai)" : "○ Opsional (Belum Dimuat)"}
            </div>
            <div className="text-[10px] text-[#A3A3A3] mt-0.5 truncate">
              {engineStatus.distilbertSource || "Hasil pengujiannya tetap tampil di web"}
            </div>
          </div>
        </div>

        {/* Form Opsional Aktifkan DistilBERT */}
        <form
          onSubmit={(e) => {
            e.preventDefault();
            if (repoInput.trim()) onMountDistilbert(repoInput.trim());
          }}
          className="space-y-2.5"
        >
          <label
            htmlFor="hf-repo-input"
            className="block font-mono-tech text-[10.5px] uppercase tracking-[0.05em] text-[#D4D4D0]"
          >
            Aktifkan DistilBERT Secara Langsung (Opsional — Alamat Hugging Face / Folder Lokal)
          </label>
          <div className="flex gap-2">
            <input
              id="hf-repo-input"
              type="text"
              value={repoInput}
              onChange={(e) => setRepoInput(e.target.value)}
              placeholder="Contoh: username/eduask-distilbert"
              className="flex-1 min-w-0 h-[42px] px-3 rounded-[11px] bg-black/70 border border-white/15 font-mono-tech text-[12px] text-white placeholder:text-white/40"
            />
            <button
              type="submit"
              disabled={mountLoading || !repoInput.trim()}
              className="h-[42px] px-4 rounded-[11px] bg-white text-black font-medium text-[13px] cursor-pointer disabled:opacity-45 whitespace-nowrap shrink-0"
            >
              {mountLoading ? "Memuat..." : "Muat Model"}
            </button>
          </div>
          {mountResponse?.error && (
            <div className="text-[12px] text-[#FF7A59]">{mountResponse.error}</div>
          )}
          {mountResponse?.loaded && (
            <div className="text-[12px] text-[#A6EF80]">
              DistilBERT berhasil dimuat dari {mountResponse.source}
            </div>
          )}
        </form>

        {/* Pengaturan Detail LIME & Animasi */}
        <div className="space-y-4 pt-3 border-t border-white/10">
          <div>
            <div className="flex justify-between font-mono-tech text-[11px] text-[#F5F5F4] mb-1">
              <label htmlFor="lime-features-slider">Jumlah kata kunci LIME yang ditampilkan</label>
              <span className="text-[#A6EF80]">{limeNumFeatures} kata</span>
            </div>
            <input
              id="lime-features-slider"
              type="range"
              min={5}
              max={16}
              value={limeNumFeatures}
              onChange={(e) => onChangeLimeFeatures(Number(e.target.value))}
              className="w-full accent-[#A6EF80] cursor-pointer"
            />
          </div>

          <div>
            <div className="flex justify-between font-mono-tech text-[11px] text-[#F5F5F4] mb-1">
              <label htmlFor="lime-samples-slider">Tingkat ketelitian analisis LIME</label>
              <span className="text-[#FFCF9C]">{limeNumSamples} variasi uji</span>
            </div>
            <input
              id="lime-samples-slider"
              type="range"
              min={100}
              max={600}
              step={50}
              value={limeNumSamples}
              onChange={(e) => onChangeLimeSamples(Number(e.target.value))}
              className="w-full accent-[#FFCF9C] cursor-pointer"
            />
          </div>

          <div className="flex items-center justify-between pt-2">
            <div>
              <div className="text-[13.5px] text-white">Kurangi Efek Animasi</div>
              <div className="text-[11.5px] text-[#B5B5B0]">
                Hentikan gerakan 3D agar lebih ringan di laptop atau HP hemat baterai
              </div>
            </div>
            <button
              type="button"
              role="switch"
              aria-checked={minimalMotion}
              onClick={() => onToggleMinimalMotion(!minimalMotion)}
              className={`w-12 h-7 rounded-full p-1 transition-colors cursor-pointer ${
                minimalMotion ? "bg-[#A6EF80]" : "bg-white/20"
              }`}
            >
              <span
                className={`block w-5 h-5 rounded-full bg-black transition-transform ${
                  minimalMotion ? "translate-x-5" : "translate-x-0"
                }`}
              />
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};
