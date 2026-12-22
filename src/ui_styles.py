"""
Adyen BFCM 2026 — Live Receipt Design System adapted for EduAsk Programming Question Quality Dashboard.

Extracted directly from https://www.awwwards.com/sites/adyen-bfcm & https://bfcm.adyen.com/:
- Core Canvas: Deep Midnight Navy (#001222), Elevated Controls (#1a2b3b), Ambient Glow (#023766)
- Editorial Light Band: Warm Sand (#f6f5f4 / #efeeed), Pure White (#ffffff)
- Brand & State Accents: Adyen Green (#00d16a / #5fce75 / #007f41), Ended Red (#f73f01 / #ce3401), Yellow (#ffc200)
- Color-Coded Thermal Receipt Papers:
  * HQ (Platform): #2DFD96 (Electric Mint)
  * Bi-LSTM / Cities: #B9D6DA (Glacier Ice-Blue)
  * LQ_EDIT (Shopping Hubs): #F7F0AF (Pale Butter-Yellow)
  * LIME / LQ_CLOSE (Categories): #F0FAFA (Frosted Alabaster)
- Typography: Plus Jakarta Sans (Adyen Sans) + IBM Plex Mono (AdyenMono) + Silkscreen (Geist Pixel)
- Zero drop shadows, crisp 1px hairlines (#ffffff30 / #0012222d), serrated zigzag receipt tear edges,
  vertical receipt barcodes, quint/expo reveal transitions, full prefers-reduced-motion & st.html() safety.
"""

from __future__ import annotations

PRESET_QUESTIONS = {
    "HQ · Pandas read_html": {
        "short_label": "HQ · PANDAS",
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
        "hint": "Receipt HQ (#34555135): judul spesifik, potongan kode minimal, traceback eksak, dan usaha pemecahan mandiri.",
    },
    "LQ_EDIT · SQL Server": {
        "short_label": "LQ_EDIT · SQL",
        "title": "How to get all the child records from different tables based on given parent ID in sql server",
        "tags": "sql, sql-server",
        "body": (
            "I am having 4 different tables like select * from System select * from Set select * from Item "
            "select * from Versions. Now for each system Id there will be n no.of Sets , and foe each set "
            "there qill be n no. of Items and for each item there will be n no.of Versions. "
            "So, Now when i give SystemId then i have to retrieve all the records from Set and Items of each set "
            "and Versions of each Items in single storedprocedure."
        ),
        "hint": "Receipt LQ_EDIT (#34552974): pertanyaan nyata namun banyak typo, tanpa skema tabel/contoh data, dan belum ada query percobaan.",
    },
    "LQ_CLOSE · Python List": {
        "short_label": "LQ_CLOSE · LIST",
        "title": "Print list content in a given order",
        "tags": "python, list, python-2.7, for-loop",
        "body": (
            "lt = ['7,777.7', '777.7', '77,777.7', '77.7']\n"
            "How can I proceed to print the list content like this ? 7,777.7 777.7 77,777.7 77.7"
        ),
        "hint": "Receipt LQ_CLOSE (#34559136): terlalu singkat tanpa aturan urutan, kode percobaan, maupun pesan error — klik tombol Reprint HQ setelah evaluasi!",
    },
    "Disagreement · React Native": {
        "short_label": "DRIFT · REACT",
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
        "hint": "Model Drift Sample (#34570193): Bi-LSTM keliru memprediksi LQ_EDIT, sedangkan DistilBERT tepat memprediksi HQ (96.8%).",
    },
}

# Verified Before-After Root-Cause Remediation Demo (LQ_CLOSE 57.5% -> HQ 93.2%, MCVE 100/100)
HQ_REVISION_DEMO = {
    "title": "ValueError when converting comma-formatted numeric strings to float in Python pandas Series",
    "tags": "python, pandas, dataframe, python-3.x",
    "body": (
        "I am working with a dataset containing comma-formatted numeric strings in Python 3 and want to parse and sort them numerically:\n\n"
        "```python\n"
        "import pandas as pd\n"
        "s = pd.Series(['7,777.7', '777.7', '77,777.7', '77.7'])\n"
        "values = s.astype(float)\n"
        "```\n\n"
        "Running the code above raises the following traceback:\n"
        "```\n"
        "Traceback (most recent call last):\n"
        "  File \"parse_numbers.py\", line 3, in <module>\n"
        "    values = s.astype(float)\n"
        "ValueError: could not convert string to float: '7,777.7'\n"
        "```\n\n"
        "I already checked `pd.to_numeric(s, errors='coerce')`, however it replaces comma-separated entries with `NaN`. "
        "What is the idiomatic way in Pandas / Python to parse locale-formatted numeric strings cleanly before sorting?"
    ),
    "hint": "Reprint HQ (MCVE 100/100): judul spesifik, potongan kode minimal, traceback ValueError eksak, dan usaha pemecahan mandiri!",
}

