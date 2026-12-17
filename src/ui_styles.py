"""Monochrome Black & White Editorial Design System with Color-on-Click Interactive States (Zero Neon)."""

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

# Color-on-Result semantic badges (subtle, refined ink tones — zero neon)
QUALITY_META = {
    "HQ": {
        "badge": "HQ · Berkualitas Tinggi",
        "short_id": "Berkualitas Tinggi",
        "color": "#1B5E3A",
        "bg": "#F2F8F4",
        "border": "#C5DFCE",
        "bar": "#2D7A50",
        "summary": "Pertanyaan terstruktur, spesifik, memuat konteks teknis yang jelas, dan siap dijawab.",
    },
    "LQ_EDIT": {
        "badge": "LQ_EDIT · Perlu Perbaikan",
        "short_id": "Perlu Perbaikan",
        "color": "#855213",
        "bg": "#FCF8F0",
        "border": "#E8D6B5",
        "bar": "#B87A2B",
        "summary": "Inti pertanyaan dapat dipahami, tetapi masih memerlukan penyuntingan struktur, kode, atau kejelasan detail.",
    },
    "LQ_CLOSE": {
        "badge": "LQ_CLOSE · Berisiko Ditutup",
        "short_id": "Berisiko Ditutup",
        "color": "#8E2D2A",
        "bg": "#FCF3F2",
        "border": "#E6C4C2",
        "bar": "#B54540",
        "summary": "Pertanyaan terlalu umum, minim pesan error/kode reproduksi, atau belum menunjukkan usaha mandiri.",
    },
}

# Monochrome-first Plotly palette with restrained royal-ink accent
CHART_COLORS = {
    "bilstm": "#8A8D94",       # Cool graphite gray
    "distilbert": "#111113",   # Deep matte ink black
    "active_accent": "#1D4ED8",# Refined royal ink blue (active highlight)
    "ochre": "#B87A2B",        # Warm ochre
    "sage": "#2D7A50",         # Deep sage
    "brick": "#B54540",        # Muted brick
    "ink": "#111113",
    "grid": "#EAEAEF",
}

CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,500;0,9..144,600;0,9..144,700;1,9..144,500;1,9..144,600&family=Plus+Jakarta+Sans:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap');

:root {
    --bg-white: #FFFFFF;
    --bg-paper: #F7F7F8;
    --bg-ink: #111113;
    --bg-ink-soft: #1B1B1F;
    --ink: #111113;
    --ink-2: #52525B;
    --ink-3: #71717A;
    --border-light: #E4E4E7;
    --border-dark: #27272A;
    --active-blue: #1D4ED8;
    --active-blue-dark: #1E40AF;
    --active-tint: #EFF4FF;
    --active-border: #BFDBFE;
}

html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
    color: var(--ink);
}

code, pre {
    font-family: 'JetBrains Mono', monospace !important;
}

.stApp {
    background-color: var(--bg-white);
    color: var(--ink);
}

/* Crisp white Streamlit header that never blurs or covers navbar */
header[data-testid="stHeader"] {
    background: #FFFFFF !important;
    backdrop-filter: none !important;
    border-bottom: 1px solid #EFEFF2;
}

/* Generous top offset so navbar sits cleanly below Streamlit Cloud's fixed bar */
.block-container,
div[data-testid="stMainBlockContainer"] {
    padding-top: 4.5rem !important;
    padding-bottom: 3rem;
    max-width: 1220px;
}

.stApp h1, .stApp h2, .stApp h3, .stApp h4 {
    color: var(--ink);
}

.stApp p, .stApp li, .stApp label {
    color: var(--ink-2);
}

/* ==========================================================================
   TOP NAVIGATION BAR (Monochrome Default -> Color on Active / Click / Hover)
   ========================================================================== */
.top-brand-serif {
    font-family: 'Fraunces', Georgia, serif;
    font-size: 1.2rem;
    font-weight: 700;
    letter-spacing: 0.04em;
    color: #111113;
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
    padding: 0.35rem 0.1rem;
}

/* Inactive / Default Buttons: Pure Black & White Monochrome */
.stButton > button {
    border-radius: 999px !important;
    font-weight: 600 !important;
    font-size: 0.84rem !important;
    transition: background-color 0.2s ease, border-color 0.2s ease, color 0.2s ease, transform 0.14s ease, box-shadow 0.2s ease !important;
    box-shadow: none !important;
}

