"""
Dynamic, Animated, Responsive Education LMS Flat Design System (ui-ux-pro-max).

- Palette (colors.csv — LMS): Education Teal (#0D9488 / #0F766E) + Course Amber (#D97706) on Soft Mint (#F0FDFA)
- Typography: Space Grotesk + DM Sans + JetBrains Mono (tabular-nums)
- Motion (§7 Animation): Staggered fadeSlideUp (45ms stagger), barGrowX, circular SVG stroke animation,
  subtle living status pulse, smooth cancellable transitions (160-220ms), full prefers-reduced-motion support.
- Responsive (§5 Layout): Breakpoints at 480px / 768px / 1024px / 1440px, 44px touch targets, zero overflow.
"""

from __future__ import annotations

PRESET_QUESTIONS = {
    "HQ · Pandas read_html": {
        "short_label": "Contoh HQ (Pandas)",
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
        "hint": "Ciri HQ: judul spesifik, kode minimal dapat direproduksi, traceback lengkap, dan langkah perbaikan mandiri disebutkan.",
    },
    "LQ_EDIT · SQL Server": {
        "short_label": "Contoh LQ_EDIT (SQL)",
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
    "LQ_CLOSE · Python List": {
        "short_label": "Contoh LQ_CLOSE (List)",
        "title": "Print list content in a given order",
        "tags": "python, list, python-2.7, for-loop",
        "body": (
            "lt = ['7,777.7', '777.7', '77,777.7', '77.7']\n"
            "How can I proceed to print the list content like this ? 7,777.7 777.7 77,777.7 77.7"
        ),
        "hint": "Sampel nyata Test Set (#34559136 · LQ_CLOSE): terlalu singkat, tanpa aturan urutan maupun percobaan kode — klik tombol revisi MCVE setelah evaluasi untuk melihat transformasinya menjadi HQ!",
    },
    "Disagreement · React Native": {
        "short_label": "Kasus React Native (HQ)",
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
        "hint": "Sampel nyata Test Set (#34570193): Bi-LSTM keliru memprediksi LQ_EDIT, sedangkan DistilBERT tepat memprediksi HQ (96.8%).",
    },
}

# Before-After Educational Revision Demo (transforms the LQ_CLOSE numeric-list question into a verified HQ 93.2% + MCVE 100/100 question)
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
    "hint": "Versi Revisi HQ (MCVE 100/100): judul spesifik, potongan kode minimal, traceback ValueError eksak, dan usaha pemecahan mandiri!",
}

QUALITY_META = {
    "HQ": {
        "code": "GRADE A",
        "badge": "HQ · Berkualitas Tinggi",
        "short_id": "Berkualitas Tinggi",
        "color": "#15803D",
        "bg": "#F0FDF4",
        "border": "#86EFAC",
        "bar": "#15803D",
        "summary": "Pertanyaan terstruktur, spesifik, memuat konteks teknis lengkap, dan siap dijawab komunitas.",
    },
    "LQ_EDIT": {
        "code": "PERLU REVISI",
        "badge": "LQ_EDIT · Perlu Perbaikan",
        "short_id": "Perlu Perbaikan",
        "color": "#B45309",
        "bg": "#FFFBEB",
        "border": "#FCD34D",
        "bar": "#D97706",
        "summary": "Inti pertanyaan dapat dipahami, namun memerlukan penyuntingan struktur, kode, atau kejelasan detail.",
    },
    "LQ_CLOSE": {
        "code": "RISIKO TUTUP",
        "badge": "LQ_CLOSE · Berisiko Ditutup",
        "short_id": "Berisiko Ditutup",
        "color": "#B91C1C",
        "bg": "#FEF2F2",
        "border": "#FCA5A5",
        "bar": "#DC2626",
        "summary": "Pertanyaan terlalu umum, minim pesan error/kode reproduksi, atau belum menunjukkan usaha mandiri.",
    },
}

CHART_COLORS = {
    "bilstm": "#64748B",
    "distilbert": "#0D9488",
    "pine": "#134E4A",
    "amber": "#D97706",
    "grade_green": "#15803D",
    "alert_red": "#DC2626",
    "grid": "#E2E8F0",
}

CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,400;0,9..40,500;0,9..40,700;1,9..40,400&family=Space+Grotesk:wght@500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap');