# Color-Coded Thermal Receipt Stock directly extracted from bfcm.adyen.com (D23rtkeW.js)
QUALITY_META = {
    "HQ": {
        "code": "VERIFIED · HQ",
        "badge": "HQ · Berkualitas Tinggi",
        "short_id": "Berkualitas Tinggi",
        "paper": "#2DFD96",          # Exact Adyen PLATFORM Electric Mint thermal paper
        "ink": "#001222",
        "muted_ink": "#102435",
        "stamp_bg": "#001222",
        "stamp_fg": "#2DFD96",
        "color": "#00D16A",
        "bar": "#001222",
        "summary": "Pertanyaan terstruktur & lengkap: siap dijawab komunitas tanpa revisi tambahan.",
    },
    "LQ_EDIT": {
        "code": "NEEDS EDIT · LQ_EDIT",
        "badge": "LQ_EDIT · Perlu Perbaikan",
        "short_id": "Perlu Penyuntingan",
        "paper": "#F7F0AF",          # Exact Adyen SHOPPING HUBS Pale Butter-Yellow paper
        "ink": "#001222",
        "muted_ink": "#303E4B",
        "stamp_bg": "#001222",
        "stamp_fg": "#F7F0AF",
        "color": "#FFC200",
        "bar": "#001222",
        "summary": "Inti pertanyaan valid, namun perlu penyuntingan struktur, kode contoh, atau kejelasan detail.",
    },
    "LQ_CLOSE": {
        "code": "RISK CLOSE · LQ_CLOSE",
        "badge": "LQ_CLOSE · Berisiko Ditutup",
        "short_id": "Berisiko Ditutup",
        "paper": "#F0FAFA",          # Exact Adyen CATEGORIES Frosted Alabaster paper + Red Stamp
        "ink": "#001222",
        "muted_ink": "#303E4B",
        "stamp_bg": "#F73F01",
        "stamp_fg": "#FFFFFF",
        "color": "#F73F01",
        "bar": "#F73F01",
        "summary": "Terlalu umum atau singkat: minim kode reproduksi, traceback error, dan usaha mandiri.",
    },
}

CHART_COLORS = {
    "bilstm": "#B9D6DA",      # Exact Adyen Glacier Ice-Blue (baseline)
    "distilbert": "#5FCE75",  # Exact Adyen Report Series 0 Green
    "adyen_green": "#00D16A", # Exact Adyen Primary Green
    "white": "#FFFFFF",       # Exact Adyen Report Series 1 White
    "yellow": "#FFC200",      # Exact Adyen Warning Yellow
    "red": "#F73F01",         # Exact Adyen Ended/Error Red
    "navy": "#001222",        # Exact Adyen Dark Canvas
    "elevated": "#1A2B3B",    # Exact Adyen Dark Surface
    "muted": "#5C6874",       # Exact Adyen Slate Muted
    "grid": "rgba(255, 255, 255, 0.11)",
}

CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700&family=Silkscreen:wght@400;700&display=swap');

:root {
    /* Exact bfcm.adyen.com Palette Tokens */
    --color-black-3200: #001222;
    --color-black-2800: #1a2b3b;
    --color-black-1900: #5c6874;
    --color-black-100: #f4f5f6;
    --color-white: #ffffff;
    --color-sand-100: #f6f5f4;
    --color-sand-200: #efeeed;
    --color-navy-glow: #023766;

    --color-green-900: #00d16a;
    --color-green-1400: #00a152;
    --color-green-1800: #007f41;
    --color-chart-0: #5fce75;
    --color-red-1500: #f73f01;
    --color-red-1800: #ce3401;
    --color-yellow-600: #ffc200;

    /* Thermal Receipt Papers (D23rtkeW.js) */
    --paper-mint: #2DFD96;
    --paper-ice: #B9D6DA;
    --paper-butter: #F7F0AF;
    --paper-alabaster: #F0FAFA;

    /* Theme-Adaptive Hairline Alphas */
    --main-strong: rgba(255, 255, 255, 0.82);
    --main-contrast: rgba(255, 255, 255, 0.56);
    --main-elevated: rgba(255, 255, 255, 0.19);
    --main-light-sec: rgba(255, 255, 255, 0.11);
    --main-light-pri: rgba(255, 255, 255, 0.05);

    /* Typography */
    --font-sans: 'Plus Jakarta Sans', Helvetica, Arial, sans-serif;
    --font-mono: 'IBM Plex Mono', ui-monospace, 'SF Mono', Menlo, monospace;
    --font-pixel: 'Silkscreen', 'IBM Plex Mono', monospace;

    /* Exact Adyen Radii & Easing */
    --radius-receipt: 0px;
    --radius-chip: 4px;
    --radius-btn: 6px;
    --ease-ui: cubic-bezier(0.4, 0, 0.2, 1);
    --ease-quint: cubic-bezier(0.23, 1, 0.32, 1);
    --ease-expo: cubic-bezier(0.19, 1, 0.22, 1);
}

