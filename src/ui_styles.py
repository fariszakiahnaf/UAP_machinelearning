"""
EduAsk Blueprint Workbench — Visually Audited Hybrid Heron AI (#1) + Cal.com (#4) Design System.

Fixes every single Streamlit 1.65 DOM/CSS edge case verified in Chrome DevTools:
- Strict white text (#FFFFFF) on primary & form-submit buttons (never overridden by body p rules)
- Native React Aria st.tabs styling ([data-testid="stTabs"] [role="tab"][aria-selected="true"])
- Unified Inter + Space Grotesk + IBM Plex Mono across ALL native Streamlit inputs & labels
- Clean frosted transparent top stHeader + hidden Deploy chrome so scrolling never clips cards
- Distinct visual hierarchy: frosted Cal.com global nav bar vs compact Heron AI monospace pin chips
- Alive GPU micro-animations, hover lifts, tactile button bevels, radar halo pins, and Cal.com
  expo-out cubic-bezier(0.19, 1, 0.22, 1) transitions that work reliably across Windows desktop setups.
"""

from __future__ import annotations

PRESET_QUESTIONS = {
    "HQ · Pandas read_html": {
        "short_label": "01 · HQ Pandas",
        "pin_code": "01",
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
        "hint": "Pin [01] · Sample HQ (#34555135): judul spesifik, potongan kode minimal, traceback eksak, dan usaha pemecahan mandiri.",
    },
    "LQ_EDIT · SQL Server": {
        "short_label": "02 · LQ_EDIT SQL",
        "pin_code": "02",
        "title": "How to get all the child records from different tables based on given parent ID in sql server",
        "tags": "sql, sql-server",
        "body": (
            "I am having 4 different tables like select * from System select * from Set select * from Item "
            "select * from Versions. Now for each system Id there will be n no.of Sets , and foe each set "
            "there qill be n no. of Items and for each item there will be n no.of Versions. "
            "So, Now when i give SystemId then i have to retrieve all the records from Set and Items of each set "
            "and Versions of each Items in single storedprocedure."
        ),
        "hint": "Pin [02] · Sample LQ_EDIT (#34552974): masalah nyata namun banyak typo, tanpa skema tabel/contoh data, dan belum ada query JOIN.",
    },
    "LQ_CLOSE · Python List": {
        "short_label": "03 · LQ_CLOSE List",
        "pin_code": "03",
        "title": "Print list content in a given order",
        "tags": "python, list, python-2.7, for-loop",
        "body": (
            "lt = ['7,777.7', '777.7', '77,777.7', '77.7']\n"
            "How can I proceed to print the list content like this ? 7,777.7 777.7 77,777.7 77.7"
        ),
        "hint": "Pin [03] · Sample LQ_CLOSE (#34559136): terlalu singkat tanpa aturan urutan, kode percobaan, maupun pesan error — uji tombol Auto-Revise MCVE setelah inspeksi!",
    },
    "Disagreement · React Native": {
        "short_label": "04 · Drift React",
        "pin_code": "04",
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
        "hint": "Pin [04] · Model Drift (#34570193): Bi-LSTM keliru memprediksi LQ_EDIT, sedangkan DistilBERT tepat memprediksi HQ (96.8%).",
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
    "hint": "Revisi Terverifikasi HQ (MCVE 100/100): judul spesifik, potongan kode minimal, traceback ValueError eksak, dan usaha pemecahan mandiri!",
}

QUALITY_META = {
    "HQ": {
        "code": "PASS · HQ",
        "rule_ref": "EDU-MCVE §1.0",
        "badge": "HQ · Berkualitas Tinggi",
        "short_id": "Berkualitas Tinggi",
        "color": "#008A38",
        "bg": "#F0FDF4",
        "border": "#BBF7D0",
        "pin_bg": "#00A544",
        "bar": "#00A544",
        "summary": "Pertanyaan terstruktur & reproduktif: memuat konteks teknis lengkap, kode minimal, dan siap dijawab komunitas.",
    },
    "LQ_EDIT": {
        "code": "WARN · LQ_EDIT",
        "rule_ref": "EDU-MCVE §2.1",
        "badge": "LQ_EDIT · Perlu Perbaikan",
        "short_id": "Perlu Penyuntingan",
        "color": "#B45309",
        "bg": "#FFFBEB",
        "border": "#FDE68A",
        "pin_bg": "#D97706",
        "bar": "#F59E0B",
        "summary": "Inti pertanyaan dapat dipahami, namun memerlukan penyuntingan struktur, kode contoh, atau kejelasan detail.",
    },
    "LQ_CLOSE": {
        "code": "FAIL · LQ_CLOSE",
        "rule_ref": "EDU-MCVE §3.4",
        "badge": "LQ_CLOSE · Berisiko Ditutup",
        "short_id": "Berisiko Ditutup",
        "color": "#CC4510",
        "bg": "#FFF5F2",
        "border": "#FECACA",
        "pin_bg": "#F15534",
        "bar": "#F15534",
        "summary": "Pertanyaan terlalu umum atau singkat: minim kode reproduksi, traceback error, atau usaha pemecahan mandiri.",
    },
}

CHART_COLORS = {
    "bilstm_bg": "#E2E8F0",    # Visible light architectural slate fill
    "bilstm_fg": "#334155",    # Crisp CAD hatch ink
    "distilbert": "#F15534",   # Heron AI signature vermilion signal
    "ink": "#242424",          # Cal.com primary ink
    "emerald": "#00A544",      # Semantic pass / HQ
    "amber": "#D97706",        # Semantic warning / LQ_EDIT
    "vermilion": "#F15534",    # Semantic alert / LQ_CLOSE
    "muted": "#D1D5DB",        # Faded node in Focus Filter
    "grid": "#ECEEF2",
}

CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500;600;700&family=Inter:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap');

:root {
    --bg-vellum: #F6F5F0;
    --bg-card: #FFFFFF;
    --bg-surface-2: #FAF9F5;
    --bg-well: #F3F4F6;
    --bg-glass: rgba(255, 255, 255, 0.82);

    --ink-primary: #242424;
    --ink-charcoal: #282828;
    --ink-body: #374151;
    --ink-subtle: #5F6570;
    --ink-muted: #6A6E78;

    --line-hairline: #E5E7EB;
    --line-card: #DEE1E6;

    --accent-vermilion: #F15534;
    --accent-vermilion-dark: #CC4510;
    --accent-emerald: #00A544;
    --accent-amber: #D97706;

    --shadow-lift: 0 0 0 1px rgba(15, 35, 75, 0.06), 0 1px 2px rgba(15, 35, 75, 0.04);
    --shadow-float: 0 0 0 1px rgba(15, 35, 75, 0.07), 0 6px 20px -6px rgba(15, 35, 75, 0.12);
    --shadow-well: inset 0 1px 3px rgba(15, 35, 75, 0.10), inset 0 0 0 1px rgba(15, 35, 75, 0.05), 0 1px 0 #FFFFFF;
    --shadow-btn-primary: inset 0 1px 0 rgba(255, 255, 255, 0.18), 0 2px 4px rgba(15, 35, 75, 0.14);

    --font-display: 'Space Grotesk', system-ui, sans-serif;
    --font-body: 'Inter', system-ui, -apple-system, sans-serif;
    --font-mono: 'IBM Plex Mono', ui-monospace, 'SF Mono', Menlo, monospace;

    --rad-sm: 8px;
    --rad-md: 10px;
    --rad-btn: 12px;
    --rad-card: 16px;
    --rad-faq: 18px;
    --ease-expo: cubic-bezier(0.19, 1, 0.22, 1);
    --ease-ui: cubic-bezier(0.4, 0, 0.2, 1);
}

/* ==========================================================================
   PURPOSEFUL GPU ANIMATIONS (Always smooth & tactile across devices)
   ========================================================================== */
@keyframes hpReveal {
    from { opacity: 0; transform: translateY(14px); }
    to { opacity: 1; transform: translateY(0); }
}

@keyframes barGrowX {
    from { transform: scaleX(0); }
    to { transform: scaleX(1); }
}

@keyframes radarHalo {
    0% { box-shadow: 0 0 0 0 rgba(241, 85, 52, 0.44); }
    70% { box-shadow: 0 0 0 11px rgba(241, 85, 52, 0); }
    100% { box-shadow: 0 0 0 0 rgba(241, 85, 52, 0); }
}

@keyframes liveDotPulse {
    0% { box-shadow: 0 0 0 0 rgba(0, 165, 68, 0.48); }
    70% { box-shadow: 0 0 0 7px rgba(0, 165, 68, 0); }
    100% { box-shadow: 0 0 0 0 rgba(0, 165, 68, 0); }
}

@keyframes scanSweep {
    0% { transform: translateX(-100%); opacity: 0; }
    20% { opacity: 0.7; }
    80% { opacity: 0.7; }
    100% { transform: translateX(400%); opacity: 0; }
}

@keyframes ringPop {
    from { opacity: 0; transform: scale(0.88); }
    to { opacity: 1; transform: scale(1); }
}

/* ==========================================================================
   BASE DRAFTING-GRID CANVAS + UNIFIED TYPOGRAPHY (NO SOURCE SANS LEAKS)
   ========================================================================== */
.stApp {
    font-family: var(--font-body) !important;
    color: var(--ink-primary);
    background-color: var(--bg-vellum);
    background-image:
        linear-gradient(to right, rgba(15, 35, 75, 0.048) 1px, transparent 1px),
        linear-gradient(to bottom, rgba(15, 35, 75, 0.048) 1px, transparent 1px);
    background-size: 32px 32px;
    font-size: 14.5px;
    line-height: 1.52;
    -webkit-font-smoothing: antialiased;
    overflow-x: hidden;
}

/* Unify font across Streamlit widgets WITHOUT touching Material Symbols icons */
.stApp [data-testid="stMarkdownContainer"],
.stApp [data-testid="stMarkdownContainer"] p,
.stApp [data-testid="stMarkdownContainer"] li,
.stApp label,
.stApp input,
.stApp textarea,
.stApp select {
    font-family: var(--font-body) !important;
}

code, pre {
    font-family: var(--font-mono) !important;
    background-color: #F3F4F6 !important;
    color: #1F2937 !important;
    border: 1px solid #E5E7EB;
    border-radius: 6px;
}

/* Protect Streamlit Material Symbols icons strictly */
[data-testid="stIconMaterial"],
.material-symbols-rounded,
.material-symbols-outlined {
    font-family: "Material Symbols Rounded", "Material Symbols Outlined", sans-serif !important;
}

.stHtml {
    margin: 0 !important;
    padding: 0 !important;
}

/* Clean frosted transparent Streamlit header — zero ugly beige cut-off or Deploy noise */
header[data-testid="stHeader"] {
    background: rgba(246, 245, 240, 0.72) !important;
    backdrop-filter: blur(12px) !important;
    -webkit-backdrop-filter: blur(12px) !important;
    border-bottom: 1px solid rgba(15, 35, 75, 0.06) !important;
    height: 2.9rem !important;
    min-height: 2.9rem !important;
}

[data-testid="stDecoration"],
[data-testid="stDeployButton"],
[data-testid="stAppDeployButton"],
.stAppDeployButton {
    display: none !important;
}

.block-container,
div[data-testid="stMainBlockContainer"] {
    padding-top: 3.45rem !important;
    padding-bottom: 3.2rem;
    padding-left: clamp(0.9rem, 2.4vw, 2.4rem) !important;
    padding-right: clamp(0.9rem, 2.4vw, 2.4rem) !important;
    max-width: 1320px;
}

.stApp h1, .stApp h2, .stApp h3 {
    font-family: var(--font-display) !important;
    color: var(--ink-primary);
    letter-spacing: -0.02em;
    text-wrap: balance;
}

/* Body text color ONLY outside buttons/tabs/pills so primary button text stays pure #FFFFFF! */
.stApp [data-testid="stMarkdownContainer"] p:not(button p):not([role="tab"] p) {
    color: var(--ink-body);
}

button:focus-visible,
a:focus-visible,
input:focus-visible,
textarea:focus-visible,
select:focus-visible,
summary:focus-visible {
    outline: 2px solid var(--accent-vermilion) !important;
    outline-offset: 2px !important;
}

/* ==========================================================================
   CAL.COM FLOATING FROSTED TOP SHELL + 4-CORNER RIVETED ICON TILE
   ========================================================================== */
.hybrid-topshell {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 10px;
    background: var(--bg-glass);
    backdrop-filter: blur(14px);
    -webkit-backdrop-filter: blur(14px);
    border: 1px solid var(--line-card);
    border-radius: var(--rad-card);
    box-shadow: var(--shadow-float);
    padding: 10px 16px;
    margin-bottom: 10px;
    animation: hpReveal 480ms var(--ease-expo) both;
}

.shell-brand {
    display: inline-flex;
    align-items: center;
    gap: 10px;
}

.rivet-tile {
    width: 36px;
    height: 36px;
    border-radius: 9px;
    border: 1px solid #DEE1E6;
    background:
        radial-gradient(circle at 4px 4px, #CBD5E1 1.3px, transparent 1.4px),
        radial-gradient(circle at calc(100% - 4px) 4px, #CBD5E1 1.3px, transparent 1.4px),
        radial-gradient(circle at 4px calc(100% - 4px), #CBD5E1 1.3px, transparent 1.4px),
        radial-gradient(circle at calc(100% - 4px) calc(100% - 4px), #CBD5E1 1.3px, transparent 1.4px),
        linear-gradient(180deg, #FFFFFF 0%, #EFEFEF 100%);
    box-shadow: inset 0 0 0 1.5px #FFFFFF, 0 1px 2px rgba(15, 35, 75, 0.06);
    display: inline-flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    transition: transform 240ms var(--ease-expo);
}

.rivet-tile:hover {
    transform: rotate(-4deg) scale(1.04);
}

.shell-title {
    font-family: var(--font-display);
    font-size: 1.04rem;
    font-weight: 700;
    color: var(--ink-primary);
    letter-spacing: -0.02em;
    line-height: 1.1;
}

.shell-sub {
    font-family: var(--font-mono);
    font-size: 0.67rem;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--ink-muted);
}

.shell-badges {
    display: inline-flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 8px;
}

.cal-pill-badge {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    min-height: 30px;
    background: #FFFFFF;
    border: 1px solid #E5E7EB;
    border-radius: var(--rad-sm);
    padding: 3px 10px 3px 5px;
    font-family: var(--font-mono);
    font-variant-numeric: tabular-nums;
    font-size: 0.71rem;
    font-weight: 500;
    color: var(--ink-primary);
    box-shadow: var(--shadow-lift);
    transition: border-color 150ms var(--ease-ui), transform 180ms var(--ease-expo);
}

.cal-pill-badge:hover {
    border-color: #282828;
    transform: translateY(-1px);
}

.cal-sub-chip {
    background: #F3F4F6;
    color: #242424;
    border-radius: 5px;
    padding: 2px 6px;
    font-size: 0.64rem;
    font-weight: 700;
    letter-spacing: 0.05em;
}

.cal-sub-chip-orange {
    background: var(--accent-vermilion);
    color: #FFFFFF;
}

.cal-sub-chip-green {
    background: #DCFCE7;
    color: #008A38;
}

.live-pulse-dot {
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: #00A544;
    display: inline-block;
    animation: liveDotPulse 2.1s infinite;
}

/* ==========================================================================
   CAL.COM KPI GRID + ROUNDED CHART CONTAINERS
   ========================================================================== */
.cal-kpi-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(215px, 1fr));
    gap: 12px;
    margin: 0 0 16px 0;
    align-items: stretch;
}

.cal-kpi-card {
    background: #FFFFFF;
    border: 1px solid var(--line-card);
    border-radius: var(--rad-card);
    box-shadow: var(--shadow-lift);
    padding: 16px 18px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 6px;
    min-width: 0;
    animation: hpReveal 500ms var(--ease-expo) both;
    transition: transform 220ms var(--ease-expo), box-shadow 200ms var(--ease-ui), border-color 180ms var(--ease-ui);
}

.cal-kpi-card:nth-child(2) { animation-delay: 60ms; }
.cal-kpi-card:nth-child(3) { animation-delay: 120ms; }
.cal-kpi-card:nth-child(4) { animation-delay: 180ms; }

.cal-kpi-card:hover {
    border-color: #282828;
    box-shadow: var(--shadow-float);
    transform: translateY(-3px);
}

.cal-kpi-top {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
}

.cal-kpi-lbl {
    font-family: var(--font-mono);
    font-size: 0.68rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--ink-muted);
}

.cal-kpi-tag {
    font-family: var(--font-mono);
    font-size: 0.65rem;
    font-weight: 700;
    padding: 2px 6px;
    border-radius: 4px;
    background: #F3F4F6;
    color: #242424;
    white-space: nowrap;
}

.cal-kpi-tag-orange {
    background: rgba(241, 85, 52, 0.12);
    color: var(--accent-vermilion-dark);
}

.cal-kpi-val {
    font-family: var(--font-display);
    font-variant-numeric: tabular-nums;
    font-size: 1.72rem;
    font-weight: 700;
    letter-spacing: -0.025em;
    color: var(--ink-primary);
    line-height: 1.12;
}

.cal-kpi-sub {
    font-size: 0.78rem;
    color: var(--ink-subtle);
    line-height: 1.4;
    min-height: 2.8em;
}

/* Make every Plotly chart sit inside a crisp rounded Cal.com card */
div[data-testid="stPlotlyChart"] {
    background: #FFFFFF;
    border: 1px solid var(--line-card);
    border-radius: var(--rad-card);
    box-shadow: var(--shadow-lift);
    padding: 8px 10px 4px 10px;
    overflow: hidden;
    transition: border-color 180ms var(--ease-ui), box-shadow 200ms var(--ease-ui);
}

div[data-testid="stPlotlyChart"]:hover {
    border-color: #CBD5E1;
    box-shadow: var(--shadow-float);
}

/* ==========================================================================
   SECTION HEADERS, TELEMETRY WELL, DIAGNOSTIC VERDICTS & HERON CHECKLIST
   ========================================================================== */
.hybrid-sec-head {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    flex-wrap: wrap;
    gap: 8px;
    margin: 20px 0 10px 0;
    padding-bottom: 8px;
    border-bottom: 1px dashed rgba(40, 40, 40, 0.22);
}

.hybrid-sec-head h2 {
    font-family: var(--font-display) !important;
    font-size: 1.16rem;
    font-weight: 700;
    color: #242424 !important;
    margin: 0;
}

.hybrid-sec-head span {
    font-family: var(--font-mono);
    font-size: 0.70rem;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: var(--ink-muted);
}

.telemetry-well {
    display: flex;
    flex-wrap: wrap;
    gap: 7px;
    background: #F3F4F6;
    box-shadow: var(--shadow-well);
    border-radius: 12px;
    padding: 8px 10px;
    margin: 6px 0 12px 0;
}

.tel-chip {
    display: inline-flex;
    align-items: center;
    font-family: var(--font-mono);
    font-variant-numeric: tabular-nums;
    font-size: 0.70rem;
    font-weight: 600;
    padding: 3px 9px;
    border-radius: 6px;
    background: #FFFFFF;
    border: 1px solid #E5E7EB;
    color: #374151;
}

.tel-chip-ok {
    background: #F0FDF4;
    border-color: #BBF7D0;
    color: #008A38;
}

.tel-chip-warn {
    background: #FFF5F2;
    border-color: #FECACA;
    color: #CC4510;
}

.verdict-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(245px, 1fr));
    gap: 12px;
    margin: 6px 0 12px 0;
    align-items: stretch;
}

