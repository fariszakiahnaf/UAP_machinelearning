"""
Swiss Minimalist Academic Design System (derived via ui-ux-pro-max skill).

- Style: Minimalism & Swiss Style (Monochrome Black & White at rest)
- Active / Clicked Feature Palette: Academic Journal / Scholarly Publishing
  (--color-primary: #1E3A5F Scholarly Navy, --color-accent: #B45309 Citation Gold)
- Typography: Academic/Research pairing (Crimson Pro + Atkinson Hyperlegible + JetBrains Mono)
- Accessibility: WCAG 2.2 AA/AAA contrast (>= 7:1 body), 44px targets, visible focus rings,
  prefers-reduced-motion support, tabular-nums, non-color-only status indicators.
"""

from __future__ import annotations

PRESET_QUESTIONS = {
    "Pilih contoh pertanyaan...": {
        "title": "",
        "tags": "",
        "body": "",
        "hint": "",
    },
    "Contoh HQ — Pandas read_html ImportError (Kualitas Tinggi)": {
        "title": "Pandas read_html raises ImportError: html5lib not found despite installing html5lib",
        "tags": "python, pandas, html5lib, beautifulsoup4",
        "body": (
            "I am trying to extract a table of US states from a Wikipedia URL using Python Pandas:\n\n"
            "```python\n"
            "import pandas as pd\n"
            "import html5lib\n"
            "f_states = pd.read_html('https://en.wikipedia.org/wiki/List_of_U.S._states')\n"
            "```\n\n"
            "However, executing the snippet above raises the following traceback:\n"
            "ImportError: html5lib not found, please install it\n\n"
            "I already installed both `html5lib` and `beautifulsoup4` via pip in my virtual environment "
            "and restarted Jupyter kernel, yet `pd.read_html()` still fails. Why does Pandas not detect "
            "the installed parser package?"
        ),
        "hint": "Ciri HQ: judul spesifik, potongan kode minimal, traceback jelas, dan langkah perbaikan mandiri disebutkan.",
    },
    "Contoh LQ_EDIT — SQL Multi-Table Query (Perlu Perbaikan)": {
        "title": "How to get all the child records from different tables based on given parent ID in sql server",
        "tags": "sql, sql-server",
        "body": (
            "I am having 4 different tables like select * from System select * from Set select * from Item "
            "select * from Versions. Now for each system Id there will be n no.of Sets , and foe each set "
            "there qill be n no. of Items and for each item there will be n no.of Versions. "
            "So, Now when i give SystemId then i have to retrieve all the records from Set and Items of each set "
            "and Versions of each Items in single storedprocedure."
        ),
        "hint": "Ciri LQ_EDIT: masalah nyata, tetapi banyak typo, tanpa skema/contoh data, dan belum ada percobaan query JOIN.",
    },
    "Contoh LQ_CLOSE — Permintaan Tugas Tanpa Usaha (Berisiko Ditutup)": {
        "title": "Print list content in a given order pls help",
        "tags": "python, list, for-loop",
        "body": (
            "lt = ['7,777.7', '777.7', '77,777.7', '77.7']\n"
            "How can I proceed to print the list content like this ? urgent homework plz give me code"
        ),
        "hint": "Ciri LQ_CLOSE: terlalu singkat, tanpa aturan pengurutan atau percobaan kode, memakai frasa memohon tugas.",
    },
    "Kasus Menantang — React Native Fetch (DistilBERT Unggul vs Bi-LSTM)": {
        "title": "React Native Post Request via Fetch throws Network Request Failed",
        "tags": "javascript, android, react-native, fetch",
        "body": (
            "I came across the following error while developing an Android App with React Native using fetch:\n\n"
            "```javascript\n"
            "fetch('http://10.0.2.2:8000/api/submit', {\n"
            "  method: 'post',\n"
            "  body: JSON.stringify({ param: 'param', param1: 'param1' })\n"
            "}).then((response) => response.json())\n"
            "  .catch((error) => { console.warn(error); });\n"
            "```\n\n"
            "The app throws: TypeError: Network request failed. "
            "When I change the code to a GET request it works fine, and Postman also returns data correctly."
        ),
        "hint": "Sampel nyata Test Set (ID 34570193): Bi-LSTM keliru memprediksi LQ_EDIT, sedangkan DistilBERT tepat memprediksi HQ (96.8%).",
    },
}

