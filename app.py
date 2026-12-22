"""
EduAsk Blueprint Workbench — Visually Audited Hybrid Heron AI (#1) + Cal.com (#4).

Preserves 100% of trained model weights (Bi-LSTM + DistilBERT), Unified Anti-Leakage
preprocessing, LIME Explainable AI, MCVE Coaching Rubric, and real 15,000 hold-out
Colab evaluation metrics — with genuine interactive animations & verified Chrome DevTools polish:
- Interactive Heron AI × Cal.com Blueprint Hero (st.html with unsafe_allow_javascript=True):
  * Real-time mouse-tracking CAD crosshair coordinates [X, Y]
  * Continuous sweeping CAD scanner line & pulsing #F15534 diagnostic pins (01 / 02 / 03)
  * Hover/click pin popovers with animated leader lines showing real UAP metrics
  * Smooth Cal.com expo-out requestAnimationFrame count-up KPIs (75.34%, 96.68%, 17.8 ms, 60,000)
- Fixed Bi-LSTM CAD-hatched Plotly bars (100% legible), zero modebar/legend collisions,
  centered donut gauges, balanced split workbench, crisp white primary button labels, and
  native React Aria st.tabs styling.
"""

from __future__ import annotations

import base64
import html
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from src.coaching import evaluate_question_rubric
from src.inference import (
    BILSTM_DIR,
    FIGURES_DIR,
    METRICS_DIR,
    BiLSTMPredictor,
    DistilBertPredictor,
    load_json_artifact,
    resolve_distilbert_source,
)
from src.preprocessing import LABEL_LIST, build_combined_text
from src.ui_styles import (
    CHART_COLORS,
    CUSTOM_CSS,
    HQ_REVISION_DEMO,
    PRESET_QUESTIONS,
    QUALITY_META,
)
from src.xai_lime import (
    explain_with_lime,
    render_highlighted_text_html,
    summarize_lime_educationally,
)

PLOTLY_CONFIG = {"displayModeBar": False, "responsive": True}


def render_html(markup: str, allow_js: bool = False) -> None:
    """Render HTML/CSS (and optional interactive JS widgets) reliably via st.html()."""
    if hasattr(st, "html"):
        if allow_js:
            try:
                st.html(markup, unsafe_allow_javascript=True)
                return
            except TypeError:
                pass
        st.html(markup)
    else:
        st.markdown(markup, unsafe_allow_html=True)


def svg_img_tag(svg_markup: str, size: int = 18) -> str:
    """Encode inline SVG as DOMPurify-safe base64 <img> for st.html()."""
    b64 = base64.b64encode(svg_markup.encode("utf-8")).decode("ascii")
    return (
        f'<img src="data:image/svg+xml;base64,{b64}" width="{size}" height="{size}" '
        f'alt="" aria-hidden="true" style="display:block; flex-shrink:0;"/>'
    )


# ============================================================================
# PAGE CONFIG & HYBRID HERON AI + CAL.COM SHELL
# ============================================================================
st.set_page_config(
    page_title="EduAsk Workbench — Bi-LSTM vs DistilBERT + LIME",
    page_icon=None,
    layout="wide",
    initial_sidebar_state="collapsed",
)
render_html(CUSTOM_CSS)

PLOTLY_HYBRID_LAYOUT = dict(
    font=dict(family="Inter, sans-serif", color="#242424", size=12),
    paper_bgcolor="#FFFFFF",
    plot_bgcolor="#FFFFFF",
    margin=dict(l=20, r=20, t=64, b=36),
    hoverlabel=dict(
        bgcolor="#242424",
        bordercolor="#242424",
        font=dict(family="IBM Plex Mono, monospace", color="#FFFFFF", size=11),
    ),
)

NAV_MODULES = [
    ("lab", "[01] Live Lab & LIME"),
    ("benchmark", "[02] Model Benchmark"),
    ("corpus", "[03] 60k Corpus & Audit"),
    ("traces", "[04] XAI & Bipartite"),
    ("docs", "[05] Docs & UAP Q&A"),
]

ICON_RIVET_LOGO = svg_img_tag(
    '<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#242424" stroke-width="2" '
    'stroke-linecap="round" stroke-linejoin="round">'
    '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1" stroke="#F15534"/>'
    '<rect x="14" y="14" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/></svg>',
    size=18,
)
ICON_PASS = svg_img_tag(
    '<svg xmlns="http://www.w3.org/2000/svg" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="#008A38" stroke-width="2.6" '
    'stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"/></svg>',
    size=13,
)
ICON_FIX = svg_img_tag(
    '<svg xmlns="http://www.w3.org/2000/svg" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="#CC4510" stroke-width="2.4" '
    'stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><line x1="12" y1="8" x2="12" y2="12"/><line x1="12" y1="16" x2="12.01" y2="16"/></svg>',
    size=13,
)

MCVE_RULE_CODES = [
    "MCVE §1.1 · TITLE",
    "MCVE §1.2 · REPRO CODE",
    "MCVE §1.3 · TRACEBACK",
    "MCVE §1.4 · EFFORT",
    "MCVE §1.5 · TAG TAXONOMY",
    "MCVE §1.6 · TONE",
]


# ============================================================================
# CACHED ARTIFACT & MODEL LOADERS (PRESERVING ALL REAL WEIGHTS & METRICS)
# ============================================================================
@st.cache_resource(show_spinner="Memuat bobot Bi-LSTM + Attention...")
def get_bilstm_predictor() -> Optional[BiLSTMPredictor]:
    try:
        return BiLSTMPredictor(BILSTM_DIR)
    except Exception:
        return None


@st.cache_resource(show_spinner="Memuat bobot DistilBERT (Fine-Tuned)...")
def get_distilbert_predictor(source: str) -> Optional[DistilBertPredictor]:
    try:
        return DistilBertPredictor(source)
    except Exception as exc:
        st.session_state["distilbert_load_error"] = str(exc)
        return None


@st.cache_data
def load_all_artifacts() -> Dict[str, Any]:
    pred_csv_path = METRICS_DIR / "test_predictions_sample.csv"
    pred_df = pd.read_csv(pred_csv_path) if pred_csv_path.exists() else None
    return {
        "results": load_json_artifact("results_summary.json"),
        "eda": load_json_artifact("eda_stats.json"),
        "bilstm_history": load_json_artifact("bilstm_history.json"),
        "distilbert_history": load_json_artifact("distilbert_history.json"),
        "lime_samples": load_json_artifact("lime_samples.json"),
        "error_samples": load_json_artifact("error_analysis_samples.json"),
        "pred_sample_df": pred_df,
    }


def get_secret_hf_repo() -> str:
    try:
        return str(st.secrets.get("DISTILBERT_MODEL_SOURCE", "")).strip()
    except Exception:
        return ""