/* ==========================================================================
   ANIMATIONS (Quint / Expo reveals, Receipt Print Slide-Down, Marquee Ticker)
   ========================================================================== */
@keyframes uiReveal {
    from { opacity: 0; transform: translateY(10px); }
    to { opacity: 1; transform: translateY(0); }
}

@keyframes receiptPrint {
    from { opacity: 0; transform: translateY(-14px); }
    to { opacity: 1; transform: translateY(0); }
}

@keyframes barGrowX {
    from { transform: scaleX(0); }
    to { transform: scaleX(1); }
}

@keyframes marqueeScroll {
    0% { transform: translateX(0%); }
    100% { transform: translateX(-50%); }
}

@keyframes statusBlink {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.35; }
}

/* ==========================================================================
   BASE MIDNIGHT NAVY CANVAS (#001222) — ZERO DROP SHADOWS
   ========================================================================== */
.stApp {
    font-family: var(--font-sans);
    background-color: var(--color-black-3200);
    background-image: linear-gradient(180deg, rgba(2, 55, 102, 0.0) 58%, rgba(2, 55, 102, 0.36) 100%);
    background-attachment: fixed;
    color: var(--color-white);
    font-size: 15px;
    line-height: 1.48;
    -webkit-font-smoothing: antialiased;
    overflow-x: hidden;
}

code, pre {
    font-family: var(--font-mono) !important;
    background-color: #07192B !important;
    color: #F0FAFA !important;
    border: 1px solid var(--main-elevated);
    border-radius: 3px;
}

/* Protect Streamlit Material Symbols icons */
[data-testid="stIconMaterial"],
.material-symbols-rounded,
.material-symbols-outlined {
    font-family: "Material Symbols Rounded", "Material Symbols Outlined", sans-serif !important;
}

.stHtml {
    margin: 0 !important;
    padding: 0 !important;
}

header[data-testid="stHeader"] {
    background: #001222 !important;
    backdrop-filter: none !important;
    border-bottom: 2px solid var(--color-green-900);
}

.block-container,
div[data-testid="stMainBlockContainer"] {
    padding-top: 3.9rem !important;
    padding-bottom: 3rem;
    padding-left: clamp(0.9rem, 2.4vw, 2.4rem) !important;
    padding-right: clamp(0.9rem, 2.4vw, 2.4rem) !important;
    max-width: 1280px;
}

.stApp h1, .stApp h2, .stApp h3 {
    font-family: var(--font-sans);
    color: var(--color-white);
    letter-spacing: -0.02em;
    text-wrap: balance;
}

.stApp p, .stApp li, .stApp label, .stCaption {
    color: var(--main-strong);
}

button:focus-visible,
a:focus-visible,
input:focus-visible,
textarea:focus-visible,
select:focus-visible,
summary:focus-visible {
    outline: 2px solid var(--color-green-900) !important;
    outline-offset: 2px !important;
}

/* ==========================================================================
   ADYEN BFCM TOP HEADER BAR (Brand + Boxed Tag + Split Status Pill)
   ========================================================================== */
.adyen-topbar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 12px;
    padding: 10px 0 14px 0;
    margin-bottom: 14px;
    border-bottom: 1px solid var(--main-light-sec);
    animation: uiReveal 420ms var(--ease-quint) both;
}

.adyen-brand-row {
    display: inline-flex;
    align-items: center;
    gap: 10px;
}

.adyen-wordmark {
    font-family: var(--font-sans);
    font-size: 1.18rem;
    font-weight: 700;
    letter-spacing: -0.03em;
    color: var(--color-green-900);
}