# WCAG AA/AAA semantic tokens for prediction outcomes (non-color-only via explicit status code)
QUALITY_META = {
    "HQ": {
        "code": "GRADE A",
        "badge": "HQ · Berkualitas Tinggi",
        "short_id": "Berkualitas Tinggi",
        "color": "#166534",
        "bg": "#F0FDF4",
        "border": "#BBF7D0",
        "bar": "#166534",
        "summary": "Pertanyaan terstruktur, spesifik, memuat konteks teknis yang jelas, dan siap dijawab.",
    },
    "LQ_EDIT": {
        "code": "REVISI",
        "badge": "LQ_EDIT · Perlu Perbaikan",
        "short_id": "Perlu Perbaikan",
        "color": "#92400E",
        "bg": "#FFFBEB",
        "border": "#FDE68A",
        "bar": "#B45309",
        "summary": "Inti pertanyaan dapat dipahami, tetapi masih memerlukan penyuntingan struktur, kode, atau kejelasan detail.",
    },
    "LQ_CLOSE": {
        "code": "RISIKO TUTUP",
        "badge": "LQ_CLOSE · Berisiko Ditutup",
        "short_id": "Berisiko Ditutup",
        "color": "#991B1B",
        "bg": "#FEF2F2",
        "border": "#FECACA",
        "bar": "#B91C1C",
        "summary": "Pertanyaan terlalu umum, minim pesan error/kode reproduksi, atau belum menunjukkan usaha mandiri.",
    },
}

# Colorblind-safe Swiss Academic chart palette (Navy + Graphite + Citation Amber)
CHART_COLORS = {
    "bilstm": "#64748B",        # Slate graphite (paired with diagonal hatch pattern)
    "distilbert": "#0F172A",    # Deep academic ink black
    "primary_navy": "#1E3A5F",  # Scholarly Navy (active accent / positive LIME)
    "citation_gold": "#B45309", # Citation Amber (contrast accent / negative LIME)
    "muted_slate": "#94A3B8",
    "grid": "#E2E8F0",
}

CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:ital,wght@0,400;0,700;1,400&family=Crimson+Pro:ital,wght@0,500;0,600;0,700;1,500;1,600&family=JetBrains+Mono:wght@400;500;600&display=swap');

:root {
    /* Semantic Tokens — ui-ux-pro-max (Minimalism & Swiss + Academic Journal) */
    --color-background: #FFFFFF;
    --color-surface: #F8FAFC;
    --color-surface-ink: #0F172A;
    --color-foreground: #0F172A;
    --color-muted-foreground: #475569;
    --color-border: #CBD5E1;
    --color-border-subtle: #E2E8F0;

    /* Color-on-Click / Active Academic Accents (WCAG AAA contrast >= 7:1 on white) */
    --color-primary: #1E3A5F;
    --color-primary-hover: #152B47;
    --color-primary-tint: #EEF4FA;
    --color-on-primary: #FFFFFF;
    --color-accent: #B45309;
    --color-accent-tint: #FEF7EC;
    --color-destructive: #B91C1C;
    --color-ring: #1E3A5F;

    /* Typography Tokens */
    --font-heading: 'Crimson Pro', Georgia, serif;
    --font-body: 'Atkinson Hyperlegible', -apple-system, BlinkMacSystemFont, sans-serif;
    --font-mono: 'JetBrains Mono', monospace;

    /* 8px Spacing Scale */
    --space-1: 4px;
    --space-2: 8px;
    --space-3: 16px;
    --space-4: 24px;
    --space-5: 32px;
    --space-6: 48px;

    /* Shared Motion Tokens (150-240ms, zero layout-shift transforms) */
    --ease-standard: cubic-bezier(0.2, 0, 0, 1);
    --dur-fast: 160ms;
    --dur-med: 220ms;
}

