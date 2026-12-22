"""
EduAsk Observability Console — Dark Mode (OLED) Design System.

Synthesizes:
- Reference Architecture: AI Agent Fleet Management Observability Dashboard UI (George Railean, Dribbble #27915114)
  * Dark matte surfaces where color is spent STRICTLY on state (Healthy/HQ, Held/LQ_EDIT, Blocked/LQ_CLOSE)
  * Fleet-first observability console with 5 linked analytical views (Console, Rings, Cloud, Bipartite, Spec)
  * Ranked Root-Cause grouping & Focus Mode (⌘H) isolating problematic questions
- ui-ux-pro-max Design System (--density 8 --motion 6):
  * App Shell pattern (Sidebar + Filterable Data Table + Detail Panel; zero marketing fluff)
  * Typography: Fira Code (telemetry, headings, tabular-nums) + Fira Sans (body UI)
  * WCAG 2.2 AA/AAA dark contrast (>= 4.5:1), 44px touch targets, GPU-only micro-animations,
    prefers-reduced-motion, Material Symbols icon protection, st.html() native compatibility.
"""

from __future__ import annotations

PRESET_QUESTIONS = {
    "HQ · Pandas read_html": {
        "short_label": "HQ · Pandas Trace",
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
        "hint": "State HEALTHY (HQ): judul spesifik, kode reproduksi minimal, traceback lengkap, dan langkah troubleshooting mandiri.",
    },
    "LQ_EDIT · SQL Server": {
        "short_label": "HELD · LQ_EDIT (SQL)",
        "title": "How to get all the child records from different tables based on given parent ID in sql server",
        "tags": "sql, sql-server",
        "body": (
            "I am having 4 different tables like select * from System select * from Set select * from Item "
            "select * from Versions. Now for each system Id there will be n no.of Sets , and foe each set "
            "there qill be n no. of Items and for each item there will be n no.of Versions. "
            "So, Now when i give SystemId then i have to retrieve all the records from Set and Items of each set "
            "and Versions of each Items in single storedprocedure."
        ),
        "hint": "State HELD (LQ_EDIT · #34552974): masalah valid namun banyak typo, tanpa skema tabel/sample data, dan tanpa percobaan query JOIN.",
    },
    "LQ_CLOSE · Python List": {
        "short_label": "BLOCKED · LQ_CLOSE",
        "title": "Print list content in a given order",
        "tags": "python, list, python-2.7, for-loop",
        "body": (
            "lt = ['7,777.7', '777.7', '77,777.7', '77.7']\n"
            "How can I proceed to print the list content like this ? 7,777.7 777.7 77,777.7 77.7"
        ),
        "hint": "State BLOCKED (LQ_CLOSE · #34559136): terlalu singkat tanpa aturan urutan, kode percobaan, maupun pesan error — klik tombol Root-Cause Fix setelah evaluasi untuk melihat lonjakan ke HQ!",
    },
    "Disagreement · React Native": {
        "short_label": "DRIFT · React Native",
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

# Verified Before-After Root-Cause Remediation Demo (transitions LQ_CLOSE 57.5% -> HQ 93.2%, MCVE 100/100)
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
    "hint": "Root-Cause Remediation (HQ · MCVE 100/100): judul spesifik, potongan kode minimal, traceback ValueError eksak, dan usaha pemecahan mandiri!",
}

# Color spent strictly on state (desaturated dark-mode accessible variants)
QUALITY_META = {
    "HQ": {
        "code": "HEALTHY",
        "badge": "HQ · Berkualitas Tinggi",
        "short_id": "Healthy / Berkualitas Tinggi",
        "color": "#4ADE80",
        "bg": "rgba(34, 197, 94, 0.08)",
        "border": "rgba(34, 197, 94, 0.35)",
        "bar": "#22C55E",
        "summary": "Pertanyaan sehat & terstruktur: memuat konteks teknis lengkap, kode minimal, dan siap dijawab komunitas.",
    },
    "LQ_EDIT": {
        "code": "HELD",
        "badge": "LQ_EDIT · Perlu Perbaikan",
        "short_id": "Held / Perlu Penyuntingan",
        "color": "#FBBF24",
        "bg": "rgba(245, 158, 11, 0.08)",
        "border": "rgba(245, 158, 11, 0.35)",
        "bar": "#F59E0B",
        "summary": "Tertahan untuk revisi: inti pertanyaan dapat dipahami, namun struktur kode/konteks perlu disunting.",
    },
    "LQ_CLOSE": {
        "code": "BLOCKED",
        "badge": "LQ_CLOSE · Berisiko Ditutup",
        "short_id": "Blocked / Berisiko Ditutup",
        "color": "#F87171",
        "bg": "rgba(239, 68, 68, 0.08)",
        "border": "rgba(239, 68, 68, 0.36)",
        "bar": "#EF4444",
        "summary": "Terblokir kualitas rendah: terlalu umum, minim kode reproduksi atau traceback error, belum menunjukkan usaha mandiri.",
    },
}

CHART_COLORS = {
    "bilstm": "#94A3B8",      # Neutral cool slate (baseline)
    "distilbert": "#38BDF8",  # Signal sky-blue (primary transformer)
    "healthy": "#22C55E",     # State: HQ / Healthy
    "held": "#F59E0B",        # State: LQ_EDIT / Warning
    "blocked": "#EF4444",     # State: LQ_CLOSE / Blocked
    "muted": "#334155",       # Faded node in Focus Mode (⌘H)
    "grid": "#1E293B",
    "surface": "#131926",
    "bg": "#090C12",
    "text": "#E2E8F0",
    "subtext": "#94A3B8",
}

CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Fira+Code:wght@400;500;600;700&family=Fira+Sans:wght@400;500;600;700&display=swap');

:root {
    --bg-canvas: #090C12;
    --bg-sidebar: #0E131D;
    --bg-surface: #131926;
    --bg-elevated: #1A2234;
    --border-hairline: #232D42;
    --border-active: #3B4B6B;

    --text-primary: #F8FAFC;
    --text-secondary: #CBD5E1;
    --text-muted: #94A3B8;

    /* Color spent strictly on state */
    --state-healthy: #22C55E;
    --state-healthy-fg: #4ADE80;
    --state-held: #F59E0B;
    --state-held-fg: #FBBF24;
    --state-blocked: #EF4444;
    --state-blocked-fg: #F87171;
    --state-signal: #38BDF8;

    --font-mono: 'Fira Code', ui-monospace, SFMono-Regular, monospace;
    --font-sans: 'Fira Sans', -apple-system, BlinkMacSystemFont, sans-serif;

    --radius-sm: 6px;
    --radius-md: 10px;
    --radius-lg: 12px;
    --ease-out: cubic-bezier(0.16, 1, 0.3, 1);
    --ease-std: cubic-bezier(0.2, 0, 0, 1);
    --dur-fast: 150ms;
    --dur-med: 260ms;
}

/* ==========================================================================
   GPU-ACCELERATED MICRO-ANIMATIONS (transform & opacity only)
   ========================================================================== */
@keyframes fadeSlideUp {
    from { opacity: 0; transform: translateY(8px); }
    to { opacity: 1; transform: translateY(0); }
}

@keyframes barGrowX {
    from { transform: scaleX(0); }
    to { transform: scaleX(1); }
}

@keyframes ringPop {
    from { opacity: 0; transform: scale(0.90); }
    to { opacity: 1; transform: scale(1); }
}

@keyframes telemetryPulse {
    0%, 100% { box-shadow: 0 0 0 0 rgba(34, 197, 94, 0.50); }
    50% { box-shadow: 0 0 0 6px rgba(34, 197, 94, 0); }
}

/* ==========================================================================
   GLOBAL DARK OBSERVABILITY SHELL
   ========================================================================== */
.stApp {
    font-family: var(--font-sans);
    background-color: var(--bg-canvas);
    color: var(--text-primary);
    font-size: 14.5px;
    line-height: 1.55;
    -webkit-font-smoothing: antialiased;
    overflow-x: hidden;
}

code, pre {
    font-family: var(--font-mono) !important;
    background-color: #0D121C !important;
    color: #E2E8F0 !important;
    border: 1px solid #232D42;
    border-radius: 5px;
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
    background: #090C12 !important;
    backdrop-filter: none !important;
    border-bottom: 1px solid #1A2234;
}

.block-container,
div[data-testid="stMainBlockContainer"] {
    padding-top: 3.9rem !important;
    padding-bottom: 2.8rem;
    padding-left: clamp(0.9rem, 2.2vw, 2.2rem) !important;
    padding-right: clamp(0.9rem, 2.2vw, 2.2rem) !important;
    max-width: 1360px;
}

.stApp h1, .stApp h2, .stApp h3 {
    font-family: var(--font-sans);
    color: var(--text-primary);
    letter-spacing: -0.02em;
    text-wrap: balance;
}

.stApp p, .stApp li, .stApp label, .stCaption {
    color: var(--text-secondary);
}

button:focus-visible,
a:focus-visible,
input:focus-visible,
textarea:focus-visible,
select:focus-visible,
summary:focus-visible {
    outline: 2px solid var(--state-signal) !important;
    outline-offset: 2px !important;
}

/* ==========================================================================
   OBSERVABILITY TOP COMMAND BAR (Breadcrumb + Fleet Counters + ⌘H Badge)
   ========================================================================== */
.obs-topbar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 10px;
    background: var(--bg-surface);
    border: 1px solid var(--border-hairline);
    border-radius: var(--radius-md);
    padding: 9px 15px;
    margin-bottom: 14px;
    animation: fadeSlideUp 240ms var(--ease-out) both;
}