:root {
    --color-primary: #0D9488;
    --color-primary-dark: #0F766E;
    --color-primary-soft: #CCFBF1;
    --color-primary-tint: #F0FDFA;
    --color-accent: #D97706;
    --color-accent-soft: #FEF3C7;
    --color-background: #F0FDFA;
    --color-card: #FFFFFF;
    --color-foreground: #134E4A;
    --color-ink: #0F172A;
    --color-muted-fg: #475569;
    --color-border: #CBD5E1;
    --color-border-teal: #99F6E4;

    --font-heading: 'Space Grotesk', -apple-system, BlinkMacSystemFont, sans-serif;
    --font-body: 'DM Sans', -apple-system, BlinkMacSystemFont, sans-serif;
    --font-mono: 'JetBrains Mono', monospace;

    --radius-sm: 8px;
    --radius-md: 12px;
    --radius-lg: 16px;
    --ease-out: cubic-bezier(0.16, 1, 0.3, 1);
    --ease-std: cubic-bezier(0.2, 0, 0, 1);
    --dur-fast: 160ms;
    --dur-med: 260ms;
}

/* ==========================================================================
   GPU-ACCELERATED MICRO-ANIMATIONS (transform & opacity only => zero reflow)
   ========================================================================== */
@keyframes fadeSlideUp {
    from {
        opacity: 0;
        transform: translateY(10px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes barGrowX {
    from {
        transform: scaleX(0);
    }
    to {
        transform: scaleX(1);
    }
}

@keyframes ringPop {
    from {
        opacity: 0;
        transform: scale(0.88);
    }
    to {
        opacity: 1;
        transform: scale(1);
    }
}

@keyframes statusPulse {
    0%, 100% {
        box-shadow: 0 0 0 0 rgba(21, 128, 61, 0.42);
    }
    50% {
        box-shadow: 0 0 0 6px rgba(21, 128, 61, 0);
    }
}

@keyframes artFloat {
    0%, 100% {
        transform: translateY(0px);
    }
    50% {
        transform: translateY(-4px);
    }
}

.stApp {
    font-family: var(--font-body);
    background-color: var(--color-background);
    color: var(--color-ink);
    font-size: 15.5px;
    line-height: 1.55;
    -webkit-font-smoothing: antialiased;
    overflow-x: hidden;
}

code, pre {
    font-family: var(--font-mono) !important;
}

/* Protect Streamlit native Material Symbols icons from font overrides */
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
    background: #F0FDFA !important;
    backdrop-filter: none !important;
    border-bottom: 1px solid #CCFBF1;
}

.block-container,
div[data-testid="stMainBlockContainer"] {
    padding-top: 4.1rem !important;
    padding-bottom: 3.2rem;
    padding-left: clamp(1rem, 2.5vw, 2.5rem) !important;
    padding-right: clamp(1rem, 2.5vw, 2.5rem) !important;
    max-width: 1260px;
}

.stApp h1, .stApp h2, .stApp h3 {
    font-family: var(--font-heading);
    color: var(--color-foreground);
    letter-spacing: -0.02em;
    text-wrap: balance;
}

.stApp p, .stApp li, .stApp label {
    color: #334155;
}

button:focus-visible,
a:focus-visible,
input:focus-visible,
textarea:focus-visible,
select:focus-visible,
summary:focus-visible {
    outline: 2px solid var(--color-primary-dark) !important;
    outline-offset: 2px !important;
}

/* ==========================================================================
   TOP BREADCRUMB BAR (Keeps orientation crystal-clear on desktop & mobile)
   ========================================================================== */
.lms-topbar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 10px;
    background: #FFFFFF;
    border: 1px solid #CCFBF1;
    border-radius: 12px;
    padding: 9px 16px;
    margin-bottom: 16px;
    animation: fadeSlideUp 280ms var(--ease-out) both;
}

.lms-crumb {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    font-size: 0.82rem;
    color: var(--color-muted-fg);
}

.lms-crumb strong {
    color: var(--color-foreground);
    font-family: var(--font-heading);
}

.lms-live-pill {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    background: #F0FDF4;
    border: 1px solid #BBF7D0;
    color: #166534;
    font-family: var(--font-mono);
    font-size: 0.72rem;
    font-weight: 600;
    padding: 4px 10px;
    border-radius: 999px;
}

.pulse-dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: #15803D;
    display: inline-block;
    animation: statusPulse 2.2s ease-in-out infinite;
}

