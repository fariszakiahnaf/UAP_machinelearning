"""
EduAsk Blueprint Workbench — Hybrid Heron AI (#1, Awwwards SOTD 7.7) + Cal.com (#4, Awwwards Nominee).

Fuses:
- Heron AI (Technical Drafting Blueprint):
  * Warm architectural drafting-paper canvas (#F6F5F0) with 32px CAD gridlines
  * Precision top ruler ticks, '+' corner crosshairs, bracketed monospace coordinates ([60,000], [01]..[05])
  * High-signal vermilion-orange (#F15534) numbered diagnostic pins with translucent radar halo
  * Hairline-divided inspector checklist rows with circular right-aligned status icons
- Cal.com (Live DevTools Extracted SaaS Tokens):
  * Floating frosted top navigation shell (rgba(244,244,244,0.78), blur(12px), 18px radius)
  * Pure #FFFFFF cards with navy-tinted micro-elevation (--shadow-hp-lift: 0 0 0 1px #0f234b0f, 0 1px 2px #0f234b0a)
  * Recessed #F3F4F6 input wells (--shadow-hp-well) & 4-corner riveted technical icon tiles
  * Tactile beveled #242424 primary CTA buttons (inset 0 1px 0 rgba(255,255,255,0.16), 14px radius)
  * #F3F4F6 pill FAQ accordions (20px radius), Cal.com expo-out curves cubic-bezier(0.19, 1, 0.22, 1) & 60ms stagger
"""

from __future__ import annotations

