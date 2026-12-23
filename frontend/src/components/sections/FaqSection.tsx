import React, { useState } from "react";
import { Plus } from "lucide-react";
import { JockeyPill } from "../primitives/JockeyPill";

const FAQ_ITEMS = [
  {
    q: "Apa sebenarnya fungsi utama website EduAsk ini?",
    a: "EduAsk membantu pelajar dan pemula memeriksa apakah pertanyaan pemrograman yang mereka tulis sudah cukup jelas sebelum dikirim ke dosen, asisten praktikum, atau forum seperti Stack Overflow. Cukup tempel judul dan isi pertanyaanmu, AI akan langsung memberi nilai (Bagus, Perlu Perbaikan, atau Kurang Jelas) lengkap dengan saran apa saja yang harus ditambah.",
  },
  {
    q: "Apakah saya boleh mengajukan pertanyaan menggunakan Bahasa Indonesia?",
    a: "Boleh! Karena model Bi-LSTM dan DistilBERT dilatih dari 60.000 pertanyaan Stack Overflow berbahasa Inggris, hasil paling akurat diperoleh jika pertanyaan ditulis dalam Bahasa Inggris. Namun EduAsk juga dilengkapi fitur Terjemahkan Otomatis (ID → EN) yang otomatis menerjemahkan kalimat Bahasa Indonesia ke Bahasa Inggris sambil menjaga potongan kode dan pesan error tetap utuh sebelum dinilai AI.",
  },
  {
    q: "Apa bedanya model Bi-LSTM dan DistilBERT, dan mana yang lebih bagus?",
    a: "Keduanya adalah model AI pembaca teks. DistilBERT lebih pintar memahami konteks kalimat panjang dan istilah pemrograman baru (akurasi 75,34%), tetapi sedikit lebih berat (0,21 detik per soal). Sebaliknya, Bi-LSTM jauh lebih ringan dan 11,9× lebih cepat (hanya 0,018 detik per soal, ukuran 20,7 MB), sehingga nyaman berjalan langsung di komputer biasa.",
  },
  {
    q: "Apa arti 3 kategori hasil (Bagus, Perlu Edit, Kurang Jelas) dan apa tugas LIME?",
    a: "Bagus (HQ) berarti pertanyaan sudah lengkap dan mudah dijawab. Perlu Edit (LQ_EDIT) berarti maksudnya terlihat namun perlu dirapikan atau ditambah detail. Kurang Jelas (LQ_CLOSE) berarti terlalu singkat dan belum ada kode atau pesan error. Tugas LIME adalah menyorot kata-kata penyebab penilaian tersebut (hijau = menguatkan, merah = berlawanan) supaya kamu tahu persis bagian mana yang perlu diubah.",
  },
  {
    q: "Dari mana AI ini belajar, dan kenapa tag HTML-nya dibersihkan dulu?",
    a: "AI dilatih dari 60.000 pertanyaan pemrograman asli di Stack Overflow (tanpa data buatan). Pada data mentah, hanya kategori tertentu yang memiliki tag HTML seperti <p> dan <code>. Kami membersihkan tag tersebut terlebih dahulu (dari 100% turun menjadi 4,3%) agar Bi-LSTM dan DistilBERT tidak 'menyontek' dari format teks, melainkan benar-benar memahami isi pertanyaannya.",
  },
];

/**
 * Zona 09 [DARK #000000] — Tanya Jawab (FAQ) dalam bahasa sehari-hari yang ramah orang awam.
 */
export const FaqSection: React.FC = () => {
  const [openIdx, setOpenIdx] = useState<number>(0);

  return (
    <section
      id="faq"
      data-polarity="dark"
      className="bg-black text-white border-t border-white/10 scroll-mt-16"
    >
      <div className="w-full max-w-[1920px] mx-auto px-5 sm:px-6 md:px-10 py-24 md:py-32">
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-12 lg:gap-10 items-start">
          <div className="lg:col-span-5 space-y-5 lg:sticky lg:top-28">
            <JockeyPill variant="dark">TANYA JAWAB (FAQ)</JockeyPill>
            <h2 className="font-display text-[36px] sm:text-[50px] lg:text-[58px] font-normal leading-[1.06] tracking-[-0.025em] text-white">
              Pertanyaan yang sering ditanyakan
            </h2>
            <p className="text-[16px] text-[#B5B5B0] leading-[1.58] max-w-[430px] m-0">
              Penjelasan singkat tanpa bahasa yang berbelit tentang tujuan web ini, cara kerja Bi-LSTM, DistilBERT, LIME, dan arti hasil penilaiannya.
            </p>
          </div>

          <div className="lg:col-span-7 divide-y divide-white/10 border-y border-white/10">
            {FAQ_ITEMS.map((item, idx) => {
              const isOpen = openIdx === idx;
              const panelId = `faq-panel-${idx}`;
              return (
                <div key={item.q} className="py-6">
                  <button
                    type="button"
                    aria-expanded={isOpen}
                    aria-controls={panelId}
                    onClick={() => setOpenIdx(isOpen ? -1 : idx)}
                    className="w-full flex items-center justify-between gap-6 text-left cursor-pointer group focus-ring-dark rounded-lg py-1"
                  >
                    <span className="font-display text-[19px] sm:text-[22px] font-normal leading-[1.32] text-white group-hover:text-white/90">
                      {item.q}
                    </span>
                    <span
                      className={`w-[36px] h-[36px] rounded-[10px] border border-white/15 flex items-center justify-center shrink-0 transition-transform duration-300 ${
                        isOpen ? "rotate-45 bg-white text-black border-white" : "text-white/80"
                      }`}
                    >
                      <Plus className="w-4 h-4" strokeWidth={1.75} />
                    </span>
                  </button>

                  {isOpen && (
                    <div id={panelId} className="pt-4 pr-10 animate-jockey-in">
                      <p className="text-[15.5px] text-[#D4D4D0] leading-[1.68] m-0">{item.a}</p>
                    </div>
                  )}
                </div>
              );
            })}
          </div>
        </div>
      </div>
    </section>
  );
};