.obs-crumb {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    font-family: var(--font-mono);
    font-size: 0.78rem;
    color: var(--text-muted);
}

.obs-crumb strong {
    color: var(--text-primary);
    font-weight: 600;
}

.obs-top-right {
    display: inline-flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 8px;
}

.obs-pill {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: #0D121C;
    border: 1px solid var(--border-hairline);
    color: var(--text-secondary);
    font-family: var(--font-mono);
    font-variant-numeric: tabular-nums;
    font-size: 0.71rem;
    font-weight: 500;
    padding: 3px 9px;
    border-radius: 999px;
}

.obs-pill-healthy {
    background: rgba(34, 197, 94, 0.10);
    border-color: rgba(34, 197, 94, 0.34);
    color: var(--state-healthy-fg);
}

.obs-pill-focus {
    background: rgba(245, 158, 11, 0.12);
    border-color: rgba(245, 158, 11, 0.42);
    color: var(--state-held-fg);
}

.pulse-dot {
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: var(--state-healthy);
    display: inline-block;
    animation: telemetryPulse 2.2s ease-in-out infinite;
}

/* ==========================================================================
   OBSERVABILITY SIDEBAR (App Shell Navigation & Model Fleet Heartbeat)
   ========================================================================== */
div[data-testid="stSidebar"] {
    background-color: var(--bg-sidebar);
    border-right: 1px solid var(--border-hairline);
}

