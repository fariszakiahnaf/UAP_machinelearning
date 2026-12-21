"""
Light-Mode Swiss Editorial Academic Studio Design System (ui-ux-pro-max).

Directly implements the skill's verified output:
- Pattern: Feature-Rich Showcase (Hero > 4-Column Numbered Swiss Feature Grid > 3-Tier Quality Guide > Model Showcase > CTA)
- Style: Minimalism & Swiss Style — Light Mode (Avoid: Dark modes), crisp 1px architectural hairline grids
- Monochrome Black & White resting state -> Academic Journal colors on click/active
  (--color-primary: #1E3A5F Scholarly Navy, --color-accent: #B45309 Citation Amber)
- Typography: Academic/Research (Crimson Pro + Atkinson Hyperlegible + JetBrains Mono, tabular-nums)
- Accessibility: WCAG 2.2 AA/AAA contrast, 44px targets, visible focus rings, reduced-motion support.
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

CHART_COLORS = {
    "bilstm": "#64748B",
    "distilbert": "#0F172A",
    "primary_navy": "#1E3A5F",
    "citation_gold": "#B45309",
    "muted_slate": "#94A3B8",
    "grid": "#E2E8F0",
}

CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:ital,wght@0,400;0,700;1,400&family=Crimson+Pro:ital,wght@0,500;0,600;0,700;1,500;1,600&family=JetBrains+Mono:wght@400;500;600&display=swap');

:root {
    --color-paper: #FBFBF9;
    --color-surface: #FFFFFF;
    --color-subtle: #F3F4F6;
    --color-ink: #0F172A;
    --color-ink-2: #334155;
    --color-muted: #475569;
    --color-rule: #0F172A;
    --color-border: #D5DBE3;
    --color-border-soft: #E5E7EB;

    /* Color-on-Click / Active Academic Accents */
    --color-primary: #1E3A5F;
    --color-primary-hover: #142945;
    --color-primary-tint: #EEF4FA;
    --color-accent: #B45309;
    --color-accent-tint: #FEF7EC;

    --font-heading: 'Crimson Pro', Georgia, serif;
    --font-body: 'Atkinson Hyperlegible', -apple-system, BlinkMacSystemFont, sans-serif;
    --font-mono: 'JetBrains Mono', monospace;

    --ease: cubic-bezier(0.2, 0, 0, 1);
    --dur: 180ms;
}

html, body, [class*="css"] {
    font-family: var(--font-body);
    color: var(--color-ink);
    font-size: 16px;
    line-height: 1.55;
    -webkit-font-smoothing: antialiased;
}

code, pre {
    font-family: var(--font-mono) !important;
}

/* Crisp Editorial Paper Canvas (Light Mode per ui-ux-pro-max Minimalism & Swiss Style) */
.stApp {
    background-color: var(--color-paper);
    color: var(--color-ink);
}

header[data-testid="stHeader"] {
    background: #FBFBF9 !important;
    backdrop-filter: none !important;
    border-bottom: 1px solid var(--color-border-soft);
}

.block-container,
div[data-testid="stMainBlockContainer"] {
    padding-top: 4.4rem !important;
    padding-bottom: 3.5rem;
    max-width: 1220px;
}

.stApp h1, .stApp h2, .stApp h3 {
    font-family: var(--font-heading);
    color: var(--color-ink);
    text-wrap: balance;
}

.stApp p, .stApp li, .stApp label {
    color: var(--color-ink-2);
}

button:focus-visible,
a:focus-visible,
input:focus-visible,
textarea:focus-visible,
select:focus-visible,
summary:focus-visible {
    outline: 2px solid var(--color-primary) !important;
    outline-offset: 2px !important;
}

/* ==========================================================================
   SWISS EDITORIAL MASTHEAD NAVBAR (Monochrome Tabs -> Colored When Clicked)
   ========================================================================== */
.masthead-rule {
    border-top: 2px solid var(--color-ink);
    border-bottom: 1px solid var(--color-border);
    padding: 6px 0;
    margin-bottom: 20px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 8px;
    font-family: var(--font-mono);
    font-size: 0.72rem;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--color-muted);
}

.brand-mark {
    font-family: var(--font-heading);
    font-size: 1.55rem;
    font-weight: 700;
    letter-spacing: 0.03em;
    color: var(--color-ink);
    display: inline-flex;
    align-items: center;
    gap: 8px;
    min-height: 44px;
}

/* Sharp Architectural Swiss Buttons (Square/Subtle 6px radius — distinct from generic pills!) */
.stButton > button {
    min-height: 44px !important;
    border-radius: 6px !important;
    font-family: var(--font-body) !important;
    font-weight: 700 !important;
    font-size: 0.86rem !important;
    letter-spacing: 0.01em !important;
    cursor: pointer !important;
    touch-action: manipulation !important;
    box-shadow: none !important;
    transition: background-color var(--dur) var(--ease),
                border-color var(--dur) var(--ease),
                color var(--dur) var(--ease) !important;
}

/* Resting Monochrome Black & White */
.stButton > button[kind="secondary"] {
    background-color: #FFFFFF !important;
    border: 1.5px solid var(--color-ink) !important;
    color: var(--color-ink) !important;
}

.stButton > button[kind="secondary"]:hover {
    background-color: var(--color-primary-tint) !important;
    border-color: var(--color-primary) !important;
    color: var(--color-primary) !important;
}

.stButton > button[kind="secondary"]:active {
    background-color: var(--color-primary) !important;
    border-color: var(--color-primary) !important;
    color: #FFFFFF !important;
}

/* Active / Clicked Feature State -> Scholarly Navy */
.stButton > button[kind="primary"],
div[data-testid="stFormSubmitButton"] > button {
    min-height: 44px !important;
    background-color: var(--color-primary) !important;
    border: 1.5px solid var(--color-primary) !important;
    color: #FFFFFF !important;
    border-radius: 6px !important;
    font-weight: 700 !important;
    padding: 0.5rem 1.25rem !important;
}

.stButton > button[kind="primary"]:hover,
div[data-testid="stFormSubmitButton"] > button:hover {
    background-color: var(--color-primary-hover) !important;
    border-color: var(--color-primary-hover) !important;
}

/* ==========================================================================
   LIGHT-MODE SWISS ACADEMIC HERO (Bright Paper + Framed Fountain Pen Gallery)
   ========================================================================== */
.swiss-hero {
    display: grid;
    grid-template-columns: minmax(300px, 1.15fr) minmax(300px, 0.95fr);
    gap: clamp(24px, 3.5vw, 48px);
    align-items: center;
    background: var(--color-surface);
    border: 1.5px solid var(--color-ink);
    padding: clamp(24px, 3.2vw, 44px);
    margin: 8px 0 24px 0;
}

@media (max-width: 900px) {
    .swiss-hero {
        grid-template-columns: 1fr;
    }
}

.swiss-eyebrow {
    display: inline-block;
    font-family: var(--font-mono);
    font-size: 0.74rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.09em;
    color: var(--color-ink);
    border: 1px solid var(--color-ink);
    padding: 3px 10px;
    margin-bottom: 16px;
}

.swiss-hero-title {
    font-family: var(--font-heading) !important;
    font-size: clamp(2.15rem, 3.9vw, 3.35rem);
    font-weight: 700;
    line-height: 1.04;
    letter-spacing: -0.02em;
    color: var(--color-ink) !important;
    margin: 0 0 16px 0;
}

.swiss-hero-title em {
    font-style: italic;
    font-weight: 600;
    text-decoration: underline;
    text-decoration-thickness: 2px;
    text-underline-offset: 5px;
}

.swiss-hero-lead {
    font-size: 1.02rem;
    line-height: 1.65;
    color: var(--color-ink-2);
    max-width: 56ch;
    margin: 0 0 22px 0;
}

.swiss-meta-strip {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    border-top: 1.5px solid var(--color-ink);
    padding-top: 14px;
    gap: 12px;
}

@media (max-width: 540px) {
    .swiss-meta-strip {
        grid-template-columns: 1fr;
    }
}

.swiss-meta-val {
    font-family: var(--font-heading);
    font-variant-numeric: tabular-nums;
    font-size: 1.55rem;
    font-weight: 700;
    line-height: 1.1;
    color: var(--color-ink);
}

.swiss-meta-lbl {
    font-family: var(--font-mono);
    font-size: 0.72rem;
    color: var(--color-muted);
    margin-top: 2px;
}

/* Gallery Mat Frame for Monochrome Fountain Pen & Ink Strokes */
.pen-gallery-frame {
    background: var(--color-paper);
    border: 1.5px solid var(--color-ink);
    padding: 14px;
    transition: border-color var(--dur) var(--ease), background-color var(--dur) var(--ease);
}

.pen-gallery-frame:hover {
    border-color: var(--color-primary);
    background: var(--color-primary-tint);
}

.pen-gallery-img-wrap {
    position: relative;
    border: 1px solid var(--color-border);
    overflow: hidden;
    background: #FFFFFF;
}

.pen-gallery-img-wrap img {
    display: block;
    width: 100%;
    height: auto;
    aspect-ratio: 16 / 10;
    object-fit: cover;
    filter: grayscale(100%) contrast(1.08);
    transition: filter 240ms var(--ease);
}

.pen-gallery-frame:hover .pen-gallery-img-wrap img {
    filter: grayscale(0%) contrast(1.04);
}

.pen-gallery-caption {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
    margin-top: 10px;
    padding-top: 8px;
    border-top: 1px solid var(--color-border);
    font-family: var(--font-mono);
    font-size: 0.72rem;
    color: var(--color-muted);
}

/* ==========================================================================
   SWISS 4-COLUMN FEATURE GRID (ui-ux-pro-max Feature-Rich Showcase Pattern)
   ========================================================================== */
.swiss-feature-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(230px, 1fr));
    border-top: 1.5px solid var(--color-ink);
    border-left: 1.5px solid var(--color-ink);
    margin: 16px 0 28px 0;
}

.swiss-feature-cell {
    background: var(--color-surface);
    border-right: 1.5px solid var(--color-ink);
    border-bottom: 1.5px solid var(--color-ink);
    padding: 20px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 10px;
    transition: background-color var(--dur) var(--ease);
}

.swiss-feature-cell:hover {
    background: var(--color-primary-tint);
}

.swiss-feature-cell:hover .sf-num {
    color: var(--color-accent);
}

.swiss-feature-cell:hover .sf-title {
    color: var(--color-primary);
}

.sf-num {
    font-family: var(--font-mono);
    font-size: 0.76rem;
    font-weight: 600;
    color: var(--color-muted);
    letter-spacing: 0.06em;
    transition: color var(--dur) var(--ease);
}

.sf-title {
    font-family: var(--font-heading);
    font-size: 1.28rem;
    font-weight: 700;
    line-height: 1.2;
    color: var(--color-ink);
    transition: color var(--dur) var(--ease);
}

.sf-desc {
    font-size: 0.87rem;
    color: var(--color-ink-2);
    line-height: 1.55;
}

.sf-foot {
    font-family: var(--font-mono);
    font-size: 0.74rem;
    font-weight: 600;
    color: var(--color-ink);
    padding-top: 8px;
    border-top: 1px solid var(--color-border-soft);
}

/* ==========================================================================
   3-TIER QUALITY GUIDE CARDS (Monochrome at Rest -> Semantic Color on Hover)
   ========================================================================== */
.tier-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
    gap: 16px;
    margin: 12px 0 28px 0;
    align-items: stretch;
}

.tier-card {
    background: var(--color-surface);
    border: 1.5px solid var(--color-ink);
    padding: 20px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 10px;
    transition: background-color var(--dur) var(--ease), border-color var(--dur) var(--ease);
}

.tier-card-hq:hover { background: #F0FDF4; border-color: #166534; }
.tier-card-edit:hover { background: #FFFBEB; border-color: #B45309; }
.tier-card-close:hover { background: #FEF2F2; border-color: #B91C1C; }

.tier-tag {
    display: inline-block;
    font-family: var(--font-mono);
    font-size: 0.72rem;
    font-weight: 600;
    padding: 2px 8px;
    border: 1px solid var(--color-ink);
    color: var(--color-ink);
}

.tier-title {
    font-family: var(--font-heading);
    font-size: 1.32rem;
    font-weight: 700;
    color: var(--color-ink);
}

.tier-example {
    font-family: var(--font-mono);
    font-size: 0.78rem;
    background: var(--color-paper);
    border-left: 2px solid var(--color-ink);
    padding: 8px 10px;
    color: var(--color-ink-2);
    line-height: 1.45;
}

/* ==========================================================================
   SECTION HEADER & SHARED SWISS CARDS (Benchmark, Dataset, Analyzer, XAI)
   ========================================================================== */
.section-bar {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    flex-wrap: wrap;
    gap: 8px;
    border-bottom: 2px solid var(--color-ink);
    padding-bottom: 8px;
    margin: 32px 0 16px 0;
}

.section-bar h2 {
    font-family: var(--font-heading) !important;
    font-size: clamp(1.4rem, 2vw, 1.8rem);
    font-weight: 700;
    color: var(--color-ink) !important;
    margin: 0;
}

.section-bar span {
    font-family: var(--font-mono);
    font-size: 0.76rem;
    color: var(--color-muted);
}

.adaptive-mono-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    gap: 16px;
    margin: 8px 0 24px 0;
    align-items: stretch;
}

.mono-card {
    background: var(--color-surface);
    border: 1.5px solid var(--color-ink);
    padding: 18px 20px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 8px;
    min-width: 0;
    transition: background-color var(--dur) var(--ease), border-color var(--dur) var(--ease);
}

.mono-card:hover {
    background: var(--color-primary-tint);
    border-color: var(--color-primary);
}

.mono-card:hover .mc-val {
    color: var(--color-primary);
}

.mono-card-inverted {
    background: var(--color-ink);
    border-color: var(--color-ink);
    color: #FFFFFF;
}

.mono-card-inverted .mc-label { color: #CBD5E1; }
.mono-card-inverted .mc-val { color: #FFFFFF; }
.mono-card-inverted .mc-sub { color: #E2E8F0; }

.mono-card-inverted:hover {
    background: var(--color-primary);
    border-color: var(--color-primary);
}

.mono-card-inverted:hover .mc-val {
    color: #FDE68A;
}

.mc-label {
    font-family: var(--font-mono);
    font-size: 0.72rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--color-muted);
}

.mc-val {
    font-family: var(--font-heading);
    font-variant-numeric: tabular-nums;
    font-size: clamp(1.6rem, 2.2vw, 2.05rem);
    font-weight: 700;
    color: var(--color-ink);
    line-height: 1.1;
    overflow-wrap: anywhere;
    transition: color var(--dur) var(--ease);
}

.mc-sub {
    font-size: 0.85rem;
    color: var(--color-ink-2);
    line-height: 1.5;
}

/* Verdict, Coach, & Error Analysis Cards */
.paper-verdict-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
    gap: 16px;
    margin: 8px 0 20px 0;
    align-items: stretch;
}

.paper-verdict {
    padding: 20px 22px;
    border: 1.5px solid var(--color-ink);
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 10px;
    min-width: 0;
}

.verdict-top {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 8px;
}

.verdict-model {
    font-family: var(--font-mono);
    font-size: 0.74rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: var(--color-ink-2);
}

.verdict-latency {
    font-family: var(--font-mono);
    font-variant-numeric: tabular-nums;
    font-size: 0.74rem;
    background: #FFFFFF;
    color: var(--color-ink);
    border: 1px solid var(--color-border);
    padding: 2px 8px;
}

.verdict-badge {
    font-family: var(--font-heading);
    font-size: clamp(1.3rem, 1.8vw, 1.55rem);
    font-weight: 700;
    line-height: 1.2;
}

.progress-track {
    background: rgba(15, 23, 42, 0.12);
    height: 7px;
    width: 100%;
    overflow: hidden;
}

.progress-fill {
    height: 100%;
}

.coach-summary {
    background: var(--color-surface);
    border: 1.5px solid var(--color-ink);
    padding: 18px 20px;
    margin-bottom: 14px;
}

.coach-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 12px;
    align-items: stretch;
}

.coach-tile {
    background: var(--color-surface);
    border: 1px solid var(--color-border);
    padding: 15px 16px;
    display: flex;
    flex-direction: column;
    gap: 6px;
    min-width: 0;
    transition: border-color var(--dur) var(--ease), background-color var(--dur) var(--ease);
}

.coach-tile:hover {
    border-color: var(--color-primary);
    background: var(--color-primary-tint);
}

.coach-tile-head {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
}

.coach-tile-title {
    font-size: 0.9rem;
    font-weight: 700;
    color: var(--color-ink);
}

.status-pill {
    font-family: var(--font-mono);
    font-variant-numeric: tabular-nums;
    font-size: 0.71rem;
    font-weight: 600;
    padding: 2px 8px;
    white-space: nowrap;
}

.pill-pass { background: #DCFCE7; color: #166534; }
.pill-warn { background: #FEF3C7; color: #92400E; }
.pill-fail { background: #FEE2E2; color: #991B1B; }

.case-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
    gap: 16px;
    align-items: stretch;
    margin-top: 10px;
}

.case-tile {
    background: var(--color-surface);
    border: 1px solid var(--color-border);
    border-top: 2px solid var(--color-ink);
    padding: 16px 18px;
    display: flex;
    flex-direction: column;
    gap: 8px;
    min-width: 0;
    transition: border-color var(--dur) var(--ease), background-color var(--dur) var(--ease);
}

.case-tile:hover {
    border-color: var(--color-primary);
    background: var(--color-primary-tint);
}

.mono-callout {
    background: var(--color-surface);
    border: 1px solid var(--color-border);
    border-left: 4px solid var(--color-ink);
    padding: 13px 16px;
    font-size: 0.9rem;
    color: var(--color-ink-2);
    line-height: 1.6;
    margin: 8px 0 16px 0;
}

.error-alert-box {
    background: #FEF2F2;
    border: 1.5px solid #FECACA;
    border-left: 4px solid #B91C1C;
    padding: 14px 18px;
    color: #7F1D1D;
    font-size: 0.92rem;
    margin-bottom: 16px;
}

/* ==========================================================================
   INTERACTIVE STREAMLIT WIDGETS (Monochrome at Rest -> Scholarly Navy Active)
   ========================================================================== */
div[data-testid="stForm"] {
    background: var(--color-surface);
    border: 1.5px solid var(--color-ink);
    border-radius: 4px;
    padding: 20px 22px;
}

div[data-testid="stForm"] input,
div[data-testid="stForm"] textarea {
    background-color: var(--color-paper) !important;
    color: var(--color-ink) !important;
    border: 1.5px solid var(--color-border) !important;
    border-radius: 4px !important;
    font-size: 0.94rem !important;
    transition: border-color var(--dur) var(--ease), box-shadow var(--dur) var(--ease) !important;
}

div[data-testid="stForm"] input:focus,
div[data-testid="stForm"] textarea:focus {
    background-color: #FFFFFF !important;
    border-color: var(--color-primary) !important;
    box-shadow: 0 0 0 3px rgba(30, 58, 95, 0.16) !important;
}

div[role="radiogroup"] {
    gap: 8px !important;
}

div[role="radiogroup"] label[data-baseweb="radio"] {
    min-height: 44px;
    background: #FFFFFF;
    border: 1.5px solid var(--color-ink);
    border-radius: 4px;
    padding: 6px 14px;
    cursor: pointer;
    transition: background-color var(--dur) var(--ease), border-color var(--dur) var(--ease);
}

div[role="radiogroup"] label[data-baseweb="radio"]:hover {
    background: var(--color-primary-tint);
    border-color: var(--color-primary);
}

div[role="radiogroup"] label[data-baseweb="radio"]:has(input:checked) {
    background: var(--color-primary) !important;
    border-color: var(--color-primary) !important;
}

div[role="radiogroup"] label[data-baseweb="radio"]:has(input:checked) p {
    color: #FFFFFF !important;
    font-weight: 700 !important;
}

div[data-testid="stExpander"] {
    background: var(--color-surface);
    border: 1.5px solid var(--color-border) !important;
    border-radius: 4px !important;
    transition: border-color var(--dur) var(--ease);
}

div[data-testid="stExpander"] summary {
    min-height: 44px;
    cursor: pointer;
}

div[data-testid="stExpander"]:has(details[open]) {
    border-color: var(--color-primary) !important;
}

div[data-testid="stExpander"]:has(details[open]) summary p {
    color: var(--color-primary) !important;
    font-weight: 700 !important;
}

div[data-testid="stSidebar"] {
    background: var(--color-surface);
    border-right: 1.5px solid var(--color-ink);
}

.sb-status-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
    background: var(--color-paper);
    border: 1px solid var(--color-border);
    padding: 10px 12px;
    margin-bottom: 8px;
    font-size: 0.84rem;
    color: var(--color-ink);
}

.sb-dot {
    display: inline-block;
    width: 8px;
    height: 8px;
    border-radius: 50%;
    margin-right: 6px;
}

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