.verdict-card {
    background: #FFFFFF;
    border: 1px solid var(--line-card);
    border-radius: 14px;
    box-shadow: var(--shadow-lift);
    padding: 15px 17px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 9px;
    min-width: 0;
    animation: hpReveal 440ms var(--ease-expo) both;
    transition: transform 220ms var(--ease-expo), box-shadow 200ms var(--ease-ui);
}

.verdict-card:nth-child(2) { animation-delay: 75ms; }
.verdict-card:hover { transform: translateY(-2px); box-shadow: var(--shadow-float); }

.verdict-top {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
}

.verdict-pin-meta {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    font-family: var(--font-mono);
    font-size: 0.69rem;
    font-weight: 700;
    text-transform: uppercase;
}

.verdict-pin {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 22px;
    height: 22px;
    border-radius: 4px;
    color: #FFFFFF;
    font-size: 0.66rem;
    font-weight: 700;
    animation: radarHalo 2.6s infinite;
}

.verdict-latency {
    font-family: var(--font-mono);
    font-variant-numeric: tabular-nums;
    font-size: 0.69rem;
    background: #FFFFFF;
    border: 1px solid #E5E7EB;
    border-radius: 6px;
    padding: 2px 7px;
    color: #374151;
}

.verdict-badge {
    font-family: var(--font-display);
    font-size: 1.18rem;
    font-weight: 700;
    line-height: 1.2;
}