.obs-brand {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 4px 2px 12px 2px;
    border-bottom: 1px solid var(--border-hairline);
    margin-bottom: 12px;
}

.obs-brand-mark {
    width: 34px;
    height: 34px;
    border-radius: 8px;
    background: #131926;
    border: 1px solid #2E3B56;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
}

.obs-brand-title {
    font-family: var(--font-mono);
    font-size: 0.96rem;
    font-weight: 700;
    color: var(--text-primary);
    line-height: 1.15;
}

.obs-brand-sub {
    font-family: var(--font-mono);
    font-size: 0.68rem;
    color: var(--text-muted);
    letter-spacing: 0.02em;
}

.sb-section-tag {
    font-family: var(--font-mono);
    font-size: 0.66rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.09em;
    color: var(--text-muted);
    margin: 14px 0 7px 0;
}

.sb-node-card {
    background: var(--bg-surface);
    border: 1px solid var(--border-hairline);
    border-radius: 8px;
    padding: 8px 11px;
    margin-bottom: 7px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-family: var(--font-mono);
    font-size: 0.74rem;
    color: var(--text-primary);
}

.sb-dot {
    display: inline-block;
    width: 7px;
    height: 7px;
    border-radius: 50%;
    margin-right: 7px;
}

/* ==========================================================================
   COMPACT CONSOLE HEADER STRIP (Replaces bloated marketing hero)
   ========================================================================== */
.obs-console-head {
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
    flex-wrap: wrap;
    gap: 12px;
    background: var(--bg-surface);
    border: 1px solid var(--border-hairline);
    border-radius: var(--radius-lg);
    padding: 16px 20px;
    margin-bottom: 14px;
    animation: fadeSlideUp 260ms var(--ease-out) both;
}

.obs-kicker {
    font-family: var(--font-mono);
    font-size: 0.69rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--state-signal);
    margin-bottom: 4px;
}