# ============================================================================
# INTERACTIVE ANIMATED HERON AI × CAL.COM BLUEPRINT HERO (LIVE JS + CANVAS)
# ============================================================================
def render_interactive_blueprint_hero(bi: Dict[str, Any], dt: Dict[str, Any]) -> None:
    """
    Signature Heron AI (#1) + Cal.com (#4) interactive CAD blueprint hero:
    - Live mouse-tracking CAD crosshair guidelines & [X, Y] coordinate readout
    - Continuous subtle CAD scanner sweep across top ruler ticks
    - 3 interactive pulsing #F15534 diagnostic pins (01 / 02 / 03) — click or hover to switch
      the animated diagnostic code-reference card & leader line!
    - Smooth Cal.com expo-out requestAnimationFrame count-up numerals on mount
    """
    dt_acc = dt["accuracy"] * 100
    bi_acc = bi["accuracy"] * 100
    dt_auc = dt["roc_auc_macro"] * 100
    bi_lat = bi["cpu_latency_ms"]
    dt_lat = dt["cpu_latency_ms"]

    hero_html = f"""
    <style>
      .hb-shell {{
        position: relative;
        background: #FFFFFF;
        border: 1px solid #DEE1E6;
        border-radius: 18px;
        box-shadow: 0 0 0 1px rgba(15,35,75,0.06), 0 8px 26px -10px rgba(15,35,75,0.12);
        overflow: hidden;
        margin: 4px 0 18px 0;
        font-family: 'Inter', system-ui, sans-serif;
      }}
      .hb-ruler {{
        position: relative;
        display: flex;
        justify-content: space-between;
        align-items: center;
        flex-wrap: wrap;
        gap: 8px;
        padding: 8px 16px;
        background:
          repeating-linear-gradient(90deg, rgba(40,40,40,0.20) 0 1px, transparent 1px 12px) left bottom / 100% 5px no-repeat,
          #FAF9F5;
        border-bottom: 1px solid #E5E7EB;
        font-family: 'IBM Plex Mono', monospace;
        font-size: 11px;
        font-weight: 600;
        letter-spacing: 0.06em;
        text-transform: uppercase;
        color: #5F6570;
        overflow: hidden;
      }}
      .hb-scan-beam {{
        position: absolute;
        top: 0; bottom: 0; left: 0;
        width: 110px;
        background: linear-gradient(90deg, transparent, rgba(241,85,52,0.16), transparent);
        pointer-events: none;
        animation: hbScan 4.8s cubic-bezier(0.4, 0, 0.2, 1) infinite;
      }}
      @keyframes hbScan {{
        0% {{ transform: translateX(-140px); }}
        100% {{ transform: translateX(1320px); }}
      }}
      .hb-grid {{
        display: grid;
        grid-template-columns: minmax(290px, 1.38fr) minmax(260px, 0.92fr);
      }}
      @media (max-width: 900px) {{
        .hb-grid {{ grid-template-columns: 1fr; }}
        .hb-canvas {{ border-right: none !important; border-bottom: 1px dashed rgba(40,40,40,0.20); }}
      }}
      .hb-canvas {{
        position: relative;
        padding: 22px 24px 20px 24px;
        border-right: 1px dashed rgba(40,40,40,0.20);
        background-color: #FFFFFF;
        background-image:
          linear-gradient(to right, rgba(15,35,75,0.032) 1px, transparent 1px),
          linear-gradient(to bottom, rgba(15,35,75,0.032) 1px, transparent 1px);
        background-size: 24px 24px;
        overflow: hidden;
      }}
      .hb-xhair-x, .hb-xhair-y {{
        position: absolute;
        pointer-events: none;
        opacity: 0;
        transition: opacity 220ms ease;
      }}
      .hb-xhair-x {{
        left: 0; right: 0; height: 1px;
        border-top: 1px dashed rgba(241, 85, 52, 0.28);
      }}
      .hb-xhair-y {{
        top: 0; bottom: 0; width: 1px;
        border-left: 1px dashed rgba(241, 85, 52, 0.28);
      }}
      .hb-canvas:hover .hb-xhair-x,
      .hb-canvas:hover .hb-xhair-y {{ opacity: 1; }}
      .hb-eyebrow {{
        font-family: 'IBM Plex Mono', monospace;
        font-size: 11px;
        font-weight: 600;
        letter-spacing: 0.07em;
        color: #6A6E78;
        margin-bottom: 6px;
        display: flex;
        align-items: center;
        gap: 8px;
      }}
      .hb-eyebrow-tag {{
        background: rgba(241, 85, 52, 0.11);
        color: #CC4510;
        padding: 2px 7px;
        border-radius: 4px;
        font-weight: 700;
      }}
      .hb-title {{
        font-family: 'Space Grotesk', sans-serif;
        font-size: clamp(22px, 2.35vw, 32px);
        font-weight: 700;
        line-height: 1.06;
        letter-spacing: -0.025em;
        text-transform: uppercase;
        color: #242424;
        margin: 0 0 10px 0;
      }}
      .hb-title em {{
        font-style: normal;
        color: #F15534;
      }}
      .hb-desc {{
        font-size: 13.8px;
        line-height: 1.56;
        color: #4B5563;
        max-width: 58ch;
        margin: 0 0 16px 0;
      }}
      /* Interactive Heron AI Diagnostic Pins */
      .hb-pin-bar {{
        display: flex;
        flex-wrap: wrap;
        gap: 8px;
        margin-bottom: 12px;
        position: relative;
        z-index: 2;
      }}
      .hb-pin-btn {{
        display: inline-flex;
        align-items: center;
        gap: 8px;
        background: #FAF9F5;
        border: 1px solid #DEE1E6;
        border-radius: 10px;
        padding: 6px 12px 6px 7px;
        font-family: 'IBM Plex Mono', monospace;
        font-size: 11.5px;
        font-weight: 600;
        color: #242424;
        cursor: pointer;
        transition: transform 200ms cubic-bezier(0.19,1,0.22,1), border-color 160ms ease, background 160ms ease, box-shadow 180ms ease;
      }}
      .hb-pin-btn:hover {{
        transform: translateY(-2px);
        border-color: #242424;
        background: #FFFFFF;
        box-shadow: 0 4px 12px -4px rgba(15,35,75,0.12);
      }}
      .hb-pin-btn.is-active {{
        background: #242424;
        border-color: #242424;
        color: #FFFFFF;
        box-shadow: inset 0 1px 0 rgba(255,255,255,0.18), 0 6px 14px -6px rgba(15,35,75,0.28);
      }}
      .hb-pin-sq {{
        width: 22px; height: 22px;
        border-radius: 4px;
        background: #F15534;
        color: #FFFFFF;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        font-size: 10.5px;
        font-weight: 700;
        animation: hbHalo 2.4s infinite;
      }}
      @keyframes hbHalo {{
        0% {{ box-shadow: 0 0 0 0 rgba(241,85,52,0.48); }}
        70% {{ box-shadow: 0 0 0 10px rgba(241,85,52,0); }}
        100% {{ box-shadow: 0 0 0 0 rgba(241,85,52,0); }}
      }}
      /* Interactive Heron AI Popover Callout Card */
      .hb-popover {{
        position: relative;
        z-index: 2;
        background: #FFFFFF;
        border: 1px solid #282828;
        border-left: 4px solid #F15534;
        border-radius: 10px;
        padding: 11px 14px;
        box-shadow: 0 4px 14px -4px rgba(15,35,75,0.10);
        transition: opacity 200ms ease, transform 240ms cubic-bezier(0.19,1,0.22,1);
      }}
      .hb-popover.is-swapping {{
        opacity: 0.25;
        transform: translateY(4px);
      }}
      .hb-pop-code {{
        font-family: 'IBM Plex Mono', monospace;
        font-size: 10.5px;
        font-weight: 700;
        color: #F15534;
        letter-spacing: 0.06em;
        margin-bottom: 2px;
      }}
      .hb-pop-title {{
        font-family: 'Space Grotesk', sans-serif;
        font-size: 14px;
        font-weight: 700;
        color: #242424;
        margin-bottom: 2px;
      }}
      .hb-pop-body {{
        font-size: 12.5px;
        color: #5F6570;
        line-height: 1.45;
      }}
      /* Right-hand Heron AI Hairline Inspector Rail */
      .hb-rail {{
        background: #FAF9F5;
        padding: 20px 22px;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        gap: 6px;
      }}
      .hb-rail-head {{
        display: flex;
        justify-content: space-between;
        align-items: center;
        font-family: 'IBM Plex Mono', monospace;
        font-size: 10.5px;
        font-weight: 600;
        letter-spacing: 0.08em;
        color: #6A6E78;
        padding-bottom: 9px;
        border-bottom: 1px solid rgba(40,40,40,0.12);
      }}
      .hb-stat-row {{
        padding: 9px 0;
        border-bottom: 1px solid rgba(40,40,40,0.09);
        transition: padding-left 200ms cubic-bezier(0.19,1,0.22,1);
      }}
      .hb-stat-row:last-child {{ border-bottom: none; padding-bottom: 0; }}
      .hb-stat-row:hover {{ padding-left: 5px; }}
      .hb-stat-top {{
        display: flex;
        justify-content: space-between;
        align-items: baseline;
        gap: 8px;
        margin-bottom: 5px;
      }}
      .hb-stat-lbl {{
        font-size: 12.5px;
        font-weight: 500;
        color: #374151;
      }}
      .hb-stat-num {{
        font-family: 'IBM Plex Mono', monospace;
        font-variant-numeric: tabular-nums;
        font-size: 14px;
        font-weight: 700;
        color: #242424;
      }}
      .hb-mini-track {{
        height: 5px;
        background: #E5E7EB;
        border-radius: 999px;
        overflow: hidden;
      }}
      .hb-mini-fill {{
        height: 100%;
        border-radius: 999px;
        width: 0%;
        transition: width 950ms cubic-bezier(0.19, 1, 0.22, 1);
      }}
    </style>

    <section class="hb-shell" id="hb-hero-root" aria-label="EduAsk Interactive Blueprint">
      <div class="hb-ruler">
        <div class="hb-scan-beam"></div>
        <span>+ WORKBENCH / EDUCATION NLP DIAGNOSTICS</span>
        <span><span id="hb-coord-readout" style="color:#F15534;">[X:0600, Y:0140]</span> &middot; 60,000 STACK OVERFLOW &middot; 0% AUG</span>
      </div>
      <div class="hb-grid">
        <div class="hb-canvas" id="hb-canvas-zone">
          <div class="hb-xhair-x" id="hb-xh-x"></div>
          <div class="hb-xhair-y" id="hb-xh-y"></div>

          <div class="hb-eyebrow">
            <span class="hb-eyebrow-tag">LIVE BLUEPRINT</span>
            <span>KLIK ATAU ARAHKAN KURSOR KE PIN DIAGNOSTIK [01]–[03]</span>
          </div>
          <h1 class="hb-title">EVALUASI KUALITAS PERTANYAAN <em>PEMROGRAMAN PELAJAR.</em></h1>
          <p class="hb-desc">
            Perbandingan <strong>Bi-LSTM + Masked Self-Attention</strong> vs <strong>Fine-Tuned DistilBERT</strong>
            berbasis <strong>Explainable AI (LIME)</strong> dan rubrik edukasi <strong>MCVE</strong> pada 60.000 data nyata.
          </p>

          <div class="hb-pin-bar" role="tablist" aria-label="Pin Diagnostik Model">
            <button type="button" class="hb-pin-btn is-active" data-pin="0">
              <span class="hb-pin-sq">01</span><span>DistilBERT {dt_acc:.2f}%</span>
            </button>
            <button type="button" class="hb-pin-btn" data-pin="1">
              <span class="hb-pin-sq">02</span><span>Bi-LSTM {bi_lat}ms CPU</span>
            </button>
            <button type="button" class="hb-pin-btn" data-pin="2">
              <span class="hb-pin-sq">03</span><span>LIME + MCVE Rubric</span>
            </button>
          </div>

          <div class="hb-popover" id="hb-pop-card">
            <div class="hb-pop-code" id="hb-pop-code">EDU-NLP §01 · PRETRAINED TRANSFORMER</div>
            <div class="hb-pop-title" id="hb-pop-title">Fine-Tuned DistilBERT unggul +3.80% Accuracy (McNemar p &lt; 0.001)</div>
            <div class="hb-pop-body" id="hb-pop-body">Mencapai 75.34% Accuracy, 75.23% Macro-F1, dan 96.68% ROC-AUC pada kelas HQ dengan memperbaiki 1,782 kesalahan Bi-LSTM pada istilah teknis.</div>
          </div>
        </div>

        <div class="hb-rail">
          <div class="hb-rail-head">
            <span>REAL-TIME TELEMETRY RAIL</span>
            <span style="color:#008A38;">● VERIFIED 15K TEST</span>
          </div>

          <div class="hb-stat-row">
            <div class="hb-stat-top">
              <span class="hb-stat-lbl">DistilBERT HQ ROC-AUC</span>
              <span class="hb-stat-num" style="color:#008A38;" data-count="96.68" data-suffix="%" data-dec="2">0.00%</span>
            </div>
            <div class="hb-mini-track"><div class="hb-mini-fill" data-width="96.7%" style="background:#00A544;"></div></div>
          </div>

          <div class="hb-stat-row">
            <div class="hb-stat-top">
              <span class="hb-stat-lbl">DistilBERT Macro ROC-AUC</span>
              <span class="hb-stat-num" data-count="{dt_auc:.2f}" data-suffix="%" data-dec="2">0.00%</span>
            </div>
            <div class="hb-mini-track"><div class="hb-mini-fill" data-width="{dt_auc:.1f}%" style="background:#F15534;"></div></div>
          </div>

          <div class="hb-stat-row">
            <div class="hb-stat-top">
              <span class="hb-stat-lbl">DistilBERT vs Bi-LSTM Accuracy</span>
              <span class="hb-stat-num" data-count="{dt_acc:.2f}" data-suffix="%" data-dec="2">0.00%</span>
            </div>
            <div class="hb-mini-track"><div class="hb-mini-fill" data-width="{dt_acc:.1f}%" style="background:#242424;"></div></div>
          </div>

          <div class="hb-stat-row">
            <div class="hb-stat-top">
              <span class="hb-stat-lbl">Bi-LSTM CPU Latency (11.9× Faster)</span>
              <span class="hb-stat-num" style="color:#CC4510;" data-count="{bi_lat:.2f}" data-suffix=" ms" data-dec="2">0.00 ms</span>
            </div>
            <div class="hb-mini-track"><div class="hb-mini-fill" data-width="86%" style="background:#D97706;"></div></div>
          </div>

          <div class="hb-stat-row">
            <div class="hb-stat-top">
              <span class="hb-stat-lbl">Anti-Leakage HTML Reduction</span>
              <span class="hb-stat-num" style="color:#008A38;">100% &rarr; 4.3%</span>
            </div>
            <div class="hb-mini-track"><div class="hb-mini-fill" data-width="95.7%" style="background:#00A544;"></div></div>
          </div>
        </div>
      </div>
    </section>

    <script>
      (function() {{
        const root = document.getElementById('hb-hero-root');
        if (!root) return;

        // 1. Live CAD crosshair tracking & coordinate display
        const canvas = document.getElementById('hb-canvas-zone');
        const xhX = document.getElementById('hb-xh-x');
        const xhY = document.getElementById('hb-xh-y');
        const coord = document.getElementById('hb-coord-readout');
        if (canvas && xhX && xhY && coord) {{
          canvas.addEventListener('mousemove', function(e) {{
            const rect = canvas.getBoundingClientRect();
            const x = Math.max(0, Math.round(e.clientX - rect.left));
            const y = Math.max(0, Math.round(e.clientY - rect.top));
            xhX.style.top = y + 'px';
            xhY.style.left = x + 'px';
            coord.textContent = '[X:' + String(x).padStart(4, '0') + ', Y:' + String(y).padStart(4, '0') + ']';
          }});
        }}

        // 2. Interactive diagnostic pin selector (click + hover)
        const pinsData = [
          {{
            code: 'EDU-NLP §01 · PRETRAINED TRANSFORMER (BEST)',
            title: 'Fine-Tuned DistilBERT unggul +3.80% Accuracy (McNemar p < 0.001)',
            body: 'Mencapai {dt_acc:.2f}% Accuracy, {dt["f1_macro"]*100:.2f}% Macro-F1, dan 96.68% ROC-AUC kelas HQ — memperbaiki 1,782 kesalahan Bi-LSTM pada istilah teknis & library baru.'
          }},
          {{
            code: 'EDU-CPU §02 · LIGHTWEIGHT RECURRENT BASELINE',
            title: 'Bi-LSTM + Masked Self-Attention 11.9× lebih cepat di CPU',
            body: 'Hanya 20.67 MB (5.24M parameter) dengan latensi {bi_lat:.2f} ms/soal (vs DistilBERT {dt_lat:.1f} ms) dan akurasi {bi_acc:.2f}% — ideal untuk pre-screening kelas real-time.'
          }},
          {{
            code: 'EDU-XAI §03 · EXPLAINABLE AI + PEDAGOGICAL RUBRIC',
            title: 'LIME Token Attribution + 6-Kriteria Checklist MCVE',
            body: 'Menyorot kata teknis pendukung (+) vs kata ambigu (−) dan memandu pelajar mengubah pertanyaan LQ_CLOSE (57.5%) menjadi HQ terverifikasi (93.2% · MCVE 100/100).'
          }}
        ];
        const pinBtns = root.querySelectorAll('.hb-pin-btn');
        const popCard = document.getElementById('hb-pop-card');
        const popCode = document.getElementById('hb-pop-code');
        const popTitle = document.getElementById('hb-pop-title');
        const popBody = document.getElementById('hb-pop-body');

        function activatePin(idx) {{
          const d = pinsData[idx];
          if (!d || !popCard) return;
          pinBtns.forEach(function(b, i) {{ b.classList.toggle('is-active', i === idx); }});
          popCard.classList.add('is-swapping');
          setTimeout(function() {{
            popCode.textContent = d.code;
            popTitle.textContent = d.title;
            popBody.textContent = d.body;
            popCard.classList.remove('is-swapping');
          }}, 120);
        }}

        pinBtns.forEach(function(btn) {{
          const idx = parseInt(btn.getAttribute('data-pin'), 10);
          btn.addEventListener('click', function() {{ activatePin(idx); }});
          btn.addEventListener('mouseenter', function() {{ activatePin(idx); }});
        }});

        // 3. Smooth Cal.com expo-out count-up animation + animated rail micro-bars
        const counters = root.querySelectorAll('[data-count]');
        const startTime = performance.now();
        const duration = 950;
        function tick(now) {{
          const t = Math.min(1, (now - startTime) / duration);
          const eased = t === 1 ? 1 : 1 - Math.pow(2, -10 * t);
          counters.forEach(function(el) {{
            const target = parseFloat(el.getAttribute('data-count'));
            const dec = parseInt(el.getAttribute('data-dec') || '2', 10);
            const suffix = el.getAttribute('data-suffix') || '';
            el.textContent = (target * eased).toFixed(dec) + suffix;
          }});
          if (t < 1) requestAnimationFrame(tick);
        }}
        requestAnimationFrame(tick);

        // Animate rail bars smoothly after initial paint
        setTimeout(function() {{
          root.querySelectorAll('.hb-mini-fill').forEach(function(bar, i) {{
            setTimeout(function() {{
              bar.style.width = bar.getAttribute('data-width') || '0%';
            }}, i * 75);
          }});
        }}, 80);
      }})();
    </script>
    """
    render_html(hero_html, allow_js=True)


# ============================================================================
# REUSABLE HYBRID UI COMPONENTS (100% st.html() Safe)
# ============================================================================
def style_hybrid_axes(fig: go.Figure) -> go.Figure:
    fig.update_xaxes(
        showgrid=False,
        linecolor="#DEE1E6",
        tickfont=dict(color="#5F6570", family="IBM Plex Mono, monospace", size=11),
    )
    fig.update_yaxes(
        gridcolor="#ECEEF2",
        zerolinecolor="#DEE1E6",
        tickfont=dict(color="#5F6570", family="IBM Plex Mono, monospace", size=11),
    )
    return fig