html, body, [class*="css"] {
    font-family: var(--font-body);
    color: var(--color-foreground);
    font-size: 16px;
    line-height: 1.55;
    -webkit-font-smoothing: antialiased;
}

code, pre {
    font-family: var(--font-mono) !important;
}

.stApp {
    background-color: var(--color-background);
    color: var(--color-foreground);
}

/* Fixed Streamlit Cloud Header Clearance */
header[data-testid="stHeader"] {
    background: #FFFFFF !important;
    backdrop-filter: none !important;
    border-bottom: 1px solid var(--color-border-subtle);
}

.block-container,
div[data-testid="stMainBlockContainer"] {
    padding-top: 4.5rem !important;
    padding-bottom: var(--space-6);
    max-width: 1200px;
}

/* Accessible Heading Hierarchy & Balanced Wrapping */
.stApp h1, .stApp h2, .stApp h3 {
    font-family: var(--font-heading);
    color: var(--color-foreground);
    text-wrap: balance;
}

.stApp p, .stApp li, .stApp label {
    color: #334155;
    line-height: 1.6;
}

/* WCAG 2.2 AAA Visible Focus Ring on Every Interactive Control */
button:focus-visible,
a:focus-visible,
input:focus-visible,
textarea:focus-visible,
select:focus-visible,
summary:focus-visible,
[tabindex]:focus-visible {
    outline: 2px solid var(--color-ring) !important;
    outline-offset: 2px !important;
}

/* ==========================================================================
   TOP NAVIGATION BAR (Monochrome Default -> Scholarly Navy When Active/Clicked)
   ========================================================================== */
.top-brand-serif {
    font-family: var(--font-heading);
    font-size: 1.38rem;
    font-weight: 700;
    letter-spacing: 0.04em;
    color: var(--color-foreground);
    display: inline-flex;
    align-items: center;
    gap: var(--space-2);
    min-height: 44px;
}

.stButton > button {
    min-height: 44px !important;
    border-radius: 999px !important;
    font-family: var(--font-body) !important;
    font-weight: 700 !important;
    font-size: 0.875rem !important;
    cursor: pointer !important;
    touch-action: manipulation !important;
    box-shadow: none !important;
    transition: background-color var(--dur-fast) var(--ease-standard),
                border-color var(--dur-fast) var(--ease-standard),
                color var(--dur-fast) var(--ease-standard),
                box-shadow var(--dur-fast) var(--ease-standard) !important;
}

/* Resting Monochrome Buttons */
.stButton > button[kind="secondary"] {
    background-color: #FFFFFF !important;
    border: 1.5px solid var(--color-border) !important;
    color: var(--color-foreground) !important;
}

.stButton > button[kind="secondary"]:hover {
    background-color: var(--color-primary-tint) !important;
    border-color: var(--color-primary) !important;
    color: var(--color-primary) !important;
}

.stButton > button[kind="secondary"]:active {
    background-color: var(--color-primary) !important;
    border-color: var(--color-primary) !important;
    color: var(--color-on-primary) !important;
}

/* Active / Clicked Feature State (Scholarly Navy — 11.4:1 AAA contrast) */
.stButton > button[kind="primary"],
div[data-testid="stFormSubmitButton"] > button {
    min-height: 44px !important;
    background-color: var(--color-primary) !important;
    border: 1.5px solid var(--color-primary) !important;
    color: var(--color-on-primary) !important;
    border-radius: 999px !important;
    font-weight: 700 !important;
    padding: 0.5rem 1.25rem !important;
    box-shadow: 0 4px 14px rgba(30, 58, 95, 0.22) !important;
}

.stButton > button[kind="primary"]:hover,
div[data-testid="stFormSubmitButton"] > button:hover {
    background-color: var(--color-primary-hover) !important;
    border-color: var(--color-primary-hover) !important;
}

/* ==========================================================================
   FRAMED MONOCHROME SWISS ACADEMIC HERO STAGE (Fountain Pen & Ink Artwork)
   ========================================================================== */
