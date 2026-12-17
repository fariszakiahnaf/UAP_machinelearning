"""Slate-blue atmospheric editorial design system matching the framed crosshair reference (zero neon)."""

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

# Restrained coastal slate + warm ochre + botanical sage semantic palette (ZERO neon)
QUALITY_META = {
    "HQ": {
        "badge": "HQ · Berkualitas Tinggi",
        "short_id": "Berkualitas Tinggi",
        "color": "#1E513B",
        "bg": "#EFF6F2",
        "border": "#C9DFD2",
        "bar": "#346F52",
        "summary": "Pertanyaan terstruktur, spesifik, memuat konteks teknis yang jelas, dan siap dijawab.",
    },
    "LQ_EDIT": {
        "badge": "LQ_EDIT · Perlu Perbaikan",
        "short_id": "Perlu Perbaikan",
        "color": "#7D521B",
        "bg": "#FBF6EC",
        "border": "#E8D7B8",
        "bar": "#B88438",
        "summary": "Inti pertanyaan dapat dipahami, tetapi masih memerlukan penyuntingan struktur, kode, atau kejelasan detail.",
    },
    "LQ_CLOSE": {
        "badge": "LQ_CLOSE · Berisiko Ditutup",
        "short_id": "Berisiko Ditutup",
        "color": "#80332F",
        "bg": "#FBF2F1",
        "border": "#E5C6C3",
        "bar": "#B04E49",
        "summary": "Pertanyaan terlalu umum, minim pesan error/kode reproduksi, atau belum menunjukkan usaha mandiri.",
    },
}

CHART_COLORS = {
    "bilstm": "#5C8396",       # Coastal dusty slate-blue
    "distilbert": "#2E5B6B",   # Deep petrol slate
    "ochre": "#C99A45",        # Warm academic ochre-gold
    "sage": "#346F52",         # Muted botanical sage
    "brick": "#B04E49",        # Muted terracotta
    "ink": "#1C2D36",
    "grid": "#E7ECEF",
}

CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,500;0,9..144,600;0,9..144,700;1,9..144,500;1,9..144,600&family=Plus+Jakarta+Sans:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap');

:root {
    --slate-deep: #365A69;
    --slate-mid: #4B798C;
    --slate-soft: #6392A3;
    --ochre-gold: #E4C35C;
    --ochre-hover: #D4B248;
    --ochre-glow: rgba(212, 165, 68, 0.50);
    --paper: #F7F9FA;
    --surface: #FFFFFF;
    --ink-dark: #182830;
    --ink-mid: #475B66;
    --ink-muted: #6A7E8A;
    --hairline-light: rgba(255, 255, 255, 0.24);
    --hairline-frame: rgba(255, 255, 255, 0.72);
    --hairline-dark: #DCE4E8;
}

html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
}

code, pre {
    font-family: 'JetBrains Mono', monospace !important;
}

