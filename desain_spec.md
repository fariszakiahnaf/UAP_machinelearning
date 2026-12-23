# DESAIN SPEC — Referensi Tunggal: Jockey by TwelveLabs (`https://jockey.stuudio.xyz/`)

> **Status Dokumen:** Analisis Forensik Lengkap 100% Terverifikasi Live Chrome DevTools (Belum Mengubah Kode Aplikasi)  
> **URL Referensi:** [https://jockey.stuudio.xyz/](https://jockey.stuudio.xyz/) — *Jockey by TwelveLabs: The Video Intelligence Agent*  
> **Agensi Kreator:** **Stuudio** (`stuudio.xyz`) — Awwwards Honorable Mention  
> **Sumber Ekstraksi:** Inspeksi langsung Desktop (`1440×900`) & Mobile (`390×844`), CSS produksi `c9ea9b6355867f69.css` (Tailwind v4.3.1), React/Next.js bundles (`app/page-14ad751b86e9d6b1.js`, `app/layout-989080e20db1d637.js`, chunks Three.js/Postprocessing `285`/`403`/`778`/`800`), serta 20+ tangkapan layar resolusi tinggi dari `0%` sampai `100%` halaman.  
> **Dokumen Pendamping:** [rencana_implementasi.md](./rencana_implementasi.md) *(rencana konversi 1-ke-1 setiap kotak video → kotak teks/kode untuk proyek UAP EduAsk di Streamlit)*.

---

## DAFTAR ISI

- [BAB 1 — Arsitektur Teknologi & Identitas Visual Global Jockey](#bab-1--arsitektur-teknologi--identitas-visual-global-jockey)
- [BAB 2 — Sistem Token Produksi Eksak (Warna, Polarity, Gradien & Shadow)](#bab-2--sistem-token-produksi-eksak-warna-polarity-gradien--shadow)
- [BAB 3 — Sistem Tipografi, Skala & Mikro-Komponen](#bab-3--sistem-tipografi-skala--mikro-komponen)
- [BAB 4 — Ritme Polaritas Gelap ↔ Terang & Navbar Adaptif](#bab-4--ritme-polaritas-gelap--terang--navbar-adaptif)
- [BAB 5 — Bedah Forensik 10 Zona Utama (0% → 100% Halaman)](#bab-5--bedah-forensik-10-zona-utama-0--100-halaman)
- [BAB 6 — Inventaris Detail Seluruh Kotak Video & Overlay (Acuan Konversi ke Teks)](#bab-6--inventaris-detail-seluruh-kotak-video--overlay-acuan-konversi-ke-teks)
- [BAB 7 — Inventaris Lengkap Animasi, 3D WebGL, Scroll Choreography & Micro-Interaction](#bab-7--inventaris-lengkap-animasi-3d-webgl-scroll-choreography--micro-interaction)
- [BAB 8 — Spesifikasi Responsif Mobile (`390×844`) & Breakpoint](#bab-8--spesifikasi-responsif-mobile-390844--breakpoint)

---

## BAB 1 — Arsitektur Teknologi & Identitas Visual Global Jockey

### 1.1 Stack Produksi Terverifikasi (Dari Network Chunks)
- **Framework:** Next.js App Router + React + **Tailwind CSS v4.3.1**.
- **3D WebGL & Post-Processing:** **Three.js** + `EffectComposer` + `RenderPass` + **`UnrealBloomPass`** (yang menghasilkan pendar lembut *iridescent bloom* pada tepi kotak-kotak di ruang 3D Hero!) + `maath` damping (`damp`, `damp3`, `dampQ` untuk kamera 3D halus seperti mentega).
- **Smooth Scroll:** **Lenis** (*smooth inertial wheel* + auto `stop()`/`start()` saat modal terbuka).
- **Ikonografi:** Minimal monochrome stroke icons (`1.5px`) + logo SVG matriks titik-piksel kuda/joki (`34×24 viewBox`, tersusun dari `rect` horizontal `height: 1.43px`, `rx: 0.42`).
- **Filosofi Visual Utama:**
  - **Ultra-Restrained Swiss Monochrome (`#000000` vs `#FFFFFF`)** yang diselingi **tepat 1 spektrum cahaya iridescent** (*Lime `#A6EF80` → Peach `#FFCF9C` → Pink `#FF8FBF` / Coral `#FF7A3C`*) hanya pada sinyal aktif, rim glow, heatmap semantik, dan kartu unggulan.
  - **Nol dekorasi tak berguna, nol kartu berdesakan:** Setiap section memiliki ruang negatif sangat lapang, kontras polaritas tegas (hitam pekat memotong langsung ke putih murni tanpa gradien abu-abu kusam), dan titik fokus visual tunggal yang sangat kuat.

---

## BAB 2 — Sistem Token Produksi Eksak (Warna, Polarity, Gradien & Shadow)

Seluruh nilai di bawah diekstrak langsung dari `:root` CSS `c9ea9b6355867f69.css` dan objek tema `TW` di `page-14ad751b86e9d6b1.js`:

```css
@property --rim-angle {
  syntax: "<angle>";
  initial-value: 0deg;
  inherits: false;
}

:root {
  /* === CORE POLARITY — DARK DEFAULT === */
  --color-page:        #000000;   /* Pure Obsidian Void */
  --color-fg:          #FFFFFF;   /* Pure White Ink */
  --color-tag:         #F4F3F3;   /* Eyebrow pill border & text (dark) */
  --border-dark:       rgba(255, 255, 255, 0.10); /* Global * { border-color: #ffffff1a } */

  /* === TWELVELABS DARK ELEVATED SURFACES (Objek TW di JS) === */
  --tw-page-bg:        #141414;   /* Elevated charcoal base */
  --tw-surface:        #1B1B1A;   /* Card surface */
  --tw-raised:         #242422;   /* Raised dark pill/button */
  --tw-input:          #2C2C2A;   /* Dark Claude composer bar */
  --tw-border:         #2B2B2A;

  /* === CORE POLARITY — LIGHT SCOPE (.light) === */
  --light-page:        #FFFFFF;   /* Pure Gallery White */
  --light-fg:          #1D1C1B;   /* Deep Warm Ink (#1d1c1c) */
  --light-surface:     #F5F5F4;   /* Subtle warm paper card */
  --light-surface-2:   #EDEDEC;   /* Secondary pill/surface */
  --light-surface-3:   #F1F2F4;   /* Plus pricing card cool light gray */
  --light-paper:       #FAF9F7;   /* Light Claude chat & Connectors banner */
  --light-border:      rgba(0, 0, 0, 0.10);
  --light-border-soft: rgba(0, 0, 0, 0.06);

  /* === MUTED TEXT HIERARCHY === */
  --neutral-400:       #A3A3A3;   /* Secondary body on dark */
  --neutral-500:       #737373;   /* Quiet metadata */
  --neutral-700:       #404040;
  --light-muted:       rgba(0, 0, 0, 0.50);
  --light-quiet:       rgba(0, 0, 0, 0.40);
  --ambient-ghost:     rgba(0, 0, 0, 0.20); /* Ambient Integration halo text */
  --ambient-pill:      rgba(0, 0, 0, 0.04); /* Ambient Integration ghost pill */

  /* === SIGNATURE LUMINOUS ACCENT SPECTRUM === */
  --tw-green:          #A6EF80;   /* TwelveLabs Lime — JSON numbers, −17%, Connected, HQ */
  --tw-peach:          #FFCF9C;   /* Mid spectrum — Pro gradient & Pegasus heatmap */
  --tw-pink:           #FF8FBF;   /* End spectrum — Pro gradient & Pegasus heatmap */
  --color-pink:        #FF69A0;   /* Vivid Pink — Python method highlight & footer glow */
  --color-orange:      #FF7A3C;   /* Warm Orange — Python string literals & hero rim */
  --color-coral:       #D97757;   /* Claude Terracotta — "New" badge & ambient glow */
  --tw-red:            #FF5C3E;   /* Alert / negative semantic accent */
  --color-blue:        #2563EB;   /* Technical link / code keyword accent */

  /* === SIGNATURE TRI-COLOR GRADIENT BORDER (Pro Card / Recommended) === */
  /* border: 1.5px solid transparent; */
  /* background: linear-gradient(#fff, #fff) padding-box,
                 linear-gradient(150deg, #a6ef80 0%, #ffcf9c 50%, #ff8fbf 100%) border-box; */

  /* === RADIUS, BLUR & CONTAINER SCALE === */
  --radius-pill:       7px;       /* Eyebrow tag pill */
  --radius-sm:         8px;       /* Mini icon button & small thumbnail */
  --radius-md:         10px;      /* 16:9 horizontal clip cards */
  --radius-btn:        14px;      /* ALL primary & outline CTA buttons (h: 44px) */
  --radius-xl:         20px;      /* Elevated inner panel */
  --radius-2xl:        28px;      /* Use Cases outer dark frame & Connectors banner */
  --radius-3xl:        32px;      /* Pricing cards */
  --blur-sm:           8px;
  --blur-md:           12px;
  --blur-xl:           24px;
  --container-shell:   1920px;    /* Wide gallery shell with px-6 md:px-10 */
}
```

### Rasio Warna Global
- **Zona Gelap (`#000000`):** ~88% pure black void & dark frames · ~9% pure white headlines & muted `#A3A3A3` copy · ~3% pendar *iridescent glow* (`#A6EF80` / `#FF7A3C` / `#FF69A0` / `#D97757`).
- **Zona Terang (`#FFFFFF`):** ~86% pure white & `#FAF9F7`/`#F5F5F4` surfaces · ~11% `#1D1C1B` & `black/50` text · ~3% spektrum `#A6EF80 → #FFCF9C → #FF8FBF` (heatmap model, border kartu unggulan, badge status).

---

## BAB 3 — Sistem Tipografi, Skala & Mikro-Komponen

### 3.1 Font Produksi vs. Alternatif Web-Font Legal 1:1
- **Font Produksi Jockey:** **`205TF Milling Triplex 1mm`** (Display `h1, h2, h3`) + **`205TF Milling Duplex 1mm`** (Body/UI) dengan fallback **`Suisse Intl`**, plus monospace sistem (`SFMono-Regular, Menlo, Consolas`) dan serif hangat pada isi balasan Claude mockup.
- **Karakter Tipografi yang WAJIB Dipertahankan:**
  - *Neo-grotesque Swiss geometris dengan sudut potongan tajam dan lebar huruf konsisten* — **bobot utama `400` (regular) untuk H2/H3/tombol** dan **`600` (semibold) khusus untuk Hero H1**! (Bukan font gemuk/tebal `800` yang terlihat murahan!).
  - Alternatif web-font legal yang paling dekat secara proporsi, x-height, dan ketajaman Swiss neo-grotesque: **`Inter Tight` / `Plus Jakarta Sans` / `Space Grotesk` (`400–600`)** untuk Display, **`Inter` (`400–500`)** untuk UI/Body, **`JetBrains Mono` / `Geist Mono`** untuk kode & timestamp, dan **`Newsreader` / `Instrument Serif`** khusus di dalam balasan assistant card (meniru serif halus Claude!).

### 3.2 Skala Tipografi Eksak (`c9ea9b6355867f69.css` & `get_css_styles`)

| Token / Elemen | Ukuran Desktop (`1440px`) | Weight | Line-Height | Letter-Spacing | Catatan |
|---|---|---|---|---|---|
| **Hero H1 (`h1`)** | **`70.4px`** (`clamp` / `4.4rem`) | `600` | `1.05` (`73.92px`) | **`-0.03em`** (`-2.112px`) | `text-balance`, pure `#FFFFFF`, rata kiri bawah di Hero |
| **`--text-hero`** | **`64px`** (`4rem`) | `400` | `1.13` | `-0.02em` | Intro Use Cases, Pricing H2, Pre-Footer H2 |
| **`--text-display`** | **`48px`** (`3rem`) | `400` | `1.05–1.17` | `-0.02em` | H2 Use Cases, Models (`MARENGO`/`PEGASUS`), Angka harga (`tabular-nums`) |
| **`--text-title`** | **`36px`** (`2.25rem`) | `400` | `1.22` | `-0.02em` | Section heading mobile/tablet |
| **`--text-title-sm`** | **`32px`** (`2rem`) | `400` | `1.25` | `-0.02em` | Judul kartu Pricing (`Free`, `Plus`, `Pro`) |
| **`--text-heading`** | **`24px`** (`1.5rem`) | `400` | `1.33` | `-0.02em` | Blockquote Testimonials & H3 Use Case features (`22px–24px`) |
| **`--text-body`** | **`16px`** (`1rem`) | `400` | `1.50` | `+0.01em` | Body copy, tombol CTA (`leading: 24px`, `tracking: 0`), jawaban FAQ |
| **`--text-caption`** | **`12px`** (`0.75rem`) | `400` | `1.67` | `+0.02em` | Eyebrow pill uppercase, footnote, subtitle kartu |
| **Micro AR / Timestamp Pill** | **`9px`** | `500` | `1.20` | `+0.12em` (AR) / `-0.02em` (time) | `MAKE UP · 95%` & `0:04–0:11` |

### 3.3 Anatomi 4 Mikro-Komponen Khas Jockey
1. **Eyebrow Pill (`MARKETING TEAMS`, `INTEGRATION`, `MARENGO`, `PRICING`, `RECOMMENDED`, `FAQ`):**
   - `height: 24px`, `border-radius: 7px`, `padding: 2.5px 6px 1px 6px`, `font-size: 12px`, `font-weight: 400`, `text-transform: uppercase`, `letter-spacing: 0.02em`, `border: 1px solid var(--color-tag)`, `background: transparent`.
2. **Primary CTA Button (`Get started ↗`, `Start building ↗`, `Upgrade to Pro`):**
   - `height: 44px`, `padding-inline: 16px`, `border-radius: 14px`, `gap: 8px`, `font-size: 16px`, `font-weight: 400`, `transition: background-color, transform, border-color 150ms cubic-bezier(0,0,0.2,1)`, `active:scale-[0.97]`.
   - Dark section: `bg: #FFFFFF`, `color: #000000`, `hover: bg-white/90`.
   - Light section: `bg: #141414`, `color: #FFFFFF`, `hover: bg-black/85`.
3. **Outline CTA Button (`Watch demo ↗`, `Talk to us`, `MCP Copy`):**
   - Dimensi identik (`h: 44px`, `px: 16px`, `rounded-[14px]`), `border: 1px solid var(--color-fg)`, `bg: transparent`, `hover: bg-fg/[0.06]`, `active:scale-[0.97]`.
4. **Floating Prompt Bar (Hero Center):**
   - `max-w-[540px]`, `height: 54px`, `rounded-[18px]`, `bg: rgba(12, 12, 12, 0.82)`, `backdrop-filter: blur(16px)`, `border: 1px solid rgba(255,255,255,0.14)`, soft ambient dark shadow. Kiri: ikon `+`; Tengah: input/auto-typing text putih; Kanan: tombol kotak membulat `↑` (`rounded-[10px]`, `border: 1px solid rgba(255,255,255,0.65)`). Di atas tengahnya menempel pill **`RESEARCH PREVIEW`** ber-border gradien coral-pink lembut.

---

## BAB 4 — Ritme Polaritas Gelap ↔ Terang & Navbar Adaptif

Salah satu faktor terkuat mengapa `jockey.stuudio.xyz` terasa sangat premium adalah **perubahan polaritas yang tajam dan terencana** (tidak seluruhnya gelap monoton, dan tidak seluruhnya putih datar):

```text
[DARK #000000]  Zona 01 · Hero 3D Perspective Cube Room + Camera Pullback + Cross-Net Unfold
[DARK #000000]  Zona 02 · 3-Column Feature Stage ("01 · SEARCH / Find any moment by meaning.")
[DARK #000000]  Zona 03 · Use Cases Intro ("Built for every layer...") + 3 Audiences (Marketing, Creators, Devs)
═══════════════ HARD-EDGE POLARITY FLIP (#000000 -> #FFFFFF) ═══════════════
[LIGHT #FFFFFF] Zona 04 · Integration — Act 1 (Sticky Light Chat + Ambient Ghost Halo) -> Act 2 (Light Python SDK)
[LIGHT #FFFFFF] Zona 05 · The Models — 3-Act 3D WebGL Stage (MARENGO Cross-Net -> PEGASUS Heatmap -> JOCKEY Floor)
[LIGHT #FFFFFF] Zona 06 · In Production (3-Column Swiss Editorial Quotes)
[LIGHT #FFFFFF] Zona 07 · Pricing / Benchmark Cards (3-Col + Sliding Toggle + Tri-Color Pro Border)
[LIGHT #FFFFFF] Zona 08 · Connectors Directory Banner Card (#FAF9F7 inner surface)
═══════════════ HARD-EDGE POLARITY FLIP (#FFFFFF -> #000000) ═══════════════
[DARK #000000]  Zona 09 · FAQ ("Common questions", 2-Col Exclusive Accordion)
[DARK #000000]  Zona 10 · Pre-Footer CTA + Glowing Edge-Detected Tracking Backdrop + Footer
```

- **Sticky Top Navbar (`fixed inset-x-0 top-0 z-[60]`, `max-w-[1920px] px-6 md:px-10 py-4`):**
  - Transisi mulus `500ms ease` mengikuti polaritas section yang sedang berada tepat di bawah tepi atas viewport:
    - Di atas Zona Gelap → transparan/`#000000`, teks & logo `#FFFFFF`, CTA putih `#FFFFFF` teks `#000000`.
    - Di atas Zona Terang → `#FFFFFF` + hairline bawah tipis `rgba(0,0,0,0.06)`, teks & logo `#1D1C1B`, CTA hitam `#141414` teks `#FFFFFF`.

---

## BAB 5 — Bedah Forensik 10 Zona Utama (0% → 100% Halaman)

### Zona 01 — Hero 3D Perspective Room & Scroll Choreography (`1330.5vh` di Jockey)
- **Fase A (0% Scroll — Inside the 3D Room):**
  - Ruang kubus perspektif 3D penuh layar (`100vw × 100dvh`) di atas `#000000`: 5 dinding wireframe (kiri, kanan, atas, bawah, belakang) terbagi grid tipis `rgba(255,255,255,0.08)` diisi ~20–24 kotak rounded-rect (`~10px–14px` radius) yang berpindah/menyala lembut dengan *iridescent bloom* tipis di tepinya.
  - **Tengah layar:** Floating dark prompt bar (`+ Find the best sh...` + tombol `↑`) dengan pill glowing **`RESEARCH PREVIEW`** tepat di atasnya.
  - **Kiri bawah:** H1 putih `70.4px` (`The agent layer for / video understanding`) + tombol outline `Watch demo ↗` (membuka full-screen modal `bg-black/90 backdrop-blur-sm z-[110]` dengan `Escape` & Lenis lock).
  - **Kanan bawah:** Kartu melayang `rounded-[20px]` ber-pendar coral-amber (`linear-gradient` warm rim) berisi tumpukan kartu gelap translusen (`Jockey by TwelveLabs [New]` + `Available in the Claude Connectors Directory ↗`).
- **Fase B (Scroll Pullback):** Kamera 3D mundur mulus keluar dari ruang sehingga seluruh ruang menyusut menjadi **Kubus Wireframe 3D melayang** di tengah kekosongan `#000000`; H1 memudar keluar; Prompt bar turun tepat di bawah kubus.
- **Fase C (Cube Cross-Net Unfold & Coral Particle Dissolution):** Kelima sisi kubus **membuka datar menjadi jaring salib** sementara kotak-kotak di dalamnya larut menjadi **partikel titik-titik koral hangat**, menampilkan ikon starburst menyala + judul tengah (`Jockey is now available in the Claude Connectors Directory`), dan kartu kanan bawah menyusut jadi pill kompak.

### Zona 02 — 3-Column Hairline Feature Stage (`01 · SEARCH`)
- Layar `#000000` terbagi 3 kolom vertikal oleh 2 garis hairline `1px rgba(255,255,255,0.10)`:
  - **Kiri (~30%):** Pill `01 · SEARCH` + H2 putih bertumpuk 3 baris (`Find any / moment / by meaning.`).
  - **Tengah (~40%):** Kubus 3D kembali menutup dalam pendar **partikel ungu/violet** di atas floating prompt bar (`+ Find every shot of the red car at night. ↑`).
  - **Kanan (~30%):** Deskripsi singkat `#A3A3A3` + eyebrow `SEARCH BY` + 7 chip border gelap (`Phrase`, `Image`, `Clip`, `Person`, `Place`, `Action`, `Object`).

### Zona 03 — Use Cases Intro & 3 Audiences (`#use-cases`, DARK `#000000`)
- **Intro:** Centered `USE CASES` pill + `64px` H2 (`Built for every layer of video intelligence.`) di atas 6 kolom perspektif kotak-kotak datar, dipisah hairline `1px rgba(255,255,255,0.10)`.
- **Pola Tetap 3 Audience (Split Asimetris 38% Kiri / 62% Kanan):**
  - Kiri: Eyebrow pill → H2 `48px` (`leading: 1.05`) → 2 baris deskripsi `#A3A3A3` → Primary White CTA `Get started ↗`.
  - Kanan Atas: Dark Showcase Frame (`#000000`, `rounded-[28px]`, `border: 1px solid rgba(255,255,255,0.10)`).
  - Kanan Bawah (sejajar tepat di bawah frame kanan): **2×2 Feature Grid** tanpa kotak (ikon outline putih `18px` + H3 `22px` putih + 2 baris `#A3A3A3`).
  - **3 Variasi Showcase Frame Kanan:**
    1. **Audience 1 (`MARKETING TEAMS`):** *Spotlight Trio* — 3 kartu vertikal `3:5` berdampingan (tengah paling besar & terang `~200×350px` `rounded-[18px]`, kiri & kanan lebih kecil & redup `~160×280px` `rounded-[16px]`), masing-masing memiliki floating pill di atas (`HIGH RETENTION` · `EDUCATIONAL` · `GOOD HOOK`), dan kartu tengah memiliki **AR White Corner-Bracket Box (`L`-corners)** + label putih solid **`MAKE UP · 95%`** (`9px`, `bg: #FFF`, `text: #000`, `rounded-[4px]`, `tracking: 0.12em`).
    2. **Audience 2 (`AI-NATIVE CREATORS`):** *Dark Assistant Mockup* — balasan teks + **3 kartu horizontal `16:9` (`rounded-[10px]`)** dengan glass timestamp badge bawah (`0:04–0:11`, `bg: rgba(0,0,0,0.40)`, `border: 0.5px solid rgba(255,255,255,0.10)`, `backdrop-blur-[1.5px]`, `9px`) + ikon aksi + starburst spinner + composer `#2C2C2A` (`rounded-[16px]`, `+`, `Sonnet 4.5 ⌄`, `↑`).
    3. **Audience 3 (`DEVELOPERS`):** *Code → 3 Tiles → JSON* — Atas: Python call (method pink `#FF69A0`, string orange `#FF7A3C`); Tengah: **3 kartu horizontal `16:9` (`rounded-[10px]`)** full-bleed tanpa overlay; Bawah: array JSON dengan angka confidence neon green **`#A6EF80`**.

### Zona 04 — Integration (`#integration`, LIGHT `#FFFFFF`, 2-Act Sticky Choreography)
- **Header:** Centered `INTEGRATION` pill + H2 `#1D1C1B` + deskripsi + tombol copy MCP (`h: 44px`, `rounded-[14px]`, `border: 1px solid #1D1C1B`).
- **Act 1 (Sticky Center Light Chat + Ambient Ghost Halo):**
  - Tengah: Kartu `#FAF9F7` `rounded-[24px]` (`~440px` lebar, bayangan lembut), header `Jockey ⌄ | Share`, bubble prompt `#F1EFEA`, teks balasan **serif**, carousel horizontal kartu `16:9` (`rounded-[14px]`, `~183px` lebar) + tombol panah bulat putih `>`, ikon aksi, starburst hitam, dan composer putih.
  - Sekelilingnya (fading in saat scroll): **7 fragmen data atmosferik ber-opasitas sangat halus (`rgba(0,0,0,0.20)` & `#A6EF80/50`)** — *Structure tree* (kiri atas), *mini thumbnail + stats* (kiri tengah), *2 row Connected badges* (kiri bawah-tengah), *2 tagged timeline rows* (kiri bawah), *Agent trace + 4 mini grayscale thumbnails* (kanan atas), *Brief structured tags* (kanan tengah), dan *Sentiment waveform area chart* (kanan bawah).
- **Act 2 (Morph → Light Python SDK Card):** Ambient collage memudar, latar dot-grid halus muncul, kartu tengah berubah menjadi **Light Code Card** (`#FAF9F7` outer `rounded-[24px]` → `#FFFFFF` inner `rounded-[16px]` + tombol Copy), diikuti header `API & SDK` + dual CTA di bawahnya.

### Zona 05 — The Models (`#models`, LIGHT `#FFFFFF`, 3-Act 3D WebGL Stage)
- **Intro:** Centered `THE MODELS` pill + H2 + subjudul di atas kubus wireframe 3D berputar.
- **Act 1 (`MARENGO`):** Copy kiri bawah (`MARENGO` pill + H2 + body); kanan 60% = **Kubus terbuka datar menjadi jaring salib 6-sisi** (grid 5×5 per sisi diisi tile).
- **Act 2 (`PEGASUS`):** Copy kiri berganti `PEGASUS`; jaring salib **miring ke belakang dalam perspektif 3D menjadi bidang lantai**, seluruh tile berubah menjadi **shader heatmap 3-warna (`#A6EF80` + `#FFCF9C` + `#FF8FBF`)**, dan **4 white callout pills bertangkai vertikal tipis** naik dari tile spesifik!
- **Act 3 (`JOCKEY`):** Copy kiri berganti `JOCKEY`; bidang lantai zoom menjadi hamparan tile penuh perspektif yang memudar lembut ke kabut putih di tepi bawah.

### Zona 06 — In Production / Testimonials (LIGHT `#FFFFFF`)
- Grid 3 kolom borderless tanpa avatar di atas `#FFFFFF`: glyph kutip pucat `“`, `blockquote` `24px` (`leading: 1.33`, `#1D1C1B`, `flex-1` agar baseline nama rata sejajar), dan nama + `Role · Company`.

### Zona 07 — Pricing / 3-Column Comparison Cards (LIGHT `#FFFFFF`)
- Header 2-kolom (H2 kiri, **sliding toggle pill `Monthly | Annual −17%`** kanan atas di `>=1025px`; di mobile pindah jadi inline `switch` di dalam kartu).
- **3 Kartu Tinggi Seragam (`grid-cols-3 gap-5`, `rounded-[32px]`, `p-8`):**
  - Kartu 1: `#FFFFFF`, `1px solid rgba(0,0,0,0.10)`, tombol outline.
  - Kartu 2: `#F1F2F4` (cool light gray), `1px solid rgba(0,0,0,0.10)`, tombol outline.
  - Kartu 3 (**`RECOMMENDED`**): `#FFFFFF` dengan **tri-color gradient border `1.5px`**: `linear-gradient(150deg, #a6ef80 0%, #ffcf9c 50%, #ff8fbf 100%)` + pill `RECOMMENDED` + tombol solid gelap full-width.

### Zona 08 — Connectors Directory Banner (LIGHT `#FFFFFF` → `#FAF9F7` inner card)
- Kartu lebar `rounded-[28px]` berlatar `#FAF9F7` (`1px solid rgba(0,0,0,0.06)`): kiri = pill, H2, deskripsi, tombol hitam `↗`; kanan = mockup jendela direktori putih dengan sidebar (`Skills / Connectors / Plugins`), search input, kartu highlight ber-badge `New` coral `#D97757`, dan fadeout halus di tepi kanan/bawah.

### Zona 09 — FAQ (`#faq`, DARK `#000000`)
- Flip keras ke `#000000`. Split 2 kolom: kiri = `FAQ` pill + `Common questions` H2; kanan (`~800px`) = 4 accordion eksklusif (*single-open*, item 1 terbuka default, `border-white/10`, ikon `+` berputar `45deg` menjadi `×`).

### Zona 10 — Pre-Footer CTA & Footer (DARK `#000000`)
- Latar belakang full-bleed animasi **edge-detected neon magenta/coral/peach** (`#FF69A0` → `#FF7A3C`) dengan **live CV tracking bounding boxes** putih tipis + label gelap (`HORSE · 93%`, `ID 02 · PERSON · 90%`).
- Overlay: Kiri = `64px` H2 + deskripsi + dual CTA (putih `Start building ↗` + outline `Talk to us`); Kanan = 4 kolom link; Bottom bar `border-t border-white/10` = brand + copyright kiri, sosial media kanan.

---

## BAB 6 — Inventaris Detail Seluruh Kotak Video & Overlay (Acuan Konversi ke Teks)

Ringkasan tepat 8 tipe kotak video di `jockey.stuudio.xyz` yang seluruhnya akan dikonversi menjadi **Kotak Teks / Kode / XAI** pada [rencana_implementasi.md](./rencana_implementasi.md):

| # | Lokasi Kotak Video | Rasio & Dimensi | Radius & Border | Overlay / Efek Khas |
|---|---|---|---|---|
| **V1** | Hero 3D Room Wall Tiles (~24 tile) | `~4:3` / `16:10` (3D perspective) | `12px`, `border-white/10` + bloom rim glow | Pendar `#A6EF80`/`#FFCF9C`/`#FF8FBF` + bergerak di grid 3D + larut jadi partikel |
| **V2** | Use Cases Intro (6 kolom perspektif) | `16:9` stacked perspective | `8px`, `border-white/10` | Receding depth fade ke `#000000` |
| **V3** | Use Case 1 Spotlight Trio (3 kartu) | Vertikal `3:5` (`200×350px` tengah, `160×280px` samping) | `18px` tengah, `16px` samping | Top floating pill (`EDUCATIONAL`) + **AR white L-corners + `#FFF` pill `9px` `MAKE UP · 95%`** |
| **V4** | Use Case 2 Dark Chat Strip (3 kartu) | Horizontal `16:9` (`~170×96px`) | `10px`, soft dark vignette | Bottom-center glass pill (`0:04–0:11`, `bg-black/40`, `border-white/10`, `blur 1.5px`, `9px`) |
| **V5** | Use Case 3 Developer API Strip (3 kartu) | Horizontal `16:9` (`~195×110px`) | `10px`, borderless | Bersih tanpa overlay, diapit kode Python atas & JSON hijau `#A6EF80` bawah |
| **V6** | Integration Light Chat Carousel (3 kartu) | Horizontal `16:9` (`~183px` lebar) | `14px` | Judul bold `12px` + subjudul `#6B6A60` di bawah kartu + tombol carousel bulat `>` |
| **V7** | Integration Ambient Ghost Mini-Clips (1 + 4) | Mini `16:9` (`~90×54px`) | `8px`, grayscale low-opacity | Play icon redup + bottom `0:00–0:18` pill `border-black/10` |
| **V8** | Models 3D Cube / Net / Heatmap Tiles + Footer | Square `1:1` / `4:3` tiles + Full-bleed Footer | `8px` pada 3D grid | Thermal heatmap `#A6EF80/#FFCF9C/#FF8FBF` + **4 rising stem callouts**; Footer **neon edge-detection + tracking boxes** |

---

## BAB 7 — Inventaris Lengkap Animasi, 3D WebGL, Scroll Choreography & Micro-Interaction

| ID | Efek / Animasi | Mekanisme Teknis di Jockey | Easing / Durasi |
|---|---|---|---|
| **J01** | **Smooth Inertial Scroll** | `Lenis` (auto-stop saat modal aktif; native touch di mobile) | Inertial damping |
| **J02** | **Hero 3D Room + Bloom + Pullback + Unfold** | `Three.js` + `UnrealBloomPass` + `maath` `damp3/dampQ` tersinkron progress scroll | Continuous 60fps |
| **J03** | **Auto-Cycling Typing Prompt** | Karakter mengetik & menghapus mulus di floating dark prompt bar Hero | ~55ms/char + jeda 1.8s |
| **J04** | **Conic Rim Glow (`--rim-angle`)** | `@property --rim-angle` berputar pelan pada tepi kartu `RESEARCH PREVIEW` & Connectors card | `6s–8s linear infinite` |
| **J05** | **Polarity-Aware Sticky Navbar** | `transition: background-color 500ms ease, color 500ms ease, border-color 500ms ease` | `500ms ease` |
| **J06** | **Button Micro-Press** | `transition: background-color, transform, border-color 150ms cubic-bezier(0,0,0.2,1); active:scale-[0.97]` | `150ms ease-out` |
| **J07** | **Full-Screen Demo Modal** | `opacity 0 → 1`, `bg-black/90 backdrop-blur-sm z-[110]`, `Escape` close + body overflow lock | `300ms ease-out` |
| **J08** | **Integration 2-Act Ambient Fade & Morph** | Sticky center card tetap diam sementara 7 fragmen ambient halo fade-in, lalu morph ke Light SDK card | Scroll-linked opacity/scale |
| **J09** | **Models 3-Act 3D Cube → Net → Tilted Heatmap** | Unfold jaring salib 6-sisi → tilt 3D plane + shader warna `#A6EF80/#FFCF9C/#FF8FBF` + 4 callout stems | Scroll-linked 60fps |
| **J10** | **Sliding Pricing Pill Toggle** | Indikator putih meluncur `translateX(0 ↔ 100%)` + angka `tabular-nums` berubah instan | `300ms ease-out` |
| **J11** | **Exclusive FAQ Accordion** | Single-open height transition + rotasi `+` `45deg → ×` | `250ms ease-out` |
| **J12** | **Footer Neon Tracking Canvas** | Garis edge-detected neon magenta/coral bergerak dengan live tracking boxes (`93%`, `90%`) | 60fps loop |

---

## BAB 8 — Spesifikasi Responsif Mobile (`390×844`) & Breakpoint

- **Breakpoint Utama Terverifikasi:** `sm: 640px`, `md: 768px`, `lg: 1024px`, **`min-[64.0625rem]` (`1025px`)** (khusus split toggle Pricing & pill desktop Hero).
- **Adaptasi Mobile (`390×844`):**
  1. **Navbar:** Link & tombol `Get started` mengecil menjadi ikon **hamburger 3-garis** di kanan (polaritas hitam/putih otomatis tetap aktif).
  2. **Hero:** Stack teks (`RESEARCH PREVIEW` → H1 → `Watch demo ↗`) berpindah **di atas** 3D room; prompt bar melayang di tengah grid vertikal; kartu kanan bawah menyusut menjadi **bottom dismissible notification pill** full-width dengan border coral-pink.
  3. **Use Cases:** Stack 1-kolom, deskripsi subtitle disingkat agar ritme padat; Trio 3 kartu vertikal menjadi **horizontal peek carousel** (kartu tengah ~70% lebar, 2 kartu samping mengintip); **2×2 Feature Grid berubah menjadi single-item carousel dengan tombol bulat `<` dan `>`**.
  4. **The Models:** Teks model (`MARENGO`/`PEGASUS`/`JOCKEY`) duduk rapi di atas garis tipis, kanvas 3D berada full-width di bawahnya.
  5. **Pricing:** Stack 1-kolom; toggle atas disembunyikan dan `role="switch"` muncul langsung di dalam kartu `Plus` & `Pro`.
  6. **Footer:** Pre-Footer CTA & 2 tombol bersebelahan duduk di atas **grid link 2×2**, diikuti bar copyright + sosial media rata kiri.