.obs-title {
    font-family: var(--font-sans) !important;
    font-size: clamp(1.22rem, 1.8vw, 1.55rem);
    font-weight: 700;
    color: var(--text-primary) !important;
    margin: 0 0 4px 0;
    line-height: 1.2;
}

.obs-subtitle {
    font-size: 0.86rem;
    color: var(--text-muted);
    margin: 0;
    max-width: 72ch;
}

.obs-fleet-summary {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    align-items: center;
}

.fleet-stat-pill {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: #0D121C;
    border: 1px solid var(--border-hairline);
    border-radius: 7px;
    padding: 5px 10px;
    font-family: var(--font-mono);
    font-variant-numeric: tabular-nums;
    font-size: 0.74rem;
    color: var(--text-secondary);
}

/* ==========================================================================
   DENSE TELEMETRY KPI STRIP & ROOT-CAUSE GROUPING CARDS
   ========================================================================== */
.obs-section-head {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    flex-wrap: wrap;
    gap: 8px;
    margin: 18px 0 10px 0;
    padding-bottom: 7px;
    border-bottom: 1px solid var(--border-hairline);
}

.obs-section-head h2 {
    font-family: var(--font-sans) !important;
    font-size: 1.06rem;
    font-weight: 600;
    color: var(--text-primary) !important;
    margin: 0;
}

.obs-section-head span {
    font-family: var(--font-mono);
    font-size: 0.74rem;
    color: var(--text-muted);
}

.obs-kpi-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
    gap: 10px;
    margin: 0 0 14px 0;
    align-items: stretch;
}

.obs-kpi-card {
    background: var(--bg-surface);
    border: 1px solid var(--border-hairline);
    border-radius: var(--radius-md);
    padding: 13px 15px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 5px;
    min-width: 0;
    animation: fadeSlideUp 320ms var(--ease-out) both;
    transition: border-color var(--dur-fast) var(--ease-std), background-color var(--dur-fast) var(--ease-std);
}

.obs-kpi-card:nth-child(1) { animation-delay: 0ms; }
.obs-kpi-card:nth-child(2) { animation-delay: 45ms; }
.obs-kpi-card:nth-child(3) { animation-delay: 90ms; }
.obs-kpi-card:nth-child(4) { animation-delay: 135ms; }

.obs-kpi-card:hover {
    border-color: var(--border-active);
    background: var(--bg-elevated);
}

.obs-kpi-head {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
}

.obs-kpi-lbl {
    font-family: var(--font-mono);
    font-size: 0.68rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--text-muted);
}

.obs-kpi-val {
    font-family: var(--font-mono);
    font-variant-numeric: tabular-nums;
    font-size: clamp(1.32rem, 1.85vw, 1.62rem);
    font-weight: 700;
    color: var(--text-primary);
    line-height: 1.15;
}

.obs-kpi-sub {
    font-size: 0.77rem;
    color: var(--text-muted);
    line-height: 1.4;
}

/* Ranked Root-Cause Grouping List (Railean Fleet Observability Signature) */
.rc-list {
    display: flex;
    flex-direction: column;
    gap: 8px;
    margin: 6px 0 14px 0;
}

.rc-row {
    background: var(--bg-surface);
    border: 1px solid var(--border-hairline);
    border-left: 3px solid var(--border-active);
    border-radius: 8px;
    padding: 11px 14px;
    display: grid;
    grid-template-columns: 1.6fr 1fr auto;
    gap: 12px;
    align-items: center;
    animation: fadeSlideUp 300ms var(--ease-out) both;
    transition: border-color var(--dur-fast) var(--ease-std), background-color var(--dur-fast) var(--ease-std);
}

.rc-row:hover {
    background: var(--bg-elevated);
    border-color: var(--border-active);
}

.rc-row-blocked { border-left-color: var(--state-blocked); }
.rc-row-held { border-left-color: var(--state-held); }
.rc-row-healthy { border-left-color: var(--state-healthy); }
.rc-row-signal { border-left-color: var(--state-signal); }

.rc-name {
    font-size: 0.86rem;
    font-weight: 600;
    color: var(--text-primary);
}

.rc-desc {
    font-size: 0.77rem;
    color: var(--text-muted);
    margin-top: 2px;
}