/* Outer atmospheric muted slate-teal canvas */
.stApp {
    background: linear-gradient(180deg, #365A69 0%, #315260 100%);
    color: #F4F8FA;
}

header[data-testid="stHeader"] {
    background: #365A69 !important;
    backdrop-filter: none !important;
    border-bottom: 1px solid rgba(255, 255, 255, 0.10);
}

.block-container,
div[data-testid="stMainBlockContainer"] {
    padding-top: 4.5rem !important;
    padding-bottom: 3rem;
    max-width: 1220px;
}

/* Make Markdown headings & text legible on slate backdrop */
.stApp h1, .stApp h2, .stApp h3, .stApp h4 {
    color: #F8FAFC;
}

.stApp p, .stApp li, .stApp label {
    color: #E6EFF3;
}

/* ==========================================================================
   TOP NAVIGATION BAR (Clean editorial links + outlined pill CTA)
   ========================================================================== */
.top-brand-serif {
    font-family: 'Fraunces', Georgia, serif;
    font-size: 1.18rem;
    font-weight: 600;
    letter-spacing: 0.04em;
    color: #FFFFFF;
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
    padding: 0.35rem 0.1rem;
}

.top-brand-dot {
    width: 9px;
    height: 9px;
    border-radius: 50%;
    background: var(--ochre-gold);
    display: inline-block;
}

/* Streamlit Buttons harmonized to the reference (Warm Butter-Gold Pill & Translucent Glass Outlined Pill) */
.stButton > button {
    border-radius: 999px !important;
    font-weight: 600 !important;
    font-size: 0.84rem !important;
    transition: all 0.16s ease !important;
    box-shadow: none !important;
}

.stButton > button[kind="primary"],
div[data-testid="stFormSubmitButton"] > button {
    background-color: var(--ochre-gold) !important;
    border: 1px solid var(--ochre-gold) !important;
    color: #1A2B34 !important;
    border-radius: 999px !important;
    font-weight: 700 !important;
    padding: 0.52rem 1.25rem !important;
}

.stButton > button[kind="primary"]:hover,
div[data-testid="stFormSubmitButton"] > button:hover {
    background-color: var(--ochre-hover) !important;
    border-color: var(--ochre-hover) !important;
}

.stButton > button[kind="secondary"] {
    background-color: rgba(255, 255, 255, 0.09) !important;
    border: 1px solid rgba(255, 255, 255, 0.38) !important;
    color: #FFFFFF !important;
}

.stButton > button[kind="secondary"]:hover {
    background-color: rgba(255, 255, 255, 0.18) !important;
    border-color: rgba(255, 255, 255, 0.68) !important;
}

/* ==========================================================================
   FRAMED EDITORIAL HERO STAGE (Direct Homage to Reference Image)
   ========================================================================== */
.hero-stage {
    position: relative;
    border: 1.5px solid var(--hairline-frame);
    border-radius: 26px;
    overflow: hidden;
    background:
        radial-gradient(circle at 67% 58%, rgba(214, 166, 68, 0.62) 0%, rgba(196, 148, 58, 0.24) 28%, rgba(54, 90, 105, 0) 56%),
        radial-gradient(circle at 18% 18%, rgba(124, 169, 184, 0.42) 0%, rgba(54, 90, 105, 0) 52%),
        linear-gradient(135deg, #477487 0%, #58889A 46%, #3D6B82 100%);
    padding: clamp(1.4rem, 2.8vw, 2.4rem) clamp(1.4rem, 3vw, 2.6rem);
    margin: 0.4rem 0 1.35rem 0;
    box-shadow: 0 24px 60px rgba(17, 36, 44, 0.28);
}

/* Subtle architectural blueprint hairlines */
.hero-grid-v1 {
    position: absolute;
    top: 0;
    bottom: 0;
    left: 44.5%;
    width: 1px;
    background: rgba(255, 255, 255, 0.15);
    pointer-events: none;
}

.hero-grid-v2 {
    position: absolute;
    top: 0;
    bottom: 0;
    right: 19%;
    width: 1px;
    background: rgba(255, 255, 255, 0.12);
    pointer-events: none;
}

.hero-grid-h1 {
    position: absolute;
    left: 0;
    right: 0;
    top: 26%;
    height: 1px;
    background: rgba(255, 255, 255, 0.12);
    pointer-events: none;
}

.hero-inner-grid {
    position: relative;
    z-index: 2;
    display: grid;
    grid-template-columns: minmax(280px, 1.05fr) minmax(290px, 1.0fr);
    gap: clamp(1.2rem, 2.6vw, 2.4rem);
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

/* Expressive Editorial Serif Headline (Matches Reference Typographic Rhythm) */
.hero-kicker {
    font-size: 0.74rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.12em;
    color: rgba(255, 255, 255, 0.78);
    margin-bottom: 0.75rem;
}

.hero-serif-display {
    font-family: 'Fraunces', Georgia, serif;
    font-size: clamp(2.35rem, 4.9vw, 4.1rem);
    font-weight: 600;
    line-height: 0.96;
    letter-spacing: -0.025em;
    color: #FFFFFF;
    margin: 0 0 1.2rem 0;
}

.hero-serif-display .line-indent {
    display: block;
    padding-left: clamp(0.6rem, 2.2vw, 2.2rem);
}

.hero-serif-display em {
    font-style: italic;
    font-weight: 500;
    color: #F6E6B2;
}

.hero-lead {
    font-size: 0.94rem;
    line-height: 1.6;
    color: rgba(244, 249, 251, 0.88);
    max-width: 44ch;
    margin: 0;
}

/* Crosshair-Framed Academic Artwork Window */
.artwork-frame-wrap {
    position: relative;
    padding: 0;
    border: 1px solid rgba(255, 255, 255, 0.45);
    background: rgba(255, 255, 255, 0.08);
    box-shadow: 0 22px 48px rgba(18, 38, 48, 0.26);
}

.artwork-frame-wrap img {
    display: block;
    width: 100%;
    height: auto;
    aspect-ratio: 16 / 10;
    object-fit: cover;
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
    background: rgba(255, 255, 255, 0.92);
}

.crosshair::before {
    top: 5px;
    left: 0;
    width: 11px;
    height: 1px;
}

.crosshair::after {
    left: 5px;
    top: 0;
    width: 1px;
    height: 11px;
}

.ch-tl { top: -6px; left: -6px; }
.ch-tr { top: -6px; right: -6px; }
.ch-bl { bottom: -6px; left: -6px; }
.ch-br { bottom: -6px; right: -6px; }

.artwork-caption {
    position: absolute;
    bottom: 10px;
    left: 12px;
    background: rgba(24, 40, 48, 0.66);
    backdrop-filter: blur(8px);
    border: 1px solid rgba(255, 255, 255, 0.2);
    color: #F4F8FA;
    font-size: 0.71rem;
    font-weight: 500;
    padding: 3px 9px;
    border-radius: 999px;
}

/* Hero Bottom Row: Frosted Glass Stat Cards (Exact Homage to 180+ & 2.4B+) */
.hero-footer-row {
    position: relative;
    z-index: 2;
    display: grid;
    grid-template-columns: minmax(250px, 1fr) minmax(300px, 1.05fr);
    gap: 1.2rem;
    align-items: end;
    margin-top: 1.8rem;
    padding-top: 1.2rem;
    border-top: 1px solid rgba(255, 255, 255, 0.14);
}

@media (max-width: 900px) {
    .hero-footer-row {
        grid-template-columns: 1fr;
    }
}

.glass-stat-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
    gap: 12px;
    align-items: stretch;
}

.glass-stat-card {
    background: rgba(255, 255, 255, 0.12);
    backdrop-filter: blur(14px);
    -webkit-backdrop-filter: blur(14px);
    border: 1px solid rgba(255, 255, 255, 0.24);
    border-radius: 18px;
    padding: 1rem 1.15rem;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 0.45rem;
    min-width: 0;
}

.glass-stat-val {
    font-family: 'Fraunces', Georgia, serif;
    font-style: italic;
    font-size: clamp(1.5rem, 2.3vw, 2rem);
    font-weight: 600;
    line-height: 1.05;
    color: #FFFFFF;
}

.glass-stat-foot {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 0.5rem;
    font-size: 0.78rem;
    color: rgba(244, 249, 251, 0.85);
}

/* ==========================================================================
   ADAPTIVE FROSTED KPI STRIP & LUMINOUS ACADEMIC PANELS (All Pages)
   ========================================================================== */
.section-bar {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    flex-wrap: wrap;
    gap: 0.45rem;
    border-bottom: 1px solid rgba(255, 255, 255, 0.18);
    padding-bottom: 0.5rem;
    margin: 1.5rem 0 1rem 0;
}

.section-bar h2 {
    font-family: 'Fraunces', Georgia, serif;
    font-size: clamp(1.25rem, 1.8vw, 1.58rem);
    font-weight: 600;
    color: #FFFFFF;
    margin: 0;
}

.section-bar span {
    font-size: 0.8rem;
    color: rgba(230, 240, 244, 0.78);
}

.adaptive-glass-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(215px, 1fr));
    gap: 14px;
    margin: 0.6rem 0 1.25rem 0;
    align-items: stretch;
}

