"""
EduAsk // Live Receipts — Programming Question Quality Dashboard (Bi-LSTM vs DistilBERT + LIME).

Visual Design System extracted directly from https://www.awwwards.com/sites/adyen-bfcm & https://bfcm.adyen.com/:
- Deep Midnight Navy (#001222) alternating with Warm Sand (#f6f5f4) editorial bands
- Color-coded Physical Thermal Receipts (#2DFD96 HQ, #F7F0AF LQ_EDIT, #F0FAFA LQ_CLOSE, #B9D6DA Bi-LSTM)
  complete with serrated zigzag tear edges, dashed thermal rules, circular rank bullets, and vertical barcodes
- Typography: Plus Jakarta Sans (Adyen Sans) + IBM Plex Mono (AdyenMono) + Silkscreen (Geist Pixel)
- Razor-thin #5fce75 / #ffffff / #B9D6DA Plotly charts on #001222, zero drop shadows, 100% st.html() safe.
"""

from __future__ import annotations

import html
from datetime import datetime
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


def render_html(markup: str) -> None:
    """Render HTML/CSS via st.html() so Streamlit 1.65+ never falls back to raw text."""
    if hasattr(st, "html"):
        st.html(markup)
    else:
        st.markdown(markup, unsafe_allow_html=True)


# ============================================================================
# PAGE CONFIG & ADYEN BFCM LIVE RECEIPT SHELL
# ============================================================================
st.set_page_config(
    page_title="EduAsk · Live Receipts — Bi-LSTM vs DistilBERT + LIME",
    page_icon=None,
    layout="wide",
    initial_sidebar_state="expanded",
)
render_html(CUSTOM_CSS)

PLOTLY_ADYEN_LAYOUT = dict(
    font=dict(family="Plus Jakarta Sans, sans-serif", color="#FFFFFF", size=12),
    paper_bgcolor="#001222",
    plot_bgcolor="#001222",
    margin=dict(l=22, r=22, t=46, b=36),
    hoverlabel=dict(
        bgcolor="#001222",
        bordercolor="#00D16A",
        font=dict(family="IBM Plex Mono, monospace", color="#FFFFFF", size=11),
    ),
)

ADYEN_VIEWS = [
    ("explore", "01 · Explore (Live Receipts)"),
    ("report", "02 · Report (Benchmark)"),
    ("corpus", "03 · Corpus (60k & Audit)"),
    ("bipartite", "04 · Traces (Bipartite & LIME)"),
    ("about", "05 · About (Spec & UAP QA)"),
]
VIEW_TITLE_MAP = dict(ADYEN_VIEWS)


# ============================================================================
# CACHED ARTIFACT & MODEL LOADERS
# ============================================================================
@st.cache_resource(show_spinner="Memuat model Bi-LSTM + Attention...")
def get_bilstm_predictor() -> Optional[BiLSTMPredictor]:
    try:
        return BiLSTMPredictor(BILSTM_DIR)
    except Exception:
        return None


@st.cache_resource(show_spinner="Memuat model DistilBERT (Fine-Tuned)...")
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
# ADYEN BFCM UI COMPONENTS (100% st.html() Safe)
# ============================================================================
def style_adyen_axes(fig: go.Figure) -> go.Figure:
    fig.update_xaxes(
        showgrid=False,
        linecolor="rgba(255,255,255,0.19)",
        tickfont=dict(color="rgba(255,255,255,0.72)", family="IBM Plex Mono, monospace", size=11),
    )
    fig.update_yaxes(
        gridcolor="rgba(255,255,255,0.11)",
        zerolinecolor="rgba(255,255,255,0.22)",
        tickfont=dict(color="rgba(255,255,255,0.72)", family="IBM Plex Mono, monospace", size=11),
    )
    return fig


def render_topbar(active_key: str, bilstm_ok: bool, distilbert_ok: bool, focus_mode: bool) -> None:
    view_name = VIEW_TITLE_MAP.get(active_key, active_key)
    dot_cls = "live-dot-green" if bilstm_ok else "live-dot-red"
    left_status = "LIVE · 2 MODELS" if (bilstm_ok and distilbert_ok) else ("LIVE · BI-LSTM" if bilstm_ok else "REPORT MODE")
    right_status = "⌘H FOCUS ON" if focus_mode else "60,000 RECEIPTS"

    render_html(
        f'<header class="adyen-topbar" aria-label="EduAsk Top Navigation">'
        f'<div class="adyen-brand-row">'
        f'<span class="adyen-wordmark">eduask</span>'
        f'<span class="adyen-boxed-tag">UAP 2026</span>'
        f'</div>'
        f'<div class="adyen-crumb">INDEX / <strong>{html.escape(view_name)}</strong></div>'
        f'<div class="adyen-split-pill">'
        f'<span class="adyen-split-left"><span class="{dot_cls}" aria-hidden="true"></span><span>{html.escape(left_status)}</span></span>'
        f'<span class="adyen-split-right">{html.escape(right_status)}</span>'
        f'</div>'
        f'</header>'
    )


def render_marquee(items: List[str]) -> None:
    chunk = "".join(f'{html.escape(txt)}<span>*</span>' for txt in items)
    render_html(
        f'<div class="adyen-marquee-wrap" aria-hidden="true">'
        f'<div class="adyen-marquee-track">{chunk}{chunk}{chunk}</div>'
        f'</div>'
    )


def render_section_head(title: str, subtitle: str = "") -> None:
    sub_html = f"<span>{html.escape(subtitle)}</span>" if subtitle else ""
    render_html(f'<div class="adyen-section-head"><h2>{html.escape(title)}</h2>{sub_html}</div>')


def render_pixel_kpis(items: List[Tuple[str, str, str, str]]) -> None:
    """Monumental Silkscreen (Geist Pixel) KPI row separated by 1px solid hairlines."""
    cells = []
    for label, value, sub, color in items:
        cells.append(
            f'<article class="adyen-kpi-cell">'
            f'<div class="adyen-kpi-lbl">{html.escape(label)}</div>'
            f'<div class="adyen-kpi-num" style="color:{color};">{html.escape(value)}</div>'
            f'<div class="adyen-kpi-sub">{html.escape(sub)}</div>'
            f'</article>'
        )
    render_html(f'<div class="adyen-kpi-grid">{"".join(cells)}</div>')


def render_thermal_receipts(results: List[Dict[str, Any]]) -> None:
    """Signature Adyen BFCM physical thermal receipt cards (0px radius + zigzag tear edge + barcode)."""
    now_str = datetime.now().strftime("%H:%M:%S WIB")
    receipts = []
    for idx, res in enumerate(results, start=1):
        lbl = res["predicted_label"]
        meta = QUALITY_META[lbl]
        conf_pct = res["confidence"] * 100
        # Sort class probabilities descending for ranked receipt rows with circular black rank dots
        ranked_probs = sorted(res["probabilities"].items(), key=lambda kv: kv[1], reverse=True)
        kv_rows = []
        for rank_i, (c_lbl, p_val) in enumerate(ranked_probs, start=1):
            kv_rows.append(
                f'<div class="receipt-kv-row">'
                f'<span><span class="receipt-rank-dot">{rank_i}</span>{html.escape(c_lbl)}</span>'
                f'<strong>{p_val * 100:.2f}%</strong>'
                f'</div>'
            )

        receipts.append(
            f'<article class="adyen-receipt" style="background:{meta["paper"]};">'
            f'<div class="receipt-zig-top" aria-hidden="true"></div>'
            f'<span class="receipt-cat-tag" style="background:{meta["stamp_bg"]}; color:{meta["stamp_fg"]}; border-color:{meta["stamp_bg"]};">'
            f'{html.escape(meta["code"])}</span>'
            f'<div class="receipt-model-title">{html.escape(res["model_name"])}</div>'
            f'<div class="receipt-model-sub">RECEIPT #{idx:02d} &middot; LATENCY {res["latency_ms"]:.1f} MS</div>'
            f'<hr class="receipt-rule"/>'
            f'<div class="receipt-big-stat">'
            f'<div class="receipt-big-label">CONFIDENCE SCORE</div>'
            f'<div class="receipt-big-num">{conf_pct:.1f}%</div>'
            f'</div>'
            f'<hr class="receipt-rule"/>'
            f'<div style="display:flex; flex-direction:column; gap:3px;">{"".join(kv_rows)}</div>'
            f'<hr class="receipt-rule"/>'
            f'<div style="font-size:0.78rem; color:#102435; line-height:1.45;">{html.escape(meta["summary"])}</div>'
            f'<div class="receipt-barcode" aria-hidden="true"></div>'
            f'<div class="receipt-footer-meta"><span>EDUASK AUDIT</span><span>PRINTED {now_str}</span></div>'
            f'<div class="receipt-zig-bottom" aria-hidden="true"></div>'
            f'</article>'
        )
    render_html(f'<div class="receipt-grid">{"".join(receipts)}</div>')