.adyen-boxed-tag {
    font-family: var(--font-mono);
    font-size: 0.72rem;
    font-weight: 500;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    color: var(--color-white);
    border: 1px solid var(--main-elevated);
    border-radius: var(--radius-chip);
    padding: 4px 8px;
}

.adyen-crumb {
    font-family: var(--font-mono);
    font-size: 0.75rem;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: var(--main-contrast);
}

.adyen-crumb strong {
    color: var(--color-white);
}

.adyen-split-pill {
    display: inline-flex;
    align-items: stretch;
    font-family: var(--font-mono);
    font-variant-numeric: tabular-nums;
    font-size: 0.72rem;
    font-weight: 500;
    text-transform: uppercase;
    color: var(--color-white);
}

.adyen-split-left {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    border: 1px solid var(--main-elevated);
    border-right: 0;
    border-radius: 4px 0 0 4px;
    padding: 5px 9px;
    background: var(--color-black-2800);
}

.adyen-split-right {
    display: inline-flex;
    align-items: center;
    border: 1px solid var(--main-elevated);
    border-radius: 0 4px 4px 0;
    padding: 5px 9px;
    background: rgba(255, 255, 255, 0.04);
    color: var(--main-strong);
}

.live-dot-green {
    width: 7px;
    height: 7px;
    border-radius: 9999px;
    background: var(--color-green-900);
    display: inline-block;
    animation: statusBlink 2.2s ease-in-out infinite;
}

.live-dot-red {
    width: 7px;
    height: 7px;
    border-radius: 9999px;
    background: var(--color-red-1500);
    display: inline-block;
}

/* ==========================================================================
   MONUMENTAL HERO STATEMENT + MONOSPACE CHAPTER MARQUEE RIBBON
   ========================================================================== */
.adyen-hero-band {
    padding: 8px 0 18px 0;
    animation: uiReveal 500ms var(--ease-quint) both;
}

.adyen-pixel-display {
    font-family: var(--font-pixel);
    font-size: clamp(1.75rem, 3.6vw, 3.15rem);
    font-weight: 400;
    line-height: 0.96;
    letter-spacing: -0.04em;
    text-transform: uppercase;
    color: var(--color-white);
    margin: 0 0 10px 0;
}

.adyen-pixel-display span {
    color: var(--color-green-900);
}

.adyen-hero-lead {
    font-size: 0.96rem;
    color: var(--main-strong);
    max-width: 68ch;
    margin: 0;
    line-height: 1.5;
}

.adyen-marquee-wrap {
    width: 100%;
    overflow: hidden;
    border-top: 1px solid var(--main-elevated);
    border-bottom: 1px solid var(--main-elevated);
    background: rgba(26, 43, 59, 0.45);
    padding: 8px 0;
    margin: 14px 0 18px 0;
    white-space: nowrap;
}

.adyen-marquee-track {
    display: inline-block;
    font-family: var(--font-mono);
    font-size: 0.74rem;
    font-weight: 500;
    letter-spacing: 0.09em;
    text-transform: uppercase;
    color: var(--main-strong);
    animation: marqueeScroll 55s linear infinite;
}

.adyen-marquee-track span {
    color: var(--color-green-900);
    margin: 0 14px;
}

/* ==========================================================================
   MONUMENTAL PIXEL KPI GRID (Hairline-Separated, Zero Drop Shadow)
   ========================================================================== */
.adyen-kpi-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(215px, 1fr));
    border-top: 1px solid var(--main-elevated);
    border-bottom: 1px solid var(--main-elevated);
    margin: 0 0 22px 0;
}

.adyen-kpi-cell {
    padding: 18px 16px;
    border-right: 1px solid var(--main-light-sec);
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 6px;
    min-width: 0;
    animation: uiReveal 460ms var(--ease-quint) both;
    transition: background-color 200ms var(--ease-ui);
}

.adyen-kpi-cell:last-child { border-right: none; }
.adyen-kpi-cell:nth-child(2) { animation-delay: 80ms; }
.adyen-kpi-cell:nth-child(3) { animation-delay: 160ms; }
.adyen-kpi-cell:nth-child(4) { animation-delay: 240ms; }

.adyen-kpi-cell:hover {
    background: var(--main-light-pri);
}

.adyen-kpi-lbl {
    font-family: var(--font-mono);
    font-size: 0.70rem;
    font-weight: 500;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--main-contrast);
}