def render_topshell(bilstm_ok: bool, distilbert_ok: bool, focus_mode: bool) -> None:
    if bilstm_ok and distilbert_ok:
        eng_chip, eng_cls, eng_txt = "2/2 LIVE", "cal-sub-chip-green", "Bi-LSTM + DistilBERT"
    elif bilstm_ok:
        eng_chip, eng_cls, eng_txt = "LIVE", "cal-sub-chip-green", "Bi-LSTM · 17.8 ms"
    else:
        eng_chip, eng_cls, eng_txt = "REPORT", "", "Colab Telemetry"

    focus_html = (
        '<span class="cal-pill-badge"><span class="cal-sub-chip cal-sub-chip-orange">FOCUS</span>Kasus Bermasalah</span>'
        if focus_mode
        else '<span class="cal-pill-badge"><span class="cal-sub-chip">DATA</span>60,000 Rows · 0% Aug</span>'
    )

    render_html(
        f'<header class="hybrid-topshell" aria-label="EduAsk Workbench Header">'
        f'<div class="shell-brand">'
        f'<div class="rivet-tile">{ICON_RIVET_LOGO}</div>'
        f'<div>'
        f'<div class="shell-title">EduAsk Workbench</div>'
        f'<div class="shell-sub">UAP MACHINE LEARNING &middot; EDUCATION &middot; UMM</div>'
        f'</div>'
        f'</div>'
        f'<div class="shell-badges">'
        f'{focus_html}'
        f'<span class="cal-pill-badge"><span class="live-pulse-dot" style="margin-left:4px;"></span><span class="cal-sub-chip {eng_cls}">{eng_chip}</span>{html.escape(eng_txt)}</span>'
        f'</div>'
        f'</header>'
    )


def render_top_nav_bar() -> None:
    cols = st.columns(len(NAV_MODULES), gap="small")
    for col, (mod_key, mod_label) in zip(cols, NAV_MODULES):
        is_active = st.session_state["active_module"] == mod_key
        with col:
            if st.button(
                mod_label,
                key=f"topnav_{mod_key}",
                type="primary" if is_active else "secondary",
                use_container_width=True,
            ):
                if not is_active:
                    st.session_state["active_module"] = mod_key
                    st.rerun()


def render_section_head(code: str, title: str, subtitle: str = "") -> None:
    sub_html = f"<span>{html.escape(subtitle)}</span>" if subtitle else ""
    render_html(
        f'<div class="hybrid-sec-head">'
        f'<h2><span style="font-family:IBM Plex Mono,monospace; color:#F15534; font-size:0.90rem; margin-right:6px;">[{html.escape(code)}]</span>{html.escape(title)}</h2>'
        f'{sub_html}'
        f'</div>'
    )


def render_cal_kpis(items: List[Tuple[str, str, str, str, bool]]) -> None:
    cards = []
    for label, tag_code, value, sub, is_orange in items:
        tag_cls = "cal-kpi-tag cal-kpi-tag-orange" if is_orange else "cal-kpi-tag"
        cards.append(
            f'<article class="cal-kpi-card">'
            f'<div class="cal-kpi-top"><span class="cal-kpi-lbl">{html.escape(label)}</span><span class="{tag_cls}">{html.escape(tag_code)}</span></div>'
            f'<div class="cal-kpi-val">{html.escape(value)}</div>'
            f'<div class="cal-kpi-sub">{html.escape(sub)}</div>'
            f'</article>'
        )
    render_html(f'<div class="cal-kpi-grid">{"".join(cards)}</div>')


def render_verdict_cards(results: List[Dict[str, Any]]) -> None:
    cards = []
    for idx, res in enumerate(results, start=1):
        lbl = res["predicted_label"]
        meta = QUALITY_META[lbl]
        conf_pct = res["confidence"] * 100
        cards.append(
            f'<article class="verdict-card" style="background:{meta["bg"]}; border-color:{meta["border"]};">'
            f'<div class="verdict-top">'
            f'<span class="verdict-pin-meta">'
            f'<span class="verdict-pin" style="background:{meta["pin_bg"]};">0{idx}</span>'
            f'<span style="color:#242424;">{html.escape(res["model_name"])}</span>'
            f'</span>'
            f'<span class="verdict-latency">{res["latency_ms"]:.1f} ms</span>'
            f'</div>'
            f'<div style="font-family:IBM Plex Mono,monospace; font-size:0.68rem; font-weight:700; color:{meta["color"]}; letter-spacing:0.05em;">{meta["rule_ref"]} &middot; {meta["code"]}</div>'
            f'<div class="verdict-badge" style="color:{meta["color"]};">{html.escape(meta["badge"])}</div>'
            f'<div><div style="display:flex; justify-content:space-between; font-size:0.78rem; color:#374151; margin-bottom:4px;">'
            f'<span>Keyakinan Prediksi</span><strong style="color:{meta["color"]}; font-family:IBM Plex Mono,monospace; font-variant-numeric:tabular-nums;">{conf_pct:.2f}%</strong></div>'
            f'<div class="progress-track" role="progressbar" aria-valuenow="{conf_pct:.0f}" aria-valuemin="0" aria-valuemax="100">'
            f'<div class="progress-fill" style="width:{min(100.0, conf_pct):.1f}%; background:{meta["bar"]};"></div></div></div>'
            f'<div style="font-size:0.81rem; color:#374151; line-height:1.46;">{html.escape(meta["summary"])}</div>'
            f'</article>'
        )
    render_html(f'<div class="verdict-grid">{"".join(cards)}</div>')


def render_heron_mcve_inspector(rubric: Dict[str, Any], show_rows: bool = True) -> None:
    score = max(0, min(100, int(rubric["score"])))
    if score >= 80:
        ring_col, fg_col = "#00A544", "#008A38"
    elif score >= 55:
        ring_col, fg_col = "#F59E0B", "#B45309"
    else:
        ring_col, fg_col = "#F15534", "#CC4510"
    deg = round(score * 3.6, 1)

    render_html(
        f'<div class="cal-panel gauge-panel">'
        f'<div class="gauge-ring-wrap" role="progressbar" aria-label="Skor Kesiapan MCVE" aria-valuenow="{score}" aria-valuemin="0" aria-valuemax="100" '
        f'style="background:conic-gradient({ring_col} {deg}deg, #ECEEF2 {deg}deg);">'
        f'<div class="gauge-ring-inner">'
        f'<span style="font-size:1.30rem; font-weight:700; color:{fg_col}; line-height:1;">{score}</span>'
        f'<span style="font-family:IBM Plex Mono,monospace; font-size:0.62rem; color:#6A6E78;">/100</span>'
        f'</div>'
        f'</div>'
        f'<div style="flex:1; min-width:200px;">'
        f'<div class="cal-kpi-lbl"><span style="color:#F15534;">[MCVE]</span> DIAGNOSTIC READINESS RUBRIC</div>'
        f'<div style="font-family:Space Grotesk,sans-serif; font-size:1.12rem; font-weight:700; color:#242424; margin:2px 0 4px 0;">{html.escape(rubric["tier"])}</div>'
        f'<div style="font-size:0.81rem; color:#5F6570; line-height:1.48;">'
        f'Lulus <strong>{rubric["passed_count"]}/{rubric["total_checks"]}</strong> kriteria bertanya efektif &middot; '
        f'<strong>{rubric["word_count"]}</strong> kata &middot; <strong>{rubric["tag_count"]}</strong> tag pemrograman.'
        f'</div>'
        f'</div>'
        f'</div>'
    )

    if not show_rows:
        return

    rows_html = []
    for idx, chk in enumerate(rubric["checks"]):
        code = MCVE_RULE_CODES[idx] if idx < len(MCVE_RULE_CODES) else f"MCVE §1.{idx+1}"
        if chk["passed"]:
            pill = f'<span class="heron-chk-pill pill-pass">{ICON_PASS}<span>PASS · {chk["points"]}/{chk["max_points"]}</span></span>'
        else:
            pill = f'<span class="heron-chk-pill pill-warn">{ICON_FIX}<span>FIX · {chk["points"]}/{chk["max_points"]}</span></span>'
        rows_html.append(
            f'<div class="heron-chk-row">'
            f'<div>'
            f'<div class="heron-chk-code">{html.escape(code)}</div>'
            f'<div class="heron-chk-title">{html.escape(chk["criterion"])}</div>'
            f'<div class="heron-chk-advice">{html.escape(chk["advice"])}</div>'
            f'</div>'
            f'{pill}'
            f'</div>'
        )
    render_html(f'<div class="heron-checklist">{"".join(rows_html)}</div>')


def render_live_telemetry_well(title: str, body: str, tags: str) -> None:
    rubric = evaluate_question_rubric(title, body, tags)
    code_ok = rubric["checks"][1]["passed"]
    err_ok = rubric["checks"][2]["passed"]
    chips = [
        (f"WORDS: {rubric['word_count']}", "tel-chip-ok" if rubric["word_count"] >= 25 else "tel-chip-warn"),
        (f"TAGS: {rubric['tag_count']}", "tel-chip-ok" if 1 <= rubric["tag_count"] <= 5 else "tel-chip-warn"),
        ("CODE: DETECTED" if code_ok else "CODE: MISSING", "tel-chip-ok" if code_ok else "tel-chip-warn"),
        ("TRACEBACK: OK" if err_ok else "TRACEBACK: NONE", "tel-chip-ok" if err_ok else "tel-chip-warn"),
        (f"MCVE: {rubric['score']}/100", "tel-chip-ok" if rubric["score"] >= 80 else "tel-chip-warn"),
    ]
    chips_html = "".join(f'<span class="tel-chip {cls}">{html.escape(txt)}</span>' for txt, cls in chips)
    render_html(f'<div class="telemetry-well">{chips_html}</div>')


# ============================================================================
# VISUALLY VERIFIED PLOTLY CHARTS (100% VISIBLE HATCHED BARS, ZERO OVERLAP)
# ============================================================================
def _bilstm_hatched_marker() -> Dict[str, Any]:
    """Crisp Heron AI CAD diagonal hatch on light slate #E2E8F0 with dark #242424 border (100% legible!)."""
    return dict(
        color=CHART_COLORS["bilstm_bg"],
        line=dict(color="#242424", width=1.1),
        pattern=dict(shape="/", bgcolor="#E2E8F0", fgcolor="#334155", solidity=0.28),
    )


def make_probability_chart(results: List[Dict[str, Any]]) -> go.Figure:
    fig = go.Figure()
    for res in results:
        probs = [res["probabilities"][c] * 100 for c in LABEL_LIST]
        is_bilstm = "Bi-LSTM" in res["model_name"]
        fig.add_trace(
            go.Bar(
                name=res["model_name"],
                x=LABEL_LIST,
                y=probs,
                text=[f"{p:.1f}%" for p in probs],
                textposition="outside",
                textfont=dict(family="IBM Plex Mono, monospace", size=11, color="#242424"),
                marker=_bilstm_hatched_marker() if is_bilstm else dict(color="#F15534", line=dict(color="#CC4510", width=0.8)),
            )
        )
    fig.update_layout(
        **PLOTLY_HYBRID_LAYOUT,
        barmode="group",
        title=dict(text="Distribusi Probabilitas Kelas (%)", x=0.02, xanchor="left", font=dict(family="Space Grotesk, sans-serif", size=14, color="#242424")),
        yaxis=dict(title="Probabilitas (%)", range=[0, 118]),
        xaxis=dict(title="Kelas Kualitas"),
        height=295,
        legend=dict(orientation="h", yanchor="bottom", y=1.01, xanchor="left", x=0.0, font=dict(size=11)),
    )
    return style_hybrid_axes(fig)


def make_lime_bar_chart(features: List[Dict[str, Any]], title: str) -> go.Figure:
    ordered = list(reversed(features))
    words = [f["word"] for f in ordered]
    weights = [f["weight"] for f in ordered]
    colors = ["#00A544" if w >= 0 else "#F15534" for w in weights]
    fig = go.Figure(
        go.Bar(
            x=weights,
            y=words,
            orientation="h",
            marker=dict(color=colors, line=dict(color="#242424", width=0.6)),
            text=[f"{w:+.3f}" for w in weights],
            textposition="outside",
            textfont=dict(family="IBM Plex Mono, monospace", size=11, color="#242424"),
        )
    )
    fig.add_vline(x=0, line_width=1.3, line_color="#282828")
    fig.update_layout(
        **PLOTLY_HYBRID_LAYOUT,
        title=dict(text=title, x=0.02, xanchor="left", font=dict(family="Space Grotesk, sans-serif", size=13, color="#242424")),
        xaxis_title="Bobot LIME (+ Mendukung [Hijau] / - Menolak [Vermilion])",
        yaxis_title="",
        height=315,
    )
    fig.update_xaxes(gridcolor="#ECEEF2", zeroline=False, tickfont=dict(color="#5F6570", family="IBM Plex Mono, monospace", size=10))
    fig.update_yaxes(showgrid=False, tickfont=dict(color="#242424", family="IBM Plex Mono, monospace", size=11))
    return fig


def make_ring_chart(label: str, value_pct: float, color: str, subtitle: str) -> go.Figure:
    rem = max(0.0, 100.0 - value_pct)
    fig = go.Figure(
        go.Pie(
            values=[value_pct, rem],
            labels=[label, "Gap"],
            hole=0.76,
            sort=False,
            direction="clockwise",
            marker=dict(colors=[color, "#ECEEF2"], line=dict(color="#FFFFFF", width=2)),
            textinfo="none",
            hovertemplate=f"<b>{label}</b>: {value_pct:.2f}%<extra></extra>",
        )
    )
    fig.update_layout(
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        showlegend=False,
        height=215,
        margin=dict(l=8, r=8, t=38, b=10),
        title=dict(text=label, x=0.5, xanchor="center", y=0.95, yanchor="top", font=dict(family="IBM Plex Mono, monospace", size=11, color="#5F6570")),
        annotations=[
            dict(
                text=f"<b>{value_pct:.2f}%</b><br><span style='font-size:10px;color:#6A6E78'>{subtitle}</span>",
                x=0.5,
                y=0.49,
                showarrow=False,
                font=dict(family="IBM Plex Mono, monospace", size=16, color="#242424"),
            )
        ],
    )
    return fig


