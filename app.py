"""
EduAsk Observability Console — Dark Fleet Management UI for Programming Question Quality AI.

Synthesizes:
- Reference Architecture: AI Agent Fleet Management Observability Dashboard UI (George Railean, Dribbble #27915114)
  * Dark matte surfaces with color spent strictly on state (Healthy/HQ, Held/LQ_EDIT, Blocked/LQ_CLOSE)
  * 5 Linked Fleet Views: Console & Live Trace, Fleet Rings & Benchmark, Corpus Cloud & Leakage,
    Bipartite & LIME Traces, System Spec & UAP Audit
  * Ranked Root-Cause Grouping + Focus Mode (⌘H) isolating problematic questions
- /ui-ux-pro-max Design System (Dark Mode OLED App Shell, Fira Code + Fira Sans, WCAG 2.2 AA/AAA,
  colorblind-safe shapes/patterns, st.html() native rendering).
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


def render_html(markup: str) -> None:
    """Render HTML/CSS via st.html() so Streamlit 1.65+ never falls back to raw text."""
    if hasattr(st, "html"):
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
# PAGE CONFIG & DARK OBSERVABILITY SHELL
# ============================================================================
st.set_page_config(
    page_title="EduAsk // Observability — Bi-LSTM vs DistilBERT + LIME Console",
    page_icon=None,
    layout="wide",
    initial_sidebar_state="expanded",
)
render_html(CUSTOM_CSS)

PLOTLY_DARK_LAYOUT = dict(
    font=dict(family="Fira Sans, sans-serif", color="#E2E8F0", size=12),
    paper_bgcolor="#131926",
    plot_bgcolor="#131926",
    margin=dict(l=22, r=22, t=46, b=34),
    hoverlabel=dict(bgcolor="#0E131D", bordercolor="#38BDF8", font=dict(family="Fira Code, monospace", color="#F8FAFC", size=12)),
)

OBS_VIEWS = [
    ("console", "01 · Console & Live Trace"),
    ("rings", "02 · Rings & Benchmark"),
    ("cloud", "03 · Corpus Cloud & Audit"),
    ("bipartite", "04 · Bipartite & LIME"),
    ("spec", "05 · System Spec & UAP"),
]
VIEW_TITLE_MAP = dict(OBS_VIEWS)

# Crisp vector icons (DOMPurify-safe data URI)
ICON_FLEET = svg_img_tag(
    '<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#38BDF8" stroke-width="2" '
    'stroke-linecap="round" stroke-linejoin="round">'
    '<circle cx="12" cy="12" r="3"/><circle cx="19" cy="5" r="2"/><circle cx="5" cy="19" r="2"/><circle cx="19" cy="19" r="2"/><circle cx="5" cy="5" r="2"/>'
    '<path d="M14.2 9.8 17.5 6.5M6.5 17.5l3.3-3.3M14.2 14.2l3.3 3.3M6.5 6.5l3.3 3.3"/></svg>',
    size=18,
)
ICON_SIGNAL_GREEN = svg_img_tag(
    '<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#4ADE80" stroke-width="2" '
    'stroke-linecap="round" stroke-linejoin="round"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"/></svg>',
    size=16,
)
ICON_SIGNAL_BLUE = svg_img_tag(
    '<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#38BDF8" stroke-width="2" '
    'stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="4"/></svg>',
    size=16,
)
ICON_SIGNAL_AMBER = svg_img_tag(
    '<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#FBBF24" stroke-width="2" '
    'stroke-linecap="round" stroke-linejoin="round"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg>',
    size=16,
)
ICON_SIGNAL_SLATE = svg_img_tag(
    '<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#94A3B8" stroke-width="2" '
    'stroke-linecap="round" stroke-linejoin="round"><path d="M12 20V10"/><path d="M18 20V4"/><path d="M6 20v-4"/></svg>',
    size=16,
)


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
# REUSABLE DARK OBSERVABILITY UI COMPONENTS
# ============================================================================
def style_dark_axes(fig: go.Figure) -> go.Figure:
    fig.update_xaxes(showgrid=False, linecolor="#232D42", tickfont=dict(color="#94A3B8", family="Fira Code, monospace", size=11))
    fig.update_yaxes(gridcolor="#1E293B", zerolinecolor="#334155", tickfont=dict(color="#94A3B8", family="Fira Code, monospace", size=11))
    return fig


def render_topbar(active_key: str, bilstm_ok: bool, distilbert_ok: bool, focus_mode: bool) -> None:
    view_name = VIEW_TITLE_MAP.get(active_key, active_key)
    if bilstm_ok and distilbert_ok:
        fleet_txt = "2/2 MODELS LIVE"
    elif bilstm_ok:
        fleet_txt = "BI-LSTM LIVE · 17.8ms"
    else:
        fleet_txt = "TELEMETRY MODE"

    focus_pill = (
        '<span class="obs-pill obs-pill-focus">⌘H FOCUS: PROBLEMATIC ONLY</span>'
        if focus_mode
        else '<span class="obs-pill">⌘H ALL STATES</span>'
    )
    render_html(
        f'<nav class="obs-topbar" aria-label="Observability Command Bar">'
        f'<div class="obs-crumb"><span>eduask-fleet</span><span>/</span><strong>{html.escape(view_name)}</strong></div>'
        f'<div class="obs-top-right">'
        f'{focus_pill}'
        f'<span class="obs-pill">60,000 CORPUS · 0% AUG</span>'
        f'<span class="obs-pill obs-pill-healthy"><span class="pulse-dot" aria-hidden="true"></span><span>{html.escape(fleet_txt)}</span></span>'
        f'</div>'
        f'</nav>'
    )


def render_section_head(title: str, subtitle: str = "") -> None:
    sub_html = f"<span>{html.escape(subtitle)}</span>" if subtitle else ""
    render_html(f'<div class="obs-section-head"><h2>{html.escape(title)}</h2>{sub_html}</div>')


def render_obs_kpis(items: List[Tuple[str, str, str, str]]) -> None:
    """items: (label, value, subtext, tone) where tone in {'healthy','signal','held','slate'}."""
    icon_map = {
        "healthy": ICON_SIGNAL_GREEN,
        "signal": ICON_SIGNAL_BLUE,
        "held": ICON_SIGNAL_AMBER,
        "slate": ICON_SIGNAL_SLATE,
    }
    val_color = {
        "healthy": "#4ADE80",
        "signal": "#38BDF8",
        "held": "#FBBF24",
        "slate": "#F8FAFC",
    }
    cards = []
    for label, value, sub, tone in items:
        ic = icon_map.get(tone, ICON_SIGNAL_SLATE)
        vc = val_color.get(tone, "#F8FAFC")
        cards.append(
            f'<article class="obs-kpi-card">'
            f'<div class="obs-kpi-head"><span class="obs-kpi-lbl">{html.escape(label)}</span>{ic}</div>'
            f'<div class="obs-kpi-val" style="color:{vc};">{html.escape(value)}</div>'
            f'<div class="obs-kpi-sub">{html.escape(sub)}</div>'
            f'</article>'
        )
    render_html(f'<div class="obs-kpi-grid">{"".join(cards)}</div>')


def render_root_cause_groups(rows: List[Tuple[str, str, float, str, str]]) -> None:
    """Railean-style ranked root-cause list collapsing fleet issues into actionable groups."""
    bar_colors = {
        "blocked": "#EF4444",
        "held": "#F59E0B",
        "healthy": "#22C55E",
        "signal": "#38BDF8",
    }
    html_rows = []
    for name, desc, pct, metric_txt, tone in rows:
        b_col = bar_colors.get(tone, "#38BDF8")
        html_rows.append(
            f'<div class="rc-row rc-row-{tone}">'
            f'<div><div class="rc-name">{html.escape(name)}</div><div class="rc-desc">{html.escape(desc)}</div></div>'
            f'<div class="rc-bar-track"><div class="rc-bar-fill" style="width:{min(100.0, max(4.0, pct)):.1f}%; background:{b_col};"></div></div>'
            f'<div class="rc-metric" style="color:{b_col};">{html.escape(metric_txt)}</div>'
            f'</div>'
        )
    render_html(f'<div class="rc-list">{"".join(html_rows)}</div>')


def render_verdict_cards(results: List[Dict[str, Any]]) -> None:
    cards = []
    for res in results:
        lbl = res["predicted_label"]
        meta = QUALITY_META[lbl]
        conf_pct = res["confidence"] * 100
        cards.append(
            f'<article class="verdict-card" style="background:{meta["bg"]}; border-color:{meta["border"]};">'
            f'<div class="verdict-top">'
            f'<span class="verdict-model">{html.escape(res["model_name"])} &middot; <strong style="color:{meta["color"]};">{meta["code"]}</strong></span>'
            f'<span class="verdict-latency">{res["latency_ms"]:.1f} ms</span></div>'
            f'<div class="verdict-badge" style="color:{meta["color"]};">{html.escape(meta["badge"])}</div>'
            f'<div><div style="display:flex; justify-content:space-between; font-size:0.78rem; color:#CBD5E1; margin-bottom:4px;">'
            f'<span>Confidence Signal</span><strong style="color:{meta["color"]}; font-family:Fira Code,monospace; font-variant-numeric:tabular-nums;">{conf_pct:.2f}%</strong></div>'
            f'<div class="progress-track" role="progressbar" aria-valuenow="{conf_pct:.0f}" aria-valuemin="0" aria-valuemax="100">'
            f'<div class="progress-fill" style="width:{min(100.0, conf_pct):.1f}%; background:{meta["bar"]};"></div></div></div>'
            f'<div style="font-size:0.81rem; color:#CBD5E1; line-height:1.45;">{html.escape(meta["summary"])}</div>'
            f'</article>'
        )
    render_html(f'<div class="verdict-grid">{"".join(cards)}</div>')


def render_coaching_panel(rubric: Dict[str, Any], show_grid: bool = True) -> None:
    """Dark circular conic-gradient MCVE readiness gauge + 6-criterion root-cause checklist."""
    score = max(0, min(100, int(rubric["score"])))
    if score >= 80:
        ring_color = "#22C55E"
        fg_color = "#4ADE80"
    elif score >= 55:
        ring_color = "#F59E0B"
        fg_color = "#FBBF24"
    else:
        ring_color = "#EF4444"
        fg_color = "#F87171"
    deg = round(score * 3.6, 1)

    render_html(
        f'<div class="obs-panel gauge-panel">'
        f'<div class="gauge-ring-wrap" role="progressbar" aria-label="Skor Kesiapan MCVE" aria-valuenow="{score}" aria-valuemin="0" aria-valuemax="100" '
        f'style="background:conic-gradient({ring_color} {deg}deg, #1E293B {deg}deg);">'
        f'<div class="gauge-ring-inner">'
        f'<span style="font-size:1.30rem; font-weight:700; color:{fg_color}; line-height:1;">{score}</span>'
        f'<span style="font-size:0.64rem; color:#94A3B8;">/ 100</span>'
        f'</div>'
        f'</div>'
        f'<div style="flex:1; min-width:200px;">'
        f'<div class="obs-kpi-lbl">MCVE READINESS &amp; ROOT-CAUSE RUBRIC</div>'
        f'<div style="font-family:Fira Code,monospace; font-size:1.05rem; font-weight:700; color:#F8FAFC; margin:3px 0 4px 0;">{html.escape(rubric["tier"])}</div>'
        f'<div style="font-size:0.81rem; color:#94A3B8; line-height:1.5;">'
        f'Passed <strong style="color:#F8FAFC;">{rubric["passed_count"]}/{rubric["total_checks"]}</strong> checks &middot; '
        f'<strong style="color:#F8FAFC;">{rubric["word_count"]}</strong> words &middot; <strong style="color:#F8FAFC;">{rubric["tag_count"]}</strong> tags.'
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
            f'<div style="font-size:0.80rem; color:#94A3B8; line-height:1.48;">{html.escape(chk["advice"])}</div>'
            f'</article>'
        )
    render_html(f'<div class="coach-grid">{"".join(tiles)}</div>')


def render_live_telemetry_chips(title: str, body: str, tags: str) -> None:
    rubric = evaluate_question_rubric(title, body, tags)
    code_ok = rubric["checks"][1]["passed"]
    err_ok = rubric["checks"][2]["passed"]
    chips = [
        (f"WORDS: {rubric['word_count']}", "tel-chip-ok" if rubric["word_count"] >= 25 else "tel-chip-warn"),
        (f"TAGS: {rubric['tag_count']}", "tel-chip-ok" if 1 <= rubric["tag_count"] <= 5 else "tel-chip-warn"),
        ("CODE: DETECTED" if code_ok else "CODE: MISSING", "tel-chip-ok" if code_ok else "tel-chip-warn"),
        ("TRACE/ERR: OK" if err_ok else "TRACE/ERR: NONE", "tel-chip-ok" if err_ok else "tel-chip-warn"),
        (f"MCVE: {rubric['score']}/100", "tel-chip-ok" if rubric["score"] >= 80 else "tel-chip-warn"),
    ]
    chips_html = "".join(f'<span class="tel-chip {cls}">{html.escape(txt)}</span>' for txt, cls in chips)
    render_html(f'<div class="telemetry-strip">{chips_html}</div>')


# ============================================================================
# DARK OBSERVABILITY CHARTS (Color spent strictly on state + shape/pattern a11y)
# ============================================================================
def make_probability_chart(results: List[Dict[str, Any]]) -> go.Figure:
    fig = go.Figure()
    for res in results:
        probs = [res["probabilities"][c] * 100 for c in LABEL_LIST]
        is_bilstm = "Bi-LSTM" in res["model_name"]
        marker_cfg = (
            dict(color=CHART_COLORS["bilstm"], pattern=dict(shape="/", fgcolor="#090C12", solidity=0.35))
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
                textfont=dict(family="Fira Code, monospace", size=11, color="#E2E8F0"),
                marker=marker_cfg,
            )
        )
    fig.update_layout(
        **PLOTLY_DARK_LAYOUT,
        barmode="group",
        title=dict(text="Class Probability Distribution (%)", font=dict(size=13, color="#F8FAFC")),
        yaxis=dict(title="Probability (%)", range=[0, 116]),
        xaxis=dict(title="Quality State"),
        height=290,
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1, font=dict(size=11)),
    )
    return style_dark_axes(fig)


def make_lime_bar_chart(features: List[Dict[str, Any]], title: str) -> go.Figure:
    ordered = list(reversed(features))
    words = [f["word"] for f in ordered]
    weights = [f["weight"] for f in ordered]
    colors = [CHART_COLORS["healthy"] if w >= 0 else CHART_COLORS["held"] for w in weights]
    patterns = ["" if w >= 0 else "/" for w in weights]
    fig = go.Figure(
        go.Bar(
            x=weights,
            y=words,
            orientation="h",
            marker=dict(color=colors, pattern=dict(shape=patterns, fgcolor="#090C12", solidity=0.30)),
            text=[f"{w:+.3f}" for w in weights],
            textposition="outside",
            textfont=dict(family="Fira Code, monospace", size=11, color="#E2E8F0"),
        )
    )
    fig.add_vline(x=0, line_width=1.2, line_color="#475569")
    fig.update_layout(
        **PLOTLY_DARK_LAYOUT,
        title=dict(text=title, font=dict(size=13, color="#F8FAFC")),
        xaxis_title="LIME Weight (+ Support [Green] / - Oppose [Amber Hatched])",
        yaxis_title="",
        height=315,
    )
    fig.update_xaxes(gridcolor="#1E293B", zeroline=False, tickfont=dict(color="#94A3B8", family="Fira Code, monospace", size=10))
    fig.update_yaxes(showgrid=False, tickfont=dict(color="#F8FAFC", family="Fira Code, monospace", size=11))
    return fig


def make_fleet_ring_chart(label: str, value_pct: float, color: str, subtitle: str) -> go.Figure:
    rem = max(0.0, 100.0 - value_pct)
    fig = go.Figure(
        go.Pie(
            values=[value_pct, rem],
            labels=[label, "Gap"],
            hole=0.76,
            sort=False,
            direction="clockwise",
            marker=dict(colors=[color, "#1E293B"], line=dict(color="#131926", width=2)),
            textinfo="none",
            hovertemplate=f"<b>{label}</b>: {value_pct:.2f}%<extra></extra>",
        )
    )
    fig.update_layout(
        paper_bgcolor="#131926",
        plot_bgcolor="#131926",
        showlegend=False,
        height=210,
        margin=dict(l=10, r=10, t=30, b=10),
        title=dict(text=label, x=0.5, font=dict(family="Fira Code, monospace", size=12, color="#CBD5E1")),
        annotations=[
            dict(
                text=f"<b>{value_pct:.2f}%</b><br><span style='font-size:10px;color:#94A3B8'>{subtitle}</span>",
                x=0.5,
                y=0.5,
                showarrow=False,
                font=dict(family="Fira Code, monospace", size=17, color=color),
            )
        ],
    )
    return fig


def make_bipartite_sankey(matrix: List[List[int]], model_label: str) -> go.Figure:
    """True Bipartite Flow (Ground Truth State -> Predicted State) across all 15,000 test questions."""
    # LABEL_LIST order: ["LQ_CLOSE", "LQ_EDIT", "HQ"]
    node_labels = [
        "TRUE · BLOCKED (LQ_CLOSE)",
        "TRUE · HELD (LQ_EDIT)",
        "TRUE · HEALTHY (HQ)",
        f"PRED · BLOCKED ({model_label})",
        f"PRED · HELD ({model_label})",
        f"PRED · HEALTHY ({model_label})",
    ]
    node_colors = [
        "#EF4444", "#F59E0B", "#22C55E",
        "#EF4444", "#F59E0B", "#22C55E",
    ]
    link_palette = {
        0: "rgba(239, 68, 68, 0.36)",
        1: "rgba(245, 158, 11, 0.36)",
        2: "rgba(34, 197, 94, 0.38)",
    }
    sources, targets, values, colors = [], [], [], []
    for r_idx in range(3):
        for c_idx in range(3):
            v = int(matrix[r_idx][c_idx])
            if v > 0:
                sources.append(r_idx)
                targets.append(3 + c_idx)
                values.append(v)
                colors.append(link_palette[r_idx] if r_idx == c_idx else "rgba(148, 163, 184, 0.20)")

    fig = go.Figure(
        go.Sankey(
            arrangement="snap",
            node=dict(
                pad=18,
                thickness=18,
                line=dict(color="#090C12", width=1),
                label=node_labels,
                color=node_colors,
            ),
            link=dict(
                source=sources,
                target=targets,
                value=values,
                color=colors,
                hovertemplate="%{source.label} → %{target.label}<br><b>%{value:,} questions</b><extra></extra>",
            ),
        )
    )
    fig.update_layout(
        paper_bgcolor="#131926",
        plot_bgcolor="#131926",
        font=dict(family="Fira Code, monospace", size=11, color="#E2E8F0"),
        title=dict(text=f"Bipartite State Flow: Ground Truth → {model_label} (15,000 Hold-Out Test Set)", font=dict(size=13, color="#F8FAFC")),
        margin=dict(l=16, r=16, t=48, b=18),
        height=370,
    )
    return fig


def make_fleet_cloud_scatter(df_p: pd.DataFrame, focus_mode: bool) -> go.Figure:
    """Railean Cloud View: 1,000 test questions mapped by Bi-LSTM vs DistilBERT confidence + ⌘H Focus Mode."""
    fig = go.Figure()
    state_cfg = [
        ("HQ", "HEALTHY · HQ", "#22C55E", "circle"),
        ("LQ_EDIT", "HELD · LQ_EDIT", "#F59E0B", "diamond"),
        ("LQ_CLOSE", "BLOCKED · LQ_CLOSE", "#EF4444", "x"),
    ]
    for lbl, name, col, sym in state_cfg:
        sub = df_p[df_p["True_Label"] == lbl]
        is_faded = focus_mode and (lbl == "HQ")
        fig.add_trace(
            go.Scatter(
                x=sub["BiLSTM_Conf"] * 100,
                y=sub["DistilBERT_Conf"] * 100,
                mode="markers",
                name=f"{name} ({len(sub)})" + (" [Faded ⌘H]" if is_faded else ""),
                marker=dict(
                    symbol=sym,
                    size=6 if is_faded else 8,
                    color="#334155" if is_faded else col,
                    opacity=0.14 if is_faded else 0.78,
                    line=dict(width=0.5, color="#090C12"),
                ),
                customdata=sub[["Id", "Title", "BiLSTM_Pred", "DistilBERT_Pred"]].values,
                hovertemplate=(
                    "<b>#%{customdata[0]}</b> · True: " + lbl + "<br>"
                    "%{customdata[1]}<br>"
                    "Bi-LSTM: %{customdata[2]} (%{x:.1f}%) | DistilBERT: %{customdata[3]} (%{y:.1f}%)<extra></extra>"
                ),
            )
        )
    fig.add_shape(type="line", x0=30, y0=30, x1=100, y1=100, line=dict(color="#334155", width=1, dash="dot"))
    fig.update_layout(
        **PLOTLY_DARK_LAYOUT,
        title=dict(
            text="Question Fleet Cloud (1,000 Test Samples · Confidence Space)"
            + (" — ⌘H FOCUS ACTIVE (HQ Faded)" if focus_mode else ""),
            font=dict(size=13, color="#F8FAFC"),
        ),
        xaxis=dict(title="Bi-LSTM Confidence (%)", range=[30, 102]),
        yaxis=dict(title="DistilBERT Confidence (%)", range=[30, 102]),
        height=395,
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1, font=dict(size=11)),
    )
    return style_dark_axes(fig)


# ============================================================================
# VIEW 01: CONSOLE & LIVE TRACE (Main Fleet Observability + Live LIME Lab)
# ============================================================================
def page_console(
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

    # Compact App-Shell Header (No marketing fluff)
    render_html(
        '<section class="obs-console-head" aria-label="EduAsk Observability Console">'
        '<div>'
        '<div class="obs-kicker">UAP PEMBELAJARAN MESIN &middot; EDUCATION OBSERVABILITY CONSOLE &middot; UMM</div>'
        '<h1 class="obs-title">Klasifikasi Kualitas Pertanyaan Pemrograman Pelajar (Bi-LSTM vs DistilBERT + LIME)</h1>'
        '<p class="obs-subtitle">Monitor kualitas 60.000 pertanyaan pemrograman berbasis status (<strong>HEALTHY · HQ</strong>, '
        '<strong>HELD · LQ_EDIT</strong>, <strong>BLOCKED · LQ_CLOSE</strong>), lacak kontribusi kata lewat <strong>LIME</strong>, '
        'dan perbaiki akar masalah pertanyaan secara instan lewat rubrik <strong>MCVE</strong>.</p>'
        '</div>'
        '<div class="obs-fleet-summary">'
        '<span class="fleet-stat-pill"><span class="sb-dot" style="background:#22C55E; margin:0;"></span>20k HQ</span>'
        '<span class="fleet-stat-pill"><span class="sb-dot" style="background:#F59E0B; margin:0;"></span>20k LQ_EDIT</span>'
        '<span class="fleet-stat-pill"><span class="sb-dot" style="background:#EF4444; margin:0;"></span>20k LQ_CLOSE</span>'
        '</div>'
        '</section>'
    )

    render_obs_kpis([
        ("DISTILBERT ACCURACY", f"{dt['accuracy']*100:.2f}%", f"+{(dt['accuracy']-bi['accuracy'])*100:.2f}% vs Bi-LSTM ({bi['accuracy']*100:.2f}%)", "signal"),
        ("HQ DETECTION ROC-AUC", "96.68%", "DistilBERT HQ F1 87.51% · Overall OvR 90.45%", "healthy"),
        ("BI-LSTM CPU LATENCY", f"{bi['cpu_latency_ms']} ms", f"11.9× faster on CPU vs DistilBERT ({dt['cpu_latency_ms']} ms)", "held"),
        ("MCNEMAR SIGNIFICANCE", "χ² = 108.14", "p < 0.001 · DistilBERT rescues 1,782 Bi-LSTM misses", "slate"),
    ])

    render_section_head(
        "Live Question Trace & Explainable AI (LIME) Inspector",
        "Load a telemetry preset or input a student question to inspect model state & token weights",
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
    p_cols = st.columns([1, 1, 1, 1, 0.58], gap="small")
    for col, pk in zip(p_cols[:4], preset_keys):
        item = PRESET_QUESTIONS[pk]
        with col:
            if st.button(item["short_label"], key=f"quick_preset_{pk}", type="secondary", use_container_width=True):
                st.session_state["input_title"] = item["title"]
                st.session_state["input_tags"] = item["tags"]
                st.session_state["input_body"] = item["body"]
                st.session_state["preset_hint"] = item["hint"]
                st.session_state["last_lab_result"] = None
                st.toast(f"Trace '{item['short_label']}' dimuat ke inspector.")
                st.rerun()
    with p_cols[4]:
        if st.button("Clear", key="btn_reset_editor", type="secondary", use_container_width=True):
            st.session_state["input_title"] = ""
            st.session_state["input_tags"] = ""
            st.session_state["input_body"] = ""
            st.session_state["preset_hint"] = ""
            st.session_state["last_lab_result"] = None
            st.rerun()

    if st.session_state.get("preset_hint"):
        render_html(
            f'<div class="obs-callout"><strong style="color:#F8FAFC;">Trace Context:</strong> {html.escape(st.session_state["preset_hint"])}</div>'
        )

    if st.session_state["input_title"] or st.session_state["input_body"]:
        render_live_telemetry_chips(
            st.session_state["input_title"],
            st.session_state["input_body"],
            st.session_state["input_tags"],
        )

    col_left, col_right = st.columns([1.08, 1.0], gap="large")

    with col_left:
        with st.form("obs_trace_form", clear_on_submit=False):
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
                height=185,
                placeholder="Sertakan potongan kode minimal (MCVE), traceback error, dan langkah debugging yang sudah dicoba...",
            )
            model_choice = st.radio(
                "Target Model Fleet",
                options=[
                    "Dual Fleet (Bi-LSTM vs DistilBERT)",
                    "Bi-LSTM + Attention (17.8 ms CPU)",
                    "DistilBERT (Fine-Tuned)",
                ],
                horizontal=False,
            )
            enable_lime = st.checkbox("Jalankan LIME Token Attribution", value=True)
            submitted = st.form_submit_button("Run Quality Trace & LIME", type="primary", use_container_width=True)

    if submitted:
        st.session_state["input_title"] = title_in
        st.session_state["input_tags"] = tags_in
        st.session_state["input_body"] = body_in

        if not title_in.strip() and not body_in.strip():
            st.session_state["last_lab_result"] = {"error": True}
        else:
            run_bilstm = model_choice in ("Dual Fleet (Bi-LSTM vs DistilBERT)", "Bi-LSTM + Attention (17.8 ms CPU)")
            run_bert = model_choice in ("Dual Fleet (Bi-LSTM vs DistilBERT)", "DistilBERT (Fine-Tuned)")
            results: List[Dict[str, Any]] = []
            lime_outputs: Dict[str, Dict[str, Any]] = {}
            distilbert_missing_notice = False

            with col_right:
                with st.status("Executing Model Inference & LIME Pipeline...", expanded=True) as status_box:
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
                            st.write("3. DistilBERT live skipped (weights not mounted; Colab telemetry active in Views 02–04).")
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

                    st.write("4. Evaluating MCVE Root-Cause Rubric...")
                    rubric = evaluate_question_rubric(title_in, body_in, tags_in)
                    status_box.update(label="Trace complete · State & LIME attribution ready.", state="complete", expanded=False)

            if results:
                hist_entry = {"Title": title_in[:58] + ("..." if len(title_in) > 58 else ""), "Tags": tags_in or "-"}
                for r in results:
                    short_key = "Bi-LSTM" if "Bi-LSTM" in r["model_name"] else "DistilBERT"
                    hist_entry[short_key] = f"{r['predicted_label']} ({r['confidence']*100:.1f}%)"
                hist_entry["MCVE"] = f"{rubric['score']}/100"
                st.session_state["analysis_history"].insert(0, hist_entry)
                st.session_state["analysis_history"] = st.session_state["analysis_history"][:12]
                st.toast(f"Trace selesai: {results[0]['predicted_label']} · MCVE {rubric['score']}/100")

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
            render_html(
                '<div class="obs-panel">'
                '<div class="obs-kpi-lbl">READY FOR TRACE INSPECTION</div>'
                '<div style="font-family:Fira Code,monospace; font-size:1.02rem; font-weight:700; color:#F8FAFC; margin:4px 0 8px 0;">Pilih Preset Trace atau Ketik Pertanyaan</div>'
                '<p style="font-size:0.83rem; color:#94A3B8; line-height:1.55; margin:0 0 8px 0;">'
                'Klik salah satu tombol trace di atas (mis. <code>BLOCKED · LQ_CLOSE</code>) lalu tekan '
                '<strong style="color:#4ADE80;">Run Quality Trace &amp; LIME</strong> untuk menginspeksi:</p>'
                '<ul style="font-size:0.82rem; color:#CBD5E1; padding-left:18px; line-height:1.68; margin:0;">'
                '<li>Status kualitas: <strong style="color:#4ADE80;">HEALTHY (HQ)</strong>, <strong style="color:#FBBF24;">HELD (LQ_EDIT)</strong>, atau <strong style="color:#F87171;">BLOCKED (LQ_CLOSE)</strong>.</li>'
                '<li>Atribusi token <strong>LIME</strong> (+ hijau solid / &minus; amber putus-putus).</li>'
                '<li>Tombol <strong>Root-Cause Remediation</strong> sekali klik untuk melihat revisi ke <code>HQ</code>.</li>'
                '</ul></div>'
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
                '<div class="error-alert-box" role="alert"><strong>Empty Trace Input:</strong> '
                'Isi minimal <strong>Judul</strong> atau <strong>Isi Pertanyaan</strong>, atau pilih preset trace di atas.</div>'
            )
        else:
            if saved.get("distilbert_missing"):
                render_html(
                    '<div class="obs-callout" role="status"><strong style="color:#FBBF24;">DistilBERT Live Offline:</strong> '
                    'Mount <code>uap_distilbert_model.zip</code> atau isi Hugging Face Repo ID di sidebar. '
                    'Seluruh metrik &amp; galeri LIME DistilBERT Colab tetap aktif di <strong>View 02–04</strong>.</div>'
                )
            res_list = saved["results"]
            if len(res_list) == 2:
                if res_list[0]["predicted_label"] == res_list[1]["predicted_label"]:
                    lbl = res_list[0]["predicted_label"]
                    render_html(
                        f'<div class="obs-callout" style="border-left-color:#22C55E;">'
                        f'<strong style="color:#4ADE80;">FLEET CONSENSUS:</strong> Kedua model sepakat pada state <strong>{lbl}</strong> ({QUALITY_META[lbl]["short_id"]}).</div>'
                    )
                else:
                    render_html(
                        f'<div class="obs-callout" style="border-left-color:#F59E0B;">'
                        f'<strong style="color:#FBBF24;">MODEL DRIFT DETECTED:</strong> Bi-LSTM <strong>{res_list[0]["predicted_label"]}</strong> vs DistilBERT <strong>{res_list[1]["predicted_label"]}</strong>.</div>'
                    )

            if res_list:
                render_verdict_cards(res_list)
                st.plotly_chart(make_probability_chart(res_list), use_container_width=True)

                top_pred = res_list[0]["predicted_label"]
                if top_pred in ("LQ_CLOSE", "LQ_EDIT"):
                    render_html(
                        '<div class="obs-callout" style="border-left-color:#F59E0B;">'
                        '<strong style="color:#FBBF24;">Root-Cause Remediation Simulator:</strong> Terapkan perbaikan berbasis MCVE '
                        '(kode minimal + traceback ValueError + konteks jelas) untuk melepaskan pertanyaan ini ke state <strong style="color:#4ADE80;">HEALTHY (HQ)</strong>.</div>'
                    )
                    if st.button("Apply Root-Cause Fix → Versi HQ (MCVE 100/100)", key="btn_apply_hq_rev", type="secondary", use_container_width=True):
                        st.session_state["input_title"] = HQ_REVISION_DEMO["title"]
                        st.session_state["input_tags"] = HQ_REVISION_DEMO["tags"]
                        st.session_state["input_body"] = HQ_REVISION_DEMO["body"]
                        st.session_state["preset_hint"] = HQ_REVISION_DEMO["hint"]
                        st.session_state["last_lab_result"] = None
                        st.toast("Draft revisi HQ dimuat! Klik 'Run Quality Trace & LIME' untuk verifikasi.")
                        st.rerun()

    if saved and not saved.get("error") and saved.get("results"):
        t_lime, t_mcve, t_prep = st.tabs([
            "LIME Token Attribution",
            "MCVE Root-Cause Rubric (0–100)",
            "Unified Preprocessor & Feedback",
        ])
        with t_lime:
            lime_outs = saved["lime_outputs"]
            if saved["enable_lime"] and lime_outs:
                st.caption("Garis solid hijau (+) = mendorong kelas prediksi · Garis putus-putus amber (−) = melemahkan kelas prediksi")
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
                st.info("LIME dinonaktifkan. Centang 'Jalankan LIME Token Attribution' lalu evaluasi ulang.")

        with t_mcve:
            render_coaching_panel(saved["rubric"], show_grid=True)

        with t_prep:
            st.markdown("**Normalized Text Input (Unified HTML + Markdown Cleaner):**")
            st.code(saved["combined_clean"], language="text")
            st.markdown("---")
            st.markdown("**Operator Feedback Loop:** Apakah diagnosis state & sorotan LIME ini akurat/membantu?")
            fb1, fb2, fb3 = st.columns([1, 1, 2])
            with fb1:
                if st.button("Accurate / Helpful", key="fb_yes", type="secondary", use_container_width=True):
                    st.session_state["feedback_stats"]["helpful"] += 1
                    st.toast("Feedback positif dicatat.")
            with fb2:
                if st.button("Needs Tuning", key="fb_no", type="secondary", use_container_width=True):
                    st.session_state["feedback_stats"]["needs_work"] += 1
                    st.toast("Feedback perbaikan dicatat.")
            with fb3:
                fb = st.session_state["feedback_stats"]
                st.caption(f"Session telemetry: {fb['helpful']} helpful · {fb['needs_work']} needs tuning")

    # Signature Railean Root-Cause Grouping Panel for the 60k Student Question Fleet
    render_section_head(
        "Fleet Root-Cause Grouping (60,000 Stack Overflow Questions)",
        "Aggregated bottlenecks holding back student question quality & model accuracy",
    )
    render_root_cause_groups([
        (
            "RC-01 · Missing Code & Short Context in Blocked Prompts (LQ_CLOSE)",
            "Median panjang LQ_CLOSE hanya 81 kata (vs HQ 111 kata) tanpa traceback atau contoh kode minimal (MCVE).",
            82.0,
            "20,000 blocked · -30 words",
            "blocked",
        ),
        (
            "RC-02 · LQ_EDIT ↔ LQ_CLOSE Low-Quality Boundary Overlap",
            "Kesalahan klasifikasi terbesar (~32%) terjadi antara dua kelas berkualitas rendah akibat ambiguitas keputusan moderator.",
            64.0,
            "~32% overlap · 2,487 dual miss",
            "held",
        ),
        (
            "RC-03 · Out-of-Vocabulary Technical Jargon Drift in Bi-LSTM",
            "Bi-LSTM terbatas pada 35k vocab Train Set; WordPiece DistilBERT memperbaiki 1,782 kesalahan Bi-LSTM (McNemar p < 0.001).",
            48.0,
            "+1,782 DistilBERT rescues",
            "signal",
        ),
        (
            "RC-04 · Raw HTML vs Markdown Format Leakage (MITIGATED)",
            "Audit menemukan 100% HQ/LQ_CLOSE berformat HTML vs 8.05% LQ_EDIT; Unified Cleaning menurunkannya ke 4.32%–4.75%.",
            95.6,
            "MITIGATED · 100% → 4.3%",
            "healthy",
        ),
    ])

    with st.expander(f"Session Trace Log ({len(st.session_state['analysis_history'])} traces) & Batch CSV Fleet Evaluator"):
        if st.session_state["analysis_history"]:
            st.dataframe(pd.DataFrame(st.session_state["analysis_history"]), use_container_width=True, hide_index=True)
        else:
            st.caption("Belum ada trace pada sesi ini.")
        st.markdown("---")
        st.markdown("**Batch CSV Fleet Evaluator (maks. 200 pertanyaan/upload — kolom `Title`, `Body`, opsional `Tags`)**")
        uploaded_csv = st.file_uploader("Upload CSV pertanyaan pelajar", type=["csv"])
        if uploaded_csv is not None:
            batch_df = pd.read_csv(uploaded_csv)
            if "Title" not in batch_df.columns or "Body" not in batch_df.columns:
                render_html(
                    '<div class="error-alert-box" role="alert"><strong>Schema mismatch:</strong> '
                    'CSV wajib memuat kolom <code>Title</code> dan <code>Body</code>.</div>'
                )
            else:
                batch_df = batch_df.head(200).copy()
                if "Tags" not in batch_df.columns:
                    batch_df["Tags"] = ""
                if st.button("Execute Batch Fleet Evaluation", type="primary"):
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
                    st.toast(f"Batch evaluation selesai ({len(batch_df)} rows).")
                    st.download_button(
                        "Download Fleet Results (.csv)",
                        data=batch_df.to_csv(index=False).encode("utf-8"),
                        file_name="hasil_klasifikasi_pertanyaan_pelajar.csv",
                        mime="text/csv",
                    )


# ============================================================================
# VIEW 02: RINGS & BENCHMARK (Concentric Health Rings + Curves + Burst Sim)
# ============================================================================
def page_rings_benchmark(artifacts: Dict[str, Any]) -> None:
    render_section_head(
        "Model Fleet Rings & Hold-Out Benchmark",
        "Official 15,000 Hold-Out Test Set · Bi-LSTM + Attention vs Fine-Tuned DistilBERT",
    )
    res = artifacts["results"]
    if not res:
        st.error("File `artifacts/metrics/results_summary.json` tidak ditemukan.")
        return

    bi, dt, cmp = res["bilstm"], res["distilbert"], res["comparison"]
    speedup = dt["cpu_latency_ms"] / max(bi["cpu_latency_ms"], 0.01)

    # Signature Radial Rings Strip (Railean "Rings" View)
    r1, r2, r3, r4 = st.columns(4)
    with r1:
        st.plotly_chart(make_fleet_ring_chart("DISTILBERT HQ AUC", dt["roc_auc_per_class"]["HQ"] * 100, "#22C55E", "HEALTHY CLASS"), use_container_width=True)
    with r2:
        st.plotly_chart(make_fleet_ring_chart("DISTILBERT MACRO AUC", dt["roc_auc_macro"] * 100, "#38BDF8", "OVR 3-CLASS"), use_container_width=True)
    with r3:
        st.plotly_chart(make_fleet_ring_chart("DISTILBERT ACCURACY", dt["accuracy"] * 100, "#38BDF8", "+3.80% GAIN"), use_container_width=True)
    with r4:
        st.plotly_chart(make_fleet_ring_chart("BI-LSTM ACCURACY", bi["accuracy"] * 100, "#94A3B8", "17.8ms CPU"), use_container_width=True)

    tab1, tab2, tab3, tab4 = st.tabs([
        "Benchmark & Per-Class F1",
        "Learning Curves",
        "McNemar & CPU Burst Simulator",
        "300 DPI Report Charts",
    ])

    bi_marker = dict(color=CHART_COLORS["bilstm"], pattern=dict(shape="/", fgcolor="#090C12", solidity=0.35))
    dt_marker = dict(color=CHART_COLORS["distilbert"])

    with tab1:
        c1, c2 = st.columns(2)
        with c1:
            overall_metrics = ["Accuracy", "Macro-F1", "Precision", "Recall", "ROC-AUC"]
            bi_vals = [bi["accuracy"]*100, bi["f1_macro"]*100, bi["precision_macro"]*100, bi["recall_macro"]*100, bi["roc_auc_macro"]*100]
            dt_vals = [dt["accuracy"]*100, dt["f1_macro"]*100, dt["precision_macro"]*100, dt["recall_macro"]*100, dt["roc_auc_macro"]*100]
            fig_ov = go.Figure()
            fig_ov.add_trace(go.Bar(name="Bi-LSTM (Hatched)", x=overall_metrics, y=bi_vals, text=[f"{v:.2f}%" for v in bi_vals], textposition="outside", textfont=dict(family="Fira Code,monospace", size=10, color="#CBD5E1"), marker=bi_marker))
            fig_ov.add_trace(go.Bar(name="DistilBERT (Signal)", x=overall_metrics, y=dt_vals, text=[f"{v:.2f}%" for v in dt_vals], textposition="outside", textfont=dict(family="Fira Code,monospace", size=10, color="#F8FAFC"), marker=dt_marker))
            fig_ov.update_layout(**PLOTLY_DARK_LAYOUT, barmode="group", title=dict(text="Overall Evaluation Metrics (15,000 Test Set)", font=dict(size=13, color="#F8FAFC")), yaxis=dict(title="Score (%)", range=[0, 114]), height=350, legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1))
            st.plotly_chart(style_dark_axes(fig_ov), use_container_width=True)

        with c2:
            bi_cls = [bi["classification_report"][c]["f1-score"] * 100 for c in LABEL_LIST]
            dt_cls = [dt["classification_report"][c]["f1-score"] * 100 for c in LABEL_LIST]
            fig_cls = go.Figure()
            fig_cls.add_trace(go.Bar(name="Bi-LSTM (Hatched)", x=LABEL_LIST, y=bi_cls, text=[f"{v:.2f}%" for v in bi_cls], textposition="outside", textfont=dict(family="Fira Code,monospace", size=10, color="#CBD5E1"), marker=bi_marker))
            fig_cls.add_trace(go.Bar(name="DistilBERT (Signal)", x=LABEL_LIST, y=dt_cls, text=[f"{v:.2f}%" for v in dt_cls], textposition="outside", textfont=dict(family="Fira Code,monospace", size=10, color="#F8FAFC"), marker=dt_marker))
            fig_cls.update_layout(**PLOTLY_DARK_LAYOUT, barmode="group", title=dict(text="Per-Class F1-Score Breakdown", font=dict(size=13, color="#F8FAFC")), yaxis=dict(title="F1-Score (%)", range=[0, 114]), height=350, legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1))
            st.plotly_chart(style_dark_axes(fig_cls), use_container_width=True)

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
                fig_l1.add_trace(go.Scatter(x=df_bi["epoch"], y=df_bi[y_tr_col]*mult, mode="lines+markers", name="Train", marker=dict(symbol="circle", size=7), line=dict(color="#94A3B8", width=2.2)))
                fig_l1.add_trace(go.Scatter(x=df_bi["epoch"], y=df_bi[y_va_col]*mult, mode="lines+markers", name="Val", marker=dict(symbol="diamond", size=8), line=dict(color="#F59E0B", width=2.2, dash="dash")))
                fig_l1.update_layout(**PLOTLY_DARK_LAYOUT, title=dict(text=f"Bi-LSTM + Attention · {y_title} (Best Epoch 7)", font=dict(size=13, color="#F8FAFC")), xaxis_title="Epoch", yaxis_title=y_title, height=330)
                st.plotly_chart(style_dark_axes(fig_l1), use_container_width=True)
            with lc2:
                fig_l2 = go.Figure()
                fig_l2.add_trace(go.Scatter(x=df_dt["epoch"], y=df_dt[y_tr_col]*mult, mode="lines+markers", name="Train", marker=dict(symbol="circle", size=7), line=dict(color="#38BDF8", width=2.2)))
                fig_l2.add_trace(go.Scatter(x=df_dt["epoch"], y=df_dt[y_va_col]*mult, mode="lines+markers", name="Val", marker=dict(symbol="diamond", size=8), line=dict(color="#22C55E", width=2.2, dash="dash")))
                fig_l2.update_layout(**PLOTLY_DARK_LAYOUT, title=dict(text=f"DistilBERT Fine-Tuned · {y_title} (Best Epoch 3)", font=dict(size=13, color="#F8FAFC")), xaxis_title="Epoch", yaxis_title=y_title, xaxis=dict(dtick=1), height=330)
                st.plotly_chart(style_dark_axes(fig_l2), use_container_width=True)

    with tab3:
        cont = cmp["contingency"]
        mc1, mc2 = st.columns([1.1, 1.0])
        with mc1:
            st.markdown(
                f"""
                **Statistical & Fleet Trade-off Analysis:**
                - **Accuracy Gain:** DistilBERT unggul **+3.80% Accuracy** (`75.34%` vs `71.54%`), **+3.45% Macro-F1** (`75.23%` vs `71.78%`), dan **+2.36% ROC-AUC** (`90.45%` vs `88.09%`).
                - **McNemar's Test:** $\\chi^2 = {cmp['mcnemar_test']['chi2_statistic']:.2f}$, $p < 0.001$ (sangat signifikan). Agreement rate **{cmp['prediction_agreement_rate']*100:.2f}%**; DistilBERT menyelamatkan **{cont['distilbert_only_correct']:,}** kesalahan Bi-LSTM (vs {cont['bilstm_only_correct']:,} sebaliknya).
                - **Deployment Trade-off:** Bi-LSTM **{speedup:.1f}× lebih cepat di CPU** (`17.79 ms` vs `212.0 ms`) dan **6.2× lebih ringan** (`20.67 MB` vs `128.40 MB`) — cocok untuk *real-time pre-check*, sedangkan DistilBERT optimal untuk verifikasi akurasi maksimal.
                """
            )
        with mc2:
            vals_c = [cont["both_correct"], cont["distilbert_only_correct"], cont["bilstm_only_correct"], cont["both_wrong"]]
            fig_cont = go.Figure(go.Bar(
                x=["Both Correct", "DistilBERT Rescue", "Bi-LSTM Rescue", "Both Missed"],
                y=vals_c,
                marker=dict(
                    color=["#22C55E", "#38BDF8", "#F59E0B", "#EF4444"],
                    pattern=dict(shape=["", "", "/", "x"], fgcolor="#090C12", solidity=0.25),
                ),
                text=[f"{v:,}" for v in vals_c],
                textposition="outside",
                textfont=dict(family="Fira Code,monospace", size=11, color="#E2E8F0"),
            ))
            fig_cont.update_layout(**PLOTLY_DARK_LAYOUT, title=dict(text="Prediction Agreement Matrix (15,000 Test Set)", font=dict(size=13, color="#F8FAFC")), yaxis=dict(title="Questions", range=[0, max(vals_c)*1.18]), height=310)
            st.plotly_chart(style_dark_axes(fig_cont), use_container_width=True)

        st.markdown("---")
        st.markdown("**CPU Burst Throughput Simulator (Beban Kelas Real-Time):**")
        n_q = st.slider("Jumlah pertanyaan pelajar diproses serentak pada server CPU:", 10, 1000, 120, step=10)
        bi_sec = (n_q * bi["cpu_latency_ms"]) / 1000.0
        dt_sec = (n_q * dt["cpu_latency_ms"]) / 1000.0
        render_obs_kpis([
            (f"BI-LSTM BURST ({n_q} Q)", f"{bi_sec:.2f} s", f"{bi['cpu_latency_ms']} ms/question · {bi['model_size_mb']} MB footprint", "healthy"),
            (f"DISTILBERT BURST ({n_q} Q)", f"{dt_sec:.2f} s", f"{dt['cpu_latency_ms']} ms/question · Highest Accuracy (+3.80%)", "signal"),
            ("LATENCY DELTA", f"{dt_sec - bi_sec:.2f} s", f"Bi-LSTM finishes {speedup:.1f}× faster on CPU", "held"),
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
# VIEW 03: CORPUS CLOUD & ANTI-LEAKAGE AUDIT (Cloud View + ⌘H Focus Mode)
# ============================================================================
def page_corpus_cloud(artifacts: Dict[str, Any], focus_mode: bool) -> None:
    render_section_head(
        "60k Corpus Cloud & Anti-Leakage Audit",
        "60k Stack Overflow Questions with Quality Rating (imoore/60k-stack-overflow-questions-with-quality-rate)",
    )
    eda = artifacts["eda"]
    if not eda:
        st.error("File `artifacts/metrics/eda_stats.json` tidak ditemukan.")
        return

    render_obs_kpis([
        ("TOTAL CORPUS", f"{eda['total_rows']:,}", "Melebihi syarat min. 50.000 teks · 0% augmentasi", "signal"),
        ("STRATIFIED SPLIT", "40.5k / 4.5k / 15k", "Train / Val / Hold-Out Test — zero data leakage", "healthy"),
        ("CLASS BALANCE", "20k : 20k : 20k", "Seimbang sempurna 1:1:1 (HQ · LQ_EDIT · LQ_CLOSE)", "slate"),
        ("MEDIAN LENGTH", f"{int(eda['overall_word_count_percentiles']['p50'])} words", f"P90 = {int(eda['overall_word_count_percentiles']['p90'])} words · MAX_LEN = 256", "held"),
    ])

    t1, t2, t3, t4 = st.tabs([
        "Fleet Cloud (1,000 Test Samples)",
        "Anti-Leakage HTML Audit",
        "Tag Telemetry & Length",
        "300 DPI EDA Charts",
    ])

    with t1:
        df_p = artifacts["pred_sample_df"]
        if df_p is not None:
            st.plotly_chart(make_fleet_cloud_scatter(df_p, focus_mode=focus_mode), use_container_width=True)
            fc1, fc2, fc3 = st.columns([1.4, 1.3, 1.0])
            with fc1:
                search_kw = st.text_input("Search title or tag:", placeholder="python, pandas, sql, react...")
            with fc2:
                default_cls = ["LQ_EDIT", "LQ_CLOSE"] if focus_mode else LABEL_LIST
                filter_cls = st.multiselect("Filter True State:", LABEL_LIST, default=default_cls)
            with fc3:
                render_html('<div style="height:26px;"></div>')
                only_disagree = st.checkbox("Only Model Drift (Disagreement)", value=False)
            view_df = df_p[df_p["True_Label"].isin(filter_cls)]
            if search_kw.strip():
                kw = search_kw.strip().lower()
                view_df = view_df[
                    view_df["Title"].astype(str).str.lower().str.contains(kw, na=False)
                    | view_df["Tags"].astype(str).str.lower().str.contains(kw, na=False)
                ]
            if only_disagree:
                view_df = view_df[view_df["BiLSTM_Pred"] != view_df["DistilBERT_Pred"]]
            st.caption(f"Showing {min(len(view_df), 100)} of {len(view_df)} matching records (Accessible Table Fallback).")
            st.dataframe(view_df.head(100), use_container_width=True, hide_index=True)

    with t2:
        leak = eda["html_leakage_audit_pct"]
        a1, a2 = st.columns([1.15, 1.0])
        with a1:
            before_y = [leak["before_cleaning"][c] for c in LABEL_LIST]
            after_y = [leak["after_cleaning"][c] for c in LABEL_LIST]
            fig_leak = go.Figure()
            fig_leak.add_trace(go.Bar(
                name="Before Cleaning (Hatched Risk)", x=LABEL_LIST, y=before_y,
                text=[f"{v:.1f}%" for v in before_y], textposition="outside",
                textfont=dict(family="Fira Code,monospace", size=11, color="#FBBF24"),
                marker=dict(color="#F59E0B", pattern=dict(shape="/", fgcolor="#090C12", solidity=0.30)),
            ))
            fig_leak.add_trace(go.Bar(
                name="After Unified Cleaning (Healthy)", x=LABEL_LIST, y=after_y,
                text=[f"{v:.2f}%" for v in after_y], textposition="outside",
                textfont=dict(family="Fira Code,monospace", size=11, color="#4ADE80"),
                marker=dict(color="#22C55E"),
            ))
            fig_leak.update_layout(**PLOTLY_DARK_LAYOUT, barmode="group", title=dict(text="Raw HTML Tag Leakage Audit: Before vs After", font=dict(size=13, color="#F8FAFC")), yaxis=dict(title="% Rows with HTML Markup", range=[0, 118]), height=355, legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1))
            st.plotly_chart(style_dark_axes(fig_leak), use_container_width=True)
        with a2:
            st.markdown(
                """
                **Critical Anti-Leakage Audit Finding**

                Pada dataset mentah Kaggle, audit mengungkap ketimpangan format markup ekstrem yang memicu *shortcut learning*:
                - **Before Cleaning:** `100.0%` pertanyaan **`HQ`** dan **`LQ_CLOSE`** tersimpan sebagai HTML (`<p>`, `<pre><code>`), sedangkan **`LQ_EDIT`** hanya `8.05%` (mayoritas Markdown mentah).
                - **Impact:** Tanpa normalisasi simetris, model menebak `LQ_EDIT` hanya dari ketiadaan `<p>` — akurasi offline semu namun gagal pada teks polos di web.
                - **Remediation:** Pipeline *Unified HTML + Markdown Cleaning* menghapus markup Stack Overflow sebelum `html.unescape()`, menjaga sintaks kode (`std::vector<int>`), dan menurunkan deteksi HTML ke `4.32%–4.75%` (murni contoh kode HTML/CSS).
                """
            )
            st.markdown(f"Kaggle Source: [{eda['kaggle_slug']}]({eda['kaggle_url']})")

    with t3:
        top_n = st.slider("Top-N Programming Tags:", min_value=5, max_value=20, value=15)
        c1, c2 = st.columns([1.2, 1.0])
        with c1:
            tags_df = pd.DataFrame(eda["top_20_tags"][:top_n]).iloc[::-1]
            fig_tags = go.Figure(go.Bar(
                x=tags_df["count"], y=tags_df["tag"], orientation="h",
                text=[f"{c:,}" for c in tags_df["count"]], textposition="outside",
                textfont=dict(family="Fira Code,monospace", size=10, color="#E2E8F0"),
                marker_color="#38BDF8",
            ))
            fig_tags.update_layout(**PLOTLY_DARK_LAYOUT, title=dict(text=f"Top {top_n} Programming Tags (60k Corpus)", font=dict(size=13, color="#F8FAFC")), xaxis_title="Frequency", yaxis_title="", height=max(320, top_n * 25))
            fig_tags.update_xaxes(gridcolor="#1E293B", range=[0, max(tags_df["count"]) * 1.18], tickfont=dict(color="#94A3B8", family="Fira Code,monospace"))
            fig_tags.update_yaxes(showgrid=False, tickfont=dict(color="#F8FAFC", family="Fira Code,monospace"))
            st.plotly_chart(fig_tags, use_container_width=True)
        with c2:
            wc_rows = [
                {"State": c, "Mean": eda["word_count_stats"][c]["mean"], "Median": int(eda["word_count_stats"][c]["median"]), "P90": eda["word_count_stats"][c]["p90"], "Max": eda["word_count_stats"][c]["max"]}
                for c in LABEL_LIST
            ]
            st.markdown("**Word Count Telemetry by State**")
            st.dataframe(pd.DataFrame(wc_rows), use_container_width=True, hide_index=True)
            render_html(
                '<div class="obs-callout" style="border-left-color:#22C55E;"><strong style="color:#4ADE80;">Pedagogical Signal:</strong> '
                'Pertanyaan <strong>HEALTHY (HQ)</strong> memiliki median <strong>111 kata</strong> (vs <code>LQ_EDIT</code> 91 kata dan <code>LQ_CLOSE</code> 81 kata), '
                'membuktikan bahwa detail konteks, kode minimal, dan traceback error meningkatkan kualitas pertanyaan secara terukur.</div>'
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
# VIEW 04: BIPARTITE FLOW & LIME ROOT-CAUSE TRACES
# ============================================================================
def page_bipartite_lime(artifacts: Dict[str, Any], focus_mode: bool) -> None:
    render_section_head(
        "Bipartite State Flow & LIME Root-Cause Traces",
        "Structural transition flow across 15,000 test questions + side-by-side LIME explainability",
    )
    res = artifacts["results"]
    lime_samples = artifacts["lime_samples"]
    error_samples = artifacts["error_samples"]

    t1, t2, t3, t4 = st.tabs([
        "Bipartite State Flow (15k)",
        "LIME Side-by-Side Inspector",
        "Error Root-Cause Traces",
        "300 DPI LIME Summary",
    ])

    with t1:
        if res:
            model_sel = st.radio(
                "Select Target Model for Bipartite Flow:",
                options=["DistilBERT (Fine-Tuned)", "Bi-LSTM + Attention"],
                horizontal=True,
            )
            cm = res["distilbert"]["confusion_matrix"] if "DistilBERT" in model_sel else res["bilstm"]["confusion_matrix"]
            st.plotly_chart(make_bipartite_sankey(cm, model_sel), use_container_width=True)

            cm_df = pd.DataFrame(cm, index=[f"TRUE · {c}" for c in LABEL_LIST], columns=[f"PRED · {c}" for c in LABEL_LIST])
            st.caption("Accessible Flow Contingency Table (exact counts across 15,000 hold-out test questions):")
            st.dataframe(cm_df, use_container_width=True)

    with t2:
        if lime_samples:
            sc1, sc2 = st.columns([2.5, 1.0])
            with sc1:
                role_labels = {
                    f"0{i+1} · {s['role'].replace('_', ' ').upper()} — {s['title'][:64]}": s
                    for i, s in enumerate(lime_samples)
                }
                chosen_key = st.selectbox("Pilih Sampel Trace LIME (3 konsensus + 3 DistilBERT rescue):", options=list(role_labels.keys()))
            with sc2:
                top_k_view = st.slider("Top-K Tokens:", 5, 10, 10)

            sample = role_labels[chosen_key]
            render_html(
                f'<div class="obs-panel">'
                f'<div style="font-family:Fira Code,monospace; font-size:0.75rem; color:#94A3B8; margin-bottom:5px;">'
                f'SO_ID <strong style="color:#F8FAFC;">#{sample["id"]}</strong> &middot; TRUE: '
                f'<strong style="color:{QUALITY_META[sample["true_label"]]["color"]};">{sample["true_label"]}</strong> &middot; '
                f'TAGS: <code>{html.escape(sample["tags"])}</code></div>'
                f'<div style="font-size:1.08rem; font-weight:700; color:#F8FAFC; margin-bottom:5px;">{html.escape(sample["title"])}</div>'
                f'<div style="font-size:0.83rem; color:#CBD5E1; line-height:1.5;">{html.escape(sample["body"][:460])}{"..." if len(sample["body"]) > 460 else ""}</div>'
                f'</div>'
            )

            lc1, lc2 = st.columns(2)
            for col, m_key, m_title in [(lc1, "bilstm", "Bi-LSTM + Attention"), (lc2, "distilbert", "DistilBERT (Fine-Tuned)")]:
                m_data = sample[m_key]
                pred_lbl = m_data["predicted_label"]
                conf = m_data["probabilities"][pred_lbl] * 100
                correct = pred_lbl == sample["true_label"]
                pill_cls = "pill-pass" if correct else "pill-fail"
                pill_txt = "MATCH" if correct else "DRIFT / MISS"
                feats = m_data["top_features_for_predicted"][:top_k_view]
                with col:
                    render_html(
                        f'<div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:7px;">'
                        f'<span style="font-family:Fira Code,monospace; font-weight:600; font-size:0.84rem; color:#F8FAFC;">{m_title} &middot; <code>{pred_lbl}</code> ({conf:.1f}%)</span>'
                        f'<span class="status-pill {pill_cls}">{pill_txt}</span></div>'
                    )
                    render_html(render_highlighted_text_html(sample["combined_text"], feats))
                    st.plotly_chart(make_lime_bar_chart(feats, f"Top-{len(feats)} LIME Attribution ({m_title})"), use_container_width=True)

    with t3:
        if error_samples:
            cat_map = {
                "distilbert_fixes_bilstm": "DistilBERT Rescues Bi-LSTM",
                "bilstm_fixes_distilbert": "Bi-LSTM Rescues DistilBERT",
                "both_misclassified": "Dual-Model Blocked / Ambiguous",
            }
            chosen_cat = st.radio("Filter Drift Category:", options=list(cat_map.keys()), format_func=lambda k: cat_map[k], horizontal=True)
            cards = []
            for err in [e for e in error_samples if e["category"] == chosen_cat]:
                true_c = QUALITY_META[err["true_label"]]["color"]
                dim_cls = " case-card-dim" if (focus_mode and err["true_label"] == "HQ" and err["category"] != "both_misclassified") else ""
                cards.append(
                    f'<article class="case-card{dim_cls}" style="border-left-color:{true_c};">'
                    f'<div style="font-size:0.90rem; font-weight:600; color:#F8FAFC; line-height:1.35;">#{err["id"]} — {html.escape(err["title"])}</div>'
                    f'<div style="font-family:Fira Code,monospace; font-size:0.74rem; color:#CBD5E1;">TRUE: <strong style="color:{true_c};">{err["true_label"]}</strong> &middot; '
                    f'Bi-LSTM: <code>{err["bilstm_pred"]}</code> ({err["bilstm_conf"]*100:.1f}%) &middot; '
                    f'DistilBERT: <code>{err["distilbert_pred"]}</code> ({err["distilbert_conf"]*100:.1f}%)</div>'
                    f'<div style="font-family:Fira Code,monospace; font-size:0.72rem; color:#94A3B8;">Tags: <code>{html.escape(err["tags"])}</code></div>'
                    f'<div style="font-size:0.80rem; color:#94A3B8; line-height:1.48; overflow-wrap:anywhere;">{html.escape(err["body_excerpt"])}...</div>'
                    f'</article>'
                )
            render_html(f'<div class="case-grid">{"".join(cards)}</div>')

    with t4:
        fpath = FIGURES_DIR / "08_lime_bilstm_vs_distilbert.png"
        if fpath.exists():
            st.image(str(fpath), caption="LIME Token Attribution Comparison: Bi-LSTM vs DistilBERT", use_container_width=True)


# ============================================================================
# VIEW 05: SYSTEM SPEC, COMPLIANCE & ASSISTANT Q&A
# ============================================================================
def page_system_spec() -> None:
    render_section_head("System Architecture, UAP Compliance & Defense Q&A", "Technical specification for UAP Machine Learning presentation")

    t1, t2, t3 = st.tabs([
        "Dual-Model Architecture",
        "UAP Module Compliance Matrix",
        "Assistant Defense Q&A",
    ])

    with t1:
        render_html(
            '<div class="verdict-grid">'
            '<article class="obs-panel" style="border-top:3px solid #94A3B8;">'
            '<div class="obs-kpi-lbl">NODE 01 &middot; RECURRENT DEEP LEARNING</div>'
            '<div style="font-family:Fira Code,monospace; font-size:1.05rem; font-weight:700; color:#F8FAFC; margin:4px 0 8px 0;">Bi-LSTM + Masked Self-Attention</div>'
            '<div style="font-size:0.83rem; color:#CBD5E1; line-height:1.62;">'
            '<strong>Backbone:</strong> Embedding (35k Train-only vocab) &rarr; SpatialDropout1D &rarr; 2-Layer Packed Bi-LSTM (hidden 128&times;2).<br>'
            '<strong>Pooling:</strong> Masked Additive Self-Attention + Masked Global Max Pooling (512-d) &rarr; LayerNorm &rarr; GELU.<br>'
            '<strong>Telemetry:</strong> 5.24M params &middot; 20.67 MB &middot; <strong style="color:#4ADE80;">17.79 ms CPU</strong> &middot; Accuracy 71.54% &middot; ROC-AUC 88.09%.</div>'
            '</article>'
            '<article class="obs-panel" style="border-top:3px solid #38BDF8;">'
            '<div class="obs-kpi-lbl" style="color:#38BDF8;">NODE 02 &middot; PRETRAINED TRANSFORMER (PRIMARY)</div>'
            '<div style="font-family:Fira Code,monospace; font-size:1.05rem; font-weight:700; color:#F8FAFC; margin:4px 0 8px 0;">Fine-Tuned DistilBERT (distilbert-base-uncased)</div>'
            '<div style="font-size:0.83rem; color:#CBD5E1; line-height:1.62;">'
            '<strong>Backbone:</strong> 6 Transformer Encoder layers (distilled BERT), 12 attention heads, WordPiece subword tokenizer.<br>'
            '<strong>Optimization:</strong> Dynamic Batch Padding, AdamW, Cosine Warmup 10%, Label Smoothing 0.05, FP16 Safetensors.<br>'
            '<strong>Telemetry:</strong> 66.96M params &middot; 128.40 MB &middot; <strong style="color:#38BDF8;">Accuracy 75.34%</strong> &middot; <strong style="color:#4ADE80;">ROC-AUC 90.45%</strong>.</div>'
            '</article>'
            '</div>'
        )

    with t2:
        checklist_df = pd.DataFrame([
            {"Kriteria Modul UAP": "Dataset Teks (min. 50.000 baris)", "Implementasi Proyek": "60.000 pertanyaan Stack Overflow (45k train + 15k valid) — 0% augmentasi", "Status": "PASS"},
            {"Kriteria Modul UAP": "Minimal 2 Model Deep Learning", "Implementasi Proyek": "Bi-LSTM + Masked Self-Attention vs Fine-Tuned DistilBERT", "Status": "PASS"},
            {"Kriteria Modul UAP": "Evaluasi & Statistik Lengkap", "Implementasi Proyek": "Accuracy, Macro/Weighted F1, Precision, Recall, ROC-AUC, Confusion Matrix, McNemar Test, CPU Latency", "Status": "PASS"},
            {"Kriteria Modul UAP": "Creative Web AI + XAI (LIME)", "Implementasi Proyek": "Dark Observability Console + Live LIME + Bipartite Flow + Fleet Cloud + ⌘H Focus + MCVE Fix", "Status": "PASS"},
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
# MAIN OBSERVABILITY APP SHELL ROUTER
# ============================================================================
def main() -> None:
    if "active_view" not in st.session_state:
        st.session_state["active_view"] = "console"

    artifacts = load_all_artifacts()
    bilstm = get_bilstm_predictor()

    with st.sidebar:
        render_html(
            f'<div class="obs-brand">'
            f'<div class="obs-brand-mark">{ICON_FLEET}</div>'
            f'<div><div class="obs-brand-title">EduAsk // OBS</div><div class="obs-brand-sub">Question Fleet Console</div></div>'
            f'</div>'
        )

        render_html('<div class="sb-section-tag">LINKED FLEET VIEWS</div>')
        for view_key, view_label in OBS_VIEWS:
            btn_type = "primary" if st.session_state["active_view"] == view_key else "secondary"
            if st.button(view_label, key=f"sb_nav_{view_key}", type=btn_type, use_container_width=True):
                st.session_state["active_view"] = view_key
                st.rerun()

        render_html('<div class="sb-section-tag">CANVAS FILTER (⌘H)</div>')
        focus_mode = st.toggle(
            "Focus Mode: Isolasi Kasus Bermasalah",
            value=False,
            help="Memudarkan node HEALTHY (HQ) pada Fleet Cloud & Error Traces agar fokus ke LQ_EDIT, LQ_CLOSE, dan Model Drift.",
        )

        render_html('<div class="sb-section-tag">MODEL FLEET HEARTBEAT</div>')
        bi_dot = "#22C55E" if bilstm is not None else "#EF4444"
        bi_txt = "ONLINE · 20.7MB" if bilstm is not None else "OFFLINE"
        render_html(
            f'<div class="sb-node-card"><span><span class="sb-dot" style="background:{bi_dot};"></span>Bi-LSTM</span><span style="color:#94A3B8;">{bi_txt}</span></div>'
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
            dt_dot, dt_txt = "#22C55E", f"ONLINE · {src_label}"
        else:
            dt_dot, dt_txt = "#F59E0B", "TELEMETRY ONLY"
        render_html(
            f'<div class="sb-node-card"><span><span class="sb-dot" style="background:{dt_dot};"></span>DistilBERT</span><span style="color:#94A3B8;">{dt_txt}</span></div>'
        )
        if distilbert is None and st.session_state.get("distilbert_load_error"):
            st.caption(f"Err: {st.session_state['distilbert_load_error'][:95]}")

        render_html('<div class="sb-section-tag">LIME PROBE CONFIG</div>')
        lime_num_features = st.slider("Top-K Features", min_value=5, max_value=15, value=10)
        lime_num_samples_bilstm = st.slider("Bi-LSTM Perturbations", min_value=60, max_value=300, value=150, step=30)
        lime_num_samples_bert = st.slider("DistilBERT Perturbations", min_value=40, max_value=200, value=80, step=20)

    active = st.session_state["active_view"]
    render_topbar(active, bilstm_ok=bilstm is not None, distilbert_ok=distilbert is not None, focus_mode=focus_mode)

    if active == "console":
        page_console(
            artifacts=artifacts,
            bilstm=bilstm,
            distilbert=distilbert,
            lime_num_features=lime_num_features,
            lime_num_samples_bilstm=lime_num_samples_bilstm,
            lime_num_samples_bert=lime_num_samples_bert,
        )
    elif active == "rings":
        page_rings_benchmark(artifacts)
    elif active == "cloud":
        page_corpus_cloud(artifacts, focus_mode=focus_mode)
    elif active == "bipartite":
        page_bipartite_lime(artifacts, focus_mode=focus_mode)
    else:
        page_system_spec()


if __name__ == "__main__":
    main()