/* ==========================================================================
   PERSISTENT LMS SIDEBAR
   ========================================================================== */
div[data-testid="stSidebar"] {
    background-color: #FFFFFF;
    border-right: 1px solid #CCFBF1;
}

.lms-brand {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 6px 2px 12px 2px;
    border-bottom: 1px solid #E2E8F0;
    margin-bottom: 12px;
}

.lms-brand-icon {
    width: 38px;
    height: 38px;
    border-radius: 10px;
    background: var(--color-primary);
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
}

.lms-brand-title {
    font-family: var(--font-heading);
    font-size: 1.18rem;
    font-weight: 700;
    color: var(--color-foreground);
    line-height: 1.15;
}

.lms-brand-sub {
    font-size: 0.75rem;
    color: var(--color-muted-fg);
}

.sb-section-tag {
    font-family: var(--font-mono);
    font-size: 0.69rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--color-muted-fg);
    margin: 14px 0 8px 0;
}

.sb-status-card {
    background: var(--color-primary-tint);
    border: 1px solid #CCFBF1;
    border-radius: 10px;
    padding: 9px 12px;
    margin-bottom: 8px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 0.82rem;
    color: var(--color-ink);
}

.sb-dot {
    display: inline-block;
    width: 8px;
    height: 8px;
    border-radius: 50%;
    margin-right: 7px;
}

/* ==========================================================================
   TACTILE BUTTONS & CLEAN STYLED TABS
   ========================================================================== */
.stButton > button {
    min-height: 44px !important;
    border-radius: 10px !important;
    font-family: var(--font-body) !important;
    font-weight: 700 !important;
    font-size: 0.86rem !important;
    cursor: pointer !important;
    touch-action: manipulation !important;
    box-shadow: none !important;
    transition: background-color var(--dur-fast) var(--ease-std),
                border-color var(--dur-fast) var(--ease-std),
                color var(--dur-fast) var(--ease-std),
                transform 110ms var(--ease-std) !important;
}

.stButton > button:active {
    transform: scale(0.985) !important;
}

.stButton > button[kind="primary"],
div[data-testid="stFormSubmitButton"] > button {
    min-height: 44px !important;
    background-color: var(--color-primary-dark) !important;
    border: 1.5px solid var(--color-primary-dark) !important;
    color: #FFFFFF !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
}

.stButton > button[kind="primary"]:hover,
div[data-testid="stFormSubmitButton"] > button:hover {
    background-color: #115E59 !important;
    border-color: #115E59 !important;
}

.stButton > button[kind="secondary"] {
    background-color: #FFFFFF !important;
    border: 1.5px solid #CBD5E1 !important;
    color: #134E4A !important;
}

.stButton > button[kind="secondary"]:hover {
    background-color: #CCFBF1 !important;
    border-color: #0D9488 !important;
    color: #0F766E !important;
}

/* Clean pill-style Streamlit Tabs */
div[data-testid="stTabs"] [role="tablist"] {
    gap: 8px;
    background: #FFFFFF;
    border: 1px solid #CCFBF1;
    border-radius: 12px;
    padding: 5px;
    overflow-x: auto;
}

div[data-testid="stTabs"] button[role="tab"] {
    min-height: 40px;
    border-radius: 9px !important;
    padding: 6px 14px !important;
    font-family: var(--font-body) !important;
    font-weight: 600 !important;
    font-size: 0.86rem !important;
    color: #475569 !important;
    border: none !important;
    transition: background-color var(--dur-fast) var(--ease-std), color var(--dur-fast) var(--ease-std) !important;
}

div[data-testid="stTabs"] button[role="tab"]:hover {
    background: #F0FDFA !important;
    color: #0F766E !important;
}

div[data-testid="stTabs"] button[role="tab"][aria-selected="true"] {
    background: var(--color-primary-dark) !important;
    color: #FFFFFF !important;
}

div[data-testid="stTabs"] [data-baseweb="tab-highlight"] {
    display: none !important;
}

/* ==========================================================================
   ANIMATED WELCOME HERO CARD
   ========================================================================== */