def make_bipartite_sankey(matrix: List[List[int]], model_label: str) -> go.Figure:
    node_labels = [
        "TRUE · LQ_CLOSE", "TRUE · LQ_EDIT", "TRUE · HQ",
        f"PRED · LQ_CLOSE ({model_label})", f"PRED · LQ_EDIT ({model_label})", f"PRED · HQ ({model_label})",
    ]
    node_colors = ["#F15534", "#D97706", "#00A544", "#F15534", "#D97706", "#00A544"]
    link_palette = {
        0: "rgba(241, 85, 52, 0.34)",
        1: "rgba(217, 119, 6, 0.32)",
        2: "rgba(0, 165, 68, 0.34)",
    }
    sources, targets, values, colors = [], [], [], []
    for r_idx in range(3):
        for c_idx in range(3):
            v = int(matrix[r_idx][c_idx])
            if v > 0:
                sources.append(r_idx)
                targets.append(3 + c_idx)
                values.append(v)
                colors.append(link_palette[r_idx] if r_idx == c_idx else "rgba(95, 101, 112, 0.16)")

    fig = go.Figure(
        go.Sankey(
            arrangement="snap",
            node=dict(pad=18, thickness=18, line=dict(color="#282828", width=0.8), label=node_labels, color=node_colors),
            link=dict(source=sources, target=targets, value=values, color=colors, hovertemplate="%{source.label} → %{target.label}<br><b>%{value:,} pertanyaan</b><extra></extra>"),
        )
    )
    fig.update_layout(
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(family="IBM Plex Mono, monospace", size=11, color="#242424"),
        title=dict(text=f"Bipartite State Flow · 15,000 Hold-Out Test Set ({model_label})", x=0.02, xanchor="left", font=dict(family="Space Grotesk, sans-serif", size=14, color="#242424")),
        margin=dict(l=14, r=14, t=48, b=16),
        height=370,
    )
    return fig


def make_fleet_cloud_scatter(df_p: pd.DataFrame, focus_mode: bool) -> go.Figure:
    fig = go.Figure()
    state_cfg = [
        ("HQ", "HQ · Berkualitas Tinggi", "#00A544", "circle"),
        ("LQ_EDIT", "LQ_EDIT · Perlu Revisi", "#D97706", "diamond"),
        ("LQ_CLOSE", "LQ_CLOSE · Risiko Tutup", "#F15534", "x"),
    ]
    for lbl, name, col, sym in state_cfg:
        sub = df_p[df_p["True_Label"] == lbl]
        is_faded = focus_mode and (lbl == "HQ")
        fig.add_trace(
            go.Scatter(
                x=sub["BiLSTM_Conf"] * 100,
                y=sub["DistilBERT_Conf"] * 100,
                mode="markers",
                name=f"{name} ({len(sub)})" + (" [Faded]" if is_faded else ""),
                marker=dict(
                    symbol=sym,
                    size=6 if is_faded else 8,
                    color="#D1D5DB" if is_faded else col,
                    opacity=0.22 if is_faded else 0.82,
                    line=dict(width=0.6, color="#FFFFFF"),
                ),
                customdata=sub[["Id", "Title", "BiLSTM_Pred", "DistilBERT_Pred"]].values,
                hovertemplate=(
                    "<b>#%{customdata[0]}</b> · True: " + lbl + "<br>"
                    "%{customdata[1]}<br>"
                    "Bi-LSTM: %{customdata[2]} (%{x:.1f}%) | DistilBERT: %{customdata[3]} (%{y:.1f}%)<extra></extra>"
                ),
            )
        )
    fig.add_shape(type="line", x0=30, y0=30, x1=100, y1=100, line=dict(color="#D1D5DB", width=1, dash="dot"))
    fig.update_layout(
        **PLOTLY_HYBRID_LAYOUT,
        title=dict(
            text="Question Confidence Cloud (1,000 Test Samples)" + (" · Focus Filter Active" if focus_mode else ""),
            x=0.02,
            xanchor="left",
            font=dict(family="Space Grotesk, sans-serif", size=14, color="#242424"),
        ),
        xaxis=dict(title="Bi-LSTM Confidence (%)", range=[30, 102]),
        yaxis=dict(title="DistilBERT Confidence (%)", range=[30, 102]),
        height=400,
        legend=dict(orientation="h", yanchor="bottom", y=1.01, xanchor="left", x=0, font=dict(size=11)),
    )
    return style_hybrid_axes(fig)