.hero-stage {
    position: relative;
    border: 1.5px solid #0F172A;
    border-radius: 24px;
    overflow: hidden;
    background:
        radial-gradient(circle at 72% 45%, rgba(255, 255, 255, 0.10) 0%, rgba(15, 23, 42, 0) 58%),
        linear-gradient(135deg, #0D1117 0%, #161B22 55%, #0F141B 100%);
    padding: clamp(24px, 3vw, 40px) clamp(24px, 3.2vw, 44px);
    margin: var(--space-2) 0 var(--space-4) 0;
}

.hero-grid-v1 {
    position: absolute;
    top: 0;
    bottom: 0;
    left: 46%;
    width: 1px;
    background: rgba(255, 255, 255, 0.11);
    pointer-events: none;
}

.hero-grid-v2 {
    position: absolute;
    top: 0;
    bottom: 0;
    right: 17%;
    width: 1px;
    background: rgba(255, 255, 255, 0.08);
    pointer-events: none;
}

.hero-grid-h1 {
    position: absolute;
    left: 0;
    right: 0;
    top: 24%;
    height: 1px;
    background: rgba(255, 255, 255, 0.09);
    pointer-events: none;
}

.hero-inner-grid {
    position: relative;
    z-index: 2;
    display: grid;
    grid-template-columns: minmax(280px, 1.05fr) minmax(290px, 1fr);
    gap: clamp(20px, 3vw, 40px);
    align-items: center;
}

@media (max-width: 900px) {
    .hero-inner-grid {
        grid-template-columns: 1fr;
    }
    .hero-grid-v1, .hero-grid-v2 {
        display: none;
    }
}

.hero-kicker {
    font-family: var(--font-mono);
    font-size: 0.75rem;
    font-weight: 500;
    text-transform: uppercase;
    letter-spacing: 0.10em;
    color: #CBD5E1;
    margin-bottom: var(--space-3);
}

.hero-serif-display {
    font-family: var(--font-heading) !important;
    font-size: clamp(2.5rem, 5vw, 4.35rem);
    font-weight: 600;
    line-height: 0.94;
    letter-spacing: -0.02em;
    color: #FFFFFF !important;
    margin: 0 0 var(--space-3) 0;
}

.hero-serif-display .line-indent {
    display: block;
    padding-left: clamp(12px, 2.2vw, 36px);
}

.hero-serif-display em {
    font-style: italic;
    font-weight: 500;
    color: #E2E8F0;
}

.hero-lead {
    font-size: 1rem;
    line-height: 1.65;
    color: #E2E8F0 !important;
    max-width: 48ch;
    margin: 0;
}

/* Crosshair-Framed Pen Artwork (Reserved Aspect Ratio => CLS = 0) */
.artwork-frame-wrap {
    position: relative;
    border: 1px solid rgba(255, 255, 255, 0.45);
    background: #FFFFFF;
    transition: border-color var(--dur-med) var(--ease-standard);
}

.artwork-frame-wrap:hover {
    border-color: #93C5FD;
}

.artwork-frame-wrap img {
    display: block;
    width: 100%;
    height: auto;
    aspect-ratio: 16 / 10;
    object-fit: cover;
    filter: grayscale(100%) contrast(1.06);
    transition: filter var(--dur-med) var(--ease-standard);
}

.artwork-frame-wrap:hover img {
    filter: grayscale(20%) contrast(1.04);
}

.crosshair {
    position: absolute;
    width: 11px;
    height: 11px;
    pointer-events: none;
    z-index: 4;
}

.crosshair::before, .crosshair::after {
    content: "";
    position: absolute;
    background: #FFFFFF;
}

.crosshair::before { top: 5px; left: 0; width: 11px; height: 1px; }
.crosshair::after { left: 5px; top: 0; width: 1px; height: 11px; }

.ch-tl { top: -6px; left: -6px; }
.ch-tr { top: -6px; right: -6px; }
.ch-bl { bottom: -6px; left: -6px; }
.ch-br { bottom: -6px; right: -6px; }

.artwork-caption {
    position: absolute;
    bottom: 10px;
    left: 12px;
    background: rgba(15, 23, 42, 0.86);
    border: 1px solid rgba(255, 255, 255, 0.24);
    color: #FFFFFF;
    font-family: var(--font-mono);
    font-size: 0.72rem;
    padding: 4px 10px;
    border-radius: 999px;
}

/* Hero Footer Row + Monochrome Frosted Metric Cards (Tabular Nums) */
.hero-footer-row {
    position: relative;
    z-index: 2;
    display: grid;
    grid-template-columns: minmax(250px, 1fr) minmax(300px, 1.05fr);
    gap: var(--space-4);
    align-items: end;
    margin-top: var(--space-5);
    padding-top: var(--space-3);
    border-top: 1px solid rgba(255, 255, 255, 0.16);
}

@media (max-width: 900px) {
    .hero-footer-row {
        grid-template-columns: 1fr;
    }
}

.glass-stat-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(156px, 1fr));
    gap: var(--space-3);
    align-items: stretch;
}