.adyen-kpi-num {
    font-family: var(--font-pixel);
    font-variant-numeric: tabular-nums;
    font-size: clamp(1.45rem, 2.2vw, 2.05rem);
    font-weight: 400;
    line-height: 0.96;
    letter-spacing: -0.04em;
    color: var(--color-green-900);
}

.adyen-kpi-sub {
    font-size: 0.79rem;
    color: var(--main-strong);
    line-height: 1.4;
}

/* ==========================================================================
   SECTION HEADINGS & LIVE TELEMETRY CHIPS
   ========================================================================== */
.adyen-section-head {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    flex-wrap: wrap;
    gap: 8px;
    margin: 22px 0 12px 0;
    padding-bottom: 8px;
    border-bottom: 1px solid var(--main-elevated);
}

.adyen-section-head h2 {
    font-family: var(--font-sans) !important;
    font-size: 1.18rem;
    font-weight: 600;
    color: var(--color-white) !important;
    margin: 0;
}

.adyen-section-head span {
    font-family: var(--font-mono);
    font-size: 0.72rem;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: var(--main-contrast);
}

.telemetry-strip {
    display: flex;
    flex-wrap: wrap;
    gap: 7px;
    margin: 6px 0 12px 0;
}

.tel-chip {
    display: inline-flex;
    align-items: center;
    font-family: var(--font-mono);
    font-variant-numeric: tabular-nums;
    font-size: 0.71rem;
    font-weight: 500;
    text-transform: uppercase;
    padding: 4px 9px;
    border-radius: var(--radius-chip);
    background: var(--color-black-2800);
    border: 1px solid var(--main-elevated);
    color: var(--color-white);
}

.tel-chip-ok {
    border-color: var(--color-green-900);
    color: var(--paper-mint);
}

.tel-chip-warn {
    border-color: var(--color-yellow-600);
    color: var(--paper-butter);
}

/* ==========================================================================
   SIGNATURE PHYSICAL THERMAL RECEIPT CARD (0px radius + Zigzag + Barcode!)
   ========================================================================== */
.receipt-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(255px, 1fr));
    gap: 18px;
    margin: 8px 0 16px 0;
    align-items: stretch;
}

.adyen-receipt {
    position: relative;
    border-radius: 0px;
    padding: 20px 18px 18px 18px;
    color: #001222;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 10px;
    min-width: 0;
    border: 1px solid transparent;
    animation: receiptPrint 520ms var(--ease-quint) both;
    transition: transform 280ms var(--ease-quint), border-color 180ms var(--ease-ui), outline-color 180ms var(--ease-ui);
    outline: 1px solid transparent;
    outline-offset: 5px;
}

.adyen-receipt:nth-child(2) { animation-delay: 110ms; }

.adyen-receipt:hover {
    outline: 1px solid #ffffff;
    transform: translateY(-3px) rotate(-0.35deg);
}