# ============================================================================
# MODULE 01: LIVE LAB & LIME WORKBENCH
# ============================================================================
def page_live_lab(
    artifacts: Dict[str, Any],
    bilstm: Optional[BiLSTMPredictor],
    distilbert: Optional[DistilBertPredictor],
    lime_num_features: int,
    lime_num_samples_bilstm: int,
    lime_num_samples_bert: int,
) -> None:
    res = artifacts["results"]
    bi = res["bilstm"] if res else {"accuracy": 0.7154, "f1_macro": 0.7178, "roc_auc_macro": 0.8809, "cpu_latency_ms": 17.79}
    dt = res["distilbert"] if res else {"accuracy": 0.7534, "f1_macro": 0.7523, "roc_auc_macro": 0.9045, "cpu_latency_ms": 212.0}

    # Interactive Animated Heron AI × Cal.com Blueprint Hero!
    render_interactive_blueprint_hero(bi=bi, dt=dt)

    render_section_head(
        "01",
        "Workbench Uji Pertanyaan & Inspektor LIME",
        "MUAT SAMPEL UJI CEPAT ATAU KETIK PERTANYAAN PEMROGRAMAN ANDA",
    )

    for k, default in [
        ("input_title", ""),
        ("input_tags", ""),
        ("input_body", ""),
        ("analysis_history", []),
        ("last_lab_result", None),
        ("feedback_stats", {"helpful": 0, "needs_work": 0}),
    ]:
        if k not in st.session_state:
            st.session_state[k] = default

    preset_keys = list(PRESET_QUESTIONS.keys())
    p_cols = st.columns([1, 1, 1, 1, 0.55], gap="small")
    for col, pk in zip(p_cols[:4], preset_keys):
        item = PRESET_QUESTIONS[pk]
        with col:
            if st.button(item["short_label"], key=f"quick_preset_{pk}", type="secondary", use_container_width=True):
                st.session_state["input_title"] = item["title"]
                st.session_state["input_tags"] = item["tags"]
                st.session_state["input_body"] = item["body"]
                st.session_state["preset_hint"] = item["hint"]
                st.session_state["last_lab_result"] = None
                st.toast(f"Sampel '{item['short_label']}' dimuat ke workbench.")
                st.rerun()
    with p_cols[4]:
        if st.button("Reset", key="btn_reset_editor", type="secondary", use_container_width=True):
            st.session_state["input_title"] = ""
            st.session_state["input_tags"] = ""
            st.session_state["input_body"] = ""
            st.session_state["preset_hint"] = ""
            st.session_state["last_lab_result"] = None
            st.rerun()

    if st.session_state.get("preset_hint"):
        render_html(
            f'<div class="cal-callout"><strong style="color:#CC4510;">DIAGNOSTIC NOTE:</strong> {html.escape(st.session_state["preset_hint"])}</div>'
        )

    if st.session_state["input_title"] or st.session_state["input_body"]:
        render_live_telemetry_well(
            st.session_state["input_title"],
            st.session_state["input_body"],
            st.session_state["input_tags"],
        )

    col_left, col_right = st.columns([1.08, 1.0], gap="large")

    with col_left:
        with st.form("hybrid_workbench_form", clear_on_submit=False):
            title_in = st.text_input(
                "Judul Pertanyaan (Title) *",
                value=st.session_state["input_title"],
                placeholder="Contoh: KeyError when merging two Pandas DataFrames on datetime column",
                help="Ringkas inti masalah + teknologi utama dalam 4–20 kata.",
            )
            tags_in = st.text_input(
                "Tag Pemrograman (Tags)",
                value=st.session_state["input_tags"],
                placeholder="python, pandas, dataframe",
                help="Masukkan 1–5 tag relevan dipisahkan koma atau spasi.",
            )
            body_in = st.text_area(
                "Isi Pertanyaan, Kode & Pesan Error (Body) *",
                value=st.session_state["input_body"],
                height=195,
                placeholder="Sertakan potongan kode minimal (MCVE), traceback error, dan langkah debugging yang sudah dicoba...",
                help="Mendukung teks polos, Markdown, dan HTML — otomatis dinormalisasi secara simetris.",
            )
            model_choice = st.radio(
                "Target Model Evaluasi",
                options=[
                    "Bandingkan Keduanya (Bi-LSTM vs DistilBERT)",
                    "Bi-LSTM + Attention (17.8 ms CPU)",
                    "DistilBERT (Fine-Tuned)",
                ],
                horizontal=False,
            )
            enable_lime = st.checkbox("Aktifkan Penjelasan Explainable AI (LIME)", value=True)
            submitted = st.form_submit_button("Jalankan Inspeksi AI & LIME", type="primary", use_container_width=True)

    if submitted:
        st.session_state["input_title"] = title_in
        st.session_state["input_tags"] = tags_in
        st.session_state["input_body"] = body_in

        if not title_in.strip() and not body_in.strip():
            st.session_state["last_lab_result"] = {"error": True}
        else:
            run_bilstm = model_choice in ("Bandingkan Keduanya (Bi-LSTM vs DistilBERT)", "Bi-LSTM + Attention (17.8 ms CPU)")
            run_bert = model_choice in ("Bandingkan Keduanya (Bi-LSTM vs DistilBERT)", "DistilBERT (Fine-Tuned)")
            results: List[Dict[str, Any]] = []
            lime_outputs: Dict[str, Dict[str, Any]] = {}
            distilbert_missing_notice = False

            with col_right:
                with st.status("Menjalankan Pipeline Evaluasi Model & LIME...", expanded=True) as status_box:
                    st.write("1. Normalisasi Unified HTML + Markdown (Anti-Leakage)...")
                    combined_clean = build_combined_text(title_in, body_in, tags_in)

                    if run_bilstm and bilstm is not None:
                        st.write("2. Inferensi Bi-LSTM + Masked Self-Attention...")
                        res_bi = bilstm.predict_single(title_in, body_in, tags_in)
                        results.append(res_bi)
                        if enable_lime:
                            st.write(f"   Menghitung atribusi kata LIME Bi-LSTM ({lime_num_samples_bilstm} sampel)...")
                            lime_outputs["Bi-LSTM + Attention"] = explain_with_lime(
                                combined_clean,
                                bilstm.predict_proba,
                                res_bi["predicted_id"],
                                num_features=lime_num_features,
                                num_samples=lime_num_samples_bilstm,
                            )

                    if run_bert:
                        if distilbert is None:
                            distilbert_missing_notice = True
                            st.write("3. DistilBERT live dilewati (bobot belum dipasang; metrik & galeri Colab tetap aktif).")
                        else:
                            st.write("3. Inferensi Fine-Tuned DistilBERT...")
                            res_dt = distilbert.predict_single(title_in, body_in, tags_in)
                            results.append(res_dt)
                            if enable_lime:
                                st.write(f"   Menghitung atribusi kata LIME DistilBERT ({lime_num_samples_bert} sampel)...")
                                lime_outputs["DistilBERT (Fine-Tuned)"] = explain_with_lime(
                                    combined_clean,
                                    distilbert.predict_proba,
                                    res_dt["predicted_id"],
                                    num_features=lime_num_features,
                                    num_samples=lime_num_samples_bert,
                                )

                    st.write("4. Memeriksa 6 kriteria checklist MCVE...")
                    rubric = evaluate_question_rubric(title_in, body_in, tags_in)
                    status_box.update(label="Inspeksi selesai · Diagnosis & LIME siap ditinjau.", state="complete", expanded=False)

            if results:
                hist_entry = {"Judul": title_in[:56] + ("..." if len(title_in) > 56 else ""), "Tag": tags_in or "-"}
                for r in results:
                    short_key = "Bi-LSTM" if "Bi-LSTM" in r["model_name"] else "DistilBERT"
                    hist_entry[short_key] = f"{r['predicted_label']} ({r['confidence']*100:.1f}%)"
                hist_entry["MCVE"] = f"{rubric['score']}/100"
                st.session_state["analysis_history"].insert(0, hist_entry)
                st.session_state["analysis_history"] = st.session_state["analysis_history"][:12]
                st.toast(f"Inspeksi selesai: {results[0]['predicted_label']} · MCVE {rubric['score']}/100")

            st.session_state["last_lab_result"] = {
                "error": False,
                "results": results,
                "lime_outputs": lime_outputs,
                "combined_clean": combined_clean,
                "rubric": rubric,
                "distilbert_missing": distilbert_missing_notice,
                "enable_lime": enable_lime,
            }

    saved = st.session_state.get("last_lab_result")
    with col_right:
        if saved is None:
            # Balanced right-hand inspector filling vertical height cleanly (zero awkward empty void!)
            render_html(
                '<div class="cal-panel">'
                '<div class="cal-kpi-lbl"><span style="color:#F15534;">[INSPECTOR]</span> ALUR DIAGNOSTIK 3 LANGKAH</div>'
                '<div style="font-family:Space Grotesk,sans-serif; font-size:1.10rem; font-weight:700; color:#242424; margin:4px 0 10px 0;">Cara Kerja Evaluasi Pertanyaan</div>'
                '<div class="heron-checklist" style="box-shadow:none; border-radius:12px;">'
                '<div class="heron-chk-row"><div><div class="heron-chk-code">STEP 01</div><div class="heron-chk-title">Muat Sampel / Ketik Pertanyaan</div><div class="heron-chk-advice">Klik salah satu tombol 01–04 di atas atau ketik pertanyaan pemrograman Anda.</div></div></div>'
                '<div class="heron-chk-row"><div><div class="heron-chk-code">STEP 02</div><div class="heron-chk-title">Inspeksi Bi-LSTM / DistilBERT + LIME</div><div class="heron-chk-advice">Model memprediksi HQ / LQ_EDIT / LQ_CLOSE beserta bobot kata berpengaruh.</div></div></div>'
                '<div class="heron-chk-row"><div><div class="heron-chk-code">STEP 03</div><div class="heron-chk-title">Revisi Instan Berbasis Rubrik MCVE</div><div class="heron-chk-advice">Uji tombol Auto-Revise pada sampel LQ_CLOSE untuk melihat lonjakan ke HQ (93.2%).</div></div></div>'
                '</div>'
                '</div>'
            )
            if st.session_state["input_title"] or st.session_state["input_body"]:
                preview_rubric = evaluate_question_rubric(
                    st.session_state["input_title"],
                    st.session_state["input_body"],
                    st.session_state["input_tags"],
                )
                render_heron_mcve_inspector(preview_rubric, show_rows=False)
            else:
                render_html(
                    '<div class="cal-panel">'
                    '<div class="cal-kpi-lbl"><span style="color:#F15534;">[LEGEND]</span> 3 KELAS KUALITAS STACK OVERFLOW</div>'
                    '<div style="display:flex; flex-direction:column; gap:8px; margin-top:10px;">'
                    '<div style="display:flex; justify-content:space-between; align-items:center; gap:8px; padding:7px 10px; background:#F0FDF4; border:1px solid #BBF7D0; border-radius:9px;">'
                    '<span style="font-size:0.80rem; color:#064E3B;"><strong>HQ</strong> · Kode minimal + error spesifik + konteks lengkap</span>'
                    '<span class="heron-chk-pill pill-pass">PASS</span></div>'
                    '<div style="display:flex; justify-content:space-between; align-items:center; gap:8px; padding:7px 10px; background:#FFFBEB; border:1px solid #FDE68A; border-radius:9px;">'
                    '<span style="font-size:0.80rem; color:#78350F;"><strong>LQ_EDIT</strong> · Masalah nyata tetapi butuh penyuntingan struktur</span>'
                    '<span class="heron-chk-pill" style="background:#FEF3C7; color:#B45309; border:1px solid #FDE68A;">EDIT</span></div>'
                    '<div style="display:flex; justify-content:space-between; align-items:center; gap:8px; padding:7px 10px; background:#FFF5F2; border:1px solid #FECACA; border-radius:9px;">'
                    '<span style="font-size:0.80rem; color:#7C2D12;"><strong>LQ_CLOSE</strong> · Terlalu singkat, tanpa kode maupun usaha mandiri</span>'
                    '<span class="heron-chk-pill pill-warn">RISK</span></div>'
                    '</div>'
                    '</div>'
                )
        elif saved.get("error"):
            render_html(
                '<div class="error-alert-box" role="alert"><strong>Input masih kosong:</strong> '
                'Isi minimal <strong>Judul</strong> atau <strong>Isi Pertanyaan</strong>, atau klik salah satu sampel 01–04 di atas.</div>'
            )
        else:
            if saved.get("distilbert_missing"):
                render_html(
                    '<div class="cal-callout" style="border-left-color:#D97706;"><strong>DistilBERT Live Belum Terpasang:</strong> '
                    'Buka sidebar kiri (ikon <code>&raquo;</code>) untuk memasukkan Hugging Face Repo ID atau pasang <code>uap_distilbert_model.zip</code>. '
                    'Metrik &amp; galeri LIME DistilBERT Colab tetap tersedia lengkap di <strong>[02] Model Benchmark</strong> &amp; <strong>[04] XAI &amp; Bipartite</strong>.</div>'
                )
            res_list = saved["results"]
            if len(res_list) == 2:
                if res_list[0]["predicted_label"] == res_list[1]["predicted_label"]:
                    lbl = res_list[0]["predicted_label"]
                    render_html(
                        f'<div class="cal-callout" style="border-left-color:#00A544;">'
                        f'<strong style="color:#008A38;">KONSENSUS MODEL:</strong> Kedua model sepakat memprediksi <strong>{lbl}</strong> ({QUALITY_META[lbl]["short_id"]}).</div>'
                    )
                else:
                    render_html(
                        f'<div class="cal-callout" style="border-left-color:#D97706;">'
                        f'<strong style="color:#B45309;">PERBEDAAN PREDIKSI (DRIFT):</strong> Bi-LSTM <strong>{res_list[0]["predicted_label"]}</strong> vs DistilBERT <strong>{res_list[1]["predicted_label"]}</strong>.</div>'
                    )

            if res_list:
                render_verdict_cards(res_list)
                st.plotly_chart(make_probability_chart(res_list), use_container_width=True, config=PLOTLY_CONFIG)

                top_pred = res_list[0]["predicted_label"]
                if top_pred in ("LQ_CLOSE", "LQ_EDIT"):
                    render_html(
                        '<div class="cal-callout">'
                        '<strong style="color:#CC4510;">AUTO-REVISE SIMULATOR (MCVE):</strong> Terapkan revisi terstruktur '
                        '(kode minimal + traceback ValueError + konteks jelas) untuk melihat perubahan prediksi menuju <strong style="color:#008A38;">HQ · Berkualitas Tinggi</strong>.</div>'
                    )
                    if st.button("Terapkan Contoh Revisi → Versi HQ (MCVE 100/100)", key="btn_apply_hq_rev", type="secondary", use_container_width=True):
                        st.session_state["input_title"] = HQ_REVISION_DEMO["title"]
                        st.session_state["input_tags"] = HQ_REVISION_DEMO["tags"]
                        st.session_state["input_body"] = HQ_REVISION_DEMO["body"]
                        st.session_state["preset_hint"] = HQ_REVISION_DEMO["hint"]
                        st.session_state["last_lab_result"] = None
                        st.toast("Draft revisi HQ dimuat! Klik 'Jalankan Inspeksi AI & LIME' untuk verifikasi.")
                        st.rerun()

    if saved and not saved.get("error") and saved.get("results"):
        t_lime, t_mcve, t_prep = st.tabs([
            "[01] LIME Token Diagnostic",
            "[02] MCVE Checklist Inspector (6 Checks)",
            "[03] Preprocessor & Feedback",
        ])
        with t_lime:
            lime_outs = saved["lime_outputs"]
            if saved["enable_lime"] and lime_outs:
                st.caption("Garis solid hijau (+) = kata mendorong prediksi · Garis putus-putus vermilion (−) = kata melemahkan prediksi")
                lime_cols = st.columns(len(lime_outs))
                for col, (m_name, lime_res) in zip(lime_cols, lime_outs.items()):
                    with col:
                        st.markdown(f"**{m_name}** · Target `{lime_res['target_label']}`")
                        render_html(render_highlighted_text_html(saved["combined_clean"], lime_res["features"]))
                        st.plotly_chart(
                            make_lime_bar_chart(lime_res["features"], f"Top-{len(lime_res['features'])} Kontribusi Kata ({m_name})"),
                            use_container_width=True,
                            config=PLOTLY_CONFIG,
                        )
                        st.markdown(summarize_lime_educationally(lime_res["target_label"], lime_res["features"]))
            else:
                st.info("Penjelasan LIME sedang dinonaktifkan. Centang 'Aktifkan Penjelasan Explainable AI (LIME)' lalu evaluasi ulang.")

        with t_mcve:
            render_heron_mcve_inspector(saved["rubric"], show_rows=True)

        with t_prep:
            st.markdown("**Teks Terpadu Hasil Unified HTML + Markdown Cleaning (Input Eksak ke Model):**")
            st.code(saved["combined_clean"], language="text")
            st.markdown("---")
            st.markdown("**Umpan Balik Kualitas Diagnosis:** Apakah prediksi dan sorotan LIME ini membantu pelajar?")
            fb1, fb2, fb3 = st.columns([1, 1, 2])
            with fb1:
                if st.button("Sangat Membantu", key="fb_yes", type="secondary", use_container_width=True):
                    st.session_state["feedback_stats"]["helpful"] += 1
                    st.toast("Terima kasih! Umpan balik positif dicatat.")
            with fb2:
                if st.button("Perlu Penyempurnaan", key="fb_no", type="secondary", use_container_width=True):
                    st.session_state["feedback_stats"]["needs_work"] += 1
                    st.toast("Masukan dicatat untuk penyempurnaan rubrik.")
            with fb3:
                fb = st.session_state["feedback_stats"]
                st.caption(f"Ringkasan sesi: {fb['helpful']} membantu · {fb['needs_work']} masukan perbaikan")

    render_html('<div style="height:10px;"></div>')
    with st.expander(f"Riwayat Uji Sesi Ini ({len(st.session_state['analysis_history'])} pertanyaan) & Evaluasi Batch CSV"):
        if st.session_state["analysis_history"]:
            st.dataframe(pd.DataFrame(st.session_state["analysis_history"]), use_container_width=True, hide_index=True)
        else:
            st.caption("Belum ada riwayat pengujian pada sesi ini.")
        st.markdown("---")
        st.markdown("**Evaluasi Batch CSV (Untuk Pengajar — Unggah Daftar Pertanyaan Kelas, maks. 200 baris)**")
        uploaded_csv = st.file_uploader("Pilih file CSV (kolom wajib: Title, Body; opsional: Tags)", type=["csv"])
        if uploaded_csv is not None:
            batch_df = pd.read_csv(uploaded_csv)
            if "Title" not in batch_df.columns or "Body" not in batch_df.columns:
                render_html(
                    '<div class="error-alert-box" role="alert"><strong>Kolom tidak sesuai:</strong> '
                    'File CSV wajib memiliki kolom <code>Title</code> dan <code>Body</code>.</div>'
                )
            else:
                batch_df = batch_df.head(200).copy()
                if "Tags" not in batch_df.columns:
                    batch_df["Tags"] = ""
                if st.button("Jalankan Evaluasi Batch CSV", type="primary"):
                    texts = [build_combined_text(r["Title"], r["Body"], r["Tags"]) for _, r in batch_df.iterrows()]
                    if bilstm is not None:
                        bi_p = bilstm.predict_proba(texts)
                        batch_df["BiLSTM_Pred"] = [LABEL_LIST[int(i)] for i in bi_p.argmax(axis=1)]
                        batch_df["BiLSTM_Conf"] = [round(float(x), 4) for x in bi_p.max(axis=1)]
                    if distilbert is not None:
                        dt_p = distilbert.predict_proba(texts)
                        batch_df["DistilBERT_Pred"] = [LABEL_LIST[int(i)] for i in dt_p.argmax(axis=1)]
                        batch_df["DistilBERT_Conf"] = [round(float(x), 4) for x in dt_p.max(axis=1)]
                    batch_df["MCVE_Score"] = [
                        evaluate_question_rubric(str(r["Title"]), str(r["Body"]), str(r["Tags"]))["score"]
                        for _, r in batch_df.iterrows()
                    ]
                    st.dataframe(batch_df, use_container_width=True)
                    st.toast(f"Evaluasi batch selesai untuk {len(batch_df)} pertanyaan!")
                    st.download_button(
                        "Unduh Hasil Evaluasi Batch (.csv)",
                        data=batch_df.to_csv(index=False).encode("utf-8"),
                        file_name="hasil_klasifikasi_pertanyaan_pelajar.csv",
                        mime="text/csv",
                    )