.progress-track {
    background: rgba(15, 35, 75, 0.08);
    border-radius: 999px;
    height: 7px;
    width: 100%;
    overflow: hidden;
}

.progress-fill {
    height: 100%;
    border-radius: 999px;
    transform-origin: left center;
    animation: barGrowX 620ms var(--ease-expo) both;
}

.cal-panel {
    background: #FFFFFF;
    border: 1px solid var(--line-card);
    border-radius: var(--rad-card);
    box-shadow: var(--shadow-lift);
    padding: 16px 18px;
    margin-bottom: 12px;
    animation: hpReveal 440ms var(--ease-expo) both;
}

.gauge-panel {
    display: flex;
    align-items: center;
    gap: 16px;
    flex-wrap: wrap;
}

.gauge-ring-wrap {
    position: relative;
    width: 84px;
    height: 84px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    animation: ringPop 460ms var(--ease-expo) both;
}

.gauge-ring-inner {
    width: 66px;
    height: 66px;
    border-radius: 50%;
    background: #FFFFFF;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    font-family: var(--font-display);
    font-variant-numeric: tabular-nums;
}

/* Signature Heron AI Hairline-Divided Checklist Inspector */
.heron-checklist {
    background: #FFFFFF;
    border: 1px solid var(--line-card);
    border-radius: var(--rad-card);
    box-shadow: var(--shadow-lift);
    overflow: hidden;
}