/* Zigzag serrated thermal paper edge top & bottom (pure CSS, DOMPurify-safe) */
.receipt-zig-top {
    height: 8px;
    margin: -20px -18px 6px -18px;
    background:
        linear-gradient(135deg, #001222 50%, transparent 50%) 0 0 / 12px 12px repeat-x,
        linear-gradient(225deg, #001222 50%, transparent 50%) 0 0 / 12px 12px repeat-x;
}

.receipt-zig-bottom {
    height: 8px;
    margin: 6px -18px -18px -18px;
    background:
        linear-gradient(315deg, #001222 50%, transparent 50%) 0 0 / 12px 12px repeat-x,
        linear-gradient(45deg, #001222 50%, transparent 50%) 0 0 / 12px 12px repeat-x;
}

.receipt-cat-tag {
    display: inline-block;
    align-self: center;
    font-family: var(--font-mono);
    font-size: 0.67rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    padding: 3px 9px;
    border: 1px solid #001222;
}

.receipt-model-title {
    font-family: var(--font-sans);
    font-size: 1.15rem;
    font-weight: 700;
    color: #001222;
    text-align: center;
    line-height: 1.18;
    margin: 2px 0 0 0;
}

.receipt-model-sub {
    font-family: var(--font-mono);
    font-size: 0.70rem;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: #303E4B;
    text-align: center;
}

.receipt-rule {
    border: 0;
    border-top: 1px dashed rgba(0, 18, 34, 0.36);
    margin: 2px 0;
}

.receipt-big-stat {
    text-align: center;
    padding: 4px 0;
}

.receipt-big-label {
    font-family: var(--font-mono);
    font-size: 0.66rem;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: #303E4B;
}

.receipt-big-num {
    font-family: var(--font-pixel);
    font-variant-numeric: tabular-nums;
    font-size: 2.05rem;
    line-height: 0.96;
    letter-spacing: -0.04em;
    color: #001222;
    margin-top: 4px;
}

.receipt-kv-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-family: var(--font-mono);
    font-variant-numeric: tabular-nums;
    font-size: 0.74rem;
    color: #102435;
    padding: 2px 0;
}

.receipt-kv-row strong {
    color: #001222;
    font-weight: 700;
}

.receipt-rank-dot {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 17px;
    height: 17px;
    border-radius: 9999px;
    background: #001222;
    color: #FFFFFF;
    font-family: var(--font-mono);
    font-size: 0.65rem;
    font-weight: 700;
    margin-right: 6px;
    flex-shrink: 0;
}

.receipt-barcode {
    height: 22px;
    width: 100%;
    margin-top: 4px;
    background: repeating-linear-gradient(
        90deg,
        #001222 0 2px, transparent 2px 4px,
        #001222 4px 7px, transparent 7px 9px,
        #001222 9px 10px, transparent 10px 13px,
        #001222 13px 16px, transparent 16px 18px,
        #001222 18px 19px, transparent 19px 23px
    );
}

.receipt-footer-meta {
    display: flex;
    justify-content: space-between;
    font-family: var(--font-mono);
    font-size: 0.64rem;
    text-transform: uppercase;
    color: #303E4B;
}

/* ==========================================================================
   ALTERNATING WARM SAND EDITORIAL BAND (#f6f5f4 — Adyen /report Signature!)
   ========================================================================== */
.adyen-sand-band {
    background: var(--color-sand-100);
    color: #001222;
    border: 1px solid #001222;
    border-radius: 0px;
    padding: clamp(18px, 2.4vw, 28px);
    margin: 18px 0;
    animation: uiReveal 480ms var(--ease-quint) both;
}

.sand-header {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    flex-wrap: wrap;
    gap: 8px;
    padding-bottom: 12px;
    margin-bottom: 16px;
    border-bottom: 1px solid rgba(0, 18, 34, 0.22);
}

.sand-title {
    font-family: var(--font-pixel);
    font-size: clamp(1.15rem, 1.9vw, 1.65rem);
    letter-spacing: -0.03em;
    text-transform: uppercase;
    color: #001222;
    margin: 0;
}

.sand-sub {
    font-family: var(--font-mono);
    font-size: 0.72rem;
    text-transform: uppercase;
    color: #5C6874;
}

.sand-insight-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 14px;
    align-items: stretch;
}

.sand-box {
    background: #FFFFFF;
    border: 1px solid #001222;
    border-radius: 0px;
    padding: 16px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 8px;
    min-width: 0;
    transition: background-color 180ms var(--ease-ui);
}

.sand-box:hover {
    background: #EFEEED;
}

.sand-box-top {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
}

.sand-index-sq {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 24px;
    height: 24px;
    background: #001222;
    color: #FFFFFF;
    font-family: var(--font-mono);
    font-size: 0.76rem;
    font-weight: 700;
}

.sand-metric-pixel {
    font-family: var(--font-pixel);
    font-variant-numeric: tabular-nums;
    font-size: 1.55rem;
    line-height: 0.96;
    letter-spacing: -0.04em;
    color: #007F41;
}

.sand-box-title {
    font-family: var(--font-sans);
    font-size: 0.94rem;
    font-weight: 700;
    color: #001222;
    line-height: 1.3;
}

.sand-box-desc {
    font-size: 0.82rem;
    color: #303E4B;
    line-height: 1.48;
}

/* ==========================================================================
   MCVE RECEIPT GAUGE, CALLOUTS & ERROR CARDS
   ========================================================================== */
.adyen-panel {
    background: rgba(26, 43, 59, 0.42);
    border: 1px solid var(--main-elevated);
    border-radius: 0px;
    padding: 16px 18px;
    margin-bottom: 12px;
    animation: uiReveal 420ms var(--ease-quint) both;
}

.gauge-panel {
    display: flex;
    align-items: center;
    gap: 18px;
    flex-wrap: wrap;
}

.gauge-ring-wrap {
    position: relative;
    width: 88px;
    height: 88px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
}

.gauge-ring-inner {
    width: 70px;
    height: 70px;
    border-radius: 50%;
    background: #001222;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    font-family: var(--font-pixel);
    font-variant-numeric: tabular-nums;
}

.coach-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(235px, 1fr));
    gap: 10px;
    align-items: stretch;
}

