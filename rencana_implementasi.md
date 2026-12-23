# RENCANA PENERAPAN DESAIN & ARSITEKTUR KODE — EduAsk × `jockey.stuudio.xyz` (100% Teks/Kode, 0% Video, Tervalidasi UI/UX Pro Max, Deploy Streamlit)

> **Status Dokumen:** Perencanaan Teknis & Visual Mendalam — Siap Review Sebelum Coding (Belum Ada Kode Aplikasi yang Diubah)  
> **Acuan Visual Eksak:** [desain_spec.md](./desain_spec.md) *(Ekstraksi Live Chrome DevTools `https://jockey.stuudio.xyz/`)*  
> **Standar Kualitas:** Tervalidasi dengan database **`ui-ux-pro-max`** (`--design-system`, `--stack threejs`, `--stack react`, `--domain gsap`, `--domain ux`, `--domain chart`) sambil mempertahankan **100% palet warna, tipografi, ritme polaritas `#000000` ↔ `#FFFFFF`, dan koreografi 3D eksak milik Jockey**.  
> **Target Deploy:** **100% Streamlit (`app.py` + `frontend/dist/` via `st.components.v1.declare_component`)** — langsung deploy ke **Streamlit Community Cloud (`*.streamlit.app`)** tanpa server tambahan dan **100% bobot model/LIME/MCVE/60k data utuh**.

---

## DAFTAR ISI