# ============================================================================
# MODULE 02: MODEL BENCHMARK (FIXED VISIBLE BI-LSTM HATCH BARS + CENTERED RINGS)
# ============================================================================
def page_benchmark(artifacts: Dict[str, Any]) -> None:
    render_section_head(
        "02",
        "Perbandingan Model: Bi-LSTM vs DistilBERT",
        "OFFICIAL 15,000 HOLD-OUT TEST SET · MCNEMAR P < 0.001",
    )
    res = artifacts["results"]
    if not res:
        st.error("File `artifacts/metrics/results_summary.json` tidak ditemukan.")
        return

    bi, dt, cmp = res["bilstm"], res["distilbert"], res["comparison"]
    speedup = dt["cpu_latency_ms"] / max(bi["cpu_latency_ms"], 0.01)

    render_cal_kpis([
        ("DISTILBERT ACCURACY", "+3.80%", f"{dt['accuracy']*100:.2f}%", f"Unggul atas Bi-LSTM ({bi['accuracy']*100:.2f}%) pada 15k Test Set", True),
        ("MACRO F1-SCORE", "+3.45%", f"{dt['f1_macro']*100:.2f}%", f"Bi-LSTM: {bi['f1_macro']*100:.2f}% · Konsisten di semua kelas", False),
        ("ROC-AUC OVR MACRO", "HQ 96.68%", f"{dt['roc_auc_macro']*100:.2f}%", f"Bi-LSTM: {bi['roc_auc_macro']*100:.2f}% · Pemisahan HQ tajam", False),
        ("KECEPATAN CPU BI-LSTM", f"{speedup:.1f}X", f"{bi['cpu_latency_ms']} ms", f"vs DistilBERT {dt['cpu_latency_ms']} ms · 6.2× lebih ringan", True),
    ])

    r1, r2, r3, r4 = st.columns(4)
    with r1:
        st.plotly_chart(make_ring_chart("DISTILBERT HQ AUC", dt["roc_auc_per_class"]["HQ"] * 100, "#00A544", "CLASS HQ"), use_container_width=True, config=PLOTLY_CONFIG)
    with r2:
        st.plotly_chart(make_ring_chart("DISTILBERT MACRO AUC", dt["roc_auc_macro"] * 100, "#F15534", "OVR 3-CLASS"), use_container_width=True, config=PLOTLY_CONFIG)
    with r3:
        st.plotly_chart(make_ring_chart("DISTILBERT ACCURACY", dt["accuracy"] * 100, "#242424", "+3.80% GAIN"), use_container_width=True, config=PLOTLY_CONFIG)
    with r4:
        st.plotly_chart(make_ring_chart("BI-LSTM ACCURACY", bi["accuracy"] * 100, "#5F6570", "17.8 MS CPU"), use_container_width=True, config=PLOTLY_CONFIG)

    tab1, tab2, tab3, tab4 = st.tabs([
        "[01] Metrik & F1 per Kelas",
        "[02] Kurva Pembelajaran",
        "[03] Uji McNemar & Simulasi CPU",
        "[04] Grafik Laporan 300 DPI",
    ])

    bi_marker = _bilstm_hatched_marker()
    dt_marker = dict(color="#F15534", line=dict(color="#CC4510", width=0.8))

    with tab1:
        c1, c2 = st.columns(2)
        with c1:
            overall_metrics = ["Accuracy", "Macro-F1", "Precision", "Recall", "ROC-AUC"]
            bi_vals = [bi["accuracy"]*100, bi["f1_macro"]*100, bi["precision_macro"]*100, bi["recall_macro"]*100, bi["roc_auc_macro"]*100]
            dt_vals = [dt["accuracy"]*100, dt["f1_macro"]*100, dt["precision_macro"]*100, dt["recall_macro"]*100, dt["roc_auc_macro"]*100]
            fig_ov = go.Figure()
            fig_ov.add_trace(go.Bar(name="Bi-LSTM (Arsir CAD)", x=overall_metrics, y=bi_vals, text=[f"{v:.2f}%" for v in bi_vals], textposition="outside", textfont=dict(family="IBM Plex Mono,monospace", size=10, color="#334155"), marker=bi_marker))
            fig_ov.add_trace(go.Bar(name="DistilBERT (Vermilion)", x=overall_metrics, y=dt_vals, text=[f"{v:.2f}%" for v in dt_vals], textposition="outside", textfont=dict(family="IBM Plex Mono,monospace", size=10, color="#242424"), marker=dt_marker))
            fig_ov.update_layout(**PLOTLY_HYBRID_LAYOUT, barmode="group", title=dict(text="Metrik Keseluruhan (15.000 Data Uji)", x=0.02, xanchor="left", font=dict(family="Space Grotesk,sans-serif", size=14, color="#242424")), yaxis=dict(title="Skor (%)", range=[0, 118]), height=365, legend=dict(orientation="h", yanchor="bottom", y=1.01, xanchor="left", x=0))
            st.plotly_chart(style_hybrid_axes(fig_ov), use_container_width=True, config=PLOTLY_CONFIG)

        with c2:
            bi_cls = [bi["classification_report"][c]["f1-score"] * 100 for c in LABEL_LIST]
            dt_cls = [dt["classification_report"][c]["f1-score"] * 100 for c in LABEL_LIST]
            fig_cls = go.Figure()
            fig_cls.add_trace(go.Bar(name="Bi-LSTM (Arsir CAD)", x=LABEL_LIST, y=bi_cls, text=[f"{v:.2f}%" for v in bi_cls], textposition="outside", textfont=dict(family="IBM Plex Mono,monospace", size=10, color="#334155"), marker=bi_marker))
            fig_cls.add_trace(go.Bar(name="DistilBERT (Vermilion)", x=LABEL_LIST, y=dt_cls, text=[f"{v:.2f}%" for v in dt_cls], textposition="outside", textfont=dict(family="IBM Plex Mono,monospace", size=10, color="#242424"), marker=dt_marker))
            fig_cls.update_layout(**PLOTLY_HYBRID_LAYOUT, barmode="group", title=dict(text="F1-Score per Kelas Kualitas", x=0.02, xanchor="left", font=dict(family="Space Grotesk,sans-serif", size=14, color="#242424")), yaxis=dict(title="F1-Score (%)", range=[0, 118]), height=365, legend=dict(orientation="h", yanchor="bottom", y=1.01, xanchor="left", x=0))
            st.plotly_chart(style_hybrid_axes(fig_cls), use_container_width=True, config=PLOTLY_CONFIG)

        summary_table = pd.DataFrame([
            {
                "Model": "Bi-LSTM + Attention", "Accuracy": f"{bi['accuracy']*100:.2f}%", "Macro-F1": f"{bi['f1_macro']*100:.2f}%",
                "Precision": f"{bi['precision_macro']*100:.2f}%", "Recall": f"{bi['recall_macro']*100:.2f}%", "ROC-AUC": f"{bi['roc_auc_macro']*100:.2f}%",
                "Parameter": f"{bi['num_parameters']:,}", "Ukuran": f"{bi['model_size_mb']} MB", "Train (T4)": f"{bi['train_time_sec']/60:.1f} mnt", "Latensi CPU": f"{bi['cpu_latency_ms']} ms",
            },
            {
                "Model": "DistilBERT (Fine-Tuned)", "Accuracy": f"{dt['accuracy']*100:.2f}%", "Macro-F1": f"{dt['f1_macro']*100:.2f}%",
                "Precision": f"{dt['precision_macro']*100:.2f}%", "Recall": f"{dt['recall_macro']*100:.2f}%", "ROC-AUC": f"{dt['roc_auc_macro']*100:.2f}%",
                "Parameter": f"{dt['num_parameters']:,}", "Ukuran": f"{dt['model_size_mb']} MB", "Train (T4)": f"{dt['train_time_sec']/60:.1f} mnt", "Latensi CPU": f"{dt['cpu_latency_ms']} ms",
            },
        ])
        st.dataframe(summary_table, use_container_width=True, hide_index=True)

    with tab2:
        hist_bi, hist_dt = artifacts["bilstm_history"], artifacts["distilbert_history"]
        if hist_bi and hist_dt:
            metric_view = st.radio("Pilih Metrik Kurva:", options=["Macro-F1 (%)", "Cross-Entropy Loss"], horizontal=True)
            df_bi, df_dt = pd.DataFrame(hist_bi), pd.DataFrame(hist_dt)
            y_tr_col, y_va_col, mult, y_title = (
                ("train_f1_macro", "val_f1_macro", 100.0, "Macro-F1 (%)")
                if metric_view == "Macro-F1 (%)"
                else ("train_loss", "val_loss", 1.0, "Loss")
            )
            lc1, lc2 = st.columns(2)
            with lc1:
                fig_l1 = go.Figure()
                fig_l1.add_trace(go.Scatter(x=df_bi["epoch"], y=df_bi[y_tr_col]*mult, mode="lines+markers", name="Train", marker=dict(symbol="circle", size=7), line=dict(color="#242424", width=2.2)))
                fig_l1.add_trace(go.Scatter(x=df_bi["epoch"], y=df_bi[y_va_col]*mult, mode="lines+markers", name="Validation", marker=dict(symbol="diamond", size=8), line=dict(color="#D97706", width=2.2, dash="dash")))
                fig_l1.update_layout(**PLOTLY_HYBRID_LAYOUT, title=dict(text=f"Bi-LSTM + Attention — {y_title} (Best Epoch 7)", x=0.02, xanchor="left", font=dict(family="Space Grotesk,sans-serif", size=13, color="#242424")), xaxis_title="Epoch", yaxis_title=y_title, height=340, legend=dict(orientation="h", yanchor="bottom", y=1.01, xanchor="left", x=0))
                st.plotly_chart(style_hybrid_axes(fig_l1), use_container_width=True, config=PLOTLY_CONFIG)
            with lc2:
                fig_l2 = go.Figure()
                fig_l2.add_trace(go.Scatter(x=df_dt["epoch"], y=df_dt[y_tr_col]*mult, mode="lines+markers", name="Train", marker=dict(symbol="circle", size=7), line=dict(color="#242424", width=2.2)))
                fig_l2.add_trace(go.Scatter(x=df_dt["epoch"], y=df_dt[y_va_col]*mult, mode="lines+markers", name="Validation", marker=dict(symbol="diamond", size=8), line=dict(color="#F15534", width=2.3)))
                fig_l2.update_layout(**PLOTLY_HYBRID_LAYOUT, title=dict(text=f"DistilBERT Fine-Tuned — {y_title} (Best Epoch 3)", x=0.02, xanchor="left", font=dict(family="Space Grotesk,sans-serif", size=13, color="#242424")), xaxis_title="Epoch", yaxis_title=y_title, xaxis=dict(dtick=1), height=340, legend=dict(orientation="h", yanchor="bottom", y=1.01, xanchor="left", x=0))
                st.plotly_chart(style_hybrid_axes(fig_l2), use_container_width=True, config=PLOTLY_CONFIG)

    with tab3:
        cont = cmp["contingency"]
        mc1, mc2 = st.columns([1.1, 1.0])
        with mc1:
            st.markdown(
                f"""
                **Interpretasi Statistik & Deployment Trade-Off:**
                - **Keunggulan Signifikan:** DistilBERT unggul **+3.80% Accuracy** (`75.34%` vs `71.54%`), **+3.45% Macro-F1** (`75.23%` vs `71.78%`), dan **+2.36% ROC-AUC** (`90.45%` vs `88.09%`).
                - **Uji McNemar:** $\\chi^2 = {cmp['mcnemar_test']['chi2_statistic']:.2f}$, $p < 0.001$. Kesepakatan prediksi **{cmp['prediction_agreement_rate']*100:.2f}%**; DistilBERT memperbaiki **{cont['distilbert_only_correct']:,}** kesalahan Bi-LSTM (vs {cont['bilstm_only_correct']:,} sebaliknya).
                - **Efisiensi Komputasi:** Bi-LSTM **{speedup:.1f}× lebih cepat di CPU** (`17.79 ms` vs `212.0 ms`) dan **6.2× lebih ringan** (`20.67 MB` vs `128.40 MB`).
                """
            )
        with mc2:
            vals_c = [cont["both_correct"], cont["distilbert_only_correct"], cont["bilstm_only_correct"], cont["both_wrong"]]
            fig_cont = go.Figure(go.Bar(
                x=["Keduanya Benar", "DistilBERT Benar", "Bi-LSTM Benar", "Keduanya Salah"],
                y=vals_c,
                marker=dict(color=["#00A544", "#F15534", "#D97706", "#64748B"], line=dict(color="#242424", width=0.6)),
                text=[f"{v:,}" for v in vals_c],
                textposition="outside",
                textfont=dict(family="IBM Plex Mono,monospace", size=11, color="#242424"),
            ))
            fig_cont.update_layout(**PLOTLY_HYBRID_LAYOUT, title=dict(text="Kesepakatan Prediksi (15.000 Data Uji)", x=0.02, xanchor="left", font=dict(family="Space Grotesk,sans-serif", size=13, color="#242424")), yaxis=dict(title="Jumlah Sampel", range=[0, max(vals_c)*1.18]), height=315)
            st.plotly_chart(style_hybrid_axes(fig_cont), use_container_width=True, config=PLOTLY_CONFIG)

        st.markdown("---")
        st.markdown("**Simulasi Beban Kelas (CPU Inference Burst Simulator):**")
        n_q = st.slider("Jumlah pertanyaan pelajar dinilai serentak pada server CPU:", 10, 1000, 120, step=10)
        bi_sec = (n_q * bi["cpu_latency_ms"]) / 1000.0
        dt_sec = (n_q * dt["cpu_latency_ms"]) / 1000.0
        render_cal_kpis([
            (f"BI-LSTM ({n_q} SOAL)", "FAST CPU", f"{bi_sec:.2f} dtk", f"Rata-rata {bi['cpu_latency_ms']} ms/soal · {bi['model_size_mb']} MB", False),
            (f"DISTILBERT ({n_q} SOAL)", "MAX ACC", f"{dt_sec:.2f} dtk", f"Rata-rata {dt['cpu_latency_ms']} ms/soal · +3.80% Accuracy", True),
            ("PENGHEMATAN WAKTU", f"{speedup:.1f}X", f"{dt_sec - bi_sec:.2f} dtk", "Bi-LSTM ideal untuk real-time pre-screening di kelas", False),
        ])

    with tab4:
        for fname, caption in [
            ("05_confusion_matrices_comparison.png", "Confusion Matrix Side-by-Side (15.000 Hold-Out Test Set)"),
            ("06_roc_curves_comparison.png", "Kurva ROC-AUC Multi-Kelas (One-vs-Rest)"),
            ("04_training_curves_comparison.png", "Kurva Loss & Macro-F1 Training vs Validation"),
            ("07_model_benchmark_comparison.png", "Ringkasan Perbandingan Metrik & Per-Class F1"),
        ]:
            fpath = FIGURES_DIR / fname
            if fpath.exists():
                st.image(str(fpath), caption=caption, use_container_width=True)