.glass-stat-card {
    background: rgba(255, 255, 255, 0.08);
    border: 1px solid rgba(255, 255, 255, 0.22);
    border-radius: 14px;
    padding: var(--space-3);
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: var(--space-2);
    min-width: 0;
    transition: background-color var(--dur-med) var(--ease-standard),
                border-color var(--dur-med) var(--ease-standard);
}

.glass-stat-card:hover {
    background: rgba(30, 58, 95, 0.65);
    border-color: rgba(147, 197, 253, 0.70);
}

.glass-stat-val {
    font-family: var(--font-heading);
    font-style: italic;
    font-variant-numeric: tabular-nums;
    font-size: clamp(1.65rem, 2.4vw, 2.15rem);
    font-weight: 600;
    line-height: 1.05;
    color: #FFFFFF;
}

.glass-stat-foot {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: var(--space-2);
    font-size: 0.82rem;
    color: #E2E8F0;
}

/* ==========================================================================
   SECTION BAR & ADAPTIVE SWISS MONOCHROME CARDS (Color-on-Interact)
   ========================================================================== */
.section-bar {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    flex-wrap: wrap;
    gap: var(--space-2);
    border-bottom: 1.5px solid var(--color-border-subtle);
    padding-bottom: var(--space-2);
    margin: var(--space-5) 0 var(--space-3) 0;
}

.section-bar h2 {
    font-family: var(--font-heading) !important;
    font-size: clamp(1.38rem, 2vw, 1.75rem);
    font-weight: 700;
    color: var(--color-foreground) !important;
    margin: 0;
}

.section-bar span {
    font-size: 0.85rem;
    color: var(--color-muted-foreground);
}

.adaptive-mono-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    gap: var(--space-3);
    margin: var(--space-2) 0 var(--space-4) 0;
    align-items: stretch;
}

.mono-card {
    background: var(--color-surface);
    border: 1.5px solid var(--color-border-subtle);
    border-radius: 14px;
    padding: 18px 20px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: var(--space-2);
    min-width: 0;
    transition: background-color var(--dur-med) var(--ease-standard),
                border-color var(--dur-med) var(--ease-standard);
}

.mono-card:hover {
    background: var(--color-primary-tint);
    border-color: var(--color-primary);
}

.mono-card:hover .mc-val {
    color: var(--color-primary);
}

.mono-card-dark {
    background: var(--color-surface-ink);
    border-color: var(--color-surface-ink);
    color: #FFFFFF;
}