.adaptive-glass-card {
    background: rgba(255, 255, 255, 0.11);
    backdrop-filter: blur(12px);
    border: 1px solid rgba(255, 255, 255, 0.22);
    border-radius: 18px;
    padding: 1.05rem 1.2rem;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 0.38rem;
    min-width: 0;
    transition: border-color 0.16s ease, background 0.16s ease;
}

.adaptive-glass-card:hover {
    border-color: rgba(255, 255, 255, 0.42);
    background: rgba(255, 255, 255, 0.15);
}

.agc-label {
    font-size: 0.71rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: rgba(235, 244, 248, 0.78);
}

.agc-val {
    font-family: 'Fraunces', Georgia, serif;
    font-style: italic;
    font-size: clamp(1.42rem, 2vw, 1.82rem);
    font-weight: 600;
    color: #FFFFFF;
    line-height: 1.12;
    overflow-wrap: anywhere;
}

.agc-val-gold {
    color: #F4DC8A !important;
}

.agc-sub {
    font-size: 0.79rem;
    color: rgba(235, 244, 248, 0.85);
    line-height: 1.42;
}

/* Academic Feature Split Card (Image + Model Overview) */
.academic-split {
    display: grid;
    grid-template-columns: minmax(260px, 1fr) minmax(300px, 1.25fr);
    gap: 16px;
    align-items: stretch;
    margin: 0.8rem 0 1.4rem 0;
}