# ============================================================================
# MODULE 03: 60K CORPUS & ANTI-LEAKAGE AUDIT
# ============================================================================
def page_corpus(artifacts: Dict[str, Any], focus_mode: bool) -> None:
    render_section_head(
        "03",
        "Eksplorasi Dataset 60k & Audit Anti-Leakage",
        "IMOORE/60K-STACK-OVERFLOW-QUESTIONS-WITH-QUALITY-RATE",
    )
    eda = artifacts["eda"]
    if not eda:
        st.error("File `artifacts/metrics/eda_stats.json` tidak ditemukan.")
        return

    render_cal_kpis([
        ("TOTAL PERTANYAAN", "0% AUG", f"{eda['total_rows']:,}", "Langsung lolos batas minimal 50.000 data teks", True),
        ("STRATIFIED SPLIT", "CLEAN", "40.5k / 4.5k / 15k", "Train / Validation / Hold-Out Test bebas kebocoran", False),
        ("KESEIMBANGAN KELAS", "1:1:1", "20k : 20k : 20k", "Seimbang sempurna (HQ · LQ_EDIT · LQ_CLOSE)", False),
        ("MEDIAN PANJANG TEKS", "MAX 256", f"{int(eda['overall_word_count_percentiles']['p50'])} kata", f"P90 = {int(eda['overall_word_count_percentiles']['p90'])} kata · Optimal MAX_LEN=256", False),
    ])

    t1, t2, t3, t4 = st.tabs([
        "[01] Question Cloud (1,000 Test)",
        "[02] Audit Anti-Leakage HTML",
        "[03] Tag Pemrograman & Panjang Teks",
        "[04] Grafik EDA 300 DPI",
    ])

    with t1:
        df_p = artifacts["pred_sample_df"]
        if df_p is not None:
            st.plotly_chart(make_fleet_cloud_scatter(df_p, focus_mode=focus_mode), use_container_width=True, config=PLOTLY_CONFIG)
            fc1, fc2, fc3 = st.columns([1.4, 1.3, 1.0])
            with fc1:
                search_kw = st.text_input("Cari kata kunci judul atau tag:", placeholder="python, pandas, sql, react...")
            with fc2:
                default_cls = ["LQ_EDIT", "LQ_CLOSE"] if focus_mode else LABEL_LIST
                filter_cls = st.multiselect("Filter True Label:", LABEL_LIST, default=default_cls)
            with fc3:
                render_html('<div style="height:26px;"></div>')
                only_disagree = st.checkbox("Hanya kasus berbeda prediksi", value=False)
            view_df = df_p[df_p["True_Label"].isin(filter_cls)]
            if search_kw.strip():
                kw = search_kw.strip().lower()
                view_df = view_df[
                    view_df["Title"].astype(str).str.lower().str.contains(kw, na=False)
                    | view_df["Tags"].astype(str).str.lower().str.contains(kw, na=False)
                ]
            if only_disagree:
                view_df = view_df[view_df["BiLSTM_Pred"] != view_df["DistilBERT_Pred"]]
            st.caption(f"Menampilkan {min(len(view_df), 100)} dari {len(view_df)} sampel cocok.")
            st.dataframe(view_df.head(100), use_container_width=True, hide_index=True)

    with t2:
        leak = eda["html_leakage_audit_pct"]
        a1, a2 = st.columns([1.15, 1.0])
        with a1:
            before_y = [leak["before_cleaning"][c] for c in LABEL_LIST]
            after_y = [leak["after_cleaning"][c] for c in LABEL_LIST]
            fig_leak = go.Figure()
            fig_leak.add_trace(go.Bar(
                name="Sebelum Cleaning (Risiko Shortcut)", x=LABEL_LIST, y=before_y,
                text=[f"{v:.1f}%" for v in before_y], textposition="outside",
                textfont=dict(family="IBM Plex Mono,monospace", size=11, color="#CC4510"),
                marker=dict(color="#F15534", line=dict(color="#CC4510", width=0.8)),
            ))
            fig_leak.add_trace(go.Bar(
                name="Sesudah Unified Cleaning (Bersih)", x=LABEL_LIST, y=after_y,
                text=[f"{v:.2f}%" for v in after_y], textposition="outside",
                textfont=dict(family="IBM Plex Mono,monospace", size=11, color="#008A38"),
                marker=dict(color="#00A544", line=dict(color="#008A38", width=0.8)),
            ))
            fig_leak.update_layout(**PLOTLY_HYBRID_LAYOUT, barmode="group", title=dict(text="Audit Tag HTML Mentah: Sebelum vs Sesudah Cleaning", x=0.02, xanchor="left", font=dict(family="Space Grotesk,sans-serif", size=14, color="#242424")), yaxis=dict(title="% Baris Mengandung HTML", range=[0, 118]), height=365, legend=dict(orientation="h", yanchor="bottom", y=1.01, xanchor="left", x=0))
            st.plotly_chart(style_hybrid_axes(fig_leak), use_container_width=True, config=PLOTLY_CONFIG)
        with a2:
            st.markdown(
                """
                **Temuan Kritis Audit Anti-Leakage**

                - **Sebelum Cleaning:** `100.0%` pertanyaan **`HQ`** dan **`LQ_CLOSE`** tersimpan sebagai HTML (`<p>`, `<pre><code>`), sedangkan **`LQ_EDIT`** hanya `8.05%` (mayoritas Markdown mentah).
                - **Risiko:** Tanpa normalisasi simetris, model akan menebak `LQ_EDIT` hanya dari ketiadaan tag `<p>` (*shortcut learning*) dan gagal ketika dipakai pelajar di web.
                - **Solusi:** Pipeline *Unified HTML + Markdown Cleaning* menghapus markup Stack Overflow sebelum `html.unescape()`, menjaga sintaks kode (`std::vector<int>`), dan menurunkan deteksi HTML ke `4.32%–4.75%`.
                """
            )
            st.markdown(f"Sumber Resmi Kaggle: [{eda['kaggle_slug']}]({eda['kaggle_url']})")

    with t3:
        top_n = st.slider("Tampilkan Top-N Tag Pemrograman:", min_value=5, max_value=20, value=15)
        c1, c2 = st.columns([1.2, 1.0])
        with c1:
            tags_df = pd.DataFrame(eda["top_20_tags"][:top_n]).iloc[::-1]
            fig_tags = go.Figure(go.Bar(
                x=tags_df["count"], y=tags_df["tag"], orientation="h",
                text=[f"{c:,}" for c in tags_df["count"]], textposition="outside",
                textfont=dict(family="IBM Plex Mono,monospace", size=10, color="#242424"),
                marker_color="#242424",
            ))
            fig_tags.update_layout(**PLOTLY_HYBRID_LAYOUT, title=dict(text=f"Top {top_n} Tag Pemrograman (60k Data)", x=0.02, xanchor="left", font=dict(family="Space Grotesk,sans-serif", size=14, color="#242424")), xaxis_title="Frekuensi", yaxis_title="", height=max(320, top_n * 25))
            fig_tags.update_xaxes(gridcolor="#ECEEF2", range=[0, max(tags_df["count"]) * 1.18], tickfont=dict(color="#5F6570", family="IBM Plex Mono,monospace"))
            fig_tags.update_yaxes(showgrid=False, tickfont=dict(color="#242424", family="IBM Plex Mono,monospace"))
            st.plotly_chart(fig_tags, use_container_width=True, config=PLOTLY_CONFIG)
        with c2:
            wc_rows = [
                {"Kelas": c, "Rata-rata": eda["word_count_stats"][c]["mean"], "Median": int(eda["word_count_stats"][c]["median"]), "P90": eda["word_count_stats"][c]["p90"], "Maks": eda["word_count_stats"][c]["max"]}
                for c in LABEL_LIST
            ]
            st.markdown("**Statistik Panjang Pertanyaan per Kelas (Kata)**")
            st.dataframe(pd.DataFrame(wc_rows), use_container_width=True, hide_index=True)
            render_html(
                '<div class="cal-callout" style="border-left-color:#00A544;"><strong style="color:#008A38;">TEMUAN EDUKASI:</strong> '
                'Pertanyaan <strong>HQ</strong> memiliki median <strong>111 kata</strong> (vs <code>LQ_EDIT</code> 91 kata dan <code>LQ_CLOSE</code> 81 kata), '
                'membuktikan konteks kode minimal &amp; traceback error berkorelasi kuat dengan kualitas pertanyaan.</div>'
            )

    with t4:
        for fname, caption in [
            ("01_eda_class_distribution.png", "Distribusi Kelas & Split Stratified 60.000 Data"),
            ("02_eda_html_leakage_audit.png", "Audit Anti-Leakage HTML vs Markdown"),
            ("03_eda_text_length_and_tags.png", "Distribusi Panjang Kata & Top 15 Tag Pemrograman"),
        ]:
            fpath = FIGURES_DIR / fname
            if fpath.exists():
                st.image(str(fpath), caption=caption, use_container_width=True)


# ============================================================================
# MODULE 04: XAI GALLERY & BIPARTITE STATE FLOW
# ============================================================================
def page_traces(artifacts: Dict[str, Any], focus_mode: bool) -> None:
    render_section_head(
        "04",
        "Bipartite State Flow, Galeri LIME & Error Analysis",
        "15,000 TEST FLOW + SIDE-BY-SIDE XAI ATTRIBUTION",
    )
    res = artifacts["results"]
    lime_samples = artifacts["lime_samples"]
    error_samples = artifacts["error_samples"]

    t1, t2, t3, t4 = st.tabs([
        "[01] Bipartite Flow (15,000)",
        "[02] LIME Side-by-Side Inspector",
        "[03] Kartu Diagnostik Error",
        "[04] Grafik LIME 300 DPI",
    ])

    with t1:
        if res:
            model_sel = st.radio(
                "Pilih Model untuk Aliran Prediksi:",
                options=["DistilBERT (Fine-Tuned)", "Bi-LSTM + Attention"],
                horizontal=True,
            )
            cm = res["distilbert"]["confusion_matrix"] if "DistilBERT" in model_sel else res["bilstm"]["confusion_matrix"]
            st.plotly_chart(make_bipartite_sankey(cm, model_sel), use_container_width=True, config=PLOTLY_CONFIG)
            cm_df = pd.DataFrame(cm, index=[f"TRUE · {c}" for c in LABEL_LIST], columns=[f"PRED · {c}" for c in LABEL_LIST])
            st.caption("Matriks kontingensi eksak (15.000 hold-out Test Set):")
            st.dataframe(cm_df, use_container_width=True)

    with t2:
        if lime_samples:
            sc1, sc2 = st.columns([2.5, 1.0])
            with sc1:
                role_labels = {
                    f"[0{i+1}] {s['role'].replace('_', ' ').upper()} — {s['title'][:64]}": s
                    for i, s in enumerate(lime_samples)
                }
                chosen_key = st.selectbox("Pilih Sampel Kasus Uji LIME (3 konsensus + 3 DistilBERT rescue):", options=list(role_labels.keys()))
            with sc2:
                top_k_view = st.slider("Top-K Kata:", 5, 10, 10)

            sample = role_labels[chosen_key]
            render_html(
                f'<div class="cal-panel">'
                f'<div style="font-family:IBM Plex Mono,monospace; font-size:0.72rem; color:#5F6570; margin-bottom:5px;">'
                f'SO_ID <strong style="color:#242424;">#{sample["id"]}</strong> &middot; TRUE: '
                f'<strong style="color:{QUALITY_META[sample["true_label"]]["color"]};">{sample["true_label"]}</strong> &middot; '
                f'TAGS: <code>{html.escape(sample["tags"])}</code></div>'
                f'<div style="font-family:Space Grotesk,sans-serif; font-size:1.12rem; font-weight:700; color:#242424; margin-bottom:5px;">{html.escape(sample["title"])}</div>'
                f'<div style="font-size:0.84rem; color:#374151; line-height:1.52;">{html.escape(sample["body"][:460])}{"..." if len(sample["body"]) > 460 else ""}</div>'
                f'</div>'
            )

            lc1, lc2 = st.columns(2)
            for col, m_key, m_title in [(lc1, "bilstm", "Bi-LSTM + Attention"), (lc2, "distilbert", "DistilBERT (Fine-Tuned)")]:
                m_data = sample[m_key]
                pred_lbl = m_data["predicted_label"]
                conf = m_data["probabilities"][pred_lbl] * 100
                correct = pred_lbl == sample["true_label"]
                pill_cls = "pill-pass" if correct else "pill-fail"
                pill_txt = "BENAR" if correct else "KELIRU"
                feats = m_data["top_features_for_predicted"][:top_k_view]
                with col:
                    render_html(
                        f'<div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:7px;">'
                        f'<span style="font-family:IBM Plex Mono,monospace; font-weight:600; font-size:0.82rem; color:#242424;">{m_title} &middot; <code>{pred_lbl}</code> ({conf:.1f}%)</span>'
                        f'<span class="heron-chk-pill {pill_cls}">{pill_txt}</span></div>'
                    )
                    render_html(render_highlighted_text_html(sample["combined_text"], feats))
                    st.plotly_chart(make_lime_bar_chart(feats, f"Top-{len(feats)} Bobot LIME ({m_title})"), use_container_width=True, config=PLOTLY_CONFIG)

    with t3:
        if error_samples:
            cat_map = {
                "distilbert_fixes_bilstm": "DistilBERT Memperbaiki Bi-LSTM",
                "bilstm_fixes_distilbert": "Bi-LSTM Memperbaiki DistilBERT",
                "both_misclassified": "Kasus Ambigu (Keduanya Keliru)",
            }
            chosen_cat = st.radio("Filter Kategori Diagnostik:", options=list(cat_map.keys()), format_func=lambda k: cat_map[k], horizontal=True)
            cards = []
            filtered = [e for e in error_samples if e["category"] == chosen_cat]
            for idx, err in enumerate(filtered, start=1):
                true_c = QUALITY_META[err["true_label"]]["color"]
                dim_cls = " case-card-dim" if (focus_mode and err["true_label"] == "HQ" and err["category"] != "both_misclassified") else ""
                cards.append(
                    f'<article class="case-card{dim_cls}">'
                    f'<div style="display:flex; justify-content:space-between; align-items:center; gap:6px;">'
                    f'<span style="font-family:IBM Plex Mono,monospace; font-size:0.68rem; font-weight:700; color:#F15534;">[CASE 0{idx}] #{err["id"]}</span>'
                    f'<span style="font-family:IBM Plex Mono,monospace; font-size:0.69rem; font-weight:700; color:{true_c};">TRUE: {err["true_label"]}</span>'
                    f'</div>'
                    f'<div style="font-family:Space Grotesk,sans-serif; font-size:0.95rem; font-weight:700; color:#242424; line-height:1.32;">{html.escape(err["title"])}</div>'
                    f'<div style="font-family:IBM Plex Mono,monospace; font-size:0.72rem; color:#374151;">'
                    f'Bi-LSTM: <code>{err["bilstm_pred"]}</code> ({err["bilstm_conf"]*100:.1f}%) &middot; '
                    f'DistilBERT: <code>{err["distilbert_pred"]}</code> ({err["distilbert_conf"]*100:.1f}%)</div>'
                    f'<div style="font-family:IBM Plex Mono,monospace; font-size:0.70rem; color:#6A6E78;">Tags: {html.escape(err["tags"])}</div>'
                    f'<div style="font-size:0.81rem; color:#5F6570; line-height:1.48; overflow-wrap:anywhere;">{html.escape(err["body_excerpt"])}...</div>'
                    f'</article>'
                )
            render_html(f'<div class="case-grid">{"".join(cards)}</div>')

    with t4:
        fpath = FIGURES_DIR / "08_lime_bilstm_vs_distilbert.png"
        if fpath.exists():
            st.image(str(fpath), caption="Perbandingan Kontribusi Kata LIME: Bi-LSTM vs DistilBERT", use_container_width=True)


