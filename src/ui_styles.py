"""
Fresh Education LMS Flat Design System — built 100% from ui-ux-pro-max skill output.

Skill Matches Applied:
- Product: LMS (Learning Management System) — Education Analytics Dashboard
- Style: Flat Design + Accessible & Ethical (clean 2D surfaces, zero heavy shadows/gradients, bold calm hierarchy)
- Colors (colors.csv — LMS):
    --color-primary: #0D9488 (Education Teal) / #0F766E (AAA-safe interactive teal)
    --color-accent: #D97706 (Course Amber)
    --color-background: #F0FDFA (Airy Mint-White)
    --color-foreground: #134E4A (Deep Pine Teal) & #0F172A (Ink)
    --color-card: #FFFFFF
    --color-border: #99F6E4 / #CBD5E1
- Typography (typography.csv — Tech/Learning Modern): Space Grotesk + DM Sans + JetBrains Mono (tabular-nums)
- Accessibility: WCAG 2.2 AA/AAA contrast, 44px touch targets, visible focus rings, reduced-motion support, colorblind-safe charts.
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
        "short_label": "Contoh LQ_CLOSE (Tugas)",
        "title": "Print list content in a given order pls help",
        "tags": "python, list, for-loop",
        "body": (
            "lt = ['7,777.7', '777.7', '77,777.7', '77.7']\n"
            "How can I proceed to print the list content like this ? urgent homework plz give me code"
        ),
        "hint": "Ciri LQ_CLOSE: terlalu singkat, tanpa aturan urutan maupun percobaan kode, memakai frasa memohon tugas.",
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

# Colorblind-safe Education LMS chart palette (Education Teal + Deep Pine + Course Amber)
CHART_COLORS = {
    "bilstm": "#64748B",        # Calm slate graphite (paired with diagonal hatch)
    "distilbert": "#0D9488",    # Education Teal (solid)
    "pine": "#134E4A",          # Deep Pine Teal
    "amber": "#D97706",         # Course Amber
    "grade_green": "#15803D",   # Grade Green
    "alert_red": "#DC2626",     # Alert Red
    "grid": "#E2E8F0",
}

CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,400;0,9..40,500;0,9..40,700;1,9..40,400&family=Space+Grotesk:wght@500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap');

:root {
    /* Semantic Tokens — ui-ux-pro-max (LMS Education Flat Design) */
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
    --color-muted-bg: #E8F4F2;
    --color-muted-fg: #475569;
    --color-border: #CBD5E1;
    --color-border-teal: #99F6E4;
    --color-destructive: #DC2626;
    --color-success: #15803D;

    --font-heading: 'Space Grotesk', -apple-system, BlinkMacSystemFont, sans-serif;
    --font-body: 'DM Sans', -apple-system, BlinkMacSystemFont, sans-serif;
    --font-mono: 'JetBrains Mono', monospace;

    --radius-sm: 8px;
    --radius-md: 12px;
    --radius-lg: 16px;
    --ease: cubic-bezier(0.2, 0, 0, 1);
    --dur: 170ms;
}

html, body, [class*="css"] {
    font-family: var(--font-body);
    color: var(--color-ink);
    font-size: 15.5px;
    line-height: 1.55;
    -webkit-font-smoothing: antialiased;
}

code, pre {
    font-family: var(--font-mono) !important;
}

.stApp {
    background-color: var(--color-background);
    color: var(--color-ink);
}

header[data-testid="stHeader"] {
    background: #F0FDFA !important;
    backdrop-filter: none !important;
    border-bottom: 1px solid #CCFBF1;
}

.block-container,
div[data-testid="stMainBlockContainer"] {
    padding-top: 4.2rem !important;
    padding-bottom: 3rem;
    max-width: 1240px;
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
   LMS SIDEBAR NAVIGATION (Persistent on Desktop >= 1024px per Skill §9)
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
   FLAT DESIGN BUTTONS (Min 44px Touch Targets, Zero Heavy Shadows)
   ========================================================================== */
.stButton > button {
    min-height: 44px !important;
    border-radius: 10px !important;
    font-family: var(--font-body) !important;
    font-weight: 700 !important;
    font-size: 0.87rem !important;
    cursor: pointer !important;
    touch-action: manipulation !important;
    box-shadow: none !important;
    transition: background-color var(--dur) var(--ease),
                border-color var(--dur) var(--ease),
                color var(--dur) var(--ease) !important;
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

/* ==========================================================================
   FLAT EDTECH WELCOME BANNER (Clean 2D Card + Flat Education Illustration)
   ========================================================================== */
.lms-welcome-card {
    display: grid;
    grid-template-columns: minmax(290px, 1.35fr) minmax(240px, 0.85fr);
    gap: 24px;
    align-items: center;
    background: #FFFFFF;
    border: 1.5px solid var(--color-border-teal);
    border-radius: var(--radius-lg);
    padding: clamp(20px, 2.6vw, 30px);
    margin-bottom: 20px;
}

@media (max-width: 900px) {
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
    font-size: clamp(1.55rem, 2.5vw, 2.15rem);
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
    margin: 0 0 16px 0;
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
    font-size: 0.78rem;
    font-weight: 700;
    padding: 5px 11px;
    border-radius: 8px;
}

.lms-art-box {
    border-radius: 12px;
    overflow: hidden;
    border: 1px solid #CCFBF1;
    background: #F0FDFA;
}

.lms-art-box img {
    display: block;
    width: 100%;
    height: auto;
    aspect-ratio: 16 / 10;
    object-fit: cover;
}

/* ==========================================================================
   FLAT LMS METRIC CARDS & SECTION HEADINGS
   ========================================================================== */
.lms-section-head {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    flex-wrap: wrap;
    gap: 8px;
    margin: 26px 0 14px 0;
    padding-bottom: 8px;
    border-bottom: 2px solid #CCFBF1;
}

.lms-section-head h2 {
    font-family: var(--font-heading) !important;
    font-size: clamp(1.25rem, 1.75vw, 1.55rem);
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
    grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
    gap: 14px;
    margin: 0 0 20px 0;
    align-items: stretch;
}

.lms-kpi-card {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-top: 3px solid var(--color-primary);
    border-radius: var(--radius-md);
    padding: 16px 18px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 6px;
    min-width: 0;
    transition: border-color var(--dur) var(--ease);
}

.lms-kpi-card:hover {
    border-color: var(--color-primary);
}

.lms-kpi-amber {
    border-top-color: var(--color-accent);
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
    font-size: clamp(1.5rem, 2.1vw, 1.88rem);
    font-weight: 700;
    color: var(--color-ink);
    line-height: 1.1;
}

.lms-kpi-sub {
    font-size: 0.8rem;
    color: var(--color-muted-fg);
    line-height: 1.4;
}

/* Verdict, Coach, & Case Cards */
.verdict-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
    gap: 14px;
    margin: 8px 0 16px 0;
    align-items: stretch;
}

.verdict-card {
    border-radius: var(--radius-md);
    padding: 18px 20px;
    border: 1.5px solid;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 8px;
    min-width: 0;
}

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
    font-size: 1.32rem;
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
}

.lms-panel {
    background: #FFFFFF;
    border: 1px solid #CBD5E1;
    border-radius: var(--radius-md);
    padding: 18px 20px;
    margin-bottom: 14px;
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
    grid-template-columns: repeat(auto-fit, minmax(290px, 1fr));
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
}

.lms-callout {
    background: #FFFFFF;
    border: 1px solid #99F6E4;
    border-left: 4px solid var(--color-primary);
    border-radius: 10px;
    padding: 13px 16px;
    font-size: 0.89rem;
    color: #1E293B;
    line-height: 1.55;
    margin: 8px 0 14px 0;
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
   CLEAN FLAT FORM, RADIO & EXPANDER STYLING
   ========================================================================== */
div[data-testid="stForm"] {
    background: #FFFFFF;
    border: 1.5px solid #CCFBF1;
    border-radius: var(--radius-lg);
    padding: 20px 22px;
}

div[data-testid="stForm"] input,
div[data-testid="stForm"] textarea {
    background-color: #F8FAFC !important;
    color: #0F172A !important;
    border: 1.5px solid #CBD5E1 !important;
    border-radius: 10px !important;
    font-size: 0.94rem !important;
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
    transition: background-color var(--dur) var(--ease), border-color var(--dur) var(--ease);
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