.lms-welcome-card {
    display: grid;
    grid-template-columns: minmax(280px, 1.35fr) minmax(240px, 0.85fr);
    gap: 24px;
    align-items: center;
    background: #FFFFFF;
    border: 1.5px solid var(--color-border-teal);
    border-radius: var(--radius-lg);
    padding: clamp(18px, 2.5vw, 28px);
    margin-bottom: 18px;
    animation: fadeSlideUp 340ms var(--ease-out) both;
}

@media (max-width: 960px) {
    .lms-welcome-card {
        grid-template-columns: 1fr;
    }
}

.lms-course-badge {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: var(--color-accent-soft);
    color: #92400E;
    font-family: var(--font-mono);
    font-size: 0.72rem;
    font-weight: 600;
    padding: 4px 11px;
    border-radius: 999px;
    margin-bottom: 10px;
}

.lms-welcome-title {
    font-family: var(--font-heading) !important;
    font-size: clamp(1.48rem, 2.4vw, 2.1rem);
    font-weight: 700;
    line-height: 1.18;
    color: var(--color-foreground) !important;
    margin: 0 0 10px 0;
}

.lms-welcome-desc {
    font-size: 0.94rem;
    color: #334155;
    line-height: 1.6;
    max-width: 58ch;
    margin: 0 0 14px 0;
}

.lms-welcome-pills {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
}

.lms-info-chip {
    background: var(--color-primary-tint);
    border: 1px solid #99F6E4;
    color: #134E4A;
    font-size: 0.77rem;
    font-weight: 700;
    padding: 5px 11px;
    border-radius: 8px;
}

.lms-art-box {
    border-radius: 12px;
    overflow: hidden;
    border: 1px solid #CCFBF1;
    background: #F0FDFA;
    animation: artFloat 5.5s ease-in-out infinite;
}

.lms-art-box img {
    display: block;
    width: 100%;
    height: auto;
    aspect-ratio: 16 / 10;
    object-fit: cover;
}

/* ==========================================================================
   STAGGERED KPI CARDS, CIRCULAR MCVE GAUGE, & INTERACTIVE TELEMETRY CHIPS
   ========================================================================== */
.lms-section-head {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    flex-wrap: wrap;
    gap: 8px;
    margin: 24px 0 12px 0;
    padding-bottom: 8px;
    border-bottom: 2px solid #CCFBF1;
}

.lms-section-head h2 {
    font-family: var(--font-heading) !important;
    font-size: clamp(1.2rem, 1.7vw, 1.5rem);
    font-weight: 700;
    color: var(--color-foreground) !important;
    margin: 0;
}

.lms-section-head span {
    font-size: 0.82rem;
    color: var(--color-muted-fg);
}

.lms-kpi-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(205px, 1fr));
    gap: 14px;
    margin: 0 0 18px 0;
    align-items: stretch;
}

.lms-kpi-card {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-top: 3px solid var(--color-primary);
    border-radius: var(--radius-md);
    padding: 15px 17px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 6px;
    min-width: 0;
    animation: fadeSlideUp 360ms var(--ease-out) both;
    transition: border-color var(--dur-fast) var(--ease-std), background-color var(--dur-fast) var(--ease-std);
}

.lms-kpi-card:nth-child(1) { animation-delay: 0ms; }
.lms-kpi-card:nth-child(2) { animation-delay: 45ms; }
.lms-kpi-card:nth-child(3) { animation-delay: 90ms; }
.lms-kpi-card:nth-child(4) { animation-delay: 135ms; }

.lms-kpi-card:hover {
    border-color: var(--color-primary);
    background: #FCFFFE;
}

.lms-kpi-amber {
    border-top-color: var(--color-accent);
}

.lms-kpi-amber:hover {
    border-color: var(--color-accent);
}

.lms-kpi-head {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
}

.lms-kpi-lbl {
    font-family: var(--font-mono);
    font-size: 0.71rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: var(--color-muted-fg);
}

.lms-kpi-val {
    font-family: var(--font-heading);
    font-variant-numeric: tabular-nums;
    font-size: clamp(1.45rem, 2vw, 1.82rem);
    font-weight: 700;
    color: var(--color-ink);
    line-height: 1.1;
}

.lms-kpi-sub {
    font-size: 0.8rem;
    color: var(--color-muted-fg);
    line-height: 1.4;
}

/* Live Editor Telemetry Chips */
.telemetry-strip {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin: 6px 0 12px 0;
}