# ============================================================================
# MODULE 05: ARCHITECTURE BLUEPRINT, UAP MATRIX & CAL.COM FAQ ACCORDIONS
# ============================================================================
def page_docs() -> None:
    render_section_head(
        "05",
        "Arsitektur Dua Model, Kepatuhan Modul & Tanya-Jawab UAP",
        "SPECIFICATION & ASSISTANT DEFENSE BRIEFING",
    )

    t1, t2, t3 = st.tabs([
        "[01] Blueprint Arsitektur Model",
        "[02] Matriks Kepatuhan Modul UAP",
        "[03] Simulasi Tanya-Jawab Asisten",
    ])

    with t1:
        render_html(
            '<div class="verdict-grid">'
            '<article class="cal-panel" style="border-top:3px solid #282828;">'
            '<div class="cal-kpi-lbl"><span style="color:#5F6570;">[MODEL 01]</span> RECURRENT DEEP LEARNING</div>'
            '<div style="font-family:Space Grotesk,sans-serif; font-size:1.18rem; font-weight:700; color:#242424; margin:4px 0 8px 0;">Bi-LSTM + Masked Self-Attention</div>'
            '<div style="font-size:0.84rem; color:#374151; line-height:1.62;">'
            '<strong>Backbone:</strong> Embedding (35k vocab Train-only) &rarr; SpatialDropout1D &rarr; 2-Layer Packed Bi-LSTM (hidden 128&times;2).<br>'
            '<strong>Pooling:</strong> Masked Additive Self-Attention + Masked Global Max Pooling (512-d) &rarr; LayerNorm &rarr; GELU.<br>'
            '<strong>Profil:</strong> 5,24M parameter &middot; 20.67 MB &middot; <strong style="color:#008A38;">17.79 ms CPU</strong> &middot; Accuracy 71.54% &middot; ROC-AUC 88.09%.</div>'
            '</article>'
            '<article class="cal-panel" style="border-top:3px solid #F15534;">'
            '<div class="cal-kpi-lbl"><span style="color:#F15534;">[MODEL 02]</span> PRETRAINED TRANSFORMER (TERBAIK)</div>'
            '<div style="font-family:Space Grotesk,sans-serif; font-size:1.18rem; font-weight:700; color:#242424; margin:4px 0 8px 0;">Fine-Tuned DistilBERT (distilbert-base-uncased)</div>'
            '<div style="font-size:0.84rem; color:#374151; line-height:1.62;">'
            '<strong>Backbone:</strong> 6 Transformer Encoder layers hasil distilasi BERT, 12 attention heads, WordPiece subword tokenizer.<br>'
            '<strong>Optimasi:</strong> Dynamic Batch Padding, AdamW, Cosine Warmup 10%, Label Smoothing 0.05, FP16 Safetensors.<br>'
            '<strong>Profil:</strong> 66,96M parameter &middot; 128.40 MB &middot; <strong style="color:#CC4510;">Accuracy 75.34%</strong> &middot; <strong style="color:#008A38;">ROC-AUC 90.45%</strong>.</div>'
            '</article>'
            '</div>'
        )

    with t2:
        checklist_df = pd.DataFrame([
            {"Kriteria Modul UAP": "Dataset Teks (min. 50.000 baris)", "Implementasi Proyek": "60.000 pertanyaan Stack Overflow (45k train + 15k valid) — 0% augmentasi", "Status": "TERPENUHI"},
            {"Kriteria Modul UAP": "Minimal 2 Model Deep Learning", "Implementasi Proyek": "Bi-LSTM + Masked Self-Attention vs Fine-Tuned DistilBERT", "Status": "TERPENUHI"},
            {"Kriteria Modul UAP": "Evaluasi & Analisis Statistik", "Implementasi Proyek": "Accuracy, Macro/Weighted F1, Precision, Recall, ROC-AUC, Confusion Matrix, McNemar Test, Latensi CPU", "Status": "TERPENUHI"},
            {"Kriteria Modul UAP": "Creative Web AI + XAI (LIME)", "Implementasi Proyek": "Hybrid Heron AI + Cal.com Workbench + Live LIME + Auto-Revise HQ + Bipartite Flow + Batch CSV", "Status": "TERPENUHI"},
            {"Kriteria Modul UAP": "Accuracy Improvement & Anti-Leakage", "Implementasi Proyek": "Unified HTML+MD Cleaner, OneCycleLR, Cosine Warmup, Label Smoothing, Dynamic Padding", "Status": "TERPENUHI"},
            {"Kriteria Modul UAP": "Dokumentasi, PDM & GitHub", "Implementasi Proyek": "README.md 5 bagian wajib, pyproject.toml (PDM), requirements.txt, Live Streamlit Cloud", "Status": "TERPENUHI"},
        ])
        st.dataframe(checklist_df, use_container_width=True, hide_index=True)

    with t3:
        qa_items = [
            (
                "01 · Mengapa akurasi tidak 95%+ seperti notebook Kaggle biasa?",
                "Karena kami melakukan **Audit Anti-Leakage**. Di dataset mentah Kaggle, 100% kelas `HQ` dan `LQ_CLOSE` mengandung tag HTML (`<p>`), sedangkan `LQ_EDIT` hanya 8.05% (Markdown). Tanpa normalisasi simetris, model melakukan *shortcut learning* sehingga akurasi offline tampak tinggi secara semu tetapi gagal saat pelajar mengetik teks polos di web. Akurasi `75.34%` (DistilBERT) dan ROC-AUC `90.45%` adalah performa semantik yang jujur."
            ),
            (
                "02 · Mengapa DistilBERT mengungguli Bi-LSTM secara signifikan (+3.80% Accuracy, +3.45% Macro-F1)?",
                "Bi-LSTM mempelajari embedding kata dari nol terbatas pada 35.000 kata di Train Set sehingga lemah terhadap istilah library/error baru (*Out-of-Vocabulary*). DistilBERT membawa representasi kontekstual pretraining + tokenisasi subword WordPiece, sehingga langsung memahami istilah seperti `React Native`, `ImportError`, dan operator teknis (McNemar $\\chi^2 = 108.14, p < 0.001$)."
            ),
            (
                "03 · Mengapa tumpang tindih terbesar berada di batas LQ_EDIT dan LQ_CLOSE?",
                "Secara semantik keduanya sama-sama pertanyaan **berkualitas rendah**; apakah berakhir disunting (`LQ_EDIT`) atau ditutup (`LQ_CLOSE`) sebagian bergantung pada dinamika moderator pasca-posting. Sebaliknya, identifikasi pertanyaan **Berkualitas Tinggi (`HQ`)** sangat akurat (DistilBERT Recall **88.32%**, F1 **87.51%**, ROC-AUC **96.68%**)."
            ),
            (
                "04 · Bagaimana cara kerja LIME dan manfaat edukatifnya bagi pelajar?",
                "LIME (*Local Interpretable Model-agnostic Explanations*) bekerja secara *model-agnostic* dengan membuat ratusan perturbasi teks (menghapus kata acak), mengamati perubahan probabilitas model, lalu melatih model regresi linear lokal untuk menghitung bobot tiap kata. Pelajar langsung melihat kata teknis spesifik (`Pandas`, `read_html`, `ValueError`) menaikkan skor `HQ`, sedangkan kata memohon/ambigu menurunkan skor."
            ),
        ]
        for q, ans in qa_items:
            with st.expander(q):
                st.markdown(ans)


# ============================================================================
# MAIN ROUTER (CAL.COM FLOATING TOP NAVIGATION + COLLAPSIBLE ENGINE SIDEBAR)
# ============================================================================
def main() -> None:
    if "active_module" not in st.session_state:
        st.session_state["active_module"] = "lab"

    artifacts = load_all_artifacts()
    bilstm = get_bilstm_predictor()

    with st.sidebar:
        render_html(
            '<div style="display:flex; align-items:center; gap:9px; padding-bottom:10px; border-bottom:1px solid #E5E7EB; margin-bottom:10px;">'
            f'<div class="rivet-tile">{ICON_RIVET_LOGO}</div>'
            '<div><div style="font-family:Space Grotesk,sans-serif; font-weight:700; font-size:0.96rem; color:#242424;">Engine Controls</div>'
            '<div style="font-family:IBM Plex Mono,monospace; font-size:0.66rem; color:#6A6E78;">MODELS &amp; LIME PROBE</div></div>'
            '</div>'
        )

        render_html('<div class="sb-section-tag">FOCUS FILTER</div>')
        focus_mode = st.toggle(
            "Isolasi Kasus Bermasalah",
            value=False,
            help="Memudarkan node HQ pada Question Cloud & Kartu Error agar fokus ke LQ_EDIT, LQ_CLOSE, dan Model Drift.",
        )

        render_html('<div class="sb-section-tag">STATUS BOBOT MODEL</div>')
        bi_dot = "#00A544" if bilstm is not None else "#F15534"
        bi_txt = "AKTIF · 20.7 MB" if bilstm is not None else "TIDAK ADA"
        render_html(
            f'<div class="sb-node-card"><span><span class="sb-dot" style="background:{bi_dot};"></span>Bi-LSTM</span><span style="color:#5F6570;">{bi_txt}</span></div>'
        )

        default_hf = get_secret_hf_repo()
        custom_hf_repo = st.text_input(
            "DistilBERT HF Repo (Opsional)",
            value=default_hf,
            placeholder="username/distilbert-so-quality",
            help="Kosongkan jika bobot lokal ada di artifacts/distilbert_model/ atau uap_distilbert_model.zip.",
        )

        distilbert_src = resolve_distilbert_source(custom_hf_repo)
        distilbert = get_distilbert_predictor(distilbert_src) if distilbert_src else None

        if distilbert is not None:
            src_label = "LOKAL" if Path(distilbert_src).exists() else "HF HUB"
            dt_dot, dt_txt = "#00A544", f"AKTIF · {src_label}"
        else:
            dt_dot, dt_txt = "#D97706", "MENUNGGU BOBOT"
        render_html(
            f'<div class="sb-node-card"><span><span class="sb-dot" style="background:{dt_dot};"></span>DistilBERT</span><span style="color:#5F6570;">{dt_txt}</span></div>'
        )
        if distilbert is None and st.session_state.get("distilbert_load_error"):
            st.caption(f"Err: {st.session_state['distilbert_load_error'][:95]}")

        render_html('<div class="sb-section-tag">PARAMETER LIME</div>')
        lime_num_features = st.slider("Jumlah Kata Kunci Top-K", min_value=5, max_value=15, value=10)
        lime_num_samples_bilstm = st.slider("Sampel Perturbasi Bi-LSTM", min_value=60, max_value=300, value=150, step=30)
        lime_num_samples_bert = st.slider("Sampel Perturbasi DistilBERT", min_value=40, max_value=200, value=80, step=20)

    active = st.session_state["active_module"]
    render_topshell(bilstm_ok=bilstm is not None, distilbert_ok=distilbert is not None, focus_mode=focus_mode)
    render_top_nav_bar()

    if active == "lab":
        page_live_lab(
            artifacts=artifacts,
            bilstm=bilstm,
            distilbert=distilbert,
            lime_num_features=lime_num_features,
            lime_num_samples_bilstm=lime_num_samples_bilstm,
            lime_num_samples_bert=lime_num_samples_bert,
        )
    elif active == "benchmark":
        page_benchmark(artifacts)
    elif active == "corpus":
        page_corpus(artifacts, focus_mode=focus_mode)
    elif active == "traces":
        page_traces(artifacts, focus_mode=focus_mode)
    else:
        page_docs()


if __name__ == "__main__":
    main()