.rc-bar-track {
    background: #0B0F17;
    border: 1px solid #1E293B;
    border-radius: 999px;
    height: 7px;
    width: 100%;
    overflow: hidden;
}

.rc-bar-fill {
    height: 100%;
    border-radius: 999px;
    transform-origin: left center;
    animation: barGrowX 520ms var(--ease-out) both;
}

.rc-metric {
    font-family: var(--font-mono);
    font-variant-numeric: tabular-nums;
    font-size: 0.78rem;
    font-weight: 600;
    color: var(--text-primary);
    text-align: right;
    white-space: nowrap;
}

/* ==========================================================================
   TELEMETRY CHIPS, VERDICT CARDS, CIRCULAR GAUGE & ROOT-CAUSE RUBRIC
   ========================================================================== */
.telemetry-strip {
    display: flex;
    flex-wrap: wrap;
    gap: 7px;
    margin: 4px 0 11px 0;
}

.tel-chip {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    font-family: var(--font-mono);
    font-variant-numeric: tabular-nums;
    font-size: 0.71rem;
    font-weight: 600;
    padding: 3px 9px;
    border-radius: 6px;
    border: 1px solid var(--border-hairline);
    background: var(--bg-surface);
    color: var(--text-secondary);
}

.tel-chip-ok {
    background: rgba(34, 197, 94, 0.10);
    border-color: rgba(34, 197, 94, 0.34);
    color: var(--state-healthy-fg);
}

.tel-chip-warn {
    background: rgba(245, 158, 11, 0.10);
    border-color: rgba(245, 158, 11, 0.34);
    color: var(--state-held-fg);
}

.verdict-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(245px, 1fr));
    gap: 10px;
    margin: 6px 0 12px 0;
    align-items: stretch;
}

.verdict-card {
    border-radius: var(--radius-md);
    padding: 14px 16px;
    border: 1px solid;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 8px;
    min-width: 0;
    animation: fadeSlideUp 280ms var(--ease-out) both;
}

.verdict-card:nth-child(2) { animation-delay: 55ms; }

.verdict-top {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 6px;
}

.verdict-model {
    font-family: var(--font-mono);
    font-size: 0.70rem;
    font-weight: 600;
    text-transform: uppercase;
    color: var(--text-secondary);
}

.verdict-latency {
    font-family: var(--font-mono);
    font-variant-numeric: tabular-nums;
    font-size: 0.70rem;
    background: #0B0F17;
    border: 1px solid var(--border-hairline);
    border-radius: 5px;
    padding: 2px 7px;
    color: var(--text-secondary);
}

.verdict-badge {
    font-family: var(--font-mono);
    font-size: 1.08rem;
    font-weight: 700;
    line-height: 1.25;
}

.progress-track {
    background: rgba(148, 163, 184, 0.16);
    border-radius: 999px;
    height: 7px;
    width: 100%;
    overflow: hidden;
}

.progress-fill {
    height: 100%;
    border-radius: 999px;
    transform-origin: left center;
    animation: barGrowX 500ms var(--ease-out) both;
}

.obs-panel {
    background: var(--bg-surface);
    border: 1px solid var(--border-hairline);
    border-radius: var(--radius-md);
    padding: 15px 17px;
    margin-bottom: 12px;
    animation: fadeSlideUp 280ms var(--ease-out) both;
}

.gauge-panel {
    display: flex;
    align-items: center;
    gap: 16px;
    flex-wrap: wrap;
}

.gauge-ring-wrap {
    position: relative;
    width: 86px;
    height: 86px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    animation: ringPop 380ms var(--ease-out) both;
}

.gauge-ring-inner {
    width: 68px;
    height: 68px;
    border-radius: 50%;
    background: var(--bg-surface);
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    font-family: var(--font-mono);
    font-variant-numeric: tabular-nums;
}

.coach-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(235px, 1fr));
    gap: 10px;
    align-items: stretch;
}

.coach-card {
    background: var(--bg-surface);
    border: 1px solid var(--border-hairline);
    border-radius: var(--radius-md);
    padding: 13px 15px;
    display: flex;
    flex-direction: column;
    gap: 6px;
    min-width: 0;
    animation: fadeSlideUp 280ms var(--ease-out) both;
    transition: border-color var(--dur-fast) var(--ease-std), background-color var(--dur-fast) var(--ease-std);
}