.tel-chip {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-family: var(--font-mono);
    font-size: 0.74rem;
    font-weight: 600;
    padding: 4px 10px;
    border-radius: 8px;
    border: 1px solid #CBD5E1;
    background: #FFFFFF;
    color: #334155;
}

.tel-chip-ok {
    background: #F0FDF4;
    border-color: #86EFAC;
    color: #15803D;
}

.tel-chip-warn {
    background: #FFFBEB;
    border-color: #FCD34D;
    color: #B45309;
}

/* Animated Verdict & Circular MCVE Gauge */
.verdict-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 14px;
    margin: 8px 0 16px 0;
    align-items: stretch;
}

.verdict-card {
    border-radius: var(--radius-md);
    padding: 17px 19px;
    border: 1.5px solid;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 8px;
    min-width: 0;
    animation: fadeSlideUp 320ms var(--ease-out) both;
}

.verdict-card:nth-child(2) { animation-delay: 60ms; }

.verdict-top {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 6px;
}

.verdict-model {
    font-family: var(--font-mono);
    font-size: 0.72rem;
    font-weight: 700;
    text-transform: uppercase;
    color: #334155;
}

.verdict-latency {
    font-family: var(--font-mono);
    font-variant-numeric: tabular-nums;
    font-size: 0.72rem;
    background: #FFFFFF;
    border: 1px solid #CBD5E1;
    border-radius: 6px;
    padding: 2px 8px;
    color: #334155;
}

.verdict-badge {
    font-family: var(--font-heading);
    font-size: 1.28rem;
    font-weight: 700;
    line-height: 1.2;
}

.progress-track {
    background: rgba(15, 23, 42, 0.10);
    border-radius: 999px;
    height: 8px;
    width: 100%;
    overflow: hidden;
}

.progress-fill {
    height: 100%;
    border-radius: 999px;
    transform-origin: left center;
    animation: barGrowX 520ms var(--ease-out) both;
}

.lms-panel {
    background: #FFFFFF;
    border: 1px solid #CBD5E1;
    border-radius: var(--radius-md);
    padding: 18px 20px;
    margin-bottom: 14px;
    animation: fadeSlideUp 320ms var(--ease-out) both;
}

.gauge-panel {
    display: flex;
    align-items: center;
    gap: 18px;
    flex-wrap: wrap;
}

.gauge-ring-wrap {
    position: relative;
    width: 92px;
    height: 92px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    animation: ringPop 420ms var(--ease-out) both;
}

.gauge-ring-inner {
    width: 74px;
    height: 74px;
    border-radius: 50%;
    background: #FFFFFF;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    font-family: var(--font-heading);
    font-variant-numeric: tabular-nums;
}

.coach-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
    gap: 12px;
    align-items: stretch;
}

.coach-card {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: var(--radius-md);
    padding: 14px 16px;
    display: flex;
    flex-direction: column;
    gap: 6px;
    min-width: 0;
    animation: fadeSlideUp 320ms var(--ease-out) both;
    transition: border-color var(--dur-fast) var(--ease-std), background-color var(--dur-fast) var(--ease-std);
}

.coach-card:nth-child(2) { animation-delay: 40ms; }
.coach-card:nth-child(3) { animation-delay: 80ms; }
.coach-card:nth-child(4) { animation-delay: 120ms; }
.coach-card:nth-child(5) { animation-delay: 160ms; }
.coach-card:nth-child(6) { animation-delay: 200ms; }

.coach-card:hover {
    border-color: var(--color-primary);
    background: #F7FFFD;
}

.coach-head {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
}

.coach-title {
    font-size: 0.88rem;
    font-weight: 700;
    color: var(--color-ink);
}

.status-pill {
    font-family: var(--font-mono);
    font-variant-numeric: tabular-nums;
    font-size: 0.7rem;
    font-weight: 700;
    padding: 2px 8px;
    border-radius: 6px;
    white-space: nowrap;
}