PRESET_QUESTIONS = {
    "HQ · Pandas read_html": {
        "short_label": "[01] HQ · Pandas",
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
        "hint": "Pin [01] · Sample HQ (#34555135): judul spesifik, potongan kode minimal, traceback eksak, dan usaha troubleshooting mandiri.",
    },
    "LQ_EDIT · SQL Server": {
        "short_label": "[02] LQ_EDIT · SQL",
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
        "short_label": "[03] LQ_CLOSE · List",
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
        "short_label": "[04] Drift · React",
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
    "bilstm": "#5F6570",       # Cal.com neutral charcoal-slate (hatched)
    "distilbert": "#F15534",   # Heron AI signature vermilion signal
    "ink": "#242424",          # Cal.com primary ink
    "emerald": "#00A544",      # Semantic pass / HQ
    "amber": "#D97706",        # Semantic warning / LQ_EDIT
    "vermilion": "#F15534",    # Semantic alert / LQ_CLOSE / active pin
    "muted": "#D1D5DB",        # Faded node in Focus Mode (⌘H)
    "grid": "#ECEEF2",
}

CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500;600;700&family=Inter:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap');

:root {
    /* Heron AI Drafting Canvas + Cal.com Crisp Surfaces */
    --bg-vellum: #F6F5F0;
    --bg-card: #FFFFFF;
    --bg-surface-2: #F9FAFB;
    --bg-well: #F3F4F6;
    --bg-glass: rgba(244, 244, 244, 0.78);

    --ink-primary: #242424;
    --ink-charcoal: #282828;
    --ink-body: #374151;
    --ink-subtle: #5F6570;
    --ink-muted: #6A6E78;

    --line-hairline: #E5E7EB;
    --line-card: #DEE1E6;
    --line-draft: rgba(40, 40, 40, 0.14);

    /* Heron AI Vermilion Signal + Cal.com Semantic Status */
    --accent-vermilion: #F15534;
    --accent-vermilion-dark: #CC4510;
    --accent-emerald: #00A544;
    --accent-amber: #D97706;

    /* Cal.com Navy-Tinted (#0f234b) Micro-Elevation Shadows */
    --shadow-lift: 0 0 0 1px rgba(15, 35, 75, 0.06), 0 1px 2px rgba(15, 35, 75, 0.04);
    --shadow-raised: inset 0 1px 0 #FFFFFF, 0 0 0 1px rgba(15, 35, 75, 0.07), 0 1px 2px rgba(15, 35, 75, 0.04);
    --shadow-float: 0 0 0 1px rgba(15, 35, 75, 0.06), 0 4px 14px -4px rgba(15, 35, 75, 0.10);
    --shadow-well: inset 0 1px 3px rgba(15, 35, 75, 0.10), inset 0 0 0 1px rgba(15, 35, 75, 0.05), 0 1px 0 #FFFFFF;
    --shadow-btn-primary: inset 0 1px 0 rgba(255, 255, 255, 0.16), 0 1px 2px rgba(0, 0, 0, 0.06);

    /* Typography */
    --font-display: 'Space Grotesk', system-ui, sans-serif;
    --font-body: 'Inter', system-ui, -apple-system, sans-serif;
    --font-mono: 'IBM Plex Mono', ui-monospace, 'SF Mono', Menlo, monospace;

    /* Cal.com Radii & Expo-Out Curves */
    --rad-sm: 8px;
    --rad-md: 10px;
    --rad-btn: 14px;
    --rad-card: 18px;
    --rad-faq: 20px;
    --ease-expo: cubic-bezier(0.19, 1, 0.22, 1);
    --ease-fly: cubic-bezier(0.22, 1, 0.36, 1);
    --ease-ui: cubic-bezier(0.4, 0, 0.2, 1);
}

/* ==========================================================================
   GPU-ACCELERATED MOTION (Cal.com Expo-Out Stagger + Heron AI Radar Halo)
   ========================================================================== */
@keyframes hpReveal {
    from { opacity: 0; transform: translateY(16px); }
    to { opacity: 1; transform: translateY(0); }
}

@keyframes barGrowX {
    from { transform: scaleX(0); }
    to { transform: scaleX(1); }
}

@keyframes radarHalo {
    0%, 100% { box-shadow: 0 0 0 0 rgba(241, 85, 52, 0.34); }
    50% { box-shadow: 0 0 0 8px rgba(241, 85, 52, 0.0); }
}

@keyframes ringScale {
    from { opacity: 0; transform: scale(0.90); }
    to { opacity: 1; transform: scale(1); }
}

/* ==========================================================================
   DRAFTING-PAPER GRID CANVAS (Heron AI Vellum #F6F5F0 + 32px CAD Grid)
   ========================================================================== */
.stApp {
    font-family: var(--font-body);
    color: var(--ink-primary);
    background-color: var(--bg-vellum);
    background-image:
        linear-gradient(to right, rgba(15, 35, 75, 0.042) 1px, transparent 1px),
        linear-gradient(to bottom, rgba(15, 35, 75, 0.042) 1px, transparent 1px);
    background-size: 32px 32px;
    font-size: 14.5px;
    line-height: 1.52;
    -webkit-font-smoothing: antialiased;
    overflow-x: hidden;
}

code, pre {
    font-family: var(--font-mono) !important;
    background-color: #F3F4F6 !important;
    color: #1F2937 !important;
    border: 1px solid #E5E7EB;
    border-radius: 6px;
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
    background: rgba(246, 245, 240, 0.90) !important;
    backdrop-filter: none !important;
    border-bottom: 1px solid rgba(40, 40, 40, 0.08);
}

.block-container,
div[data-testid="stMainBlockContainer"] {
    padding-top: 3.9rem !important;
    padding-bottom: 3.2rem;
    padding-left: clamp(0.9rem, 2.4vw, 2.4rem) !important;
    padding-right: clamp(0.9rem, 2.4vw, 2.4rem) !important;
    max-width: 1320px;
}

.stApp h1, .stApp h2, .stApp h3 {
    font-family: var(--font-display);
    color: var(--ink-primary);
    letter-spacing: -0.02em;
    text-wrap: balance;
}

.stApp p, .stApp li, .stApp label, .stCaption {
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
   CAL.COM FLOATING FROSTED TOP SHELL + HERON AI COORDINATE META
   ========================================================================== */
.hybrid-topshell {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 10px;
    background: var(--bg-glass);
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    border: 1px solid #DEE1E6;
    border-radius: var(--rad-card);
    box-shadow: var(--shadow-float);
    padding: 10px 16px;
    margin-bottom: 14px;
    animation: hpReveal 460ms var(--ease-expo) both;
}

.shell-brand {
    display: inline-flex;
    align-items: center;
    gap: 10px;
}

/* Cal.com 4-corner riveted technical icon tile */
.rivet-tile {
    width: 34px;
    height: 34px;
    border-radius: 9px;
    border: 1px solid #DEE1E6;
    background:
        radial-gradient(circle at 4px 4px, #D1D5DB 1.3px, transparent 1.4px),
        radial-gradient(circle at calc(100% - 4px) 4px, #D1D5DB 1.3px, transparent 1.4px),
        radial-gradient(circle at 4px calc(100% - 4px), #D1D5DB 1.3px, transparent 1.4px),
        radial-gradient(circle at calc(100% - 4px) calc(100% - 4px), #D1D5DB 1.3px, transparent 1.4px),
        linear-gradient(180deg, #FFFFFF 0%, #EFEFEF 100%);
    box-shadow: inset 0 0 0 1.5px #FFFFFF, 0 1px 2px rgba(15, 35, 75, 0.06);
    display: inline-flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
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

/* Cal.com Pill Badge with inner sub-chip */
.cal-pill-badge {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    min-height: 30px;
    background: #FFFFFF;
    border: 1px solid #E5E7EB;
    border-radius: var(--rad-sm);
    padding: 3px 10px 3px 4px;
    font-family: var(--font-mono);
    font-variant-numeric: tabular-nums;
    font-size: 0.71rem;
    font-weight: 500;
    color: var(--ink-primary);
    box-shadow: var(--shadow-lift);
}

.cal-sub-chip {
    background: #F3F4F6;
    color: #242424;
    border-radius: 5px;
    padding: 2px 6px;
    font-size: 0.65rem;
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

/* ==========================================================================
   HERON AI ARCHITECTURAL BLUEPRINT FRAME (Ruler Ticks + Crosshairs + Pins)
   ========================================================================== */
.blueprint-hero {
    position: relative;
    background: #FFFFFF;
    border: 1px solid #282828;
    border-radius: var(--rad-card);
    box-shadow: var(--shadow-float);
    overflow: hidden;
    margin-bottom: 18px;
    animation: hpReveal 560ms var(--ease-expo) both;
}

/* Precision CAD ruler strip across the top of the frame */
.blueprint-ruler {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 8px;
    padding: 7px 16px;
    background:
        repeating-linear-gradient(90deg, rgba(40,40,40,0.22) 0 1px, transparent 1px 12px) left bottom / 100% 5px no-repeat,
        #FAF9F5;
    border-bottom: 1px solid rgba(40, 40, 40, 0.14);
    font-family: var(--font-mono);
    font-size: 0.68rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.07em;
    color: var(--ink-subtle);
}

.bp-coord {
    color: var(--accent-vermilion);
    font-weight: 700;
}

.blueprint-body {
    display: grid;
    grid-template-columns: minmax(280px, 1.45fr) minmax(240px, 0.85fr);
    gap: 0;
}

@media (max-width: 900px) {
    .blueprint-body { grid-template-columns: 1fr; }
}

.bp-left {
    padding: 20px 22px;
    border-right: 1px dashed rgba(40, 40, 40, 0.22);
    position: relative;
}

@media (max-width: 900px) {
    .bp-left { border-right: none; border-bottom: 1px dashed rgba(40, 40, 40, 0.22); }
}

.bp-crosshair {
    font-family: var(--font-mono);
    font-size: 0.72rem;
    color: rgba(40, 40, 40, 0.35);
    user-select: none;
}

.bp-headline {
    font-family: var(--font-display) !important;
    font-size: clamp(1.38rem, 2.3vw, 2.02rem);
    font-weight: 700;
    text-transform: uppercase;
    line-height: 1.06;
    letter-spacing: -0.025em;
    color: #242424 !important;
    margin: 6px 0 10px 0;
}

.bp-headline span {
    color: var(--accent-vermilion);
}

.bp-lead {
    font-size: 0.90rem;
    color: var(--ink-body);
    line-height: 1.55;
    max-width: 60ch;
    margin: 0 0 14px 0;
}

.bp-pins-row {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
}

.heron-pin-item {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    background: #FAF9F5;
    border: 1px solid #DEE1E6;
    border-radius: 8px;
    padding: 5px 10px 5px 6px;
    font-family: var(--font-mono);
    font-size: 0.72rem;
    color: #242424;
}

.heron-pin-sq {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 22px;
    height: 22px;
    border-radius: 3px;
    background: var(--accent-vermilion);
    color: #FFFFFF;
    font-family: var(--font-mono);
    font-size: 0.67rem;
    font-weight: 700;
    animation: radarHalo 2.6s ease-in-out infinite;
}

.bp-right {
    padding: 18px 20px;
    background: #FAF9F5;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 8px;
}

.bp-rail-kicker {
    font-family: var(--font-mono);
    font-size: 0.66rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--ink-muted);
    padding-bottom: 8px;
    border-bottom: 1px solid rgba(40, 40, 40, 0.14);
}

.bp-rail-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 8px 0;
    border-bottom: 1px solid rgba(40, 40, 40, 0.10);
    font-size: 0.82rem;
    color: #242424;
}

.bp-rail-row:last-child { border-bottom: none; padding-bottom: 0; }

.bp-rail-val {
    font-family: var(--font-mono);
    font-variant-numeric: tabular-nums;
    font-weight: 700;
    font-size: 0.80rem;
    color: #242424;
}

/* ==========================================================================
   CAL.COM FEATURE KPI GRID (White Elevated Cards + Riveted Micro-Badges)
   ========================================================================== */
.cal-kpi-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(215px, 1fr));
    gap: 12px;
    margin: 0 0 18px 0;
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
    animation: hpReveal 520ms var(--ease-expo) both;
    transition: transform 200ms var(--ease-expo), box-shadow 180ms var(--ease-ui), border-color 180ms var(--ease-ui);
}

.cal-kpi-card:nth-child(2) { animation-delay: 60ms; }
.cal-kpi-card:nth-child(3) { animation-delay: 120ms; }
.cal-kpi-card:nth-child(4) { animation-delay: 180ms; }

.cal-kpi-card:hover {
    border-color: #282828;
    box-shadow: var(--shadow-float);
    transform: translateY(-2px);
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
}

.cal-kpi-tag-orange {
    background: rgba(241, 85, 52, 0.12);
    color: var(--accent-vermilion-dark);
}

.cal-kpi-val {
    font-family: var(--font-display);
    font-variant-numeric: tabular-nums;
    font-size: clamp(1.48rem, 2.0vw, 1.85rem);
    font-weight: 700;
    letter-spacing: -0.02em;
    color: var(--ink-primary);
    line-height: 1.1;
}

.cal-kpi-sub {
    font-size: 0.79rem;
    color: var(--ink-subtle);
    line-height: 1.4;
}

/* ==========================================================================
   SECTION HEADERS, TELEMETRY WELL & HERON DIAGNOSTIC VERDICT CARDS
   ========================================================================== */
.hybrid-sec-head {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    flex-wrap: wrap;
    gap: 8px;
    margin: 22px 0 12px 0;
    padding-bottom: 8px;
    border-bottom: 1px dashed rgba(40, 40, 40, 0.22);
}

.hybrid-sec-head h2 {
    font-family: var(--font-display) !important;
    font-size: 1.18rem;
    font-weight: 700;
    color: #242424 !important;
    margin: 0;
}

.hybrid-sec-head span {
    font-family: var(--font-mono);
    font-size: 0.71rem;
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

/* Heron AI Diagnostic Verdict Cards with Numbered Pin + Cal.com Card Polish */
.verdict-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(245px, 1fr));
    gap: 12px;
    margin: 6px 0 12px 0;
    align-items: stretch;
}

.verdict-card {
    background: #FFFFFF;
    border: 1px solid #282828;
    border-radius: 14px;
    box-shadow: var(--shadow-lift);
    padding: 15px 17px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 9px;
    min-width: 0;
    animation: hpReveal 440ms var(--ease-expo) both;
}

.verdict-card:nth-child(2) { animation-delay: 65ms; }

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
    width: 21px;
    height: 21px;
    border-radius: 3px;
    color: #FFFFFF;
    font-size: 0.66rem;
    font-weight: 700;
}

.verdict-latency {
    font-family: var(--font-mono);
    font-variant-numeric: tabular-nums;
    font-size: 0.69rem;
    background: #F3F4F6;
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
    background: #F3F4F6;
    border-radius: 999px;
    height: 7px;
    width: 100%;
    overflow: hidden;
}

.progress-fill {
    height: 100%;
    border-radius: 999px;
    transform-origin: left center;
    animation: barGrowX 520ms var(--ease-expo) both;
}

/* Heron AI Hairline-Divided Inspector Checklist + Cal.com Score Card */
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
    animation: ringScale 420ms var(--ease-expo) both;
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
    transition: background-color 150ms var(--ease-ui);
}

.heron-chk-row:last-child { border-bottom: none; }
.heron-chk-row:hover { background: #FAF9F5; }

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
    transition: transform 200ms var(--ease-expo), border-color 160ms var(--ease-ui), opacity 160ms var(--ease-ui);
}

.case-card:hover {
    border-color: #282828;
    transform: translateY(-2px);
}

.case-card-dim {
    opacity: 0.28;
    filter: grayscale(0.8);
}

/* ==========================================================================
   CAL.COM TACTILE BEVELED BUTTONS, SEGMENTED TABS, FORMS & PILL FAQ ACCORDIONS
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

/* Tactile Cal.com Primary (#242424 + top inner bevel) & Secondary (#FFFFFF outlined) Buttons */
.stButton > button {
    min-height: 44px !important;
    border-radius: var(--rad-btn) !important;
    font-family: var(--font-body) !important;
    font-weight: 600 !important;
    font-size: 0.82rem !important;
    cursor: pointer !important;
    touch-action: manipulation !important;
    transition: background-color 150ms var(--ease-ui), border-color 150ms var(--ease-ui),
                box-shadow 150ms var(--ease-ui), transform 110ms var(--ease-ui) !important;
}

.stButton > button:active {
    transform: scale(0.985) !important;
    box-shadow: none !important;
}

.stButton > button[kind="primary"],
div[data-testid="stFormSubmitButton"] > button {
    min-height: 44px !important;
    background-color: #242424 !important;
    border: 1px solid #242424 !important;
    color: #FFFFFF !important;
    border-radius: var(--rad-btn) !important;
    box-shadow: var(--shadow-btn-primary) !important;
    font-weight: 600 !important;
}

.stButton > button[kind="primary"]:hover,
div[data-testid="stFormSubmitButton"] > button:hover {
    background-color: #363636 !important;
    border-color: #363636 !important;
}

.stButton > button[kind="secondary"] {
    background-color: #FFFFFF !important;
    border: 1px solid #E5E7EB !important;
    color: #242424 !important;
    box-shadow: 0 1px 2px rgba(15, 35, 75, 0.04) !important;
}

.stButton > button[kind="secondary"]:hover {
    background-color: #F3F4F6 !important;
    border-color: #282828 !important;
    color: #111111 !important;
}

/* Cal.com Segmented Tabs (10px radius) */
div[data-testid="stTabs"] [role="tablist"] {
    gap: 6px;
    background: #F3F4F6;
    box-shadow: var(--shadow-well);
    border-radius: 12px;
    padding: 4px;
    overflow-x: auto;
}

div[data-testid="stTabs"] button[role="tab"] {
    min-height: 38px;
    border-radius: var(--rad-md) !important;
    padding: 5px 14px !important;
    font-family: var(--font-mono) !important;
    font-weight: 600 !important;
    font-size: 0.74rem !important;
    color: var(--ink-muted) !important;
    border: none !important;
    transition: background-color 120ms ease-out, color 120ms ease-out !important;
}

div[data-testid="stTabs"] button[role="tab"]:hover {
    color: #242424 !important;
}

div[data-testid="stTabs"] button[role="tab"][aria-selected="true"] {
    background: #FFFFFF !important;
    color: #242424 !important;
    box-shadow: var(--shadow-lift) !important;
}

div[data-testid="stTabs"] [data-baseweb="tab-highlight"] {
    display: none !important;
}

/* Cal.com Elevated White Form Card + #F3F4F6 Recessed Inputs */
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
    background-color: #F3F4F6 !important;
    color: #242424 !important;
    border: 1px solid #E5E7EB !important;
    border-radius: 10px !important;
    font-size: 0.90rem !important;
    transition: background-color 150ms var(--ease-ui), border-color 150ms var(--ease-ui) !important;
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
    min-height: 42px;
    background: #F9FAFB;
    border: 1px solid #E5E7EB;
    border-radius: 10px;
    padding: 5px 12px;
    cursor: pointer;
    transition: background-color 140ms var(--ease-ui), border-color 140ms var(--ease-ui);
}

div[role="radiogroup"] label[data-baseweb="radio"]:has(input:checked) {
    background: #242424 !important;
    border-color: #242424 !important;
}

div[role="radiogroup"] label[data-baseweb="radio"]:has(input:checked) p {
    color: #FFFFFF !important;
    font-weight: 600 !important;
}

/* Cal.com Soft #F3F4F6 Pill FAQ Accordions (20px radius, smooth expo open) */
div[data-testid="stExpander"] {
    background: #F3F4F6 !important;
    border: 1px solid #E5E7EB !important;
    border-radius: var(--rad-faq) !important;
    margin-bottom: 8px;
    transition: background-color 180ms var(--ease-expo), border-color 180ms var(--ease-expo);
}

div[data-testid="stExpander"]:has(details[open]) {
    background: #FFFFFF !important;
    border-color: #282828 !important;
    box-shadow: var(--shadow-lift);
}

div[data-testid="stExpander"] summary {
    min-height: 48px;
    padding: 4px 8px;
    cursor: pointer;
}

div[data-testid="stExpander"] summary p {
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
        padding-top: 3.8rem !important;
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

/* Full WCAG Reduced Motion Support */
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