def render_coaching_panel(rubric: Dict[str, Any], show_grid: bool = True) -> None:
    """MCVE Circular Gauge + Warm Sand sharp-bordered audit boxes."""
    score = max(0, min(100, int(rubric["score"])))
    if score >= 80:
        ring_color, fg_color = "#00D16A", "#00D16A"
    elif score >= 55:
        ring_color, fg_color = "#FFC200", "#FFC200"
    else:
        ring_color, fg_color = "#F73F01", "#F73F01"
    deg = round(score * 3.6, 1)

    render_html(
        f'<div class="adyen-panel gauge-panel">'
        f'<div class="gauge-ring-wrap" role="progressbar" aria-label="Skor MCVE" aria-valuenow="{score}" aria-valuemin="0" aria-valuemax="100" '
        f'style="background:conic-gradient({ring_color} {deg}deg, rgba(255,255,255,0.12) {deg}deg);">'
        f'<div class="gauge-ring-inner">'
        f'<span style="font-size:1.25rem; color:{fg_color}; line-height:1;">{score}</span>'
        f'<span style="font-family:IBM Plex Mono,monospace; font-size:0.62rem; color:rgba(255,255,255,0.6);">/100</span>'
        f'</div>'
        f'</div>'
        f'<div style="flex:1; min-width:200px;">'
        f'<div class="adyen-kpi-lbl">MCVE QUESTION QUALITY RECEIPT</div>'
        f'<div style="font-family:Plus Jakarta Sans,sans-serif; font-size:1.12rem; font-weight:700; color:#FFFFFF; margin:3px 0 4px 0;">{html.escape(rubric["tier"])}</div>'
        f'<div style="font-family:IBM Plex Mono,monospace; font-size:0.76rem; color:rgba(255,255,255,0.75);">'
        f'PASSED {rubric["passed_count"]}/{rubric["total_checks"]} CHECKS &middot; {rubric["word_count"]} WORDS &middot; {rubric["tag_count"]} TAGS'
        f'</div>'
        f'</div>'
        f'</div>'
    )

    if not show_grid:
        return

    tiles = []
    for chk in rubric["checks"]:
        pill_cls = "pill-pass" if chk["passed"] else "pill-warn"
        pill_txt = f"PASS · {chk['points']}/{chk['max_points']}" if chk["passed"] else f"FIX · {chk['points']}/{chk['max_points']}"
        tiles.append(
            f'<article class="coach-card">'
            f'<div class="coach-head"><span class="coach-title">{html.escape(chk["criterion"])}</span>'
            f'<span class="status-pill {pill_cls}">{pill_txt}</span></div>'
            f'<div style="font-size:0.81rem; color:#303E4B; line-height:1.48;">{html.escape(chk["advice"])}</div>'
            f'</article>'
        )
    render_html(f'<div class="coach-grid">{"".join(tiles)}</div>')


def render_live_telemetry_chips(title: str, body: str, tags: str) -> None:
    rubric = evaluate_question_rubric(title, body, tags)
    code_ok = rubric["checks"][1]["passed"]
    err_ok = rubric["checks"][2]["passed"]
    chips = [
        (f"WORDS {rubric['word_count']}", "tel-chip-ok" if rubric["word_count"] >= 25 else "tel-chip-warn"),
        (f"TAGS {rubric['tag_count']}", "tel-chip-ok" if 1 <= rubric["tag_count"] <= 5 else "tel-chip-warn"),
        ("CODE OK" if code_ok else "NO CODE", "tel-chip-ok" if code_ok else "tel-chip-warn"),
        ("ERROR TRACE OK" if err_ok else "NO ERROR TRACE", "tel-chip-ok" if err_ok else "tel-chip-warn"),
        (f"MCVE {rubric['score']}/100", "tel-chip-ok" if rubric["score"] >= 80 else "tel-chip-warn"),
    ]
    chips_html = "".join(f'<span class="tel-chip {cls}">{html.escape(txt)}</span>' for txt, cls in chips)
    render_html(f'<div class="telemetry-strip">{chips_html}</div>')


# ============================================================================
# ADYEN BFCM /REPORT STYLE PLOTLY CHARTS (#5fce75, #ffffff, #B9D6DA on #001222)
# ============================================================================
def make_probability_chart(results: List[Dict[str, Any]]) -> go.Figure:
    fig = go.Figure()
    for res in results:
        probs = [res["probabilities"][c] * 100 for c in LABEL_LIST]
        is_bilstm = "Bi-LSTM" in res["model_name"]
        marker_cfg = (
            dict(color=CHART_COLORS["bilstm"], pattern=dict(shape="/", fgcolor="#001222", solidity=0.35))
            if is_bilstm
            else dict(color=CHART_COLORS["distilbert"])
        )
        fig.add_trace(
            go.Bar(
                name=res["model_name"],
                x=LABEL_LIST,
                y=probs,
                text=[f"{p:.1f}%" for p in probs],
                textposition="outside",
                textfont=dict(family="IBM Plex Mono, monospace", size=11, color="#FFFFFF"),
                marker=marker_cfg,
            )
        )
    fig.update_layout(
        **PLOTLY_ADYEN_LAYOUT,
        barmode="group",
        title=dict(text="CLASS PROBABILITY LEDGER (%)", font=dict(family="IBM Plex Mono, monospace", size=12, color="#FFFFFF")),
        yaxis=dict(title="Probability (%)", range=[0, 118]),
        xaxis=dict(title="Quality Class"),
        height=280,
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1, font=dict(size=11)),
    )
    return style_adyen_axes(fig)


def make_lime_bar_chart(features: List[Dict[str, Any]], title: str) -> go.Figure:
    ordered = list(reversed(features))
    words = [f["word"] for f in ordered]
    weights = [f["weight"] for f in ordered]
    colors = ["#2DFD96" if w >= 0 else "#F73F01" for w in weights]
    patterns = ["" if w >= 0 else "/" for w in weights]
    fig = go.Figure(
        go.Bar(
            x=weights,
            y=words,
            orientation="h",
            marker=dict(color=colors, pattern=dict(shape=patterns, fgcolor="#001222", solidity=0.28)),
            text=[f"{w:+.3f}" for w in weights],
            textposition="outside",
            textfont=dict(family="IBM Plex Mono, monospace", size=11, color="#FFFFFF"),
        )
    )
    fig.add_vline(x=0, line_width=1.2, line_color="rgba(255,255,255,0.45)")
    fig.update_layout(
        **PLOTLY_ADYEN_LAYOUT,
        title=dict(text=title.upper(), font=dict(family="IBM Plex Mono, monospace", size=12, color="#FFFFFF")),
        xaxis_title="LIME Weight (+ Mint Support / - Red Hatched Oppose)",
        yaxis_title="",
        height=315,
    )
    fig.update_xaxes(gridcolor="rgba(255,255,255,0.11)", zeroline=False, tickfont=dict(color="rgba(255,255,255,0.72)", family="IBM Plex Mono, monospace", size=10))
    fig.update_yaxes(showgrid=False, tickfont=dict(color="#FFFFFF", family="IBM Plex Mono, monospace", size=11))
    return fig


def make_ring_chart(label: str, value_pct: float, color: str, subtitle: str) -> go.Figure:
    rem = max(0.0, 100.0 - value_pct)
    fig = go.Figure(
        go.Pie(
            values=[value_pct, rem],
            labels=[label, "Gap"],
            hole=0.78,
            sort=False,
            direction="clockwise",
            marker=dict(colors=[color, "#1A2B3B"], line=dict(color="#001222", width=2)),
            textinfo="none",
            hovertemplate=f"<b>{label}</b>: {value_pct:.2f}%<extra></extra>",
        )
    )
    fig.update_layout(
        paper_bgcolor="#001222",
        plot_bgcolor="#001222",
        showlegend=False,
        height=210,
        margin=dict(l=8, r=8, t=30, b=8),
        title=dict(text=label, x=0.5, font=dict(family="IBM Plex Mono, monospace", size=11, color="rgba(255,255,255,0.82)")),
        annotations=[
            dict(
                text=f"<b>{value_pct:.2f}%</b><br><span style='font-size:10px;color:#B9D6DA'>{subtitle}</span>",
                x=0.5,
                y=0.5,
                showarrow=False,
                font=dict(family="IBM Plex Mono, monospace", size=16, color=color),
            )
        ],
    )
    return fig


def make_bipartite_sankey(matrix: List[List[int]], model_label: str) -> go.Figure:
    node_labels = [
        "TRUE · LQ_CLOSE", "TRUE · LQ_EDIT", "TRUE · HQ",
        f"PRED · LQ_CLOSE ({model_label})", f"PRED · LQ_EDIT ({model_label})", f"PRED · HQ ({model_label})",
    ]
    node_colors = ["#F73F01", "#FFC200", "#00D16A", "#F73F01", "#FFC200", "#00D16A"]
    link_palette = {
        0: "rgba(247, 63, 1, 0.40)",
        1: "rgba(255, 194, 0, 0.38)",
        2: "rgba(0, 209, 106, 0.42)",
    }
    sources, targets, values, colors = [], [], [], []
    for r_idx in range(3):
        for c_idx in range(3):
            v = int(matrix[r_idx][c_idx])
            if v > 0:
                sources.append(r_idx)
                targets.append(3 + c_idx)
                values.append(v)
                colors.append(link_palette[r_idx] if r_idx == c_idx else "rgba(185, 214, 218, 0.18)")

    fig = go.Figure(
        go.Sankey(
            arrangement="snap",
            node=dict(pad=18, thickness=18, line=dict(color="#001222", width=1), label=node_labels, color=node_colors),
            link=dict(source=sources, target=targets, value=values, color=colors, hovertemplate="%{source.label} → %{target.label}<br><b>%{value:,} questions</b><extra></extra>"),
        )
    )
    fig.update_layout(
        paper_bgcolor="#001222",
        plot_bgcolor="#001222",
        font=dict(family="IBM Plex Mono, monospace", size=11, color="#FFFFFF"),
        title=dict(text=f"BIPARTITE STATE FLOW · 15,000 TEST QUESTIONS ({model_label.upper()})", font=dict(size=12, color="#FFFFFF")),
        margin=dict(l=14, r=14, t=46, b=16),
        height=370,
    )
    return fig