.mono-card-dark .mc-label { color: #CBD5E1; }
.mono-card-dark .mc-val { color: #FFFFFF; }
.mono-card-dark .mc-sub { color: #E2E8F0; }

.mono-card-dark:hover {
    background: var(--color-primary);
    border-color: var(--color-primary);
}

.mono-card-dark:hover .mc-val {
    color: #FDE68A;
}

.mc-label {
    font-family: var(--font-mono);
    font-size: 0.74rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: var(--color-muted-foreground);
}

.mc-val {
    font-family: var(--font-heading);
    font-style: italic;
    font-variant-numeric: tabular-nums;
    font-size: clamp(1.55rem, 2.2vw, 2rem);
    font-weight: 700;
    color: var(--color-foreground);
    line-height: 1.12;
    overflow-wrap: anywhere;
    transition: color var(--dur-fast) var(--ease-standard);
}

.mc-sub {
    font-size: 0.85rem;
    color: #334155;
    line-height: 1.5;
}

/* Verdict, Coach, & Case Grids */
.paper-verdict-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(290px, 1fr));
    gap: var(--space-3);
    margin: var(--space-2) 0 var(--space-4) 0;
    align-items: stretch;
}

.paper-verdict {
    border-radius: 16px;
    padding: 20px 22px;
    border: 1.5px solid var(--color-border);
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 10px;
    min-width: 0;
    color: var(--color-foreground);
}

.verdict-top {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: var(--space-2);
}

.verdict-model {
    font-family: var(--font-mono);
    font-size: 0.75rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: #334155;
}

.verdict-latency {
    font-family: var(--font-mono);
    font-variant-numeric: tabular-nums;
    font-size: 0.75rem;
    background: #FFFFFF;
    color: #334155;
    border: 1px solid var(--color-border);
    border-radius: 999px;
    padding: 2px 10px;
}

.verdict-badge {
    font-family: var(--font-heading);
    font-size: clamp(1.3rem, 1.8vw, 1.55rem);
    font-weight: 700;
    line-height: 1.2;
}

.progress-track {
    background: rgba(15, 23, 42, 0.12);
    border-radius: 999px;
    height: 8px;
    width: 100%;
    overflow: hidden;
}

.progress-fill {
    height: 100%;
    border-radius: 999px;
}

.coach-summary {
    background: var(--color-surface);
    border: 1.5px solid var(--color-border-subtle);
    border-radius: 16px;
    padding: 20px 22px;
    margin-bottom: var(--space-3);
    color: var(--color-foreground);
}

.coach-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
    gap: 12px;
    align-items: stretch;
}

.coach-tile {
    background: #FFFFFF;
    border: 1.5px solid var(--color-border-subtle);
    border-radius: 14px;
    padding: 16px 18px;
    display: flex;
    flex-direction: column;
    gap: 6px;
    min-width: 0;
    transition: border-color var(--dur-fast) var(--ease-standard),
                background-color var(--dur-fast) var(--ease-standard);
}

.coach-tile:hover {
    border-color: var(--color-primary);
    background: var(--color-primary-tint);
}

.coach-tile-head {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: var(--space-2);
}

.coach-tile-title {
    font-size: 0.9rem;
    font-weight: 700;
    color: var(--color-foreground);
}

.status-pill {
    font-family: var(--font-mono);
    font-variant-numeric: tabular-nums;
    font-size: 0.72rem;
    font-weight: 600;
    padding: 3px 9px;
    border-radius: 999px;
    white-space: nowrap;
}