.stButton > button[kind="secondary"] {
    background-color: #FFFFFF !important;
    border: 1px solid #D4D4D8 !important;
    color: #111113 !important;
}

.stButton > button[kind="secondary"]:hover {
    background-color: var(--active-tint) !important;
    border-color: var(--active-blue) !important;
    color: var(--active-blue) !important;
}

.stButton > button[kind="secondary"]:active,
.stButton > button[kind="secondary"]:focus {
    background-color: var(--active-blue) !important;
    border-color: var(--active-blue) !important;
    color: #FFFFFF !important;
    transform: scale(0.98);
}

/* Active / Clicked Feature State (type="primary"): Lights Up in Editorial Royal Ink Blue */
.stButton > button[kind="primary"],
div[data-testid="stFormSubmitButton"] > button {
    background-color: var(--active-blue) !important;
    border: 1px solid var(--active-blue) !important;
    color: #FFFFFF !important;
    border-radius: 999px !important;
    font-weight: 600 !important;
    padding: 0.52rem 1.2rem !important;
    box-shadow: 0 6px 18px rgba(29, 78, 216, 0.22) !important;
}

.stButton > button[kind="primary"]:hover,
div[data-testid="stFormSubmitButton"] > button:hover {
    background-color: var(--active-blue-dark) !important;
    border-color: var(--active-blue-dark) !important;
}

.stButton > button[kind="primary"]:active,
div[data-testid="stFormSubmitButton"] > button:active {
    transform: scale(0.98);
}

/* ==========================================================================
   FRAMED MONOCHROME EDITORIAL HERO STAGE (Inspired by Reference Composition)
   ========================================================================== */
.hero-stage {
    position: relative;
    border: 1.5px solid #111113;
    border-radius: 26px;
    overflow: hidden;
    background:
        radial-gradient(circle at 72% 48%, rgba(255, 255, 255, 0.14) 0%, rgba(255, 255, 255, 0.03) 34%, rgba(17, 17, 19, 0) 60%),
        linear-gradient(135deg, #111113 0%, #1C1C20 55%, #121215 100%);
    padding: clamp(1.5rem, 2.8vw, 2.45rem) clamp(1.45rem, 3vw, 2.65rem);
    margin: 0.45rem 0 1.35rem 0;
    box-shadow: 0 22px 52px rgba(17, 17, 19, 0.14);
}

/* Architectural monochrome blueprint lines */
.hero-grid-v1 {
    position: absolute;
    top: 0;
    bottom: 0;
    left: 45%;
    width: 1px;
    background: rgba(255, 255, 255, 0.11);
    pointer-events: none;
}

.hero-grid-v2 {
    position: absolute;
    top: 0;
    bottom: 0;
    right: 18%;
    width: 1px;
    background: rgba(255, 255, 255, 0.08);
    pointer-events: none;
}

.hero-grid-h1 {
    position: absolute;
    left: 0;
    right: 0;
    top: 25%;
    height: 1px;
    background: rgba(255, 255, 255, 0.09);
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

.hero-kicker {
    font-size: 0.72rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.12em;
    color: rgba(255, 255, 255, 0.62);
    margin-bottom: 0.75rem;
}

.hero-serif-display {
    font-family: 'Fraunces', Georgia, serif;
    font-size: clamp(2.35rem, 4.9vw, 4.1rem);
    font-weight: 600;
    line-height: 0.96;
    letter-spacing: -0.025em;
    color: #FFFFFF !important;
    margin: 0 0 1.15rem 0;
}

.hero-serif-display .line-indent {
    display: block;
    padding-left: clamp(0.6rem, 2.2vw, 2.2rem);
}

.hero-serif-display em {
    font-style: italic;
    font-weight: 500;
    color: #D4D4D8;
}

.hero-lead {
    font-size: 0.94rem;
    line-height: 1.6;
    color: rgba(244, 244, 245, 0.80) !important;
    max-width: 44ch;
    margin: 0;
}

/* Crosshair-Framed Monochrome Fountain Pen Artwork */
.artwork-frame-wrap {
    position: relative;
    border: 1px solid rgba(255, 255, 255, 0.42);
    background: #FFFFFF;
    box-shadow: 0 20px 44px rgba(0, 0, 0, 0.35);
    transition: border-color 0.25s ease, transform 0.25s ease;
}

.artwork-frame-wrap:hover {
    border-color: #60A5FA;
    transform: translateY(-2px);
}

.artwork-frame-wrap img {
    display: block;
    width: 100%;
    height: auto;
    aspect-ratio: 16 / 10;
    object-fit: cover;
    filter: grayscale(100%) contrast(1.06);
    transition: filter 0.3s ease;
}

.artwork-frame-wrap:hover img {
    filter: grayscale(0%) contrast(1.04);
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
    background: rgba(17, 17, 19, 0.80);
    backdrop-filter: blur(8px);
    border: 1px solid rgba(255, 255, 255, 0.20);
    color: #FFFFFF;
    font-size: 0.71rem;
    font-weight: 500;
    padding: 3px 10px;
    border-radius: 999px;
}

/* Hero Bottom Row: Monochrome Frosted Glass Cards (Color Shift on Hover/Click) */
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
    background: rgba(255, 255, 255, 0.08);
    backdrop-filter: blur(12px);
    border: 1px solid rgba(255, 255, 255, 0.20);
    border-radius: 16px;
    padding: 1rem 1.15rem;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 0.45rem;
    min-width: 0;
    transition: background-color 0.22s ease, border-color 0.22s ease;
}

.glass-stat-card:hover {
    background: rgba(29, 78, 216, 0.24);
    border-color: rgba(147, 197, 253, 0.65);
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
    color: rgba(244, 244, 245, 0.80);
}

/* ==========================================================================
   ADAPTIVE MONOCHROME CARDS WITH COLOR-ON-HOVER / COLOR-ON-ACTIVE
   ========================================================================== */
.section-bar {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    flex-wrap: wrap;
    gap: 0.45rem;
    border-bottom: 1px solid var(--border-light);
    padding-bottom: 0.5rem;
    margin: 1.55rem 0 1rem 0;
}

.section-bar h2 {
    font-family: 'Fraunces', Georgia, serif;
    font-size: clamp(1.25rem, 1.8vw, 1.55rem);
    font-weight: 600;
    color: var(--ink) !important;
    margin: 0;
}

.section-bar span {
    font-size: 0.8rem;
    color: var(--ink-3);
}

.adaptive-mono-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(215px, 1fr));
    gap: 14px;
    margin: 0.6rem 0 1.25rem 0;
    align-items: stretch;
}