def make_fleet_cloud_scatter(df_p: pd.DataFrame, focus_mode: bool) -> go.Figure:
    fig = go.Figure()
    state_cfg = [
        ("HQ", "HQ · VERIFIED", "#2DFD96", "circle"),
        ("LQ_EDIT", "LQ_EDIT · EDIT", "#F7F0AF", "diamond"),
        ("LQ_CLOSE", "LQ_CLOSE · RISK", "#F73F01", "x"),
    ]
    for lbl, name, col, sym in state_cfg:
        sub = df_p[df_p["True_Label"] == lbl]
        is_faded = focus_mode and (lbl == "HQ")
        fig.add_trace(
            go.Scatter(
                x=sub["BiLSTM_Conf"] * 100,
                y=sub["DistilBERT_Conf"] * 100,
                mode="markers",
                name=f"{name} ({len(sub)})" + (" [FADED ⌘H]" if is_faded else ""),
                marker=dict(
                    symbol=sym,
                    size=6 if is_faded else 8,
                    color="#1A2B3B" if is_faded else col,
                    opacity=0.16 if is_faded else 0.84,
                    line=dict(width=0.5, color="#001222"),
                ),
                customdata=sub[["Id", "Title", "BiLSTM_Pred", "DistilBERT_Pred"]].values,
                hovertemplate=(
                    "<b>#%{customdata[0]}</b> · TRUE: " + lbl + "<br>"
                    "%{customdata[1]}<br>"
                    "Bi-LSTM: %{customdata[2]} (%{x:.1f}%) | DistilBERT: %{customdata[3]} (%{y:.1f}%)<extra></extra>"
                ),
            )
        )
    fig.add_shape(type="line", x0=30, y0=30, x1=100, y1=100, line=dict(color="rgba(255,255,255,0.22)", width=1, dash="dot"))
    fig.update_layout(
        **PLOTLY_ADYEN_LAYOUT,
        title=dict(
            text="QUESTION CLOUD (1,000 TEST SAMPLES)" + (" · ⌘H FOCUS ACTIVE" if focus_mode else ""),
            font=dict(family="IBM Plex Mono, monospace", size=12, color="#FFFFFF"),
        ),
        xaxis=dict(title="Bi-LSTM Confidence (%)", range=[30, 102]),
        yaxis=dict(title="DistilBERT Confidence (%)", range=[30, 102]),
        height=390,
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1, font=dict(size=11)),
    )
    return style_adyen_axes(fig)