@media (max-width: 880px) {
    .academic-split {
        grid-template-columns: 1fr;
    }
}

.academic-photo-card {
    position: relative;
    border-radius: 20px;
    overflow: hidden;
    border: 1px solid rgba(255, 255, 255, 0.28);
    min-height: 250px;
    background: #2C4A57;
}

.academic-photo-card img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    display: block;
}

.academic-photo-overlay {
    position: absolute;
    inset: auto 0 0 0;
    background: linear-gradient(180deg, rgba(24, 40, 48, 0) 0%, rgba(24, 40, 48, 0.84) 100%);
    padding: 1.4rem 1.25rem 1.05rem 1.25rem;
    color: #FFFFFF;
}

/* Luminous High-Legibility Paper Panels for Verdicts, Coaching, Cases, & Forms */
.paper-verdict-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(290px, 1fr));
    gap: 14px;
    margin: 0.6rem 0 1.15rem 0;
    align-items: stretch;
}

.paper-verdict {
    border-radius: 18px;
    padding: 1.2rem 1.3rem;
    border: 1px solid var(--hairline-dark);
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 0.55rem;
    min-width: 0;
    color: var(--ink-dark);
}

.verdict-top {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 0.4rem;
}

.verdict-model {
    font-size: 0.73rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: var(--ink-mid);
}

.verdict-latency {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem;
    background: #FFFFFF;
    color: var(--ink-mid);
    border: 1px solid #D8E2E7;
    border-radius: 999px;
    padding: 2px 9px;
}

.verdict-badge {
    font-family: 'Fraunces', Georgia, serif;
    font-size: clamp(1.18rem, 1.6vw, 1.38rem);
    font-weight: 600;
    line-height: 1.2;
}

.progress-track {
    background: rgba(24, 40, 48, 0.10);
    border-radius: 999px;
    height: 7px;
    width: 100%;
    overflow: hidden;
}

.progress-fill {
    height: 100%;
    border-radius: 999px;
}