.pill-pass { background: #DCFCE7; color: #166534; }
.pill-warn { background: #FEF3C7; color: #92400E; }
.pill-fail { background: #FEE2E2; color: #991B1B; }

.case-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
    gap: var(--space-3);
    align-items: stretch;
    margin-top: var(--space-2);
}

.case-tile {
    background: var(--color-surface);
    border: 1.5px solid var(--color-border-subtle);
    border-radius: 14px;
    padding: 18px 20px;
    display: flex;
    flex-direction: column;
    gap: 8px;
    min-width: 0;
    transition: border-color var(--dur-fast) var(--ease-standard),
                background-color var(--dur-fast) var(--ease-standard);
}

.case-tile:hover {
    border-color: var(--color-primary);
    background: var(--color-primary-tint);
}

.mono-callout {
    background: var(--color-surface);
    border: 1px solid var(--color-border);
    border-left: 4px solid var(--color-foreground);
    border-radius: 10px;
    padding: 14px 18px;
    font-size: 0.92rem;
    color: #1E293B;
    line-height: 1.6;
    margin: var(--space-2) 0 var(--space-3) 0;
}

.error-alert-box {
    background: #FEF2F2;
    border: 1.5px solid #FECACA;
    border-left: 4px solid #B91C1C;
    border-radius: 10px;
    padding: 14px 18px;
    color: #7F1D1D;
    font-size: 0.92rem;
    margin-bottom: var(--space-3);
}

/* ==========================================================================
   INTERACTIVE STREAMLIT WIDGETS (Monochrome -> Scholarly Navy on Click/Focus)
   ========================================================================== */
div[data-testid="stForm"] {
    background: var(--color-surface);
    border: 1.5px solid var(--color-border-subtle);
    border-radius: 18px;
    padding: 22px 24px;
}

div[data-testid="stForm"] input,
div[data-testid="stForm"] textarea {
    background-color: #FFFFFF !important;
    color: var(--color-foreground) !important;
    border: 1.5px solid var(--color-border) !important;
    border-radius: 10px !important;
    font-size: 0.95rem !important;
    transition: border-color var(--dur-fast) var(--ease-standard),
                box-shadow var(--dur-fast) var(--ease-standard) !important;
}

div[data-testid="stForm"] input:focus,
div[data-testid="stForm"] textarea:focus {
    border-color: var(--color-primary) !important;
    box-shadow: 0 0 0 3px rgba(30, 58, 95, 0.16) !important;
}

/* Radio Pills: Monochrome at rest -> Scholarly Navy when selected */
div[role="radiogroup"] {
    gap: 8px !important;
}

div[role="radiogroup"] label[data-baseweb="radio"] {
    min-height: 44px;
    background: #FFFFFF;
    border: 1.5px solid var(--color-border);
    border-radius: 999px;
    padding: 6px 14px;
    cursor: pointer;
    transition: background-color var(--dur-fast) var(--ease-standard),
                border-color var(--dur-fast) var(--ease-standard);
}

div[role="radiogroup"] label[data-baseweb="radio"]:hover {
    border-color: var(--color-primary);
    background: var(--color-primary-tint);
}

div[role="radiogroup"] label[data-baseweb="radio"]:has(input:checked) {
    background: var(--color-primary) !important;
    border-color: var(--color-primary) !important;
}

div[role="radiogroup"] label[data-baseweb="radio"]:has(input:checked) p {
    color: #FFFFFF !important;
    font-weight: 700 !important;
}

/* Expanders: Monochrome closed -> Scholarly Navy when clicked open */
div[data-testid="stExpander"] {
    background: #FFFFFF;
    border: 1.5px solid var(--color-border-subtle) !important;
    border-radius: 14px !important;
    transition: border-color var(--dur-fast) var(--ease-standard),
                box-shadow var(--dur-fast) var(--ease-standard);
}

div[data-testid="stExpander"] summary {
    min-height: 44px;
    cursor: pointer;
}

div[data-testid="stExpander"]:has(details[open]) {
    border-color: var(--color-primary) !important;
    box-shadow: 0 6px 20px rgba(30, 58, 95, 0.08);
}

div[data-testid="stExpander"]:has(details[open]) summary p {
    color: var(--color-primary) !important;
    font-weight: 700 !important;
}

/* Sidebar */
div[data-testid="stSidebar"] {
    background: var(--color-surface);
    border-right: 1px solid var(--color-border-subtle);
}

.sb-status-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: var(--space-2);
    background: #FFFFFF;
    border: 1px solid var(--color-border);
    border-radius: 10px;
    padding: 10px 12px;
    margin-bottom: var(--space-2);
    font-size: 0.84rem;
    color: var(--color-foreground);
}

.sb-dot {
    display: inline-block;
    width: 8px;
    height: 8px;
    border-radius: 50%;
    margin-right: 6px;
}

/* WCAG Reduced Motion Compliance */
@media (prefers-reduced-motion: reduce) {
    *, *::before, *::after {
        animation-duration: 0.01ms !important;
        animation-iteration-count: 1 !important;
        transition-duration: 0.01ms !important;
        scroll-behavior: auto !important;
    }
}
</style>
"""