.coach-card {
    background: #F6F5F4;
    border: 1px solid #001222;
    border-radius: 0px;
    padding: 14px 15px;
    color: #001222;
    display: flex;
    flex-direction: column;
    gap: 6px;
    min-width: 0;
}

.coach-head {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
}

.coach-title {
    font-size: 0.86rem;
    font-weight: 700;
    color: #001222;
}

.status-pill {
    font-family: var(--font-mono);
    font-variant-numeric: tabular-nums;
    font-size: 0.67rem;
    font-weight: 700;
    padding: 2px 7px;
    border-radius: 2px;
    white-space: nowrap;
}

.pill-pass { background: #2DFD96; color: #001222; border: 1px solid #001222; }
.pill-warn { background: #F7F0AF; color: #001222; border: 1px solid #001222; }
.pill-fail { background: #F73F01; color: #FFFFFF; border: 1px solid #001222; }

.adyen-callout {
    background: var(--color-black-2800);
    border: 1px solid var(--main-elevated);
    border-left: 3px solid var(--color-green-900);
    border-radius: 0px;
    padding: 11px 14px;
    font-size: 0.85rem;
    color: var(--main-strong);
    line-height: 1.5;
    margin: 8px 0 12px 0;
}

.error-alert-box {
    background: rgba(247, 63, 1, 0.14);
    border: 1px solid var(--color-red-1500);
    border-left: 4px solid var(--color-red-1500);
    border-radius: 0px;
    padding: 11px 14px;
    color: #FFFFFF;
    font-size: 0.86rem;
    margin-bottom: 12px;
}

.case-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(275px, 1fr));
    gap: 12px;
    align-items: stretch;
    margin-top: 8px;
}

.case-card {
    background: #F6F5F4;
    border: 1px solid #001222;
    border-top: 4px solid #001222;
    border-radius: 0px;
    padding: 15px 16px;
    color: #001222;
    display: flex;
    flex-direction: column;
    gap: 6px;
    min-width: 0;
    transition: opacity 180ms var(--ease-ui), transform 220ms var(--ease-quint);
}

.case-card:hover {
    transform: translateY(-2px);
}

.case-card-dim {
    opacity: 0.28;
    filter: grayscale(0.8);
}

/* ==========================================================================
   SIDEBAR & STREAMLIT NATIVE WIDGETS — EXACT ADYEN RADII (4px / 6px)
   ========================================================================== */
div[data-testid="stSidebar"] {
    background-color: #07182B;
    border-right: 1px solid var(--main-light-sec);
}

.sb-brand {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 4px 2px 12px 2px;
    border-bottom: 1px solid var(--main-light-sec);
    margin-bottom: 12px;
}

.sb-section-tag {
    font-family: var(--font-mono);
    font-size: 0.66rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.09em;
    color: var(--main-contrast);
    margin: 14px 0 7px 0;
}

.sb-node-card {
    background: var(--color-black-2800);
    border: 1px solid var(--main-elevated);
    border-radius: var(--radius-chip);
    padding: 8px 10px;
    margin-bottom: 7px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-family: var(--font-mono);
    font-size: 0.72rem;
    color: var(--color-white);
}

/* Primary Pill = Solid #FFFFFF bg + #001222 ink (Exact Adyen Explore/Report Active Pill!) */
.stButton > button {
    min-height: 44px !important;
    border-radius: var(--radius-chip) !important;
    font-family: var(--font-mono) !important;
    font-weight: 600 !important;
    font-size: 0.75rem !important;
    text-transform: uppercase !important;
    letter-spacing: 0.04em !important;
    cursor: pointer !important;
    touch-action: manipulation !important;
    box-shadow: none !important;
    transition: background-color 250ms var(--ease-ui), color 250ms var(--ease-ui), border-color 250ms var(--ease-ui) !important;
}

.stButton > button[kind="primary"],
div[data-testid="stFormSubmitButton"] > button {
    min-height: 46px !important;
    background-color: #FFFFFF !important;
    border: 1px solid #FFFFFF !important;
    color: #001222 !important;
    border-radius: var(--radius-btn) !important;
    font-family: var(--font-mono) !important;
    font-weight: 700 !important;
}

.stButton > button[kind="primary"]:hover,
div[data-testid="stFormSubmitButton"] > button:hover {
    background-color: var(--color-green-900) !important;
    border-color: var(--color-green-900) !important;
    color: #001222 !important;
}

.stButton > button[kind="secondary"] {
    background-color: var(--color-black-2800) !important;
    border: 1px solid var(--main-elevated) !important;
    color: var(--color-white) !important;
    backdrop-filter: blur(2px);
}

.stButton > button[kind="secondary"]:hover {
    background-color: #FFFFFF !important;
    border-color: #FFFFFF !important;
    color: #001222 !important;
}

/* Exact Adyen Tabs */
div[data-testid="stTabs"] [role="tablist"] {
    gap: 6px;
    background: var(--color-black-2800);
    border: 1px solid var(--main-elevated);
    border-radius: var(--radius-chip);
    padding: 4px;
    overflow-x: auto;
}

div[data-testid="stTabs"] button[role="tab"] {
    min-height: 38px;
    border-radius: 4px !important;
    padding: 5px 13px !important;
    font-family: var(--font-mono) !important;
    font-weight: 600 !important;
    font-size: 0.74rem !important;
    text-transform: uppercase !important;
    color: var(--main-strong) !important;
    border: none !important;
}

div[data-testid="stTabs"] button[role="tab"]:hover {
    background: rgba(255, 255, 255, 0.12) !important;
    color: #FFFFFF !important;
}

div[data-testid="stTabs"] button[role="tab"][aria-selected="true"] {
    background: #FFFFFF !important;
    color: #001222 !important;
}

div[data-testid="stTabs"] [data-baseweb="tab-highlight"] {
    display: none !important;
}

/* Forms & Inputs */
div[data-testid="stForm"] {
    background: rgba(26, 43, 59, 0.42);
    border: 1px solid var(--main-elevated);
    border-radius: 0px;
    padding: 18px 20px;
}

div[data-testid="stForm"] input,
div[data-testid="stForm"] textarea,
div[data-testid="stTextInput"] input {
    background-color: #001222 !important;
    color: #FFFFFF !important;
    border: 1px solid var(--main-elevated) !important;
    border-radius: var(--radius-chip) !important;
    font-size: 0.90rem !important;
}

div[data-testid="stForm"] input:focus,
div[data-testid="stForm"] textarea:focus,
div[data-testid="stTextInput"] input:focus {
    border-color: var(--color-green-900) !important;
    box-shadow: none !important;
}

div[role="radiogroup"] { gap: 7px !important; }

div[role="radiogroup"] label[data-baseweb="radio"] {
    min-height: 42px;
    background: var(--color-black-2800);
    border: 1px solid var(--main-elevated);
    border-radius: var(--radius-chip);
    padding: 5px 12px;
    cursor: pointer;
}

div[role="radiogroup"] label[data-baseweb="radio"]:has(input:checked) {
    background: #FFFFFF !important;
    border-color: #FFFFFF !important;
}

div[role="radiogroup"] label[data-baseweb="radio"]:has(input:checked) p {
    color: #001222 !important;
    font-weight: 700 !important;
}

div[data-testid="stExpander"] {
    background: rgba(26, 43, 59, 0.42);
    border: 1px solid var(--main-elevated) !important;
    border-radius: 0px !important;
}

div[data-testid="stDataFrame"] {
    overflow-x: auto;
    border-radius: 0px;
    border: 1px solid var(--main-elevated);
}

/* Mobile & Tablet Responsive Breakpoints (375px / 480px / 768px) */
@media (max-width: 768px) {
    .block-container,
    div[data-testid="stMainBlockContainer"] {
        padding-top: 3.8rem !important;
    }
    .adyen-kpi-grid { grid-template-columns: repeat(2, 1fr); }
    .adyen-kpi-cell { border-right: none; border-bottom: 1px solid var(--main-light-sec); }
    .gauge-panel { flex-direction: column; align-items: flex-start; }
}

@media (max-width: 480px) {
    .adyen-kpi-grid, .receipt-grid, .sand-insight-grid, .coach-grid, .case-grid {
        grid-template-columns: 1fr;
    }
}

/* Full WCAG Reduced Motion Support */
@media (prefers-reduced-motion: reduce) {
    *, *::before, *::after {
        animation-duration: 0.01ms !important;
        animation-iteration-count: 1 !important;
        transition-duration: 0.01ms !important;
        scroll-behavior: auto !important;
    }
    .adyen-marquee-track { animation: none !important; }
}
</style>
"""