.coach-summary {
    background: var(--paper);
    border: 1px solid rgba(255, 255, 255, 0.35);
    border-radius: 18px;
    padding: 1.15rem 1.3rem;
    margin-bottom: 0.85rem;
    color: var(--ink-dark);
}

.coach-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 12px;
    align-items: stretch;
}

.coach-tile {
    background: var(--surface);
    border: 1px solid var(--hairline-dark);
    border-radius: 15px;
    padding: 0.9rem 1.05rem;
    display: flex;
    flex-direction: column;
    gap: 0.38rem;
    min-width: 0;
    color: var(--ink-dark);
}

.coach-tile-head {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 0.5rem;
}

.coach-tile-title {
    font-size: 0.85rem;
    font-weight: 700;
    color: var(--ink-dark);
}

.status-pill {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.68rem;
    font-weight: 600;
    padding: 2px 8px;
    border-radius: 999px;
    white-space: nowrap;
}

.pill-pass { background: #E4F0E8; color: #1E513B; }
.pill-warn { background: #F7ECDA; color: #7D521B; }
.pill-fail { background: #F5E2E0; color: #80332F; }

.case-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
    gap: 14px;
    align-items: stretch;
    margin-top: 0.65rem;
}

.case-tile {
    background: var(--paper);
    border: 1px solid var(--hairline-dark);
    border-radius: 16px;
    padding: 1.05rem 1.15rem;
    display: flex;
    flex-direction: column;
    gap: 0.45rem;
    min-width: 0;
    color: var(--ink-dark);
}

.glass-callout {
    background: rgba(255, 255, 255, 0.11);
    border: 1px solid rgba(255, 255, 255, 0.24);
    border-left: 3px solid var(--ochre-gold);
    border-radius: 14px;
    padding: 0.85rem 1.05rem;
    font-size: 0.86rem;
    color: #F2F7FA;
    line-height: 1.55;
    margin: 0.55rem 0 0.95rem 0;
}

/* Clean Paper Form Container so text inputs stay razor-sharp & readable */
div[data-testid="stForm"] {
    background: #F7F9FA;
    border: 1px solid rgba(255, 255, 255, 0.45);
    border-radius: 20px;
    padding: 1.25rem 1.35rem;
}

div[data-testid="stForm"] label,
div[data-testid="stForm"] p,
div[data-testid="stForm"] span {
    color: #182830 !important;
}

div[data-testid="stForm"] input,
div[data-testid="stForm"] textarea {
    background-color: #FFFFFF !important;
    color: #182830 !important;
    border: 1px solid #CBD8DF !important;
    border-radius: 10px !important;
}

/* Selectbox & Inputs outside forms */
div[data-baseweb="select"] > div {
    background-color: rgba(255, 255, 255, 0.94) !important;
    color: #182830 !important;
    border-radius: 12px !important;
}

div[data-baseweb="select"] span {
    color: #182830 !important;
}

/* Expander styled as clean frosted glass */
div[data-testid="stExpander"] {
    background: rgba(255, 255, 255, 0.09);
    border: 1px solid rgba(255, 255, 255, 0.22) !important;
    border-radius: 16px !important;
}

div[data-testid="stExpander"] summary,
div[data-testid="stExpander"] summary p {
    color: #FFFFFF !important;
    font-weight: 600 !important;
}

/* Sidebar harmonized with deep coastal slate */
div[data-testid="stSidebar"] {
    background: #2C4B58;
    border-right: 1px solid rgba(255, 255, 255, 0.16);
}

.sb-status-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.5rem;
    background: rgba(255, 255, 255, 0.10);
    border: 1px solid rgba(255, 255, 255, 0.20);
    border-radius: 12px;
    padding: 0.55rem 0.78rem;
    margin-bottom: 0.45rem;
    font-size: 0.8rem;
    color: #FFFFFF;
}

.sb-dot {
    display: inline-block;
    width: 8px;
    height: 8px;
    border-radius: 50%;
    margin-right: 6px;
}
</style>
"""