.pill-pass { background: #DCFCE7; color: #15803D; }
.pill-warn { background: #FEF3C7; color: #B45309; }
.pill-fail { background: #FEE2E2; color: #B91C1C; }

.case-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
    gap: 14px;
    align-items: stretch;
    margin-top: 10px;
}

.case-card {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-left: 4px solid var(--color-primary);
    border-radius: var(--radius-md);
    padding: 16px 18px;
    display: flex;
    flex-direction: column;
    gap: 7px;
    min-width: 0;
    animation: fadeSlideUp 320ms var(--ease-out) both;
    transition: border-color var(--dur-fast) var(--ease-std), background-color var(--dur-fast) var(--ease-std);
}

.case-card:hover {
    border-color: var(--color-primary);
    background: #F7FFFD;
}

.lms-callout {
    background: #FFFFFF;
    border: 1px solid #99F6E4;
    border-left: 4px solid var(--color-primary);
    border-radius: 10px;
    padding: 12px 15px;
    font-size: 0.88rem;
    color: #1E293B;
    line-height: 1.55;
    margin: 8px 0 14px 0;
    animation: fadeSlideUp 240ms var(--ease-out) both;
}

.error-alert-box {
    background: #FEF2F2;
    border: 1px solid #FCA5A5;
    border-left: 4px solid #DC2626;
    border-radius: 10px;
    padding: 13px 16px;
    color: #991B1B;
    font-size: 0.9rem;
    margin-bottom: 14px;
}

/* ==========================================================================
   CLEAN FORM, RADIO, EXPANDER & RESPONSIVE TABLE RULES
   ========================================================================== */
div[data-testid="stForm"] {
    background: #FFFFFF;
    border: 1.5px solid #CCFBF1;
    border-radius: var(--radius-lg);
    padding: 18px 20px;
}

div[data-testid="stForm"] input,
div[data-testid="stForm"] textarea {
    background-color: #F8FAFC !important;
    color: #0F172A !important;
    border: 1.5px solid #CBD5E1 !important;
    border-radius: 10px !important;
    font-size: 0.94rem !important;
    transition: border-color var(--dur-fast) var(--ease-std), box-shadow var(--dur-fast) var(--ease-std) !important;
}

div[data-testid="stForm"] input:focus,
div[data-testid="stForm"] textarea:focus {
    background-color: #FFFFFF !important;
    border-color: var(--color-primary) !important;
    box-shadow: 0 0 0 3px rgba(13, 148, 136, 0.16) !important;
}

div[role="radiogroup"] {
    gap: 8px !important;
}

div[role="radiogroup"] label[data-baseweb="radio"] {
    min-height: 44px;
    background: #FFFFFF;
    border: 1.5px solid #CBD5E1;
    border-radius: 10px;
    padding: 6px 14px;
    cursor: pointer;
    transition: background-color var(--dur-fast) var(--ease-std), border-color var(--dur-fast) var(--ease-std);
}

div[role="radiogroup"] label[data-baseweb="radio"]:hover {
    border-color: var(--color-primary);
    background: #F0FDFA;
}

div[role="radiogroup"] label[data-baseweb="radio"]:has(input:checked) {
    background: var(--color-primary-dark) !important;
    border-color: var(--color-primary-dark) !important;
}

div[role="radiogroup"] label[data-baseweb="radio"]:has(input:checked) p {
    color: #FFFFFF !important;
    font-weight: 700 !important;
}

div[data-testid="stExpander"] {
    background: #FFFFFF;
    border: 1px solid #CBD5E1 !important;
    border-radius: 12px !important;
}

div[data-testid="stExpander"] summary {
    min-height: 44px;
    cursor: pointer;
}

div[data-testid="stExpander"]:has(details[open]) {
    border-color: var(--color-primary) !important;
}

div[data-testid="stExpander"]:has(details[open]) summary p {
    color: var(--color-primary-dark) !important;
    font-weight: 700 !important;
}

div[data-testid="stDataFrame"] {
    overflow-x: auto;
    border-radius: 10px;
}

/* Mobile & Tablet Breakpoint Polish (375px / 480px / 768px) */
@media (max-width: 768px) {
    .block-container,
    div[data-testid="stMainBlockContainer"] {
        padding-top: 3.9rem !important;
    }
    .lms-topbar {
        padding: 8px 12px;
    }
    .lms-kpi-grid {
        grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
        gap: 10px;
    }
    .gauge-panel {
        flex-direction: column;
        align-items: flex-start;
    }
}

@media (max-width: 480px) {
    .lms-kpi-grid {
        grid-template-columns: 1fr;
    }
    .verdict-grid, .coach-grid, .case-grid {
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