.mono-card {
    background: var(--bg-paper);
    border: 1px solid var(--border-light);
    border-radius: 16px;
    padding: 1.05rem 1.2rem;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 0.38rem;
    min-width: 0;
    transition: background-color 0.22s ease, border-color 0.22s ease, color 0.22s ease;
}

.mono-card:hover {
    background: var(--active-tint);
    border-color: var(--active-blue);
}

.mono-card:hover .mc-val {
    color: var(--active-blue);
}

.mono-card-dark {
    background: var(--bg-ink);
    border-color: var(--bg-ink);
    color: #FFFFFF;
}

.mono-card-dark .mc-label { color: rgba(255, 255, 255, 0.64); }
.mono-card-dark .mc-val { color: #FFFFFF; }
.mono-card-dark .mc-sub { color: rgba(255, 255, 255, 0.78); }

.mono-card-dark:hover {
    background: #172554;
    border-color: var(--active-blue);
}

.mono-card-dark:hover .mc-val {
    color: #BFDBFE;
}

.mc-label {
    font-size: 0.71rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--ink-3);
}

.mc-val {
    font-family: 'Fraunces', Georgia, serif;
    font-style: italic;
    font-size: clamp(1.42rem, 2vw, 1.82rem);
    font-weight: 600;
    color: var(--ink);
    line-height: 1.12;
    overflow-wrap: anywhere;
    transition: color 0.2s ease;
}

.mc-sub {
    font-size: 0.79rem;
    color: var(--ink-2);
    line-height: 1.45;
}

/* Verdict, Coach, & Case Grids */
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
    border: 1px solid var(--border-light);
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 0.55rem;
    min-width: 0;
    color: var(--ink);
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
    color: var(--ink-2);
}

.verdict-latency {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem;
    background: #FFFFFF;
    color: var(--ink-2);
    border: 1px solid var(--border-light);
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
    background: rgba(17, 17, 19, 0.10);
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
    background: var(--bg-paper);
    border: 1px solid var(--border-light);
    border-radius: 18px;
    padding: 1.15rem 1.3rem;
    margin-bottom: 0.85rem;
    color: var(--ink);
}