.heron-chk-row {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    gap: 14px;
    padding: 13px 18px;
    border-bottom: 1px solid #ECEEF2;
    transition: background-color 150ms var(--ease-ui), padding-left 180ms var(--ease-expo);
}

.heron-chk-row:last-child { border-bottom: none; }
.heron-chk-row:hover { background: #FAF9F5; padding-left: 22px; }

.heron-chk-code {
    font-family: var(--font-mono);
    font-size: 0.66rem;
    font-weight: 700;
    color: var(--accent-vermilion);
    letter-spacing: 0.05em;
    margin-bottom: 2px;
}

.heron-chk-title {
    font-size: 0.89rem;
    font-weight: 600;
    color: #242424;
    margin-bottom: 2px;
}

.heron-chk-advice {
    font-size: 0.80rem;
    color: var(--ink-subtle);
    line-height: 1.48;
}

.heron-chk-pill {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-family: var(--font-mono);
    font-variant-numeric: tabular-nums;
    font-size: 0.69rem;
    font-weight: 700;
    padding: 4px 10px;
    border-radius: 999px;
    white-space: nowrap;
    flex-shrink: 0;
}

.pill-pass { background: #F0FDF4; color: #008A38; border: 1px solid #BBF7D0; }
.pill-warn { background: #FFF5F2; color: #CC4510; border: 1px solid #FECACA; }
.pill-fail { background: #FEF2F2; color: #DC2626; border: 1px solid #FCA5A5; }

.cal-callout {
    background: #FFFFFF;
    border: 1px solid #DEE1E6;
    border-left: 3px solid var(--accent-vermilion);
    border-radius: 10px;
    box-shadow: var(--shadow-lift);
    padding: 11px 14px;
    font-size: 0.84rem;
    color: #374151;
    line-height: 1.5;
    margin: 8px 0 12px 0;
}

.error-alert-box {
    background: #FFF5F2;
    border: 1px solid #FCA5A5;
    border-left: 4px solid #F15534;
    border-radius: 10px;
    padding: 12px 15px;
    color: #7C2D12;
    font-size: 0.87rem;
    margin-bottom: 12px;
}

.case-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
    gap: 12px;
    align-items: stretch;
    margin-top: 8px;
}

.case-card {
    background: #FFFFFF;
    border: 1px solid var(--line-card);
    border-radius: 14px;
    box-shadow: var(--shadow-lift);
    padding: 15px 17px;
    display: flex;
    flex-direction: column;
    gap: 6px;
    min-width: 0;
    transition: transform 220ms var(--ease-expo), border-color 160ms var(--ease-ui), box-shadow 180ms var(--ease-ui), opacity 180ms var(--ease-ui);
}

.case-card:hover {
    border-color: #282828;
    box-shadow: var(--shadow-float);
    transform: translateY(-3px);
}

.case-card-dim {
    opacity: 0.26;
    filter: grayscale(0.8);
}

/* ==========================================================================
   FIX #1: CRYSTAL-CLEAR PRIMARY BUTTONS + SMOOTH TRANSITIONS ON ALL BUTTONS
   ========================================================================== */
div[data-testid="stSidebar"] {
    background-color: #FFFFFF;
    border-right: 1px solid #E5E7EB;
}

.sb-section-tag {
    font-family: var(--font-mono);
    font-size: 0.66rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--ink-muted);
    margin: 14px 0 7px 0;
}

.sb-node-card {
    background: #F9FAFB;
    border: 1px solid #E5E7EB;
    border-radius: 10px;
    padding: 8px 11px;
    margin-bottom: 7px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-family: var(--font-mono);
    font-size: 0.73rem;
    color: #242424;
}

.sb-dot {
    display: inline-block;
    width: 7px;
    height: 7px;
    border-radius: 50%;
    margin-right: 7px;
}

.stButton > button,
div[data-testid="stFormSubmitButton"] > button {
    min-height: 42px !important;
    border-radius: var(--rad-btn) !important;
    font-family: var(--font-body) !important;
    font-weight: 600 !important;
    font-size: 0.82rem !important;
    cursor: pointer !important;
    touch-action: manipulation !important;
    transition: background-color 160ms var(--ease-ui), border-color 160ms var(--ease-ui),
                box-shadow 180ms var(--ease-ui), transform 140ms var(--ease-expo) !important;
}

.stButton > button:active,
div[data-testid="stFormSubmitButton"] > button:active {
    transform: scale(0.98) !important;
    box-shadow: none !important;
}

/* Primary & Submit Button: Crisp #FFFFFF text on #242424 tactile beveled dark fill! */
.stButton > button[kind="primary"],
div[data-testid="stFormSubmitButton"] > button {
    background-color: #242424 !important;
    border: 1px solid #242424 !important;
    color: #FFFFFF !important;
    box-shadow: var(--shadow-btn-primary) !important;
}

.stButton > button[kind="primary"] *,
.stButton > button[kind="primary"] p,
div[data-testid="stFormSubmitButton"] > button *,
div[data-testid="stFormSubmitButton"] > button p {
    color: #FFFFFF !important;
    font-weight: 600 !important;
}

.stButton > button[kind="primary"]:hover,
div[data-testid="stFormSubmitButton"] > button:hover {
    background-color: #F15534 !important;
    border-color: #F15534 !important;
    transform: translateY(-1px) !important;
    box-shadow: 0 6px 16px -4px rgba(241, 85, 52, 0.42) !important;
}

/* Secondary Outlined Button */
.stButton > button[kind="secondary"] {
    background-color: #FFFFFF !important;
    border: 1px solid #DEE1E6 !important;
    color: #242424 !important;
    box-shadow: var(--shadow-lift) !important;
}

.stButton > button[kind="secondary"] *,
.stButton > button[kind="secondary"] p {
    color: #242424 !important;
}

.stButton > button[kind="secondary"]:hover {
    background-color: #FAF9F5 !important;
    border-color: #242424 !important;
    transform: translateY(-1px) !important;
    box-shadow: var(--shadow-float) !important;
}

/* ==========================================================================
   FIX #3: REACT ARIA ST.TABS (Streamlit 1.65 uses div[role="tab"]!)
   ========================================================================== */
div[data-testid="stTabs"] [role="tablist"] {
    display: flex !important;
    gap: 6px !important;
    background: #F3F4F6 !important;
    box-shadow: var(--shadow-well) !important;
    border: 1px solid #E5E7EB !important;
    border-radius: 12px !important;
    padding: 5px !important;
    margin-bottom: 14px !important;
    overflow-x: auto !important;
}

div[data-testid="stTabs"] [role="tab"] {
    min-height: 36px !important;
    border-radius: 9px !important;
    padding: 6px 14px !important;
    border: 1px solid transparent !important;
    background: transparent !important;
    cursor: pointer !important;
    transition: background-color 150ms var(--ease-ui), color 150ms var(--ease-ui),
                box-shadow 150ms var(--ease-ui), transform 140ms var(--ease-expo) !important;
}

div[data-testid="stTabs"] [role="tab"] p {
    font-family: var(--font-mono) !important;
    font-weight: 600 !important;
    font-size: 0.74rem !important;
    color: #5F6570 !important;
    margin: 0 !important;
}

div[data-testid="stTabs"] [role="tab"]:hover {
    background: rgba(255, 255, 255, 0.65) !important;
}

div[data-testid="stTabs"] [role="tab"]:hover p {
    color: #242424 !important;
}

div[data-testid="stTabs"] [role="tab"][aria-selected="true"],
div[data-testid="stTabs"] [role="tab"][data-selected="true"],
div[data-testid="stTabs"] [role="tab"][data-selected] {
    background: #FFFFFF !important;
    border-color: #DEE1E6 !important;
    box-shadow: var(--shadow-lift) !important;
}

div[data-testid="stTabs"] [role="tab"][aria-selected="true"] p,
div[data-testid="stTabs"] [role="tab"][data-selected="true"] p,
div[data-testid="stTabs"] [role="tab"][data-selected] p {
    color: #242424 !important;
    font-weight: 700 !important;
}

/* Hide raw Streamlit tab bottom underline indicator */
div[data-testid="stTabs"] [data-baseweb="tab-highlight"],
div[data-testid="stTabs"] [data-testid="stTabHighlight"] {
    display: none !important;
}

/* ==========================================================================
   FORMS, RADIOS & CAL.COM WHITE EXPANDER / FAQ ACCORDIONS
   ========================================================================== */
div[data-testid="stForm"] {
    background: #FFFFFF;
    border: 1px solid var(--line-card);
    border-radius: var(--rad-card);
    box-shadow: var(--shadow-lift);
    padding: 18px 20px;
}

div[data-testid="stForm"] input,
div[data-testid="stForm"] textarea,
div[data-testid="stTextInput"] input {
    font-family: var(--font-body) !important;
    background-color: #F3F4F6 !important;
    color: #242424 !important;
    border: 1px solid #E5E7EB !important;
    border-radius: 10px !important;
    font-size: 0.90rem !important;
    transition: background-color 150ms var(--ease-ui), border-color 150ms var(--ease-ui), box-shadow 150ms var(--ease-ui) !important;
}

div[data-testid="stForm"] input:focus,
div[data-testid="stForm"] textarea:focus,
div[data-testid="stTextInput"] input:focus {
    background-color: #FFFFFF !important;
    border-color: #242424 !important;
    box-shadow: 0 0 0 3px rgba(241, 85, 52, 0.14) !important;
}

div[role="radiogroup"] { gap: 7px !important; }

div[role="radiogroup"] label[data-baseweb="radio"] {
    min-height: 40px;
    background: #F9FAFB;
    border: 1px solid #E5E7EB;
    border-radius: 10px;
    padding: 5px 12px;
    cursor: pointer;
    transition: background-color 150ms var(--ease-ui), border-color 150ms var(--ease-ui);
}

div[role="radiogroup"] label[data-baseweb="radio"]:hover {
    border-color: #242424;
}

div[role="radiogroup"] label[data-baseweb="radio"]:has(input:checked) {
    background: #242424 !important;
    border-color: #242424 !important;
}

div[role="radiogroup"] label[data-baseweb="radio"]:has(input:checked) *,
div[role="radiogroup"] label[data-baseweb="radio"]:has(input:checked) p {
    color: #FFFFFF !important;
    font-weight: 600 !important;
}

/* Crisp White Cal.com Card Expander / FAQ Pill Rows */
div[data-testid="stExpander"] {
    background: #FFFFFF !important;
    border: 1px solid var(--line-card) !important;
    border-radius: var(--rad-faq) !important;
    box-shadow: var(--shadow-lift) !important;
    margin-bottom: 10px;
    transition: border-color 180ms var(--ease-expo), box-shadow 180ms var(--ease-expo), transform 180ms var(--ease-expo);
}

div[data-testid="stExpander"]:hover {
    border-color: #282828 !important;
}

div[data-testid="stExpander"]:has(details[open]) {
    border-color: #282828 !important;
    box-shadow: var(--shadow-float) !important;
}

div[data-testid="stExpander"] summary {
    min-height: 48px;
    padding: 4px 8px;
    cursor: pointer;
}

div[data-testid="stExpander"] summary p {
    font-family: var(--font-body) !important;
    font-weight: 600 !important;
    color: #242424 !important;
}

div[data-testid="stDataFrame"] {
    overflow-x: auto;
    border-radius: 14px;
    border: 1px solid #DEE1E6;
    background: #FFFFFF;
}

/* Responsive Breakpoints (375px / 480px / 768px) */
@media (max-width: 768px) {
    .block-container,
    div[data-testid="stMainBlockContainer"] {
        padding-top: 3.3rem !important;
    }
    .hybrid-topshell { padding: 8px 12px; border-radius: 14px; }
    .cal-kpi-grid { grid-template-columns: repeat(2, 1fr); }
    .heron-chk-row { flex-direction: column; gap: 6px; }
    .gauge-panel { flex-direction: column; align-items: flex-start; }
}

@media (max-width: 480px) {
    .cal-kpi-grid, .verdict-grid, .case-grid {
        grid-template-columns: 1fr;
    }
}
</style>
"""
