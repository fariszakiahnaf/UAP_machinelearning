import React from "react";
import type { ResultsSummary } from "../../types/eduask";
import { JockeyPill } from "../primitives/JockeyPill";

interface FindingsSectionProps {
  results: ResultsSummary;
}

/**
 * Zona 06 [LIGHT #FFFFFF] — 3 Kesimpulan Utama dalam bahasa populer yang mudah dipahami siapa saja.
 */
export const FindingsSection: React.FC<FindingsSectionProps> = ({ results }) => {
  const speedup = (results.distilbert.cpu_latency_ms / results.bilstm.cpu_latency_ms).toFixed(1);

  const findings = [
    {
      quote:
        "Membersihkan tag HTML bawaan dari 100% menjadi 4,3% membuat AI berhenti 'menyontek' format teks — sehingga benar-benar belajar membedakan pertanyaan yang jelas dan yang membingungkan.",
      author: "1. Data Latih yang Adil & Bersih",
      role: "60.000 pertanyaan asli Stack Overflow tanpa data palsu",
    },
    {
      quote: `Dari 15.000 soal ujian, DistilBERT menang akurasi (${(
        results.distilbert.accuracy * 100
      ).toFixed(2)}%) dan berhasil menjawab benar ${results.comparison.contingency.distilbert_only_correct.toLocaleString()} soal yang sempat salah ditebak oleh Bi-LSTM.`,
      author: "2. DistilBERT Unggul dalam Ketepatan",
      role: "Unggul +3,80% akurasi · Terbukti nyata secara statistik",
    },
    {
      quote: `Sebaliknya, Bi-LSTM unggul jauh di kecepatan: ${speedup}× lebih cepat (hanya 0,018 detik per soal) dengan ukuran file ${results.bilstm.model_size_mb.toFixed(
        1
      )} MB, sehingga sangat nyaman dipakai langsung di kelas tanpa server mahal.`,
      author: "3. Bi-LSTM Unggul dalam Kecepatan",
      role: "0,018 detik (Bi-LSTM) vs 0,212 detik (DistilBERT) di CPU",
    },
  ];

  return (
    <section data-polarity="light" className="light bg-white text-[#1D1C1B] border-t border-black/10">
      <div className="w-full max-w-[1920px] mx-auto px-5 sm:px-6 md:px-10 py-20 md:py-28">
        <div className="mb-12">
          <JockeyPill variant="light">3 KESIMPULAN UTAMA</JockeyPill>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-12 lg:gap-10">
          {findings.map((f) => (
            <article key={f.author} className="flex flex-col justify-between gap-8">
              <div className="space-y-4">
                <div
                  aria-hidden="true"
                  className="font-serif-claude text-[54px] leading-[0.6] text-black/15 select-none"
                >
                  “
                </div>
                <p className="font-display text-[21px] sm:text-[23px] font-normal leading-[1.38] tracking-[-0.015em] text-[#1D1C1B] m-0">
                  {f.quote}
                </p>
              </div>

              <div className="pt-4 border-t border-black/[0.08]">
                <div className="text-[14.5px] font-medium text-[#1D1C1B]">{f.author}</div>
                <div className="font-mono-tech text-[11.5px] text-[#525252] mt-0.5">{f.role}</div>
              </div>
            </article>
          ))}
        </div>
      </div>
    </section>
  );
};