.coach-card:nth-child(2) { animation-delay: 40ms; }
.coach-card:nth-child(3) { animation-delay: 80ms; }
.coach-card:nth-child(4) { animation-delay: 120ms; }
.coach-card:nth-child(5) { animation-delay: 160ms; }
.coach-card:nth-child(6) { animation-delay: 200ms; }

.coach-card:hover {
    border-color: var(--border-active);
    background: var(--bg-elevated);
}

.coach-head {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
}

.coach-title {
    font-size: 0.85rem;
    font-weight: 600;
    color: var(--text-primary);
}

.status-pill {
    font-family: var(--font-mono);
    font-variant-numeric: tabular-nums;
    font-size: 0.67rem;
    font-weight: 700;
    padding: 2px 7px;
    border-radius: 5px;
    white-space: nowrap;
}

.pill-pass { background: rgba(34, 197, 94, 0.14); color: #4ADE80; border: 1px solid rgba(34, 197, 94, 0.30); }
.pill-warn { background: rgba(245, 158, 11, 0.14); color: #FBBF24; border: 1px solid rgba(245, 158, 11, 0.30); }
.pill-fail { background: rgba(239, 68, 68, 0.14); color: #F87171; border: 1px solid rgba(239, 68, 68, 0.30); }

.case-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(275px, 1fr));
    gap: 10px;
    align-items: stretch;
    margin-top: 8px;
}

.case-card {
    background: var(--bg-surface);
    border: 1px solid var(--border-hairline);
    border-left: 3px solid var(--state-signal);
    border-radius: var(--radius-md);
    padding: 14px 16px;
    display: flex;
    flex-direction: column;
    gap: 6px;
    min-width: 0;
    animation: fadeSlideUp 280ms var(--ease-out) both;
    transition: border-color var(--dur-fast) var(--ease-std), background-color var(--dur-fast) var(--ease-std), opacity var(--dur-fast) var(--ease-std);
}

.case-card:hover {
    border-color: var(--border-active);
    background: var(--bg-elevated);
}

.case-card-dim {
    opacity: 0.28;
    filter: grayscale(0.75);
}

.obs-callout {
    background: var(--bg-surface);
    border: 1px solid var(--border-hairline);
    border-left: 3px solid var(--state-signal);
    border-radius: 8px;
    padding: 10px 14px;
    font-size: 0.84rem;
    color: var(--text-secondary);
    line-height: 1.5;
    margin: 6px 0 12px 0;
    animation: fadeSlideUp 220ms var(--ease-out) both;
}

.error-alert-box {
    background: rgba(239, 68, 68, 0.10);
    border: 1px solid rgba(239, 68, 68, 0.35);
    border-left: 3px solid #EF4444;
    border-radius: 8px;
    padding: 11px 14px;
    color: #FECACA;
    font-size: 0.86rem;
    margin-bottom: 12px;
}

/* ==========================================================================
   STREAMLIT NATIVE WIDGETS — DARK OBSERVABILITY POLISH
   ========================================================================== */
.stButton > button {
    min-height: 44px !important;
    border-radius: 8px !important;
    font-family: var(--font-mono) !important;
    font-weight: 600 !important;
    font-size: 0.77rem !important;
    cursor: pointer !important;
    touch-action: manipulation !important;
    box-shadow: none !important;
    transition: background-color var(--dur-fast) var(--ease-std),
                border-color var(--dur-fast) var(--ease-std),
                color var(--dur-fast) var(--ease-std),
                transform 100ms var(--ease-std) !important;
}

.stButton > button:active {
    transform: scale(0.985) !important;
}

.stButton > button[kind="primary"],
div[data-testid="stFormSubmitButton"] > button {
    min-height: 44px !important;
    background-color: #16A34A !important;
    border: 1px solid #22C55E !important;
    color: #FFFFFF !important;
    border-radius: 8px !important;
    font-family: var(--font-mono) !important;
    font-weight: 700 !important;
}

.stButton > button[kind="primary"]:hover,
div[data-testid="stFormSubmitButton"] > button:hover {
    background-color: #15803D !important;
    border-color: #4ADE80 !important;
}

.stButton > button[kind="secondary"] {
    background-color: var(--bg-surface) !important;
    border: 1px solid var(--border-hairline) !important;
    color: var(--text-secondary) !important;
}

.stButton > button[kind="secondary"]:hover {
    background-color: var(--bg-elevated) !important;
    border-color: #475569 !important;
    color: var(--text-primary) !important;
}

/* Segmented Observability Tabs */
div[data-testid="stTabs"] [role="tablist"] {
    gap: 6px;
    background: var(--bg-surface);
    border: 1px solid var(--border-hairline);
    border-radius: 10px;
    padding: 4px;
    overflow-x: auto;
}

div[data-testid="stTabs"] button[role="tab"] {
    min-height: 38px;
    border-radius: 7px !important;
    padding: 5px 13px !important;
    font-family: var(--font-mono) !important;
    font-weight: 600 !important;
    font-size: 0.77rem !important;
    color: var(--text-muted) !important;
    border: none !important;
    transition: background-color var(--dur-fast) var(--ease-std), color var(--dur-fast) var(--ease-std) !important;
}

div[data-testid="stTabs"] button[role="tab"]:hover {
    background: var(--bg-elevated) !important;
    color: var(--text-primary) !important;
}

div[data-testid="stTabs"] button[role="tab"][aria-selected="true"] {
    background: #1E293B !important;
    color: #F8FAFC !important;
    border: 1px solid #38BDF8 !important;
}

div[data-testid="stTabs"] [data-baseweb="tab-highlight"] {
    display: none !important;
}

/* Form Container & Inputs */
div[data-testid="stForm"] {
    background: var(--bg-surface);
    border: 1px solid var(--border-hairline);
    border-radius: var(--radius-lg);
    padding: 16px 18px;
}

div[data-testid="stForm"] input,
div[data-testid="stForm"] textarea,
div[data-testid="stTextInput"] input {
    background-color: #0B0F17 !important;
    color: #F8FAFC !important;
    border: 1px solid #232D42 !important;
    border-radius: 8px !important;
    font-size: 0.90rem !important;
    transition: border-color var(--dur-fast) var(--ease-std), box-shadow var(--dur-fast) var(--ease-std) !important;
}

div[data-testid="stForm"] input:focus,
div[data-testid="stForm"] textarea:focus,
div[data-testid="stTextInput"] input:focus {
    background-color: #0D131F !important;
    border-color: var(--state-signal) !important;
    box-shadow: 0 0 0 2px rgba(56, 189, 248, 0.22) !important;
}

div[role="radiogroup"] {
    gap: 7px !important;
}

div[role="radiogroup"] label[data-baseweb="radio"] {
    min-height: 42px;
    background: #0D121C;
    border: 1px solid var(--border-hairline);
    border-radius: 8px;
    padding: 5px 12px;
    cursor: pointer;
    transition: background-color var(--dur-fast) var(--ease-std), border-color var(--dur-fast) var(--ease-std);
}

div[role="radiogroup"] label[data-baseweb="radio"]:hover {
    border-color: var(--border-active);
    background: var(--bg-elevated);
}

div[role="radiogroup"] label[data-baseweb="radio"]:has(input:checked) {
    background: #1E293B !important;
    border-color: var(--state-signal) !important;
}

div[role="radiogroup"] label[data-baseweb="radio"]:has(input:checked) p {
    color: #F8FAFC !important;
    font-weight: 600 !important;
}

div[data-testid="stExpander"] {
    background: var(--bg-surface);
    border: 1px solid var(--border-hairline) !important;
    border-radius: 10px !important;
}

div[data-testid="stExpander"] summary {
    min-height: 44px;
    cursor: pointer;
}

div[data-testid="stExpander"]:has(details[open]) {
    border-color: var(--border-active) !important;
}

div[data-testid="stDataFrame"] {
    overflow-x: auto;
    border-radius: 8px;
    border: 1px solid var(--border-hairline);
}

/* Mobile & Tablet Breakpoints (375px / 480px / 768px) */
@media (max-width: 768px) {
    .block-container,
    div[data-testid="stMainBlockContainer"] {
        padding-top: 3.8rem !important;
    }
    .obs-topbar { padding: 8px 11px; }
    .rc-row { grid-template-columns: 1fr; gap: 6px; }
    .rc-metric { text-align: left; }
    .obs-kpi-grid { grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); }
    .gauge-panel { flex-direction: column; align-items: flex-start; }
}

@media (max-width: 480px) {
    .obs-kpi-grid, .verdict-grid, .coach-grid, .case-grid {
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