1. [Filosofi Utama: Mengapa Kotak Teks Pengganti Video Akan Terlihat Sama Mewahnya dengan Jockey](#1-filosofi-utama-mengapa-kotak-teks-pengganti-video-akan-terlihat-sama-mewahnya-dengan-jockey)
2. [Spesifikasi Pixel-Level 8 Tipe Kotak Video (`V1–V8`) → Kotak Teks/Kode EduAsk](#2-spesifikasi-pixel-level-8-tipe-kotak-video-v1v8--kotak-tekskode-eduask)
3. [Peta Lengkap 10 Zona Halaman & Alur Penelitian UAP (Anti-Sesak!)](#3-peta-lengkap-10-zona-halaman--alur-penelitian-uap-anti-sesak)
4. [Full-Screen Analytics & 300 DPI Explorer Modal (Menjaga Halaman Utama Sebersih Jockey)](#4-full-screen-analytics--300-dpi-explorer-modal-menjaga-halaman-utama-sebersih-jockey)
5. [Guardrail Kualitas & Performa Hasil Audit `ui-ux-pro-max`](#5-guardrail-kualitas--performa-hasil-audit-ui-ux-pro-max)
6. [Struktur Folder, Paket & Jembatan Streamlit (`app.py` ↔ React/Three.js)](#6-struktur-folder-paket--jembatan-streamlit-apppy--reactthreejs)
7. [Roadmap Eksekusi 5 Fase + Checklist Uji Live Chrome](#7-roadmap-eksekusi-5-fase--checklist-uji-live-chrome)

---

## 1. Filosofi Utama: Mengapa Kotak Teks Pengganti Video Akan Terlihat Sama Mewahnya dengan Jockey

Tantangan terpenting dari permintaan Anda adalah: **bagaimana mengganti setiap kotak video di `jockey.stuudio.xyz` menjadi kotak teks/kode penelitian, TAPI mata orang yang melihat langsung menangkap rasa, kemewahan, pencahayaan, kepadatan, dan presisi visual yang SAMA PERSIS dengan `jockey.stuudio.xyz`?**

Kuncinya ada pada **5 Aturan Rekonstruksi Visual** ini:

1. **Pertahankan 100% Siluet, Rasio Aspek, & Radius Kotak Asli Jockey:**
   - Hero 3D wall tiles tetap `4:3` (`512×320`, `rounded-[12px]`), Spotlight Trio tetap vertikal `3:5` (`210×350px` tengah & `165×280px` samping), Dark Chat & Developer strip tetap horizontal `16:9` (`rounded-[10px]`), Light Integration carousel tetap `16:9` (`rounded-[14px]`).
2. **Buat Setiap "Kotak Teks" Memiliki Kedalaman Material & Pencahayaan Sinematik (Bukan Kotak Teks Polos!):**
   - Pada zona gelap (`#000000`), setiap kotak teks memakai **permukaan obsidian berlapis `#111110`**, border tipis `1px rgba(255,255,255,0.11)`, **top-left ambient glow lembut 18%** sesuai kelas (`#A6EF80` lime untuk `HQ`, `#FFCF9C` peach untuk `LQ_EDIT`, `#FF5C3E` coral-red untuk `LQ_CLOSE`), cuplikan kode monospace berwarna sintaks Jockey (`#FF69A0` pink · `#FF7A3C` orange · `#A6EF80` lime), dan vignette bawah halus tempat **glass pill `9px`** duduk!
3. **Pertahankan 100% Elemen "Signature Jockey" pada Kotak Teks:**
   - **AR White Corner Brackets (`L`-corners)** + pill putih solid `9px` (`#FFF` bg, `#000` text, `tracking: 0.12em`) yang di Jockey menandai objek video (`MAKE UP · 95%`), di EduAsk menandai **token LIME / baris Traceback kritis** (`LIME +0.24 · 93.2%`) langsung di atas cuplikan kode!
   - **Glass Timestamp Pill bawah (`0:04–0:11`)** diganti persis ukurannya (`rounded-[3.4px] border-[0.5px] border-white/15 bg-black/50 backdrop-blur-[2px] text-[9px]`) menjadi **`HQ · 93.2%`**, **`LIME · TOP-10`**, **`MCVE · 100/100`**.
   - **Tri-Color Semantic Heatmap (`#A6EF80 → #FFCF9C → #FF8FBF`)** pada tahap 3D `PEGASUS` di Jockey diterapkan identik pada tahap 3D **`DISTILBERT`** untuk memvisualkan panas perhatian (*attention*) pada tile teks!
4. **Strict Polarity Cadence (`#000000` ↔ `#FFFFFF`) + Tipografi Ramping (`weight 400`):**
   - H2/H3 dan tombol memakai **bobot `400` (regular)** yang elegan dan tajam (`Inter Tight` / `Space Grotesk` `400`, khusus Hero H1 `600` ukuran `70.4px` tracking `-0.03em`) — menghilangkan kesan "font terlalu tebal / template dashboard murahan".
5. **Pisahkan Halaman Showcase dari Deep Analytics Modal (Anti-Sesak!):**
   - Semua alat berat UAP (Question Cloud 1.000 titik, Bipartite Sankey 15.000, Learning Curves, Simulator CPU, Error Analysis, Batch CSV, & 8 PNG 300 DPI) **tetap 100% interaktif** di dalam **Full-Screen Glass Modal Explorer** (identik dengan modal `Watch demo` Jockey `bg-black/90 backdrop-blur-sm z-[110]`), sementara **Live Lab PyTorch + LIME** terpasang langsung menyatu di **Use Case 2** & **Integration**!

---

## 2. Spesifikasi Pixel-Level 8 Tipe Kotak Video (`V1–V8`) → Kotak Teks/Kode EduAsk

| Kode | Kotak Video di Jockey | Spesifikasi Eksak Kotak Teks Pengganti di EduAsk (0% Video) | Isi Data Nyata Proyek Anda |
|---|---|---|---|
| **`V1`** | **Hero 3D Room Wall Tiles** (~24 kotak pada 5 dinding wireframe 3D + *iridescent bloom* + pullback kubus + unfold partikel) | **Shared Pool 12× `THREE.CanvasTexture` (`512×320px`, Retina crisp, < 8 MB VRAM):** Latar `#111110`, border `rgba(255,255,255,0.14)`, radial top glow tipis (`#A6EF80` / `#FFCF9C` / `#FF5C3E`), header mono `● HQ · #34555135`, judul 2 baris `#F5F5F4` (`18px`), 3 baris kode syntax-tinted (`#FF69A0` / `#FF7A3C`), & bottom-right badge (`96.7% AUC`). Dipasang pada 5 dinding ruang 3D wireframe `rgba(255,255,255,0.08)` + edge glow lembut! | 12 sampel nyata dari `PRESET_QUESTIONS`, `lime_samples.json`, & `error_analysis_samples.json` (`Pandas read_html`, `React Native fetch`, `SQL Server 4 tables`, `Ruby &. operator`, `Python list order`, `OpenCV webcam`, dll.). |
| **`V2`** | **Use Cases Intro** (6 kolom perspektif 3D potongan video receding ke hitam) | **6 Kolom Perspektif CSS 3D** berisi 24 mini *Text-Card Slices* (`aspect-[16/9]`, `rounded-[8px]`, `bg-[#121211]`, `border-white/10`, fade mask bawah ke `#000000`): tiap slice memuat 1 baris judul pertanyaan + chip tag `#python` / `#javascript` / `#sql` / `#java` / `#c#` / `#android` + titik warna kelas. | Diambil langsung dari `test_predictions_sample.csv` (1.000 sampel nyata) & Top-6 Tag dari `eda_stats.json`. |
| **`V3`** | **Use Case 1 Spotlight Trio** (3 video vertikal `3:5` + top pill + AR white corner brackets `MAKE UP · 95%`) | **3 Kartu Teks Vertikal `3:5` Interaktif** di dalam frame `#000000` `rounded-[28px]` `border-white/10`:<br>• **Kiri (`165×280px`, `rounded-[16px]`, redup):** Pill atas `LQ_CLOSE · 57.5%` → teks *"Print list content in a given order"* + 2 baris singkat + stempel `✕ NO TRACEBACK`.<br>• **Tengah (`210×350px`, `rounded-[18px]`, spotlight terang):** Pill atas `HQ · BERKUALITAS TINGGI` → judul *"Pandas read_html raises ImportError..."* + blok kode Python + **AR White L-Corner Brackets** membungkus baris `ImportError: html5lib` dengan label putih solid `9px`: **`LIME +0.24 · 93.2%`**!<br>• **Kanan (`165×280px`, `rounded-[16px]`, redup):** Pill atas `LQ_EDIT · PERLU REVISI` → *"SQL Server 4 tables join"* + stempel `△ TYPO / NO JOIN`.<br>**Interaktif:** Klik kartu kiri/kanan langsung menggeser spotlight & bisa 1-klik dimuat ke Live Lab! | Preset `01 HQ Pandas`, `02 LQ_EDIT SQL`, `03 LQ_CLOSE List` (100% asli dari `src/ui_styles.py`). |
| **`V4`** | **Use Case 2 Dark Claude Box** (3 klip video `16:9` + glass timestamp `0:04–0:11` + spinner `✳` + dark composer `#2C2C2A`) | **LIVE REAL-TIME QUESTION LAB (100% Fungsional PyTorch + LIME!):**<br>Di atas composer `#2C2C2A` duduk **3 Kartu Teks Hasil `16:9` (`rounded-[10px]`, `#141413`, `border-white/10`)** dengan glass pill bawah identik (`rounded-[3.4px] bg-black/50 border-white/15 backdrop-blur-[2px] text-[9px]`):<br>1. **Kartu 1 (Verdict & Proba):** Kelas besar + 3 bar probabilitas + pill **`CONF · 93.2%`**.<br>2. **Kartu 2 (LIME Tokens):** Cuplikan teks dengan token `#A6EF80` (`+` solid) & `#FF5C3E` (`−` dashed) + pill **`LIME · TOP-10`** *(klik buka detail grafik Top-K!)*<br>3. **Kartu 3 (MCVE Score):** Ring mini skor `0–100` + 6 status dot MCVE + pill **`MCVE · 100/100`** *(klik buka 6 saran perbaikan Bahasa Indonesia!)*<br>Jika hasil `LQ_CLOSE`/`LQ_EDIT`, muncul tombol glow **`✦ Auto-Revise MCVE ke HQ (57.5% → 93.2%)`**. | Output LIVE langsung dari `BiLSTMPredictor`, opsional `DistilBertPredictor`, `explain_with_lime()`, `evaluate_question_rubric()`, & `HQ_REVISION_DEMO` di `app.py`! |
| **`V5`** | **Use Case 3 Developer API** (Python atas → 3 frame video `16:9` → JSON angka hijau `#A6EF80`) | **Code → 3 Kartu Teks Pipeline `16:9` → JSON Output:**<br>• **Atas:** Kode asli `build_combined_text()` & `predict_single()` (pink `#FF69A0`, orange `#FF7A3C`).<br>• **Tengah (3 kartu `16:9` `rounded-[10px]` `#141413`):**<br>  1. `RAW HTML (100%)` — tag `<p><code>` disorot risiko shortcut merah `#FF5C3E`.<br>  2. `UNIFIED CLEAN (4.32%)` — teks bersih simetris + `std::vector<int>` aman hijau `#A6EF80`.<br>  3. `LIME WEIGHTS` — daftar bobot kata `+0.22 / +0.18 / -0.19`.<br>• **Bawah:** JSON array hasil riset asli dengan angka neon green `#A6EF80` (`0.9668`, `0.8751`, `17.79`, `20.67`). | Logika eksak `src/preprocessing.py`, `eda_stats.json` (`100% → 4.32%`), & `results_summary.json`. |
| **`V6`** | **Integration Act 1 Light Chat Carousel** (3 kartu foto gunung `16:9` `rounded-[14px]` + tombol `>`) | **3 Kartu Teks LIME Side-by-Side `16:9` (`rounded-[14px]`, `#FFFFFF`, `border-black/10`):**<br>• **Kartu 1:** Cuplikan teks dengan sorotan token **Bi-LSTM** → label bawah `Bi-LSTM + Attention` / `Prediksi: LQ_EDIT (59.5%) ✕`.<br>• **Kartu 2:** Cuplikan teks dengan sorotan token **DistilBERT** → label bawah `DistilBERT Fine-Tuned` / `Rescue: HQ (96.8%) ✓`.<br>• **Kartu 3:** Mini diverging bar bobot Top-K LIME → label bawah `Selisih Bobot Token` / `WordPiece Context`.<br>Header dropdown memungkinkan memilih seluruh **6 sampel nyata `lime_samples.json`** + tombol `Muat ke Live Lab ↑`. | 6 kasus nyata `artifacts/metrics/lime_samples.json` (3 konsensus + 3 DistilBERT rescue). |
| **`V7`** | **Integration Ambient Ghost Mini-Clips** (1 mini video kiri + 4 mini video grayscale kanan, `aria-hidden`) | **5 Mini Kartu Teks Grayscale (`90×54px`, `rounded-[8px]`, `bg-black/[0.04]`, `border-black/10`):** Menampilkan baris-baris mini kode & label `01 · HQ`, `02 · EDIT`, `03 · CLOSE`, `04 · CLEAN`, plus pill bawah `4.32% HTML` — **murni dekoratif (`aria-hidden="true"`)** di sekitar kartu tengah yang tajam agar visual atmosferiknya 100% identik Jockey tanpa melanggar aturan kontras WCAG! | Metrik nyata `eda_stats.json`, `error_analysis_samples.json`, & `bilstm_history.json`. |
| **`V8`** | **Models 3D Cube / Net / Thermal Heatmap Tiles** + **Footer Edge-Detected Tracking Video (`footer-clip.mp4`)** | **1) Models 3D Stage (`#FFFFFF`):** Menggunakan ulang **shared pool `CanvasTexture` kartu teks** yang sama: Kubus 3D → Jaring Salib 6-Sisi (`BI-LSTM`) → Bidang Miring **Thermal Heatmap 3-Warna `#A6EF80 / #FFCF9C / #FF8FBF` + 4 Callout Pills bertangkai vertikal** (`DISTILBERT`) → Receding Floor (`LIME + MCVE`).<br>**2) Footer Canvas (`#000000`, 0% video):** HTML5 Canvas 60fps menggambar **gelombang vektor atensi & siluet token neon edge-detected (`#FF69A0 → #FF7A3C → #FFCF9C`)** dengan **live white tracking bounding boxes** + label gelap `9px` (`HQ · 96.7%`, `TRACEBACK · +0.24`, `MCVE · 100/100`)! | Angka eksak `results_summary.json` (`96.68%`, `χ²=108.14`, `+1,782`, `75.34%`). |

---

## 3. Peta Lengkap 10 Zona Halaman & Alur Penelitian UAP (Anti-Sesak!)

Urutan polaritas **100% identik** dengan `jockey.stuudio.xyz`:

```mermaid
flowchart TB
    N["ZONA 00 · Sticky Polarity Navbar (Auto Dark #000 <-> Light #FFF · 500ms)"]
    Z1["ZONA 01 [DARK #000] · Hero 3D Perspective Room (24 Text-Cards) + Prompt Bar -> Pullback Cube -> Coral Unfold"]
    Z2["ZONA 02 [DARK #000] · 3-Col Hairline Stage: 01 · DIAGNOSE + Violet Particle Cube + 7 MCVE Chips"]
    Z3["ZONA 03 [DARK #000] · Use Cases Intro (6 Perspective Text Cols) + 3 Core Modules:<br/>3.1 Spotlight Trio 3 Kelas (AR Brackets) · 3.2 LIVE LAB PyTorch + LIME · 3.3 Pipeline Code -> Text Cards -> JSON"]
    Z4["ZONA 04 [LIGHT #FFF] · Integration: Sticky Light LIME Inspector (6 Kasus) + 7 Ambient Ghost Halo -> Light Code Card"]
    Z5["ZONA 05 [LIGHT #FFF] · The Models 3D Stage: Bi-LSTM Cross-Net -> DistilBERT 3-Color Heatmap + 4 Stems -> LIME Floor"]
    Z6["ZONA 06 [LIGHT #FFF] · Temuan Riset (3-Col Swiss Editorial Quotes: Anti-Leakage, McNemar, 11.9x CPU)"]
    Z7["ZONA 07 [LIGHT #FFF] · Benchmark 15k (3 Cards + Sliding Toggle Metrik/CPU + Tri-Color Gradient Border DistilBERT)"]
    Z8["ZONA 08 [LIGHT #FFF] · Explorer 60k & 300 DPI Hub Card (#FAF9F7) -> Buka Full-Screen Analytics Modal"]
    Z9["ZONA 09 [DARK #000] · FAQ Sidang UAP (2-Col Single-Open Exclusive Accordion + -> x)"]
    Z10["ZONA 10 [DARK #000] · Pre-Footer CTA + Neon Neural-Token Tracking Canvas + Footer"]

    N -.-> Z1 --> Z2 --> Z3 --> Z4 --> Z5 --> Z6 --> Z7 --> Z8 --> Z9 --> Z10
```

---

## 4. Full-Screen Analytics & 300 DPI Explorer Modal (Menjaga Halaman Utama Sebersih Jockey)

Mengadopsi langsung modal full-screen `Watch demo` milik Jockey (`fixed inset-0 z-[110] bg-black/90 backdrop-blur-md`, `Escape` close, fokus terperangkap, Lenis otomatis pause), kita menyediakan **1 Pusat Analitik Mendalam 6-Tab** yang dapat dibuka dari Hero (`Explorer 60k & 300 DPI ↗`), Zona 07 (`Lihat Detail Benchmark & Kurva`), Zona 08 (`Buka Full-Screen Explorer ↗`), atau Navbar:

| Tab Modal | Isi Fungsional (100% Data & Kode Asli) |
|---|---|
| **01 · Benchmark & Learning Curves** | Grouped Bar 5 Metrik & Per-Class F1 (pola arsir + warna untuk aksesibilitas colorblind), Kurva Training vs Validation (Bi-LSTM 10 epoch & DistilBERT 4 epoch, toggle F1/Loss), Matriks McNemar ($\chi^2 = 108.14$), + **Simulator Beban Kelas CPU** (slider 10–1.000 soal). |
| **02 · Question Cloud (1.000 Test)** | Scatter plot Bi-LSTM vs DistilBERT confidence (1.000 sampel nyata), live search ber-`<label>`, filter kelas, toggle *Model Drift*, & toggle *Focus Filter* (memudarkan `HQ`). |
| **03 · Audit Anti-Leakage & Top Tags** | Bar chart HTML Before (`100%`) vs After (`4.32%–4.75%`), slider Top-N Tag Pemrograman (5–20), & tabel median panjang kata (`HQ 111` vs `LQ_EDIT 91` vs `LQ_CLOSE 81`). |
| **04 · Bipartite Sankey Flow (15.000)** | Custom SVG Bipartite Sankey interaktif (toggle DistilBERT vs Bi-LSTM) + tabel kontingensi 3×3 eksak. |
| **05 · Error Analysis & Batch CSV** | Filter 3 kategori Error (`DistilBERT Rescue`, `Bi-LSTM Rescue`, `Ambigu`) dengan tombol `Uji di Live Lab` + uploader **Batch CSV** (hingga 200 pertanyaan, unduh CSV hasil). |
| **06 · Galeri Laporan 300 DPI (8 PNG)** | Grid seluruh 8 grafik publikasi 300 DPI (`./figures/01_*.png` s/d `08_*.png`) + Click-to-Zoom Lightbox + tombol unduh PNG. |

*(Plus **Engine Controls Drawer** ringkas di tombol status navbar `● Bi-LSTM 17.8ms` untuk mount bobot `DistilBERT` via Hugging Face Repo / lokal & mengatur 3 slider hyperparameter LIME!)*

---

## 5. Guardrail Kualitas & Performa Hasil Audit `ui-ux-pro-max`

Seluruh aturan prioritas 1–10 dari database `ui-ux-pro-max` diwajibkan pada setiap komponen:

1. **Aksesibilitas & Kontras (Priority 1 — CRITICAL):**
   - Seluruh teks terbaca pada kartu gelap (`#111110`/`#141413`) memakai `#F5F5F4` (`>15:1`) dan metadata `#B5B5B0` (`>8:1`); pada kartu terang (`#FFFFFF`/`#FAF9F7`) memakai `#1D1C1B` (`>16:1`) dan metadata `#525252` (`>7:1`) — **nol gray-on-gray rendah kontras!**
   - Fragmen *Ambient Ghost Halo* di Zona 04 diberi `aria-hidden="true"` karena murni atmosfer dekoratif.
   - Setiap input di Dark Composer (`Judul`, `Tags`, `Isi Pertanyaan`) dan Search Explorer memiliki `<label>` terlihat (`ui-ux-pro-max` Form Rule), bukan placeholder saja.
   - Modal Explorer & Engine Drawer menerapkan **Focus Trap (`Tab` / `Shift+Tab`)**, tutup lewat `Escape`, dan mengembalikan fokus ke tombol pembuka saat ditutup.
   - Pengumuman hasil inferensi & LIME memakai **1 live region atomik** (`role="status" aria-atomic="true"`).
   - **Dual Encoding:** Kelas kualitas (`✓ HQ`, `△ LQ_EDIT`, `✕ LQ_CLOSE`), LIME (`+` garis bawah solid vs `−` garis bawah putus-putus), dan grafik perbandingan tidak pernah bergantung pada warna saja.
2. **Touch, Sizing & Compact Label Overflow (Priority 2 & 5):**
   - Semua tombol CTA & aksi memiliki tinggi/area sentuh minimal **`44×44px`** (identik dengan `h-[44px]` Jockey!).
   - Seluruh pill/badge memakai `whitespace-nowrap shrink-0` dengan kontainer fleksibel (`min-w-0`) agar **tidak pernah patah ke 2 baris** pada layar `390px`.
3. **Three.js VRAM & Zero-Freeze Scroll Architecture (Priority 3 & 7 — CRITICAL):**
   - **Shared Texture Pool:** Hanya 12 `THREE.CanvasTexture` (`512×320`) dibuat sekali lalu dipakai ulang di seluruh tile Hero & Models (< 8 MB VRAM).
   - **Explicit GPU Cleanup:** Seluruh `geometry.dispose()`, `material.dispose()`, `texture.dispose()`, dan `renderer.dispose()` dipanggil saat unmount.
   - **Container-Based Sizing:** `renderer.setSize(canvas.clientWidth, canvas.clientHeight)` + `camera.aspect = canvas.clientWidth / canvas.clientHeight` (bukan `window.innerWidth`), menjamin tampilan `390×844` dan iframe Streamlit selalu proporsional sempurna.
   - **Offscreen Pause (`IntersectionObserver`):** Loop `requestAnimationFrame` pada WebGL Hero, WebGL Models, dan Canvas Footer **otomatis berhenti** saat keluar dari viewport!
   - **Larangan Mutlak:** **ZERO `ResizeObserver(document.body)` + `ScrollTrigger.refresh()`**; seluruh progres scroll dihitung via **passive `scroll` + `requestAnimationFrame`** (60fps tanpa pernah membekukan tab Chrome!).
   - **Pinning Budget (`ui-ux-pro-max` GSAP Rule):** Maksimal **2 stage sticky/pinned di desktop** (`Zona 01 Hero 3D` & `Zona 05 Models 3D`, plus sticky ringan di `Zona 04`), dan pada mobile (`< 768px`) beralih ke susunan vertikal rapi tanpa scroll-hijacking!
   - **No Emoji as Icons:** 100% SVG crisp (`lucide-react` stroke `1.5px` + custom Pixel-Matrix SVG logo & starburst `✳`).

---

## 6. Struktur Folder, Paket & Jembatan Streamlit (`app.py` ↔ React/Three.js)

- **`app.py` (Host Streamlit):** **Tetap memakai arsitektur full-viewport `st.components.v1.declare_component("eduask_workbench", path="frontend/dist")` yang sudah terbukti lolos 0-error!** Hanya ubah background awal shell menjadi `#000000` (serasi Hero gelap Jockey). Seluruh `src/` & `artifacts/` **0% diubah**.
- **Update Paket `frontend/package.json`:** Tambah `three` + `@types/three` (GSAP/ScrollTrigger tidak perlu dipakai untuk pinning berat — diganti `lenis` + passive `rAF` + `framer-motion` + `three` + `recharts` + `lucide-react`!).
- **Font Google Fonts di `frontend/index.html`:** `Inter Tight` (`400;500;600`), `Inter` (`400;500;600`), `Geist Mono` (`400;500;600`), dan `Newsreader` (`400;500` untuk teks serif balasan asisten di Zona 04).
- **Struktur Komponen Bersih (`frontend/src/`):**
  ```text
  frontend/src/
  ├── lib/
  │   ├── streamlitBridge.ts          # [TETAP] Jembatan resmi Streamlit v1 <-> React
  │   └── questionCardTextures.ts     # [BARU] Shared 12-card 512x320 CanvasTexture generator + dispose()
  ├── styles/
  │   ├── tokens.css                  # [BARU] Token eksak Jockey (#000/#FFF/#141414/#A6EF80/#FFCF9C/#FF8FBF/...)
  │   └── animations.css              # [BARU] --rim-angle glow, typing cursor, starburst spin, tri-color border
  ├── hooks/
  │   ├── useSmoothScroll.ts          # [TETAP] Lenis (auto-stop saat Modal buka, native touch di mobile)
  │   └── usePolarityNav.ts           # [BARU] Passive rAF mendeteksi section .light vs dark -> navbar 500ms flip
  └── components/
      ├── primitives/
      │   ├── JockeyLogo.tsx          # Custom Pixel-Matrix EduAsk SVG mark (gaya 1.43px rect Jockey)
      │   ├── JockeyPill.tsx          # Exact h-[24px] rounded-[7px] 12px uppercase border pill
      │   ├── JockeyButton.tsx        # Exact h-[44px] px-[16px] rounded-[14px] active:scale-[0.97]
      │   └── ArBracketHighlight.tsx  # Exact L-shaped white corner brackets + 9px solid white badge
      ├── canvas/
      │   ├── HeroRoom3D.tsx          # Three.js 3D Wireframe Room + 24 Text-Cards + Pullback + Coral Unfold
      │   ├── ModelsStage3D.tsx       # Three.js 3-Act: Bi-LSTM Cross-Net -> DistilBERT Heatmap + 4 Stems -> LIME Floor
      │   └── FooterTrackingCanvas.tsx# Procedural 2D Canvas Neon Edge-Detected Neural Wave + Live Tracking Boxes
      ├── modals/
      │   ├── AnalyticsExplorerModal.tsx # Full-screen bg-black/90 modal (6 tabs: Benchmark, Cloud 1k, Audit, Sankey, Error/Batch, 300 DPI)
      │   └── EngineSettingsModal.tsx    # Mount DistilBERT HF + 3 LIME Sliders + Focus Filter + Motion toggle
      └── sections/
          ├── PolarityNavbar.tsx      # Zona 00: Sticky Dark/Light Auto-Switching Top Bar
          ├── HeroSection.tsx         # Zona 01 & 02: 3D Room + Prompt Bar + Pullback/Unfold + 3-Col 01·DIAGNOSE
          ├── UseCasesSection.tsx     # Zona 03: Intro 6-Col + 3.1 Spotlight Trio + 3.2 LIVE LAB + 3.3 Pipeline Code->JSON
          ├── IntegrationSection.tsx  # Zona 04 [LIGHT]: Sticky Light LIME Inspector + 7 Ambient Ghost Halo -> Light SDK Card
          ├── ModelsSection.tsx       # Zona 05 [LIGHT]: 3-Act 3D Models Choreography
          ├── FindingsSection.tsx     # Zona 06 [LIGHT]: 3-Col Swiss Editorial Findings
          ├── BenchmarkCardsSection.tsx # Zona 07 [LIGHT]: 3 Cards + Sliding Toggle + Tri-Color Pro Border
          ├── ExplorerBannerSection.tsx # Zona 08 [LIGHT]: #FAF9F7 Directory Banner -> Opens Analytics Modal
          ├── FaqSection.tsx          # Zona 09 [DARK]: Exclusive Single-Open FAQ (+ -> x)
          └── FooterSection.tsx       # Zona 10 [DARK]: Neon Tracking Canvas + CTA + 4-Col Links
  ```

---

## 7. Roadmap Eksekusi 5 Fase + Checklist Uji Live Chrome

| Fase | Fokus | Kriteria Lulus |
|---|---|---|
| **Fase 1** | Install `three` & `@types/three`, ganti `index.html`, `tokens.css`, `animations.css`, `questionCardTextures.ts`, primitives Jockey, & `PolarityNavbar` + `usePolarityNav`. | `tsc --noEmit` 0 error; tekstur 12 kartu teks tajam & disposal bersih. |
| **Fase 2** | Bangun **Zona 01–02 (`HeroRoom3D.tsx` + `HeroSection.tsx`)** lengkap 24 kartu teks 3D, auto-typing & interactive prompt bar, camera pullback → cross-net unfold → 3-kolom `01 · DIAGNOSE`. | 60fps desktop, clean vertical layout di mobile `390px`, VRAM stabil. |
| **Fase 3** | Bangun **Zona 03 (`UseCasesSection.tsx`)**: Intro 6-kolom perspektif teks, **3.1 Spotlight Trio 3:5 + AR Brackets**, **3.2 Dark Live Lab (Real Bi-LSTM/DistilBERT + Async LIME + Auto-Revise HQ)**, **3.3 Code → 3 Pipeline Text Cards → JSON `#A6EF80`**. | Uji live `LQ_CLOSE 57.5% → HQ 93.2%`, `MCVE 100/100`, & LIME tokens tanpa reload/kedip. |
| **Fase 4** | Bangun **Zona 04–08 (`LIGHT #FFFFFF`)** + **Full-Screen `AnalyticsExplorerModal.tsx`** + **`EngineSettingsModal.tsx`**: Integration LIME + 7 Ghost Halo, Models 3D 3-Act (Heatmap + 4 Stems), Findings, 3-Card Benchmark (Tri-Color Pro Border + Sliding Toggle), & Explorer Hub. | Navbar otomatis flip `#000 ↔ #FFF` tepat di batas polaritas; semua 6 tab modal & 8 PNG 300 DPI aktif. |
| **Fase 5** | Bangun **Zona 09–10 (`DARK #000000`: FAQ Exclusive Accordion + `FooterTrackingCanvas.tsx`)**, update shell `#000000` di `app.py`, `npm run build`, lalu **Audit Live Chrome DevTools (`1440×900` & `390×844`)** pada `streamlit run app.py` (cek kontras, 0 error, 0 freeze, semua animasi & inferensi ML) → Commit & Push ke GitHub! | 100% PASS Desktop & Mobile di live Chrome sebelum push. |

---

## Konfirmasi Sebelum Mulai Fase 1
Silakan review rencana detail di atas, lalu konfirmasi 2 hal singkat ini:
1. **Bahasa Judul Hero & Section:** Pilih **(A) Bilingual Tech-Editorial** (headline singkat bergaya Jockey Inggris-Indonesia seperti *"The AI agent for question quality"* + seluruh penjelasan, LIME, MCVE, & FAQ Bahasa Indonesia) **atau** **(B) Full Bahasa Indonesia** (*"Lapisan AI untuk kualitas pertanyaan"*).
2. Jika rencana konversi 8 tipe kotak video → kotak teks/kode & arsitektur `ui-ux-pro-max` ini sudah sesuai dengan yang Anda bayangkan, balas **"mulai"** untuk langsung eksekusi Fase 1!