# ============================================================================
# VIEW 01: EXPLORE (LIVE THERMAL RECEIPT LAB + WARM SAND EDITORIAL BAND)
# ============================================================================
def page_explore(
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

    render_html(
        '<section class="adyen-hero-band">'
        '<h1 class="adyen-pixel-display">WE HAVE THE <span>RECEIPTS.</span></h1>'
        '<p class="adyen-hero-lead">Uji pertanyaan pemrograman pelajar secara langsung dengan perbandingan '
        '<strong>Bi-LSTM + Attention</strong> dan <strong>Fine-Tuned DistilBERT</strong> — setiap diagnosis kualitas '
        'dan penjelasan kata <strong>LIME</strong> dicetak seketika sebagai <em>Live Quality Receipt</em>.</p>'
        '</section>'
    )

    render_marquee([
        "60,000 STACK OVERFLOW QUESTIONS",
        "0% AUGMENTATION",
        "BI-LSTM + ATTENTION VS DISTILBERT",
        "EXPLAINABLE AI: LIME",
        "ANTI-LEAKAGE HTML+MD CLEANER",
        "UAP MACHINE LEARNING UMM",
    ])

    render_pixel_kpis([
        ("DISTILBERT ACCURACY", f"{dt['accuracy']*100:.2f}%", f"+{(dt['accuracy']-bi['accuracy'])*100:.2f}% di atas Bi-LSTM ({bi['accuracy']*100:.2f}%)", "#00D16A"),
        ("HQ ROC-AUC SCORE", "96.68%", "DistilBERT HQ F1 87.51% · Macro OvR 90.45%", "#2DFD96"),
        ("BI-LSTM CPU SPEED", f"{bi['cpu_latency_ms']}MS", f"11.9× lebih cepat dari DistilBERT ({dt['cpu_latency_ms']} ms)", "#B9D6DA"),
        ("MCNEMAR TEST", "X2 108.1", "p < 0.001 pada 15,000 hold-out Test Set", "#F7F0AF"),
    ])

    render_section_head(
        "Cetak Live Quality Receipt & LIME Attribution",
        "PILIH FILTER CONTOH UJI ATAU KETIK PERTANYAAN PEMROGRAMAN ANDA",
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
                st.toast(f"Sample '{item['short_label']}' dimuat ke editor.")
                st.rerun()
    with p_cols[4]:
        if st.button("CLEAR", key="btn_reset_editor", type="secondary", use_container_width=True):
            st.session_state["input_title"] = ""
            st.session_state["input_tags"] = ""
            st.session_state["input_body"] = ""
            st.session_state["preset_hint"] = ""
            st.session_state["last_lab_result"] = None
            st.rerun()

    if st.session_state.get("preset_hint"):
        render_html(
            f'<div class="adyen-callout"><strong style="color:#FFFFFF;">RECEIPT NOTE:</strong> {html.escape(st.session_state["preset_hint"])}</div>'
        )

    if st.session_state["input_title"] or st.session_state["input_body"]:
        render_live_telemetry_chips(
            st.session_state["input_title"],
            st.session_state["input_body"],
            st.session_state["input_tags"],
        )

    col_left, col_right = st.columns([1.05, 1.05], gap="large")

    with col_left:
        with st.form("adyen_receipt_form", clear_on_submit=False):
            title_in = st.text_input(
                "Judul Pertanyaan (Title) *",
                value=st.session_state["input_title"],
                placeholder="Contoh: KeyError when merging two Pandas DataFrames on datetime column",
            )
            tags_in = st.text_input(
                "Tag Pemrograman (Tags)",
                value=st.session_state["input_tags"],
                placeholder="python, pandas, dataframe",
            )
            body_in = st.text_area(
                "Isi Pertanyaan, Kode & Traceback Error (Body) *",
                value=st.session_state["input_body"],
                height=190,
                placeholder="Sertakan potongan kode minimal (MCVE), traceback error, dan langkah pemecahan yang sudah dicoba...",
            )
            model_choice = st.radio(
                "Model Target Evaluasi",
                options=[
                    "Bandingkan Keduanya (Bi-LSTM vs DistilBERT)",
                    "Bi-LSTM + Attention (17.8 ms CPU)",
                    "DistilBERT (Fine-Tuned)",
                ],
                horizontal=False,
            )
            enable_lime = st.checkbox("Cetak LIME Token Attribution Receipt", value=True)
            submitted = st.form_submit_button("PRINT QUALITY RECEIPT & LIME", type="primary", use_container_width=True)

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
                with st.status("Printing Live Quality Receipt & Computing LIME...", expanded=True) as status_box:
                    st.write("1. Unified HTML + Markdown Anti-Leakage Normalization...")
                    combined_clean = build_combined_text(title_in, body_in, tags_in)

                    if run_bilstm and bilstm is not None:
                        st.write("2. Running Bi-LSTM + Masked Self-Attention...")
                        res_bi = bilstm.predict_single(title_in, body_in, tags_in)
                        results.append(res_bi)
                        if enable_lime:
                            st.write(f"   Computing LIME Bi-LSTM ({lime_num_samples_bilstm} perturbations)...")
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
                            st.write("3. DistilBERT live belum terpasang (metrik & LIME Colab tetap lengkap di View 02–04).")
                        else:
                            st.write("3. Running Fine-Tuned DistilBERT...")
                            res_dt = distilbert.predict_single(title_in, body_in, tags_in)
                            results.append(res_dt)
                            if enable_lime:
                                st.write(f"   Computing LIME DistilBERT ({lime_num_samples_bert} perturbations)...")
                                lime_outputs["DistilBERT (Fine-Tuned)"] = explain_with_lime(
                                    combined_clean,
                                    distilbert.predict_proba,
                                    res_dt["predicted_id"],
                                    num_features=lime_num_features,
                                    num_samples=lime_num_samples_bert,
                                )

                    st.write("4. Evaluating MCVE Educational Rubric...")
                    rubric = evaluate_question_rubric(title_in, body_in, tags_in)
                    status_box.update(label="Receipt printed · Hasil klasifikasi & LIME siap.", state="complete", expanded=False)

            if results:
                hist_entry = {"Title": title_in[:56] + ("..." if len(title_in) > 56 else ""), "Tags": tags_in or "-"}
                for r in results:
                    short_key = "Bi-LSTM" if "Bi-LSTM" in r["model_name"] else "DistilBERT"
                    hist_entry[short_key] = f"{r['predicted_label']} ({r['confidence']*100:.1f}%)"
                hist_entry["MCVE"] = f"{rubric['score']}/100"
                st.session_state["analysis_history"].insert(0, hist_entry)
                st.session_state["analysis_history"] = st.session_state["analysis_history"][:12]
                st.toast(f"Receipt tercetak: {results[0]['predicted_label']} · MCVE {rubric['score']}/100")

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
            # Preview Glacier Ice-Blue Receipt showing how thermal receipts work!
            render_html(
                '<article class="adyen-receipt" style="background:#B9D6DA;">'
                '<div class="receipt-zig-top" aria-hidden="true"></div>'
                '<span class="receipt-cat-tag" style="background:#001222; color:#B9D6DA;">READY TO PRINT</span>'
                '<div class="receipt-model-title">Live Quality Audit Receipt</div>'
                '<div class="receipt-model-sub">BI-LSTM VS DISTILBERT &middot; EXPLAINABLE AI LIME</div>'
                '<hr class="receipt-rule"/>'
                '<div class="receipt-kv-row"><span><span class="receipt-rank-dot">1</span>PAPER #2DFD96</span><strong>HQ · VERIFIED</strong></div>'
                '<div class="receipt-kv-row"><span><span class="receipt-rank-dot">2</span>PAPER #F7F0AF</span><strong>LQ_EDIT · EDIT</strong></div>'
                '<div class="receipt-kv-row"><span><span class="receipt-rank-dot">3</span>PAPER #F0FAFA</span><strong>LQ_CLOSE · RISK</strong></div>'
                '<hr class="receipt-rule"/>'
                '<div style="font-size:0.80rem; color:#102435; line-height:1.48;">'
                'Pilih salah satu filter contoh di atas (mis. <strong>LQ_CLOSE · LIST</strong>) lalu tekan '
                '<strong>PRINT QUALITY RECEIPT &amp; LIME</strong> untuk mencetak struk hasil klasifikasi beserta sorotan kata LIME.</div>'
                '<div class="receipt-barcode" aria-hidden="true"></div>'
                '<div class="receipt-footer-meta"><span>EDUASK STUDIO</span><span>60K CORPUS</span></div>'
                '<div class="receipt-zig-bottom" aria-hidden="true"></div>'
                '</article>'
            )
            if st.session_state["input_title"] or st.session_state["input_body"]:
                preview_rubric = evaluate_question_rubric(
                    st.session_state["input_title"],
                    st.session_state["input_body"],
                    st.session_state["input_tags"],
                )
                render_coaching_panel(preview_rubric, show_grid=False)
        elif saved.get("error"):
            render_html(
                '<div class="error-alert-box" role="alert"><strong>INPUT KOSONG:</strong> '
                'Isi minimal <strong>Judul</strong> atau <strong>Isi Pertanyaan</strong>, atau klik salah satu preset di atas.</div>'
            )
        else:
            if saved.get("distilbert_missing"):
                render_html(
                    '<div class="adyen-callout" style="border-left-color:#FFC200;"><strong style="color:#FFC200;">DISTILBERT LIVE OFFLINE:</strong> '
                    'Mount <code>uap_distilbert_model.zip</code> atau isi Hugging Face Repo ID di sidebar. '
                    'Seluruh metrik &amp; galeri LIME DistilBERT Colab tetap lengkap di <strong>02 · Report</strong> &amp; <strong>04 · Traces</strong>.</div>'
                )
            res_list = saved["results"]
            if len(res_list) == 2:
                if res_list[0]["predicted_label"] == res_list[1]["predicted_label"]:
                    lbl = res_list[0]["predicted_label"]
                    render_html(
                        f'<div class="adyen-callout" style="border-left-color:#00D16A;">'
                        f'<strong style="color:#2DFD96;">CONSENSUS:</strong> Kedua model sepakat mencetak <strong>{lbl}</strong> ({QUALITY_META[lbl]["short_id"]}).</div>'
                    )
                else:
                    render_html(
                        f'<div class="adyen-callout" style="border-left-color:#FFC200;">'
                        f'<strong style="color:#F7F0AF;">MODEL DRIFT:</strong> Bi-LSTM <strong>{res_list[0]["predicted_label"]}</strong> vs DistilBERT <strong>{res_list[1]["predicted_label"]}</strong>.</div>'
                    )

            if res_list:
                render_thermal_receipts(res_list)
                st.plotly_chart(make_probability_chart(res_list), use_container_width=True)

                top_pred = res_list[0]["predicted_label"]
                if top_pred in ("LQ_CLOSE", "LQ_EDIT"):
                    render_html(
                        '<div class="adyen-callout" style="border-left-color:#FFC200;">'
                        '<strong style="color:#F7F0AF;">REPRINT SIMULATOR:</strong> Terapkan perbaikan berbasis MCVE '
                        '(kode minimal + traceback ValueError + konteks jelas) untuk mencetak ulang pertanyaan ini menjadi <strong style="color:#2DFD96;">HQ · VERIFIED</strong>.</div>'
                    )
                    if st.button("REPRINT DRAFT → VERSI HQ (MCVE 100/100)", key="btn_apply_hq_rev", type="secondary", use_container_width=True):
                        st.session_state["input_title"] = HQ_REVISION_DEMO["title"]
                        st.session_state["input_tags"] = HQ_REVISION_DEMO["tags"]
                        st.session_state["input_body"] = HQ_REVISION_DEMO["body"]
                        st.session_state["preset_hint"] = HQ_REVISION_DEMO["hint"]
                        st.session_state["last_lab_result"] = None
                        st.toast("Draft revisi HQ dimuat! Klik 'PRINT QUALITY RECEIPT & LIME' untuk melihat struk HQ.")
                        st.rerun()

    if saved and not saved.get("error") and saved.get("results"):
        t_lime, t_mcve, t_prep = st.tabs([
            "LIME TOKEN RECEIPT",
            "MCVE AUDIT RUBRIC (0–100)",
            "PREPROCESSED TEXT & FEEDBACK",
        ])
        with t_lime:
            lime_outs = saved["lime_outputs"]
            if saved["enable_lime"] and lime_outs:
                st.caption("Highlight Mint (#2DFD96) garis solid = mendukung kelas prediksi · Garis putus-putus merah (#CE3401) = melemahkan prediksi")
                lime_cols = st.columns(len(lime_outs))
                for col, (m_name, lime_res) in zip(lime_cols, lime_outs.items()):
                    with col:
                        st.markdown(f"**{m_name}** · Target `{lime_res['target_label']}`")
                        render_html(render_highlighted_text_html(saved["combined_clean"], lime_res["features"]))
                        st.plotly_chart(
                            make_lime_bar_chart(lime_res["features"], f"Top-{len(lime_res['features'])} LIME Weights ({m_name})"),
                            use_container_width=True,
                        )
                        st.markdown(summarize_lime_educationally(lime_res["target_label"], lime_res["features"]))
            else:
                st.info("LIME dinonaktifkan. Centang 'Cetak LIME Token Attribution Receipt' lalu evaluasi ulang.")

        with t_mcve:
            render_coaching_panel(saved["rubric"], show_grid=True)

        with t_prep:
            st.markdown("**Teks Terpadu Hasil Unified HTML + Markdown Cleaning (Input Eksak ke Model):**")
            st.code(saved["combined_clean"], language="text")
            st.markdown("---")
            st.markdown("**Umpan Balik Evaluasi:** Apakah diagnosis struk & sorotan LIME ini membantu?")
            fb1, fb2, fb3 = st.columns([1, 1, 2])
            with fb1:
                if st.button("ACCURATE / HELPFUL", key="fb_yes", type="secondary", use_container_width=True):
                    st.session_state["feedback_stats"]["helpful"] += 1
                    st.toast("Umpan balik positif dicatat.")
            with fb2:
                if st.button("NEEDS REVISION", key="fb_no", type="secondary", use_container_width=True):
                    st.session_state["feedback_stats"]["needs_work"] += 1
                    st.toast("Masukan perbaikan dicatat.")
            with fb3:
                fb = st.session_state["feedback_stats"]
                st.caption(f"Sesi ini: {fb['helpful']} membantu · {fb['needs_work']} masukan perbaikan")

    # Signature Alternating Warm Sand Editorial Band (#f6f5f4 — exact Adyen /report insight cards!)
    render_html(
        '<section class="adyen-sand-band" aria-label="Temuan Utama Eksperimen 60k">'
        '<div class="sand-header">'
        '<h2 class="sand-title">KEY INSIGHTS · 60,000 QUESTIONS</h2>'
        '<span class="sand-sub">EDITORIAL REPORT SUMMARY · ZERO AUGMENTATION</span>'
        '</div>'
        '<div class="sand-insight-grid">'
        '<article class="sand-box">'
        '<div class="sand-box-top"><span class="sand-index-sq">1</span><span class="sand-metric-pixel" style="color:#007F41;">96.68%</span></div>'
        '<div class="sand-box-title">Deteksi Pertanyaan Berkualitas Tinggi (HQ) Sangat Tajam</div>'
        '<div class="sand-box-desc">Fine-Tuned DistilBERT mencapai ROC-AUC 96.68% dan Recall 88.32% pada kelas HQ, membuktikan kemampuan identifikasi pertanyaan siap-jawab komunitas.</div>'
        '</article>'
        '<article class="sand-box">'
        '<div class="sand-box-top"><span class="sand-index-sq">2</span><span class="sand-metric-pixel" style="color:#007F41;">+1,782</span></div>'
        '<div class="sand-box-title">Keunggulan Kontekstual WordPiece Atas Bi-LSTM (p &lt; 0.001)</div>'
        '<div class="sand-box-desc">Uji McNemar (&chi;&sup2; = 108.14) membuktikan DistilBERT memperbaiki 1,782 kesalahan Bi-LSTM terutama pada jargon teknis dan library baru (OOV).</div>'
        '</article>'
        '<article class="sand-box">'
        '<div class="sand-box-top"><span class="sand-index-sq">3</span><span class="sand-metric-pixel" style="color:#001222;">11.9X</span></div>'
        '<div class="sand-box-title">Trade-Off Kecepatan CPU &amp; Ukuran Model Bi-LSTM</div>'
        '<div class="sand-box-desc">Bi-LSTM + Attention hanya 20.67 MB dan berjalan 17.79 ms di CPU (11.9&times; lebih cepat dari DistilBERT 212 ms), ideal untuk pre-screening real-time di kelas.</div>'
        '</article>'
        '<article class="sand-box">'
        '<div class="sand-box-top"><span class="sand-index-sq">4</span><span class="sand-metric-pixel" style="color:#CE3401;">100%→4%</span></div>'
        '<div class="sand-box-title">Mitigasi Kebocoran Format HTML vs Markdown</div>'
        '<div class="sand-box-desc">Audit menemukan 100% HQ &amp; LQ_CLOSE berformat HTML vs 8.05% LQ_EDIT; Unified Cleaning menurunkannya ke 4.32%–4.75% agar model belajar semantik secara jujur.</div>'
        '</article>'
        '</div>'
        '</section>'
    )

    with st.expander(f"RECEIPT LOG SESI INI ({len(st.session_state['analysis_history'])} RECEIPTS) & BATCH CSV EVALUATOR"):
        if st.session_state["analysis_history"]:
            st.dataframe(pd.DataFrame(st.session_state["analysis_history"]), use_container_width=True, hide_index=True)
        else:
            st.caption("Belum ada struk tercetak pada sesi ini.")
        st.markdown("---")
        st.markdown("**Batch CSV Evaluator (maks. 200 baris — kolom `Title`, `Body`, opsional `Tags`)**")
        uploaded_csv = st.file_uploader("Upload CSV pertanyaan pelajar", type=["csv"])
        if uploaded_csv is not None:
            batch_df = pd.read_csv(uploaded_csv)
            if "Title" not in batch_df.columns or "Body" not in batch_df.columns:
                render_html(
                    '<div class="error-alert-box" role="alert"><strong>SCHEMA ERROR:</strong> '
                    'File CSV wajib memuat kolom <code>Title</code> dan <code>Body</code>.</div>'
                )
            else:
                batch_df = batch_df.head(200).copy()
                if "Tags" not in batch_df.columns:
                    batch_df["Tags"] = ""
                if st.button("RUN BATCH RECEIPT EVALUATION", type="primary"):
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
                    st.toast(f"Batch selesai ({len(batch_df)} pertanyaan).")
                    st.download_button(
                        "DOWNLOAD BATCH RECEIPTS (.CSV)",
                        data=batch_df.to_csv(index=False).encode("utf-8"),
                        file_name="hasil_klasifikasi_pertanyaan_pelajar.csv",
                        mime="text/csv",
                    )


# ============================================================================
# VIEW 02: REPORT (BENCHMARK, RINGS, CURVES & CPU BURST SIMULATOR)
# ============================================================================
def page_report(artifacts: Dict[str, Any]) -> None:
    render_html(
        '<section class="adyen-hero-band">'
        '<h1 class="adyen-pixel-display">MODEL BENCHMARK <span>REPORT.</span></h1>'
        '<p class="adyen-hero-lead">Evaluasi resmi pada <strong>15.000 data hold-out Test Set</strong> Stack Overflow: '
        'Bi-LSTM + Masked Self-Attention dibandingkan langsung dengan Fine-Tuned DistilBERT.</p>'
        '</section>'
    )
    render_marquee(["HOW THEY PERFORMED", "15,000 HOLD-OUT TEST SET", "MCNEMAR P < 0.001", "CPU LATENCY TRADE-OFF"])

    res = artifacts["results"]
    if not res:
        st.error("File `artifacts/metrics/results_summary.json` tidak ditemukan.")
        return

    bi, dt, cmp = res["bilstm"], res["distilbert"], res["comparison"]
    speedup = dt["cpu_latency_ms"] / max(bi["cpu_latency_ms"], 0.01)

    r1, r2, r3, r4 = st.columns(4)
    with r1:
        st.plotly_chart(make_ring_chart("DISTILBERT HQ AUC", dt["roc_auc_per_class"]["HQ"] * 100, "#00D16A", "CLASS HQ"), use_container_width=True)
    with r2:
        st.plotly_chart(make_ring_chart("DISTILBERT MACRO AUC", dt["roc_auc_macro"] * 100, "#5FCE75", "OVR 3-CLASS"), use_container_width=True)
    with r3:
        st.plotly_chart(make_ring_chart("DISTILBERT ACCURACY", dt["accuracy"] * 100, "#FFFFFF", "+3.80% GAIN"), use_container_width=True)
    with r4:
        st.plotly_chart(make_ring_chart("BI-LSTM ACCURACY", bi["accuracy"] * 100, "#B9D6DA", "17.8 MS CPU"), use_container_width=True)

    tab1, tab2, tab3, tab4 = st.tabs([
        "METRICS & F1 BREAKDOWN",
        "LEARNING CURVES",
        "MCNEMAR & CPU SIMULATOR",
        "300 DPI REPORT CHARTS",
    ])

    bi_marker = dict(color="#B9D6DA", pattern=dict(shape="/", fgcolor="#001222", solidity=0.35))
    dt_marker = dict(color="#5FCE75")

    with tab1:
        c1, c2 = st.columns(2)
        with c1:
            overall_metrics = ["Accuracy", "Macro-F1", "Precision", "Recall", "ROC-AUC"]
            bi_vals = [bi["accuracy"]*100, bi["f1_macro"]*100, bi["precision_macro"]*100, bi["recall_macro"]*100, bi["roc_auc_macro"]*100]
            dt_vals = [dt["accuracy"]*100, dt["f1_macro"]*100, dt["precision_macro"]*100, dt["recall_macro"]*100, dt["roc_auc_macro"]*100]
            fig_ov = go.Figure()
            fig_ov.add_trace(go.Bar(name="Bi-LSTM (Ice Hatched)", x=overall_metrics, y=bi_vals, text=[f"{v:.2f}%" for v in bi_vals], textposition="outside", textfont=dict(family="IBM Plex Mono,monospace", size=10, color="#B9D6DA"), marker=bi_marker))
            fig_ov.add_trace(go.Bar(name="DistilBERT (Adyen Green)", x=overall_metrics, y=dt_vals, text=[f"{v:.2f}%" for v in dt_vals], textposition="outside", textfont=dict(family="IBM Plex Mono,monospace", size=10, color="#FFFFFF"), marker=dt_marker))
            fig_ov.update_layout(**PLOTLY_ADYEN_LAYOUT, barmode="group", title=dict(text="OVERALL METRICS (15,000 TEST SET)", font=dict(family="IBM Plex Mono,monospace", size=12, color="#FFFFFF")), yaxis=dict(title="Score (%)", range=[0, 114]), height=350, legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1))
            st.plotly_chart(style_adyen_axes(fig_ov), use_container_width=True)

        with c2:
            bi_cls = [bi["classification_report"][c]["f1-score"] * 100 for c in LABEL_LIST]
            dt_cls = [dt["classification_report"][c]["f1-score"] * 100 for c in LABEL_LIST]
            fig_cls = go.Figure()
            fig_cls.add_trace(go.Bar(name="Bi-LSTM (Ice Hatched)", x=LABEL_LIST, y=bi_cls, text=[f"{v:.2f}%" for v in bi_cls], textposition="outside", textfont=dict(family="IBM Plex Mono,monospace", size=10, color="#B9D6DA"), marker=bi_marker))
            fig_cls.add_trace(go.Bar(name="DistilBERT (Adyen Green)", x=LABEL_LIST, y=dt_cls, text=[f"{v:.2f}%" for v in dt_cls], textposition="outside", textfont=dict(family="IBM Plex Mono,monospace", size=10, color="#FFFFFF"), marker=dt_marker))
            fig_cls.update_layout(**PLOTLY_ADYEN_LAYOUT, barmode="group", title=dict(text="PER-CLASS F1-SCORE", font=dict(family="IBM Plex Mono,monospace", size=12, color="#FFFFFF")), yaxis=dict(title="F1-Score (%)", range=[0, 114]), height=350, legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1))
            st.plotly_chart(style_adyen_axes(fig_cls), use_container_width=True)

        summary_table = pd.DataFrame([
            {
                "Model": "Bi-LSTM + Attention", "Accuracy": f"{bi['accuracy']*100:.2f}%", "Macro-F1": f"{bi['f1_macro']*100:.2f}%",
                "Precision": f"{bi['precision_macro']*100:.2f}%", "Recall": f"{bi['recall_macro']*100:.2f}%", "ROC-AUC": f"{bi['roc_auc_macro']*100:.2f}%",
                "Params": f"{bi['num_parameters']:,}", "Size": f"{bi['model_size_mb']} MB", "T4 Train": f"{bi['train_time_sec']/60:.1f} m", "CPU Latency": f"{bi['cpu_latency_ms']} ms",
            },
            {
                "Model": "DistilBERT (Fine-Tuned)", "Accuracy": f"{dt['accuracy']*100:.2f}%", "Macro-F1": f"{dt['f1_macro']*100:.2f}%",
                "Precision": f"{dt['precision_macro']*100:.2f}%", "Recall": f"{dt['recall_macro']*100:.2f}%", "ROC-AUC": f"{dt['roc_auc_macro']*100:.2f}%",
                "Params": f"{dt['num_parameters']:,}", "Size": f"{dt['model_size_mb']} MB", "T4 Train": f"{dt['train_time_sec']/60:.1f} m", "CPU Latency": f"{dt['cpu_latency_ms']} ms",
            },
        ])
        st.dataframe(summary_table, use_container_width=True, hide_index=True)

    with tab2:
        hist_bi, hist_dt = artifacts["bilstm_history"], artifacts["distilbert_history"]
        if hist_bi and hist_dt:
            metric_view = st.radio("Metric Curve:", options=["Macro-F1 (%)", "Cross-Entropy Loss"], horizontal=True)
            df_bi, df_dt = pd.DataFrame(hist_bi), pd.DataFrame(hist_dt)
            y_tr_col, y_va_col, mult, y_title = (
                ("train_f1_macro", "val_f1_macro", 100.0, "Macro-F1 (%)")
                if metric_view == "Macro-F1 (%)"
                else ("train_loss", "val_loss", 1.0, "Loss")
            )
            lc1, lc2 = st.columns(2)
            with lc1:
                fig_l1 = go.Figure()
                fig_l1.add_trace(go.Scatter(x=df_bi["epoch"], y=df_bi[y_tr_col]*mult, mode="lines+markers", name="Train", marker=dict(symbol="circle", size=6), line=dict(color="#FFFFFF", width=2)))
                fig_l1.add_trace(go.Scatter(x=df_bi["epoch"], y=df_bi[y_va_col]*mult, mode="lines+markers", name="Val", marker=dict(symbol="diamond", size=7), line=dict(color="#B9D6DA", width=2, dash="dash")))
                fig_l1.update_layout(**PLOTLY_ADYEN_LAYOUT, title=dict(text=f"BI-LSTM · {y_title.upper()} (BEST EPOCH 7)", font=dict(family="IBM Plex Mono,monospace", size=12, color="#FFFFFF")), xaxis_title="Epoch", yaxis_title=y_title, height=330)
                st.plotly_chart(style_adyen_axes(fig_l1), use_container_width=True)
            with lc2:
                fig_l2 = go.Figure()
                fig_l2.add_trace(go.Scatter(x=df_dt["epoch"], y=df_dt[y_tr_col]*mult, mode="lines+markers", name="Train", marker=dict(symbol="circle", size=6), line=dict(color="#FFFFFF", width=2)))
                fig_l2.add_trace(go.Scatter(x=df_dt["epoch"], y=df_dt[y_va_col]*mult, mode="lines+markers", name="Val", marker=dict(symbol="diamond", size=7), line=dict(color="#5FCE75", width=2.2)))
                fig_l2.update_layout(**PLOTLY_ADYEN_LAYOUT, title=dict(text=f"DISTILBERT · {y_title.upper()} (BEST EPOCH 3)", font=dict(family="IBM Plex Mono,monospace", size=12, color="#FFFFFF")), xaxis_title="Epoch", yaxis_title=y_title, xaxis=dict(dtick=1), height=330)
                st.plotly_chart(style_adyen_axes(fig_l2), use_container_width=True)

    with tab3:
        cont = cmp["contingency"]
        mc1, mc2 = st.columns([1.1, 1.0])
        with mc1:
            st.markdown(
                f"""
                **Statistik Signifikansi & Trade-Off Model:**
                - **Accuracy Gain:** DistilBERT unggul **+3.80% Accuracy** (`75.34%` vs `71.54%`), **+3.45% Macro-F1** (`75.23%` vs `71.78%`), dan **+2.36% ROC-AUC** (`90.45%` vs `88.09%`).
                - **Uji McNemar:** $\\chi^2 = {cmp['mcnemar_test']['chi2_statistic']:.2f}$, $p < 0.001$. Agreement rate **{cmp['prediction_agreement_rate']*100:.2f}%**; DistilBERT memperbaiki **{cont['distilbert_only_correct']:,}** kesalahan Bi-LSTM (vs {cont['bilstm_only_correct']:,} sebaliknya).
                - **Efisiensi Deployment:** Bi-LSTM **{speedup:.1f}× lebih cepat di CPU** (`17.79 ms` vs `212.0 ms`) dan **6.2× lebih ringan** (`20.67 MB` vs `128.40 MB`).
                """
            )
        with mc2:
            vals_c = [cont["both_correct"], cont["distilbert_only_correct"], cont["bilstm_only_correct"], cont["both_wrong"]]
            fig_cont = go.Figure(go.Bar(
                x=["Both Correct", "DistilBERT Only", "Bi-LSTM Only", "Both Wrong"],
                y=vals_c,
                marker=dict(
                    color=["#2DFD96", "#5FCE75", "#F7F0AF", "#F73F01"],
                    pattern=dict(shape=["", "", "/", "x"], fgcolor="#001222", solidity=0.25),
                ),
                text=[f"{v:,}" for v in vals_c],
                textposition="outside",
                textfont=dict(family="IBM Plex Mono,monospace", size=11, color="#FFFFFF"),
            ))
            fig_cont.update_layout(**PLOTLY_ADYEN_LAYOUT, title=dict(text="PREDICTION AGREEMENT (15,000 TEST SET)", font=dict(family="IBM Plex Mono,monospace", size=12, color="#FFFFFF")), yaxis=dict(title="Questions", range=[0, max(vals_c)*1.18]), height=310)
            st.plotly_chart(style_adyen_axes(fig_cont), use_container_width=True)

        st.markdown("---")
        st.markdown("**CPU Burst Throughput Simulator (Simulasi Beban Kelas Real-Time):**")
        n_q = st.slider("Simulasikan jumlah pertanyaan pelajar dinilai serentak di CPU:", 10, 1000, 120, step=10)
        bi_sec = (n_q * bi["cpu_latency_ms"]) / 1000.0
        dt_sec = (n_q * dt["cpu_latency_ms"]) / 1000.0
        render_pixel_kpis([
            (f"BI-LSTM ({n_q} Q)", f"{bi_sec:.2f}S", f"{bi['cpu_latency_ms']} ms/soal · {bi['model_size_mb']} MB", "#2DFD96"),
            (f"DISTILBERT ({n_q} Q)", f"{dt_sec:.2f}S", f"{dt['cpu_latency_ms']} ms/soal · Akurasi tertinggi", "#FFFFFF"),
            ("TIME SAVED", f"{dt_sec - bi_sec:.2f}S", f"Bi-LSTM {speedup:.1f}× lebih cepat pada beban CPU", "#F7F0AF"),
        ])

    with tab4:
        for fname, caption in [
            ("05_confusion_matrices_comparison.png", "Confusion Matrix Side-by-Side (15,000 Hold-Out Test Set)"),
            ("06_roc_curves_comparison.png", "ROC-AUC Multi-Class Curves (One-vs-Rest)"),
            ("04_training_curves_comparison.png", "Training vs Validation Loss & Macro-F1 Curves"),
            ("07_model_benchmark_comparison.png", "Model Benchmark & Per-Class F1 Summary"),
        ]:
            fpath = FIGURES_DIR / fname
            if fpath.exists():
                st.image(str(fpath), caption=caption, use_container_width=True)