.coach-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 12px;
    align-items: stretch;
}

.coach-tile {
    background: #FFFFFF;
    border: 1px solid var(--border-light);
    border-radius: 15px;
    padding: 0.9rem 1.05rem;
    display: flex;
    flex-direction: column;
    gap: 0.38rem;
    min-width: 0;
    transition: border-color 0.2s ease, background-color 0.2s ease;
}

.coach-tile:hover {
    border-color: var(--active-blue);
    background: var(--active-tint);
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
    color: var(--ink);
}

.status-pill {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.68rem;
    font-weight: 600;
    padding: 2px 8px;
    border-radius: 999px;
    white-space: nowrap;
}

.pill-pass { background: #E6F4EC; color: #1B5E3A; }
.pill-warn { background: #FBF0DF; color: #855213; }
.pill-fail { background: #FAE7E6; color: #8E2D2A; }

.case-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
    gap: 14px;
    align-items: stretch;
    margin-top: 0.65rem;
}

.case-tile {
    background: var(--bg-paper);
    border: 1px solid var(--border-light);
    border-radius: 16px;
    padding: 1.05rem 1.15rem;
    display: flex;
    flex-direction: column;
    gap: 0.45rem;
    min-width: 0;
    transition: border-color 0.2s ease, background-color 0.2s ease;
}

.case-tile:hover {
    border-color: var(--active-blue);
    background: var(--active-tint);
}

.mono-callout {
    background: var(--bg-paper);
    border: 1px solid var(--border-light);
    border-left: 3px solid var(--ink);
    border-radius: 12px;
    padding: 0.85rem 1.05rem;
    font-size: 0.86rem;
    color: var(--ink-2);
    line-height: 1.55;
    margin: 0.55rem 0 0.95rem 0;
}

/* ==========================================================================
   INTERACTIVE STREAMLIT WIDGETS: MONOCHROME -> COLOR WHEN CLICKED / FOCUSED
   ========================================================================== */
div[data-testid="stForm"] {
    background: var(--bg-paper);
    border: 1px solid var(--border-light);
    border-radius: 20px;
    padding: 1.25rem 1.35rem;
}

div[data-testid="stForm"] input,
div[data-testid="stForm"] textarea {
    background-color: #FFFFFF !important;
    color: #111113 !important;
    border: 1px solid #D4D4D8 !important;
    border-radius: 10px !important;
    transition: border-color 0.18s ease, box-shadow 0.18s ease !important;
}

div[data-testid="stForm"] input:focus,
div[data-testid="stForm"] textarea:focus {
    border-color: var(--active-blue) !important;
    box-shadow: 0 0 0 3px rgba(29, 78, 216, 0.14) !important;
}

/* Radio pills & checkboxes turn royal blue when selected */
div[role="radiogroup"] label[data-baseweb="radio"] {
    background: #FFFFFF;
    border: 1px solid #D4D4D8;
    border-radius: 999px;
    padding: 0.28rem 0.78rem;
    margin-right: 0.35rem;
    transition: all 0.18s ease;
}

div[role="radiogroup"] label[data-baseweb="radio"]:has(input:checked) {
    background: var(--active-tint) !important;
    border-color: var(--active-blue) !important;
}

div[role="radiogroup"] label[data-baseweb="radio"]:has(input:checked) p {
    color: var(--active-blue) !important;
    font-weight: 600 !important;
}

/* Expanders: Monochrome when closed -> Active Blue accent border/header when clicked open */
div[data-testid="stExpander"] {
    background: #FFFFFF;
    border: 1px solid var(--border-light) !important;
    border-radius: 14px !important;
    transition: border-color 0.2s ease, background-color 0.2s ease;
}

div[data-testid="stExpander"]:has(details[open]) {
    border-color: var(--active-blue) !important;
    box-shadow: 0 6px 20px rgba(29, 78, 216, 0.08);
}

div[data-testid="stExpander"]:has(details[open]) summary p {
    color: var(--active-blue) !important;
}

div[data-testid="stSidebar"] {
    background: var(--bg-paper);
    border-right: 1px solid var(--border-light);
}

.sb-status-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.5rem;
    background: #FFFFFF;
    border: 1px solid var(--border-light);
    border-radius: 12px;
    padding: 0.55rem 0.78rem;
    margin-bottom: 0.45rem;
    font-size: 0.8rem;
    color: var(--ink);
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