# ============================================================================
# VIEW 03: CORPUS (60K CLOUD, ANTI-LEAKAGE AUDIT & TAG LEADERBOARD)
# ============================================================================
def page_corpus(artifacts: Dict[str, Any], focus_mode: bool) -> None:
    render_html(
        '<section class="adyen-hero-band">'
        '<h1 class="adyen-pixel-display">60,000 QUESTIONS <span>AUDITED.</span></h1>'
        '<p class="adyen-hero-lead">Eksplorasi korpus <strong>60k Stack Overflow Questions with Quality Rating</strong> '
        'lengkap dengan <em>Anti-Leakage Audit</em>, Question Cloud interaktif, dan papan peringkat tag pemrograman.</p>'
        '</section>'
    )
    render_marquee(["WHAT THEY ASKED", "20K HQ · 20K LQ_EDIT · 20K LQ_CLOSE", "ANTI-LEAKAGE HTML AUDIT", "MAX_LEN 256 TOKENS"])

    eda = artifacts["eda"]
    if not eda:
        st.error("File `artifacts/metrics/eda_stats.json` tidak ditemukan.")
        return

    render_pixel_kpis([
        ("TOTAL CORPUS", f"{eda['total_rows']:,}", "Lolos syarat min. 50.000 data · 0% augmentasi", "#00D16A"),
        ("TRAIN / VAL / TEST", "40.5K/15K", "40,500 Train · 4,500 Val · 15,000 Test", "#FFFFFF"),
        ("CLASS RATIO", "1:1:1", "Seimbang sempurna 20k HQ / 20k EDIT / 20k CLOSE", "#B9D6DA"),
        ("MEDIAN LENGTH", f"{int(eda['overall_word_count_percentiles']['p50'])} WDS", f"P90 = {int(eda['overall_word_count_percentiles']['p90'])} kata · MAX_LEN = 256", "#F7F0AF"),
    ])

    t1, t2, t3, t4 = st.tabs([
        "QUESTION CLOUD (1,000 TEST)",
        "ANTI-LEAKAGE HTML AUDIT",
        "TAG LEADERBOARD & LENGTH",
        "300 DPI EDA CHARTS",
    ])

    with t1:
        df_p = artifacts["pred_sample_df"]
        if df_p is not None:
            st.plotly_chart(make_fleet_cloud_scatter(df_p, focus_mode=focus_mode), use_container_width=True)
            fc1, fc2, fc3 = st.columns([1.4, 1.3, 1.0])
            with fc1:
                search_kw = st.text_input("Cari kata kunci judul atau tag:", placeholder="python, pandas, sql, react...")
            with fc2:
                default_cls = ["LQ_EDIT", "LQ_CLOSE"] if focus_mode else LABEL_LIST
                filter_cls = st.multiselect("Filter True Label:", LABEL_LIST, default=default_cls)
            with fc3:
                render_html('<div style="height:26px;"></div>')
                only_disagree = st.checkbox("Hanya kasus Model Drift", value=False)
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
                name="Sebelum Cleaning (Risk)", x=LABEL_LIST, y=before_y,
                text=[f"{v:.1f}%" for v in before_y], textposition="outside",
                textfont=dict(family="IBM Plex Mono,monospace", size=11, color="#F7F0AF"),
                marker=dict(color="#F73F01", pattern=dict(shape="/", fgcolor="#001222", solidity=0.28)),
            ))
            fig_leak.add_trace(go.Bar(
                name="Sesudah Unified Cleaning", x=LABEL_LIST, y=after_y,
                text=[f"{v:.2f}%" for v in after_y], textposition="outside",
                textfont=dict(family="IBM Plex Mono,monospace", size=11, color="#2DFD96"),
                marker=dict(color="#00D16A"),
            ))
            fig_leak.update_layout(**PLOTLY_ADYEN_LAYOUT, barmode="group", title=dict(text="HTML MARKUP LEAKAGE AUDIT: BEFORE VS AFTER", font=dict(family="IBM Plex Mono,monospace", size=12, color="#FFFFFF")), yaxis=dict(title="% Baris Mengandung HTML", range=[0, 118]), height=355, legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1))
            st.plotly_chart(style_adyen_axes(fig_leak), use_container_width=True)
        with a2:
            st.markdown(
                """
                **Temuan Kritis Audit Anti-Leakage**

                - **Sebelum Cleaning:** `100.0%` pertanyaan **`HQ`** dan **`LQ_CLOSE`** tersimpan sebagai HTML (`<p>`, `<pre><code>`), sedangkan **`LQ_EDIT`** hanya `8.05%` (mayoritas Markdown mentah).
                - **Risiko:** Tanpa normalisasi simetris, model akan menebak `LQ_EDIT` hanya dari ketiadaan tag `<p>` (*shortcut learning*).
                - **Solusi:** Pipeline *Unified HTML + Markdown Cleaning* menghapus tag markup Stack Overflow sebelum `html.unescape()`, menjaga sintaks kode (`std::vector<int>`), dan menurunkan deteksi HTML ke `4.32%–4.75%`.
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
                textfont=dict(family="IBM Plex Mono,monospace", size=10, color="#FFFFFF"),
                marker_color="#5FCE75",
            ))
            fig_tags.update_layout(**PLOTLY_ADYEN_LAYOUT, title=dict(text=f"TOP {top_n} PROGRAMMING TAGS (60K CORPUS)", font=dict(family="IBM Plex Mono,monospace", size=12, color="#FFFFFF")), xaxis_title="Frequency", yaxis_title="", height=max(320, top_n * 25))
            fig_tags.update_xaxes(gridcolor="rgba(255,255,255,0.11)", range=[0, max(tags_df["count"]) * 1.18], tickfont=dict(color="rgba(255,255,255,0.72)", family="IBM Plex Mono,monospace"))
            fig_tags.update_yaxes(showgrid=False, tickfont=dict(color="#FFFFFF", family="IBM Plex Mono,monospace"))
            st.plotly_chart(fig_tags, use_container_width=True)
        with c2:
            wc_rows = [
                {"Kelas": c, "Mean": eda["word_count_stats"][c]["mean"], "Median": int(eda["word_count_stats"][c]["median"]), "P90": eda["word_count_stats"][c]["p90"], "Max": eda["word_count_stats"][c]["max"]}
                for c in LABEL_LIST
            ]
            st.markdown("**Statistik Panjang Pertanyaan per Kelas (Kata)**")
            st.dataframe(pd.DataFrame(wc_rows), use_container_width=True, hide_index=True)
            render_html(
                '<div class="adyen-callout"><strong style="color:#2DFD96;">INSIGHT EDUKASI:</strong> '
                'Pertanyaan <strong>HQ</strong> memiliki median <strong>111 kata</strong> (vs <code>LQ_EDIT</code> 91 kata dan <code>LQ_CLOSE</code> 81 kata), '
                'menunjukkan pelajar yang menyertakan kode &amp; error menghasilkan kualitas jauh lebih tinggi.</div>'
            )

    with t4:
        for fname, caption in [
            ("01_eda_class_distribution.png", "Class Distribution & 60k Stratified Split"),
            ("02_eda_html_leakage_audit.png", "Anti-Leakage HTML vs Markdown Audit"),
            ("03_eda_text_length_and_tags.png", "Text Length Distribution & Top 15 Tags"),
        ]:
            fpath = FIGURES_DIR / fname
            if fpath.exists():
                st.image(str(fpath), caption=caption, use_container_width=True)


# ============================================================================
# VIEW 04: TRACES (BIPARTITE SANKEY + LIME RECEIPT GALLERY + ERROR CARDS)
# ============================================================================
def page_traces(artifacts: Dict[str, Any], focus_mode: bool) -> None:
    render_html(
        '<section class="adyen-hero-band">'
        '<h1 class="adyen-pixel-display">EXPLAINABLE AI <span>TRACES.</span></h1>'
        '<p class="adyen-hero-lead">Aliran transisi prediksi <strong>Bipartite Flow</strong> pada 15.000 data uji, '
        'perbandingan struk sorotan kata <strong>LIME</strong> <em>side-by-side</em>, dan studi kasus error analysis.</p>'
        '</section>'
    )
    render_marquee(["BIPARTITE FLOW 15,000", "LIME SIDE-BY-SIDE RECEIPTS", "ERROR ANALYSIS", "DISTILBERT RESCUES BI-LSTM"])

    res = artifacts["results"]
    lime_samples = artifacts["lime_samples"]
    error_samples = artifacts["error_samples"]

    t1, t2, t3, t4 = st.tabs([
        "BIPARTITE FLOW (15,000)",
        "LIME SIDE-BY-SIDE RECEIPTS",
        "ERROR ANALYSIS CARDS",
        "300 DPI LIME SUMMARY",
    ])

    with t1:
        if res:
            model_sel = st.radio(
                "Pilih Model untuk Aliran Transisi:",
                options=["DistilBERT (Fine-Tuned)", "Bi-LSTM + Attention"],
                horizontal=True,
            )
            cm = res["distilbert"]["confusion_matrix"] if "DistilBERT" in model_sel else res["bilstm"]["confusion_matrix"]
            st.plotly_chart(make_bipartite_sankey(cm, model_sel), use_container_width=True)
            cm_df = pd.DataFrame(cm, index=[f"TRUE · {c}" for c in LABEL_LIST], columns=[f"PRED · {c}" for c in LABEL_LIST])
            st.caption("Tabel kontingensi eksak (15.000 hold-out Test Set):")
            st.dataframe(cm_df, use_container_width=True)

    with t2:
        if lime_samples:
            sc1, sc2 = st.columns([2.5, 1.0])
            with sc1:
                role_labels = {
                    f"0{i+1} · {s['role'].replace('_', ' ').upper()} — {s['title'][:64]}": s
                    for i, s in enumerate(lime_samples)
                }
                chosen_key = st.selectbox("Pilih Kasus Uji LIME (3 konsensus + 3 DistilBERT rescue):", options=list(role_labels.keys()))
            with sc2:
                top_k_view = st.slider("Top-K Kata:", 5, 10, 10)

            sample = role_labels[chosen_key]
            render_html(
                f'<div class="adyen-panel">'
                f'<div style="font-family:IBM Plex Mono,monospace; font-size:0.74rem; color:rgba(255,255,255,0.7); margin-bottom:5px;">'
                f'SO_ID <strong style="color:#FFFFFF;">#{sample["id"]}</strong> &middot; TRUE: '
                f'<strong style="color:{QUALITY_META[sample["true_label"]]["color"]};">{sample["true_label"]}</strong> &middot; '
                f'TAGS: <code>{html.escape(sample["tags"])}</code></div>'
                f'<div style="font-size:1.10rem; font-weight:700; color:#FFFFFF; margin-bottom:5px;">{html.escape(sample["title"])}</div>'
                f'<div style="font-size:0.84rem; color:rgba(255,255,255,0.82); line-height:1.5;">{html.escape(sample["body"][:460])}{"..." if len(sample["body"]) > 460 else ""}</div>'
                f'</div>'
            )

            lc1, lc2 = st.columns(2)
            for col, m_key, m_title in [(lc1, "bilstm", "Bi-LSTM + Attention"), (lc2, "distilbert", "DistilBERT (Fine-Tuned)")]:
                m_data = sample[m_key]
                pred_lbl = m_data["predicted_label"]
                conf = m_data["probabilities"][pred_lbl] * 100
                correct = pred_lbl == sample["true_label"]
                pill_cls = "pill-pass" if correct else "pill-fail"
                pill_txt = "MATCH" if correct else "MISS"
                feats = m_data["top_features_for_predicted"][:top_k_view]
                with col:
                    render_html(
                        f'<div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:7px;">'
                        f'<span style="font-family:IBM Plex Mono,monospace; font-weight:600; font-size:0.82rem; color:#FFFFFF;">{m_title} &middot; <code>{pred_lbl}</code> ({conf:.1f}%)</span>'
                        f'<span class="status-pill {pill_cls}">{pill_txt}</span></div>'
                    )
                    render_html(render_highlighted_text_html(sample["combined_text"], feats))
                    st.plotly_chart(make_lime_bar_chart(feats, f"Top-{len(feats)} LIME ({m_title})"), use_container_width=True)

    with t3:
        if error_samples:
            cat_map = {
                "distilbert_fixes_bilstm": "DistilBERT Memperbaiki Bi-LSTM",
                "bilstm_fixes_distilbert": "Bi-LSTM Memperbaiki DistilBERT",
                "both_misclassified": "Kasus Ambigu (Keduanya Keliru)",
            }
            chosen_cat = st.radio("Kategori Error Analysis:", options=list(cat_map.keys()), format_func=lambda k: cat_map[k], horizontal=True)
            cards = []
            for err in [e for e in error_samples if e["category"] == chosen_cat]:
                true_c = QUALITY_META[err["true_label"]]["color"]
                dim_cls = " case-card-dim" if (focus_mode and err["true_label"] == "HQ" and err["category"] != "both_misclassified") else ""
                cards.append(
                    f'<article class="case-card{dim_cls}" style="border-top-color:{true_c};">'
                    f'<div style="font-size:0.92rem; font-weight:700; color:#001222; line-height:1.35;">#{err["id"]} — {html.escape(err["title"])}</div>'
                    f'<div style="font-family:IBM Plex Mono,monospace; font-size:0.72rem; color:#102435;">TRUE: <strong>{err["true_label"]}</strong> &middot; '
                    f'Bi-LSTM: {err["bilstm_pred"]} ({err["bilstm_conf"]*100:.1f}%) &middot; '
                    f'DistilBERT: {err["distilbert_pred"]} ({err["distilbert_conf"]*100:.1f}%)</div>'
                    f'<div style="font-family:IBM Plex Mono,monospace; font-size:0.70rem; color:#5C6874;">Tags: {html.escape(err["tags"])}</div>'
                    f'<div style="font-size:0.81rem; color:#303E4B; line-height:1.48; overflow-wrap:anywhere;">{html.escape(err["body_excerpt"])}...</div>'
                    f'</article>'
                )
            render_html(f'<div class="case-grid">{"".join(cards)}</div>')

    with t4:
        fpath = FIGURES_DIR / "08_lime_bilstm_vs_distilbert.png"
        if fpath.exists():
            st.image(str(fpath), caption="Perbandingan Kontribusi Kata LIME: Bi-LSTM vs DistilBERT", use_container_width=True)


# ============================================================================
# VIEW 05: ABOUT (MODEL SPEC RECEIPTS, UAP COMPLIANCE & DEFENSE Q&A)
# ============================================================================
def page_about() -> None:
    render_html(
        '<section class="adyen-hero-band">'
        '<h1 class="adyen-pixel-display">SYSTEM SPEC &amp; <span>UAP AUDIT.</span></h1>'
        '<p class="adyen-hero-lead">Dokumentasi arsitektur dua model deep learning, checklist kepatuhan modul UAP, '
        'dan simulasi tanya-jawab presentasi.</p>'
        '</section>'
    )

    t1, t2, t3 = st.tabs([
        "MODEL ARCHITECTURE RECEIPTS",
        "UAP COMPLIANCE MATRIX",
        "ASSISTANT DEFENSE Q&A",
    ])

    with t1:
        render_html(
            '<div class="receipt-grid">'
            '<article class="adyen-receipt" style="background:#B9D6DA;">'
            '<div class="receipt-zig-top" aria-hidden="true"></div>'
            '<span class="receipt-cat-tag" style="background:#001222; color:#B9D6DA;">MODEL 01 · RECURRENT DL</span>'
            '<div class="receipt-model-title">Bi-LSTM + Masked Self-Attention</div>'
            '<div class="receipt-model-sub">PYTORCH · FROM SCRATCH · 5.24M PARAMS</div>'
            '<hr class="receipt-rule"/>'
            '<div class="receipt-kv-row"><span>ACCURACY (TEST 15K)</span><strong>71.54%</strong></div>'
            '<div class="receipt-kv-row"><span>MACRO F1 / ROC-AUC</span><strong>71.78% / 88.09%</strong></div>'
            '<div class="receipt-kv-row"><span>MODEL FOOTPRINT</span><strong>20.67 MB</strong></div>'
            '<div class="receipt-kv-row"><span>CPU INFERENCE</span><strong>17.79 MS</strong></div>'
            '<hr class="receipt-rule"/>'
            '<div style="font-size:0.79rem; color:#102435; line-height:1.5;">'
            'Embedding (35k Train-only vocab) &rarr; SpatialDropout1D &rarr; 2-Layer Packed Bi-LSTM (128&times;2) '
            '&rarr; Masked Additive Attention + Global Max Pool (512-d) &rarr; LayerNorm &rarr; GELU.</div>'
            '<div class="receipt-barcode" aria-hidden="true"></div>'
            '<div class="receipt-zig-bottom" aria-hidden="true"></div>'
            '</article>'
            '<article class="adyen-receipt" style="background:#2DFD96;">'
            '<div class="receipt-zig-top" aria-hidden="true"></div>'
            '<span class="receipt-cat-tag" style="background:#001222; color:#2DFD96;">MODEL 02 · TRANSFORMER (BEST)</span>'
            '<div class="receipt-model-title">Fine-Tuned DistilBERT</div>'
            '<div class="receipt-model-sub">DISTILBERT-BASE-UNCASED · 66.96M PARAMS</div>'
            '<hr class="receipt-rule"/>'
            '<div class="receipt-kv-row"><span>ACCURACY (TEST 15K)</span><strong>75.34% (+3.80%)</strong></div>'
            '<div class="receipt-kv-row"><span>MACRO F1 / ROC-AUC</span><strong>75.23% / 90.45%</strong></div>'
            '<div class="receipt-kv-row"><span>HQ CLASS ROC-AUC</span><strong>96.68% (F1 87.51%)</strong></div>'
            '<div class="receipt-kv-row"><span>FP16 SAFETENSORS</span><strong>128.40 MB</strong></div>'
            '<hr class="receipt-rule"/>'
            '<div style="font-size:0.79rem; color:#102435; line-height:1.5;">'
            '6 Transformer Encoder layers, 12 attention heads, WordPiece subword tokenizer, Dynamic Batch Padding, '
            'AdamW + Cosine Warmup 10%, Label Smoothing 0.05.</div>'
            '<div class="receipt-barcode" aria-hidden="true"></div>'
            '<div class="receipt-zig-bottom" aria-hidden="true"></div>'
            '</article>'
            '</div>'
        )

    with t2:
        checklist_df = pd.DataFrame([
            {"Kriteria Modul UAP": "Dataset Teks (min. 50.000 baris)", "Implementasi Proyek": "60.000 pertanyaan Stack Overflow (45k train + 15k valid) — 0% augmentasi", "Status": "PASS"},
            {"Kriteria Modul UAP": "Minimal 2 Model Deep Learning", "Implementasi Proyek": "Bi-LSTM + Masked Self-Attention vs Fine-Tuned DistilBERT", "Status": "PASS"},
            {"Kriteria Modul UAP": "Evaluasi & Statistik Lengkap", "Implementasi Proyek": "Accuracy, Macro/Weighted F1, Precision, Recall, ROC-AUC, Confusion Matrix, McNemar Test, CPU Latency", "Status": "PASS"},
            {"Kriteria Modul UAP": "Creative Web AI + XAI (LIME)", "Implementasi Proyek": "Adyen BFCM Live Receipt UI + Live LIME + Reprint HQ Simulator + Bipartite Flow + Batch CSV", "Status": "PASS"},
            {"Kriteria Modul UAP": "Accuracy Improvement & Anti-Leakage", "Implementasi Proyek": "Unified HTML+MD Cleaner, OneCycleLR, Cosine Warmup, Label Smoothing, Dynamic Padding", "Status": "PASS"},
            {"Kriteria Modul UAP": "Dokumentasi, PDM & GitHub", "Implementasi Proyek": "README.md 5 bagian wajib, pyproject.toml (PDM), requirements.txt, Live Streamlit Cloud", "Status": "PASS"},
        ])
        st.dataframe(checklist_df, use_container_width=True, hide_index=True)

    with t3:
        qa_items = [
            (
                "01 · Mengapa akurasi tidak 95%+ seperti notebook Kaggle biasa?",
                "Karena kami melakukan **Audit Anti-Leakage**. Di data mentah Kaggle, 100% `HQ` dan `LQ_CLOSE` mengandung tag HTML (`<p>`), sedangkan `LQ_EDIT` hanya 8.05% (Markdown). Tanpa normalisasi simetris, model melakukan *shortcut learning* yang gagal saat pelajar mengetik teks polos di web. Akurasi `75.34%` (DistilBERT) dan ROC-AUC `90.45%` adalah skor jujur berbasis semantik bahasa."
            ),
            (
                "02 · Mengapa DistilBERT unggul signifikan atas Bi-LSTM (+3.80% Acc, +3.45% Macro-F1)?",
                "Bi-LSTM mempelajari embedding dari nol (terbatas 35k vocab Train Set) sehingga lemah pada istilah library/error baru (*OOV*). DistilBERT membawa representasi kontekstual pretraining + subword WordPiece sehingga langsung memahami istilah seperti `React Native`, `ImportError`, dan operator teknis (McNemar $\\chi^2 = 108.14, p < 0.001$)."
            ),
            (
                "03 · Mengapa tumpang tindih terbesar ada di batas LQ_EDIT dan LQ_CLOSE?",
                "Keduanya sama-sama pertanyaan **berkualitas rendah**; pembeda apakah disunting (`LQ_EDIT`) atau ditutup (`LQ_CLOSE`) sebagian bergantung pada dinamika moderator pasca-posting. Sementara pemisahan pertanyaan **HQ** sangat tinggi (DistilBERT Recall **88.32%**, F1 **87.51%**, ROC-AUC **96.68%**)."
            ),
            (
                "04 · Bagaimana LIME bekerja dan manfaatnya bagi pelajar?",
                "LIME (*Local Interpretable Model-agnostic Explanations*) membuat ratusan perturbasi teks (menghapus kata acak), mengukur perubahan probabilitas model, lalu melatih regresi linear lokal untuk bobot tiap kata. Pelajar langsung melihat kata teknis spesifik (`Pandas`, `read_html`, `ValueError`) menaikkan skor `HQ`, sementara kata ambigu/memohon menurunkan skor."
            ),
        ]
        for q, ans in qa_items:
            with st.expander(q):
                st.markdown(ans)


# ============================================================================
# MAIN ROUTER (ADYEN BFCM APP SHELL)
# ============================================================================
def main() -> None:
    if "active_view" not in st.session_state:
        st.session_state["active_view"] = "explore"

    artifacts = load_all_artifacts()
    bilstm = get_bilstm_predictor()

    with st.sidebar:
        render_html(
            '<div class="sb-brand">'
            '<span class="adyen-wordmark">eduask</span>'
            '<span class="adyen-boxed-tag">LIVE RECEIPTS</span>'
            '</div>'
        )

        render_html('<div class="sb-section-tag">NAVIGATION</div>')
        for view_key, view_label in ADYEN_VIEWS:
            btn_type = "primary" if st.session_state["active_view"] == view_key else "secondary"
            if st.button(view_label, key=f"sb_nav_{view_key}", type=btn_type, use_container_width=True):
                st.session_state["active_view"] = view_key
                st.rerun()

        render_html('<div class="sb-section-tag">FOCUS FILTER (⌘H)</div>')
        focus_mode = st.toggle(
            "Isolasi Kasus Bermasalah",
            value=False,
            help="Memudarkan node HQ pada Question Cloud & Error Cards agar fokus ke LQ_EDIT, LQ_CLOSE, dan Model Drift.",
        )

        render_html('<div class="sb-section-tag">MODEL STATUS</div>')
        bi_dot = "live-dot-green" if bilstm is not None else "live-dot-red"
        bi_txt = "LIVE · 20.7MB" if bilstm is not None else "OFFLINE"
        render_html(
            f'<div class="sb-node-card"><span><span class="{bi_dot}" style="margin-right:7px;"></span>BI-LSTM</span><span style="color:rgba(255,255,255,0.68);">{bi_txt}</span></div>'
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
            src_label = "LOCAL" if Path(distilbert_src).exists() else "HF HUB"
            dt_dot, dt_txt = "live-dot-green", f"LIVE · {src_label}"
        else:
            dt_dot, dt_txt = "live-dot-red", "REPORT ONLY"
        render_html(
            f'<div class="sb-node-card"><span><span class="{dt_dot}" style="margin-right:7px;"></span>DISTILBERT</span><span style="color:rgba(255,255,255,0.68);">{dt_txt}</span></div>'
        )
        if distilbert is None and st.session_state.get("distilbert_load_error"):
            st.caption(f"Err: {st.session_state['distilbert_load_error'][:95]}")

        render_html('<div class="sb-section-tag">LIME RECEIPT CONFIG</div>')
        lime_num_features = st.slider("Top-K Tokens", min_value=5, max_value=15, value=10)
        lime_num_samples_bilstm = st.slider("Bi-LSTM Perturbations", min_value=60, max_value=300, value=150, step=30)
        lime_num_samples_bert = st.slider("DistilBERT Perturbations", min_value=40, max_value=200, value=80, step=20)

    active = st.session_state["active_view"]
    render_topbar(active, bilstm_ok=bilstm is not None, distilbert_ok=distilbert is not None, focus_mode=focus_mode)

    if active == "explore":
        page_explore(
            artifacts=artifacts,
            bilstm=bilstm,
            distilbert=distilbert,
            lime_num_features=lime_num_features,
            lime_num_samples_bilstm=lime_num_samples_bilstm,
            lime_num_samples_bert=lime_num_samples_bert,
        )
    elif active == "report":
        page_report(artifacts)
    elif active == "corpus":
        page_corpus(artifacts, focus_mode=focus_mode)
    elif active == "bipartite":
        page_traces(artifacts, focus_mode=focus_mode)
    else:
        page_about()


if __name__ == "__main__":
    main()
