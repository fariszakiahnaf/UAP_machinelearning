"""
EduAsk — Klasifikasi Tingkat Kualitas Pertanyaan Pemrograman bagi Pelajar
Menggunakan Perbandingan Bi-LSTM dan DistilBERT Berbasis LIME.

UI/UX Architecture follows Minimalism & Swiss Style + Academic Journal Publishing
design system (Crimson Pro + Atkinson Hyperlegible + JetBrains Mono, WCAG 2.2 AA/AAA).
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
    PROJECT_ROOT,
    BiLSTMPredictor,
    DistilBertPredictor,
    load_json_artifact,
    resolve_distilbert_source,
)
from src.preprocessing import LABEL_LIST, build_combined_text
from src.ui_styles import (
    CHART_COLORS,
    CUSTOM_CSS,
    PRESET_QUESTIONS,
    QUALITY_META,
)
from src.xai_lime import (
    explain_with_lime,
    render_highlighted_text_html,
    summarize_lime_educationally,
)

# ============================================================================
# PAGE CONFIG & DESIGN SYSTEM
# ============================================================================
st.set_page_config(
    page_title="EDUASK — Klasifikasi Kualitas Pertanyaan Pemrograman (Bi-LSTM vs DistilBERT + LIME)",
    page_icon=None,
    layout="wide",
    initial_sidebar_state="collapsed",
)
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

ASSETS_DIR = PROJECT_ROOT / "assets"

PLOTLY_BASE_LAYOUT = dict(
    font=dict(family="Atkinson Hyperlegible, sans-serif", color="#0F172A", size=13),
    paper_bgcolor="#FFFFFF",
    plot_bgcolor="#FFFFFF",
    margin=dict(l=24, r=24, t=48, b=36),
)

NAV_PAGES = [
    ("overview", "Overview"),
    ("analyzer", "Analyzer"),
    ("benchmark", "Benchmark"),
    ("dataset", "Dataset"),
    ("xai", "XAI & Q&A"),
]

# Decorative SVGs strictly hidden from screen readers (aria-hidden="true")
PEN_NIB_SVG = (
    '<svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="#0F172A" stroke-width="1.9" '
    'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg">'
    '<path d="M12 19l7-7 3 3-7 7-3-3z"/>'
    '<path d="M18 13l-1.5-7.5L2 2l3.5 14.5L13 18l5-5z"/>'
    '<path d="M2 2l7.586 7.586"/>'
    '<circle cx="11" cy="11" r="2"/>'
    '</svg>'
)

ICON_BOOK_SVG = (
    '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#E2E8F0" stroke-width="1.8" '
    'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">'
    '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/>'
    '<path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/>'
    '</svg>'
)

ICON_CLOCK_SVG = (
    '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#E2E8F0" stroke-width="1.8" '
    'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">'
    '<circle cx="12" cy="12" r="9"/>'
    '<path d="M12 7v5l3 2"/>'
    '</svg>'
)


# ============================================================================
# CACHED LOADERS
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


@st.cache_data
def load_image_data_uri(filename: str) -> Optional[str]:
    path = ASSETS_DIR / filename
    if not path.exists():
        return None
    ext = path.suffix.lower().lstrip(".")
    mime = "jpeg" if ext in ("jpg", "jpeg") else ext
    b64 = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:image/{mime};base64,{b64}"


def get_secret_hf_repo() -> str:
    try:
        return str(st.secrets.get("DISTILBERT_MODEL_SOURCE", "")).strip()
    except Exception:
        return ""


def go_to_page(page_key: str) -> None:
    st.session_state["active_page"] = page_key


# ============================================================================
# REUSABLE SWISS ACADEMIC COMPONENTS (Monochrome Default -> Navy on Active)
# ============================================================================
def render_top_navbar(bilstm_ok: bool, distilbert_ok: bool) -> None:
    active = st.session_state.get("active_page", "overview")
    c_brand, c_n1, c_n2, c_n3, c_n4, c_n5, c_cta = st.columns(
        [1.55, 0.92, 0.94, 1.04, 0.92, 1.04, 1.32],
        gap="small",
    )
    with c_brand:
        st.markdown(
            f'<div class="top-brand-serif" role="banner">EDUASK {PEN_NIB_SVG}</div>',
            unsafe_allow_html=True,
        )

    for col, (key, label) in zip([c_n1, c_n2, c_n3, c_n4, c_n5], NAV_PAGES):
        with col:
            # Strict single-active highlight: only selected feature tab turns Scholarly Navy
            btn_type = "primary" if active == key else "secondary"
            if st.button(label, key=f"nav_{key}", type=btn_type, use_container_width=True):
                go_to_page(key)
                st.rerun()

    with c_cta:
        status_lbl = "2 Model Siap" if (bilstm_ok and distilbert_ok) else ("Bi-LSTM Siap" if bilstm_ok else "Status Model")
        if st.button(status_lbl, key="nav_cta_demo", type="secondary", use_container_width=True):
            go_to_page("analyzer")
            st.rerun()


def render_section_bar(title: str, subtitle: str = "") -> None:
    sub_html = f"<span>{html.escape(subtitle)}</span>" if subtitle else ""
    st.markdown(f'<div class="section-bar"><h2>{html.escape(title)}</h2>{sub_html}</div>', unsafe_allow_html=True)


def render_mono_kpis(items: List[Tuple[str, str, str, bool]]) -> None:
    cards = []
    for label, value, sub, is_dark in items:
        cls = "mono-card mono-card-dark" if is_dark else "mono-card"
        cards.append(
            f'<article class="{cls}">'
            f'<div class="mc-label">{html.escape(label)}</div>'
            f'<div class="mc-val">{html.escape(value)}</div>'
            f'<div class="mc-sub">{html.escape(sub)}</div>'
            f'</article>'
        )
    st.markdown(f'<div class="adaptive-mono-grid">{"".join(cards)}</div>', unsafe_allow_html=True)


def render_verdict_cards(results: List[Dict[str, Any]]) -> None:
    cards = []
    for res in results:
        lbl = res["predicted_label"]
        meta = QUALITY_META[lbl]
        conf_pct = res["confidence"] * 100
        cards.append(
            f'<article class="paper-verdict" style="background:{meta["bg"]}; border-color:{meta["border"]};">'
            f'<div class="verdict-top">'
            f'<span class="verdict-model">{html.escape(res["model_name"])} &middot; <strong>{meta["code"]}</strong></span>'
            f'<span class="verdict-latency">{res["latency_ms"]:.1f} ms</span></div>'
            f'<div class="verdict-badge" style="color:{meta["color"]};">{html.escape(meta["badge"])}</div>'
            f'<div><div style="display:flex; justify-content:space-between; font-size:0.84rem; color:#334155; margin-bottom:4px;">'
            f'<span>Keyakinan Prediksi</span><strong style="color:{meta["color"]}; font-family:JetBrains Mono,monospace; font-variant-numeric:tabular-nums;">{conf_pct:.2f}%</strong></div>'
            f'<div class="progress-track" role="progressbar" aria-valuenow="{conf_pct:.0f}" aria-valuemin="0" aria-valuemax="100">'
            f'<div class="progress-fill" style="width:{min(100.0, conf_pct):.1f}%; background:{meta["bar"]};"></div></div></div>'
            f'<div style="font-size:0.88rem; color:#334155; line-height:1.55;">{html.escape(meta["summary"])}</div>'
            f'</article>'
        )
    st.markdown(f'<div class="paper-verdict-grid">{"".join(cards)}</div>', unsafe_allow_html=True)


def render_coaching_panel(rubric: Dict[str, Any]) -> None:
    score = rubric["score"]
    tier_color = rubric["tier_color"]
    st.markdown(
        f'<div class="coach-summary">'
        f'<div style="display:flex; justify-content:space-between; align-items:baseline; flex-wrap:wrap; gap:8px; margin-bottom:8px;">'
        f'<div><div class="mc-label">Rubrik Edukasi Bertanya (MCVE)</div>'
        f'<div style="font-family:Crimson Pro,Georgia,serif; font-size:1.35rem; font-weight:700; color:#0F172A;">{html.escape(rubric["tier"])}</div></div>'
        f'<div style="font-family:JetBrains Mono,monospace; font-variant-numeric:tabular-nums; font-size:1.5rem; font-weight:700; color:{tier_color};">{score}<span style="font-size:0.9rem; color:#475569;">/100</span></div>'
        f'</div>'
        f'<div class="progress-track" role="progressbar" aria-valuenow="{score}" aria-valuemin="0" aria-valuemax="100" style="margin-bottom:8px;">'
        f'<div class="progress-fill" style="width:{score}%; background:{tier_color};"></div></div>'
        f'<div style="font-size:0.85rem; color:#334155;">Terpenuhi <strong>{rubric["passed_count"]} dari {rubric["total_checks"]}</strong> kriteria &middot; {rubric["word_count"]} kata &middot; {rubric["tag_count"]} tag pemrograman</div>'
        f'</div>',
        unsafe_allow_html=True,
    )
    tiles = []
    for chk in rubric["checks"]:
        pill_cls = "pill-pass" if chk["passed"] else "pill-warn"
        pill_txt = f"LULUS · {chk['points']}/{chk['max_points']}" if chk["passed"] else f"REVISI · {chk['points']}/{chk['max_points']}"
        tiles.append(
            f'<article class="coach-tile">'
            f'<div class="coach-tile-head"><span class="coach-tile-title">{html.escape(chk["criterion"])}</span>'
            f'<span class="status-pill {pill_cls}">{pill_txt}</span></div>'
            f'<div style="font-size:0.86rem; color:#334155; line-height:1.5;">{html.escape(chk["advice"])}</div>'
            f'</article>'
        )
    st.markdown(f'<div class="coach-grid">{"".join(tiles)}</div>', unsafe_allow_html=True)


def style_plotly_axes(fig: go.Figure) -> go.Figure:
    fig.update_xaxes(showgrid=False, linecolor="#CBD5E1", tickfont=dict(color="#334155"))
    fig.update_yaxes(gridcolor="#E2E8F0", zerolinecolor="#CBD5E1", tickfont=dict(color="#334155"))
    return fig


def make_probability_chart(results: List[Dict[str, Any]]) -> go.Figure:
    fig = go.Figure()
    for i, res in enumerate(results):
        probs = [res["probabilities"][c] * 100 for c in LABEL_LIST]
        is_bilstm = "Bi-LSTM" in res["model_name"]
        marker_cfg = (
            dict(color=CHART_COLORS["bilstm"], pattern=dict(shape="/", fgcolor="#FFFFFF", solidity=0.35))
            if is_bilstm
            else dict(color=CHART_COLORS["primary_navy"])
        )
        fig.add_trace(
            go.Bar(
                name=res["model_name"],
                x=LABEL_LIST,
                y=probs,
                text=[f"{p:.1f}%" for p in probs],
                textposition="outside",
                marker=marker_cfg,
            )
        )
    fig.update_layout(
        **PLOTLY_BASE_LAYOUT,
        barmode="group",
        title="Distribusi Probabilitas Kelas (%)",
        yaxis=dict(title="Probabilitas (%)", range=[0, 114]),
        xaxis=dict(title="Kelas Kualitas"),
        height=330,
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
    )
    return style_plotly_axes(fig)


def make_lime_bar_chart(features: List[Dict[str, Any]], title: str) -> go.Figure:
    """Colorblind-safe LIME chart: Scholarly Navy (+) solid vs Citation Amber (-) hatched."""
    ordered = list(reversed(features))
    words = [f["word"] for f in ordered]
    weights = [f["weight"] for f in ordered]
    colors = [CHART_COLORS["primary_navy"] if w >= 0 else CHART_COLORS["citation_gold"] for w in weights]
    patterns = ["" if w >= 0 else "/" for w in weights]
    fig = go.Figure(
        go.Bar(
            x=weights,
            y=words,
            orientation="h",
            marker=dict(color=colors, pattern=dict(shape=patterns, fgcolor="#FFFFFF", solidity=0.3)),
            text=[f"{w:+.3f}" for w in weights],
            textposition="outside",
        )
    )
    fig.add_vline(x=0, line_width=1.4, line_color="#334155")
    fig.update_layout(
        **PLOTLY_BASE_LAYOUT,
        title=title,
        xaxis_title="Bobot LIME (+ Mendukung [Biru] / - Menolak [Amber Bergaris])",
        yaxis_title="",
        height=335,
    )
    fig.update_xaxes(gridcolor="#E2E8F0", zeroline=False, tickfont=dict(color="#334155"))
    fig.update_yaxes(showgrid=False, tickfont=dict(color="#0F172A"))
    return fig


# ============================================================================
# PAGE 1: SWISS ACADEMIC MONOCHROME HERO OVERVIEW
# ============================================================================
def page_overview(artifacts: Dict[str, Any]) -> None:
    res = artifacts["results"]
    bi = res["bilstm"] if res else {"accuracy": 0.7154, "f1_macro": 0.7178, "roc_auc_macro": 0.8809, "cpu_latency_ms": 17.79, "model_size_mb": 20.67}
    dt = res["distilbert"] if res else {"accuracy": 0.7534, "f1_macro": 0.7523, "roc_auc_macro": 0.9045, "cpu_latency_ms": 212.0, "model_size_mb": 128.4}

    hero_img_uri = load_image_data_uri("hero_pen.jpg")
    if hero_img_uri:
        img_tag = f'<img src="{hero_img_uri}" alt="Foto makro pena tinta hitam-putih dengan goresan sketsa akademik di atas kertas katun"/>'
    else:
        img_tag = '<div style="aspect-ratio:16/10; display:flex; align-items:center; justify-content:center; color:#0F172A;">Ilustrasi Pena Akademik</div>'

    hero_stage_html = (
        '<section class="hero-stage" aria-label="Pengantar EduAsk AI">'
        '<div class="hero-grid-v1" aria-hidden="true"></div>'
        '<div class="hero-grid-v2" aria-hidden="true"></div>'
        '<div class="hero-grid-h1" aria-hidden="true"></div>'
        '<div class="hero-inner-grid">'
        '<div>'
        '<div class="hero-kicker">UAP Pembelajaran Mesin &middot; Tema Education &middot; UMM</div>'
        '<h1 class="hero-serif-display">'
        'ASK'
        '<span class="line-indent">SM<em>A</em>RTER</span>'
        'QUESTI<em>O</em>NS'
        '</h1>'
        '<p class="hero-lead">Klasifikasi tingkat kualitas pertanyaan pemrograman bagi pelajar menggunakan perbandingan '
        '<strong>Bi-LSTM</strong> dan <strong>DistilBERT</strong> berbasis <strong>Explainable AI (LIME)</strong>.</p>'
        '</div>'
        '<figure class="artwork-frame-wrap" style="margin:0;">'
        '<span class="crosshair ch-tl" aria-hidden="true"></span>'
        '<span class="crosshair ch-tr" aria-hidden="true"></span>'
        '<span class="crosshair ch-bl" aria-hidden="true"></span>'
        '<span class="crosshair ch-br" aria-hidden="true"></span>'
        f'{img_tag}'
        '<figcaption class="artwork-caption">Academic Ink &middot; 60k Stack Overflow</figcaption>'
        '</figure>'
        '</div>'
        '<div class="hero-footer-row">'
        '<div>'
        '<div style="font-size:0.9rem; color:#E2E8F0; line-height:1.65; max-width:46ch;">'
        'Dirancang bebas <em>data leakage</em> HTML/Markdown agar penilaian kualitas pertanyaan teks polos pelajar '
        'akurat, transparan per kata kunci, dan mudah dipelajari.'
        '</div>'
        '</div>'
        '<div class="glass-stat-grid">'
        '<div class="glass-stat-card">'
        '<div class="glass-stat-val">60,000</div>'
        f'<div class="glass-stat-foot"><span>Pertanyaan Stack Overflow</span>{ICON_BOOK_SVG}</div>'
        '</div>'
        '<div class="glass-stat-card">'
        f'<div class="glass-stat-val">{dt["roc_auc_macro"]*100:.1f}%</div>'
        f'<div class="glass-stat-foot"><span>DistilBERT ROC-AUC</span>{ICON_CLOCK_SVG}</div>'
        '</div>'
        '</div>'
        '</div>'
        '</section>'
    )
    st.markdown(hero_stage_html, unsafe_allow_html=True)

    # Single clear Primary CTA + subordinate monochrome actions (ui-ux-pro-max primary-action rule)
    b1, b2, b3, b4 = st.columns([1.25, 1.25, 1.15, 1.15], gap="small")
    with b1:
        if st.button("Mulai Analisis & LIME", key="hero_btn_analyze", type="primary", use_container_width=True):
            go_to_page("analyzer")
            st.rerun()
    with b2:
        if st.button("Perbandingan Model", key="hero_btn_bench", type="secondary", use_container_width=True):
            go_to_page("benchmark")
            st.rerun()
    with b3:
        if st.button("Eksplorasi Dataset 60k", key="hero_btn_eda", type="secondary", use_container_width=True):
            go_to_page("dataset")
            st.rerun()
    with b4:
        if st.button("Galeri LIME & Q&A", key="hero_btn_xai", type="secondary", use_container_width=True):
            go_to_page("xai")
            st.rerun()

    render_section_bar("Ringkasan Hasil Eksperimen", "Dievaluasi pada 15.000 data hold-out Test Set (valid.csv)")
    render_mono_kpis([
        ("Accuracy DistilBERT", f"{dt['accuracy']*100:.2f}%", f"+{(dt['accuracy']-bi['accuracy'])*100:.2f}% vs Bi-LSTM ({bi['accuracy']*100:.2f}%)", True),
        ("Macro F1-Score", f"{dt['f1_macro']*100:.2f}%", f"Bi-LSTM: {bi['f1_macro']*100:.2f}% · McNemar p < 0.001", False),
        ("HQ Class ROC-AUC", "96.68%", "DistilBERT F1 kelas HQ 87.51% (Recall 88.32%)", False),
        ("Latensi CPU Bi-LSTM", f"{bi['cpu_latency_ms']} ms", f"11.9× lebih cepat dari DistilBERT ({dt['cpu_latency_ms']} ms)", True),
    ])

    render_section_bar("Dua Arsitektur Deep Learning yang Dibandingkan", "Recurrent Attention dari nol vs Pretrained Transformer")
    st.markdown(
        '<div class="adaptive-mono-grid" style="grid-template-columns:repeat(auto-fit, minmax(300px, 1fr));">'
        '<article class="mono-card" style="gap:10px;">'
        '<div class="mc-label">Model 01 &middot; Recurrent Deep Learning</div>'
        '<div style="font-family:Crimson Pro,Georgia,serif; font-size:1.4rem; font-weight:700;">Bi-LSTM + Masked Self-Attention</div>'
        '<div class="mc-sub" style="line-height:1.65;">'
        '<strong>Backbone:</strong> Embedding (35k vocab Train-only) &rarr; SpatialDropout1D &rarr; 2-Layer Packed Bi-LSTM (hidden 128&times;2).<br>'
        '<strong>Pooling:</strong> Masked Additive Self-Attention + Masked Global Max Pooling (512-d) &rarr; LayerNorm &rarr; GELU.<br>'
        '<strong>Profil:</strong> 5,24M parameter &middot; 20.67 MB &middot; <strong>17.79 ms CPU</strong> &middot; Accuracy 71.54% &middot; ROC-AUC 88.09%.</div>'
        '</article>'
        '<article class="mono-card mono-card-dark" style="gap:10px;">'
        '<div class="mc-label">Model 02 &middot; Pretrained Transformer (Akurasi Terbaik)</div>'
        '<div style="font-family:Crimson Pro,Georgia,serif; font-size:1.4rem; font-weight:700; color:#FFFFFF;">Fine-Tuned DistilBERT (distilbert-base-uncased)</div>'
        '<div class="mc-sub" style="line-height:1.65;">'
        '<strong>Backbone:</strong> 6 Transformer Encoder layers hasil knowledge distillation BERT, 12 heads, WordPiece subword.<br>'
        '<strong>Optimasi:</strong> Dynamic Batch Padding, AdamW, Cosine Warmup 10%, Label Smoothing 0.05, FP16 Safetensors.<br>'
        '<strong>Profil:</strong> 66,96M parameter &middot; 128.40 MB &middot; <strong>Accuracy 75.34%</strong> &middot; <strong>ROC-AUC 90.45%</strong>.</div>'
        '</article>'
        '</div>',
        unsafe_allow_html=True,
    )

    with st.expander("Checklist Pemenuhan Kriteria Modul UAP Pembelajaran Mesin"):
        checklist_df = pd.DataFrame([
            {"Kriteria Modul UAP": "Tipe Data Teks (min. 50.000 data)", "Implementasi Proyek": "60.000 pertanyaan Stack Overflow (train 45k + valid 15k) — 0% augmentasi", "Status": "Terpenuhi"},
            {"Kriteria Modul UAP": "Minimal 2 Model Deep Learning", "Implementasi Proyek": "Bi-LSTM + Masked Self-Attention vs Fine-Tuned DistilBERT", "Status": "Terpenuhi"},
            {"Kriteria Modul UAP": "Perbandingan & Analisis Metrik", "Implementasi Proyek": "Accuracy, Macro/Weighted F1, Precision, Recall, ROC-AUC, Confusion Matrix, McNemar Test, Latensi CPU", "Status": "Terpenuhi"},
            {"Kriteria Modul UAP": "Creative Web AI + XAI (LIME)", "Implementasi Proyek": "Web EduAsk (Swiss Academic UI) + Live LIME + Rubrik Edukasi MCVE + Batch CSV", "Status": "Terpenuhi"},
            {"Kriteria Modul UAP": "Accuracy Improvement & Anti-Leakage", "Implementasi Proyek": "Unified HTML+MD Cleaning, OneCycleLR, Cosine Warmup, Label Smoothing, Dynamic Padding", "Status": "Terpenuhi"},
            {"Kriteria Modul UAP": "Dokumentasi, PDM & GitHub", "Implementasi Proyek": "README.md 5 bagian wajib, pyproject.toml (PDM), requirements.txt, Live Streamlit Cloud", "Status": "Terpenuhi"},
        ])
        st.dataframe(checklist_df, use_container_width=True, hide_index=True)


# ============================================================================
# PAGE 2: LIVE QUESTION ANALYZER + LIME XAI + EDUCATIONAL COACH
# ============================================================================
def page_analyzer(
    bilstm: Optional[BiLSTMPredictor],
    distilbert: Optional[DistilBertPredictor],
    lime_num_features: int,
    lime_num_samples_bilstm: int,
    lime_num_samples_bert: int,
) -> None:
    render_section_bar(
        "Uji & Analisis Pertanyaan Pemrograman",
        "Prediksi langsung Bi-LSTM vs DistilBERT dengan penjelasan LIME dan rubrik edukasi MCVE",
    )

    for k, default in [("input_title", ""), ("input_tags", ""), ("input_body", ""), ("analysis_history", [])]:
        if k not in st.session_state:
            st.session_state[k] = default

    pcol1, pcol2 = st.columns([3.5, 1.0])
    with pcol1:
        selected_preset = st.selectbox(
            "Contoh Pertanyaan Siap Uji (Opsional)",
            options=list(PRESET_QUESTIONS.keys()),
            key="preset_dropdown",
        )
    with pcol2:
        st.markdown('<div style="height:28px;"></div>', unsafe_allow_html=True)
        if st.button("Muat Contoh", type="secondary", use_container_width=True):
            preset = PRESET_QUESTIONS[selected_preset]
            st.session_state["input_title"] = preset["title"]
            st.session_state["input_tags"] = preset["tags"]
            st.session_state["input_body"] = preset["body"]
            st.session_state["preset_hint"] = preset["hint"]
            st.rerun()

    if st.session_state.get("preset_hint"):
        st.markdown(
            f'<div class="mono-callout"><strong>Catatan Sampel:</strong> {html.escape(st.session_state["preset_hint"])}</div>',
            unsafe_allow_html=True,
        )

    with st.form("question_analyzer_form", clear_on_submit=False):
        c1, c2 = st.columns([2.2, 1.0])
        with c1:
            title_in = st.text_input(
                "Judul Pertanyaan (Title) *",
                value=st.session_state["input_title"],
                placeholder="Contoh: KeyError when merging two Pandas DataFrames on datetime column",
                help="Wajib diisi (atau isi Body). Ringkas inti masalah dan teknologi yang digunakan dalam 4–20 kata.",
            )
        with c2:
            tags_in = st.text_input(
                "Tag Pemrograman (Tags)",
                value=st.session_state["input_tags"],
                placeholder="python, pandas, dataframe",
                help="Pisahkan dengan koma atau spasi (1–5 tag relevan).",
            )

        body_in = st.text_area(
            "Isi Pertanyaan, Potongan Kode & Pesan Error (Body) *",
            value=st.session_state["input_body"],
            height=180,
            placeholder="Jelaskan inti masalah, sertakan potongan kode minimal (MCVE), pesan error/traceback, dan langkah yang sudah dicoba...",
            help="Mendukung teks polos, Markdown (```kode```), maupun HTML—akan dinormalisasi otomatis secara simetris.",
        )

        opt1, opt2 = st.columns([1.9, 1.1])
        with opt1:
            model_choice = st.radio(
                "Mode Model",
                options=[
                    "Bandingkan Keduanya (Bi-LSTM vs DistilBERT)",
                    "Bi-LSTM + Attention (Cepat)",
                    "DistilBERT (Fine-Tuned)",
                ],
                horizontal=True,
            )
        with opt2:
            st.markdown('<div style="height:26px;"></div>', unsafe_allow_html=True)
            enable_lime = st.checkbox("Aktifkan Explainable AI (LIME)", value=True)

        submitted = st.form_submit_button("Analisis Kualitas Pertanyaan", type="primary", use_container_width=True)

    if submitted:
        st.session_state["input_title"] = title_in
        st.session_state["input_tags"] = tags_in
        st.session_state["input_body"] = body_in

        if not title_in.strip() and not body_in.strip():
            st.markdown(
                '<div class="error-alert-box" role="alert"><strong>Input belum lengkap:</strong> '
                'Mohon isi minimal <strong>Judul Pertanyaan</strong> atau <strong>Isi Pertanyaan</strong> terlebih dahulu, '
                'atau pilih contoh pertanyaan di bagian atas lalu klik <em>Muat Contoh</em>.</div>',
                unsafe_allow_html=True,
            )
            return

        run_bilstm = model_choice in ("Bandingkan Keduanya (Bi-LSTM vs DistilBERT)", "Bi-LSTM + Attention (Cepat)")
        run_bert = model_choice in ("Bandingkan Keduanya (Bi-LSTM vs DistilBERT)", "DistilBERT (Fine-Tuned)")

        results: List[Dict[str, Any]] = []
        lime_outputs: Dict[str, Dict[str, Any]] = {}
        combined_clean = build_combined_text(title_in, body_in, tags_in)

        if run_bilstm:
            if bilstm is None:
                st.error("Model Bi-LSTM tidak ditemukan di `artifacts/bilstm_model/`.")
            else:
                res_bi = bilstm.predict_single(title_in, body_in, tags_in)
                results.append(res_bi)
                if enable_lime:
                    with st.spinner(f"Menghitung atribusi LIME untuk Bi-LSTM ({lime_num_samples_bilstm} sampel)..."):
                        lime_outputs["Bi-LSTM + Attention"] = explain_with_lime(
                            combined_clean,
                            bilstm.predict_proba,
                            res_bi["predicted_id"],
                            num_features=lime_num_features,
                            num_samples=lime_num_samples_bilstm,
                        )

        if run_bert:
            if distilbert is None:
                st.markdown(
                    '<div class="mono-callout" role="status"><strong>Inferensi Live DistilBERT Belum Aktif:</strong> letakkan <code>uap_distilbert_model.zip</code> '
                    'di folder root proyek atau buka Sidebar (ikon <code>&gt;</code> kiri atas) untuk mengisi Hugging Face Repo ID. '
                    'Seluruh metrik &amp; galeri LIME DistilBERT dari Colab tetap tersedia di menu Benchmark &amp; XAI.</div>',
                    unsafe_allow_html=True,
                )
            else:
                res_dt = distilbert.predict_single(title_in, body_in, tags_in)
                results.append(res_dt)
                if enable_lime:
                    with st.spinner(f"Menghitung atribusi LIME untuk DistilBERT ({lime_num_samples_bert} sampel)..."):
                        lime_outputs["DistilBERT (Fine-Tuned)"] = explain_with_lime(
                            combined_clean,
                            distilbert.predict_proba,
                            res_dt["predicted_id"],
                            num_features=lime_num_features,
                            num_samples=lime_num_samples_bert,
                        )

        if not results:
            return

        hist_entry = {"Judul": title_in[:64] + ("..." if len(title_in) > 64 else ""), "Tag": tags_in or "-"}
        for r in results:
            short_key = "Bi-LSTM" if "Bi-LSTM" in r["model_name"] else "DistilBERT"
            hist_entry[short_key] = f"{r['predicted_label']} ({r['confidence']*100:.1f}%)"
        st.session_state["analysis_history"].insert(0, hist_entry)
        st.session_state["analysis_history"] = st.session_state["analysis_history"][:10]

        render_section_bar("Hasil Klasifikasi", "Prediksi kelas kualitas dan tingkat keyakinan model")

        if len(results) == 2:
            if results[0]["predicted_label"] == results[1]["predicted_label"]:
                lbl = results[0]["predicted_label"]
                st.markdown(
                    f'<div class="mono-callout" role="status" style="border-left-color:#166534; background:#F0FDF4; color:#14532D;">'
                    f'<strong>Konsensus Model:</strong> Bi-LSTM dan DistilBERT sepakat memprediksi kelas <strong>{lbl}</strong> ({QUALITY_META[lbl]["short_id"]}).</div>',
                    unsafe_allow_html=True,
                )
            else:
                st.markdown(
                    f'<div class="mono-callout" role="status" style="border-left-color:#B45309; background:#FFFBEB; color:#78350F;">'
                    f'<strong>Perbedaan Prediksi:</strong> Bi-LSTM memprediksi <strong>{results[0]["predicted_label"]}</strong> ({results[0]["confidence"]*100:.1f}%), '
                    f'sedangkan DistilBERT memprediksi <strong>{results[1]["predicted_label"]}</strong> ({results[1]["confidence"]*100:.1f}%).</div>',
                    unsafe_allow_html=True,
                )

        render_verdict_cards(results)
        st.plotly_chart(make_probability_chart(results), use_container_width=True)

        with st.expander("Pratinjau Teks Hasil Unified Preprocessing (HTML + Markdown Simetris)"):
            st.code(combined_clean, language="text")

        if enable_lime and lime_outputs:
            render_section_bar(
                "Penjelasan Explainable AI (LIME)",
                "Garis solid biru (+) = mendukung prediksi · Garis putus-putus amber (−) = melemahkan prediksi",
            )
            lime_cols = st.columns(len(lime_outputs))
            for col, (m_name, lime_res) in zip(lime_cols, lime_outputs.items()):
                with col:
                    st.markdown(f"**{m_name}** · Target `{lime_res['target_label']}`")
                    st.markdown(render_highlighted_text_html(combined_clean, lime_res["features"]), unsafe_allow_html=True)
                    st.plotly_chart(
                        make_lime_bar_chart(lime_res["features"], f"Top-{len(lime_res['features'])} Atribusi Kata ({m_name})"),
                        use_container_width=True,
                    )
                    st.markdown(summarize_lime_educationally(lime_res["target_label"], lime_res["features"]))

        render_section_bar("Umpan Balik Edukasi Pertanyaan", "Evaluasi 6 kriteria pertanyaan pemrograman efektif (MCVE)")
        render_coaching_panel(evaluate_question_rubric(title_in, body_in, tags_in))

    if st.session_state["analysis_history"]:
        with st.expander(f"Riwayat Analisis Sesi Ini ({len(st.session_state['analysis_history'])} pertanyaan)"):
            st.dataframe(pd.DataFrame(st.session_state["analysis_history"]), use_container_width=True, hide_index=True)

    with st.expander("Evaluasi Batch CSV (Unggah Daftar Pertanyaan Pelajar)"):
        st.caption("Unggah file `.csv` dengan kolom `Title`, `Body`, dan opsional `Tags` (maks. 200 baris per batch).")
        uploaded_csv = st.file_uploader("Pilih file CSV pertanyaan pelajar", type=["csv"])
        if uploaded_csv is not None:
            batch_df = pd.read_csv(uploaded_csv)
            if "Title" not in batch_df.columns or "Body" not in batch_df.columns:
                st.markdown(
                    '<div class="error-alert-box" role="alert"><strong>Format kolom tidak sesuai:</strong> '
                    'File CSV wajib memuat kolom <code>Title</code> dan <code>Body</code> (opsional: <code>Tags</code>).</div>',
                    unsafe_allow_html=True,
                )
            else:
                batch_df = batch_df.head(200).copy()
                if "Tags" not in batch_df.columns:
                    batch_df["Tags"] = ""
                if st.button("Jalankan Klasifikasi Batch", type="primary"):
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
                    st.download_button(
                        "Unduh Hasil Batch (.csv)",
                        data=batch_df.to_csv(index=False).encode("utf-8"),
                        file_name="hasil_klasifikasi_pertanyaan_pelajar.csv",
                        mime="text/csv",
                    )


# ============================================================================
# PAGE 3: BENCHMARK COMPARISON (Accessible Pattern + Color Charts)
# ============================================================================
def page_benchmark(artifacts: Dict[str, Any]) -> None:
    render_section_bar(
        "Perbandingan Performa Model",
        "Official Hold-Out Test Set: 15.000 pertanyaan Stack Overflow yang tidak terlihat saat training",
    )
    res = artifacts["results"]
    if not res:
        st.error("File `artifacts/metrics/results_summary.json` tidak ditemukan.")
        return

    bi, dt, cmp = res["bilstm"], res["distilbert"], res["comparison"]
    speedup = dt["cpu_latency_ms"] / max(bi["cpu_latency_ms"], 0.01)

    render_mono_kpis([
        ("Accuracy · DistilBERT", f"{dt['accuracy']*100:.2f}%", f"+{cmp['accuracy_diff']*100:.2f}% dibanding Bi-LSTM ({bi['accuracy']*100:.2f}%)", True),
        ("Macro F1-Score", f"{dt['f1_macro']*100:.2f}%", f"+{cmp['f1_macro_diff']*100:.2f}% dibanding Bi-LSTM ({bi['f1_macro']*100:.2f}%)", False),
        ("ROC-AUC OvR Macro", f"{dt['roc_auc_macro']*100:.2f}%", f"Bi-LSTM: {bi['roc_auc_macro']*100:.2f}% · HQ AUC: {dt['roc_auc_per_class']['HQ']*100:.2f}%", False),
        ("Kecepatan CPU Bi-LSTM", f"{speedup:.1f}×", f"{bi['cpu_latency_ms']} ms vs {dt['cpu_latency_ms']} ms · McNemar p < 0.001", True),
    ])

    bi_bar_marker = dict(color=CHART_COLORS["bilstm"], pattern=dict(shape="/", fgcolor="#FFFFFF", solidity=0.35))
    dt_bar_marker = dict(color=CHART_COLORS["distilbert"])

    c1, c2 = st.columns(2)
    with c1:
        overall_metrics = ["Accuracy", "Macro-F1", "Precision", "Recall", "ROC-AUC"]
        bi_vals = [bi["accuracy"]*100, bi["f1_macro"]*100, bi["precision_macro"]*100, bi["recall_macro"]*100, bi["roc_auc_macro"]*100]
        dt_vals = [dt["accuracy"]*100, dt["f1_macro"]*100, dt["precision_macro"]*100, dt["recall_macro"]*100, dt["roc_auc_macro"]*100]
        fig_ov = go.Figure()
        fig_ov.add_trace(go.Bar(name="Bi-LSTM + Attention (Arsir)", x=overall_metrics, y=bi_vals, text=[f"{v:.2f}%" for v in bi_vals], textposition="outside", marker=bi_bar_marker))
        fig_ov.add_trace(go.Bar(name="DistilBERT (Solid)", x=overall_metrics, y=dt_vals, text=[f"{v:.2f}%" for v in dt_vals], textposition="outside", marker=dt_bar_marker))
        fig_ov.update_layout(**PLOTLY_BASE_LAYOUT, barmode="group", title="Metrik Keseluruhan (15.000 Data Uji)", yaxis=dict(title="Skor (%)", range=[0, 112]), height=365, legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1))
        st.plotly_chart(style_plotly_axes(fig_ov), use_container_width=True)

    with c2:
        bi_cls = [bi["classification_report"][c]["f1-score"] * 100 for c in LABEL_LIST]
        dt_cls = [dt["classification_report"][c]["f1-score"] * 100 for c in LABEL_LIST]
        fig_cls = go.Figure()
        fig_cls.add_trace(go.Bar(name="Bi-LSTM + Attention (Arsir)", x=LABEL_LIST, y=bi_cls, text=[f"{v:.2f}%" for v in bi_cls], textposition="outside", marker=bi_bar_marker))
        fig_cls.add_trace(go.Bar(name="DistilBERT (Solid)", x=LABEL_LIST, y=dt_cls, text=[f"{v:.2f}%" for v in dt_cls], textposition="outside", marker=dt_bar_marker))
        fig_cls.update_layout(**PLOTLY_BASE_LAYOUT, barmode="group", title="F1-Score per Kelas Kualitas", yaxis=dict(title="F1-Score (%)", range=[0, 112]), height=365, legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1))
        st.plotly_chart(style_plotly_axes(fig_cls), use_container_width=True)

    hist_bi, hist_dt = artifacts["bilstm_history"], artifacts["distilbert_history"]
    if hist_bi and hist_dt:
        render_section_bar("Kurva Pembelajaran", "Konvergensi Train (garis solid) vs Validation (garis putus-putus) Macro-F1")
        lc1, lc2 = st.columns(2)
        df_bi, df_dt = pd.DataFrame(hist_bi), pd.DataFrame(hist_dt)
        with lc1:
            fig_l1 = go.Figure()
            fig_l1.add_trace(go.Scatter(x=df_bi["epoch"], y=df_bi["train_f1_macro"]*100, mode="lines+markers", name="Train Macro-F1", marker=dict(symbol="circle", size=7), line=dict(color=CHART_COLORS["distilbert"], width=2.2)))
            fig_l1.add_trace(go.Scatter(x=df_bi["epoch"], y=df_bi["val_f1_macro"]*100, mode="lines+markers", name="Val Macro-F1", marker=dict(symbol="diamond", size=8), line=dict(color=CHART_COLORS["primary_navy"], width=2.2, dash="dash")))
            fig_l1.update_layout(**PLOTLY_BASE_LAYOUT, title="Bi-LSTM + Attention (Best Val: Epoch 7 · 71.57%)", xaxis_title="Epoch", yaxis_title="Macro-F1 (%)", height=320)
            st.plotly_chart(style_plotly_axes(fig_l1), use_container_width=True)
        with lc2:
            fig_l2 = go.Figure()
            fig_l2.add_trace(go.Scatter(x=df_dt["epoch"], y=df_dt["train_f1_macro"]*100, mode="lines+markers", name="Train Macro-F1", marker=dict(symbol="circle", size=7), line=dict(color=CHART_COLORS["distilbert"], width=2.2)))
            fig_l2.add_trace(go.Scatter(x=df_dt["epoch"], y=df_dt["val_f1_macro"]*100, mode="lines+markers", name="Val Macro-F1", marker=dict(symbol="diamond", size=8), line=dict(color=CHART_COLORS["primary_navy"], width=2.2, dash="dash")))
            fig_l2.update_layout(**PLOTLY_BASE_LAYOUT, title="DistilBERT Fine-Tuned (Best Val: Epoch 3 · 75.47%)", xaxis_title="Epoch", yaxis_title="Macro-F1 (%)", xaxis=dict(dtick=1), height=320)
            st.plotly_chart(style_plotly_axes(fig_l2), use_container_width=True)

    render_section_bar("Ringkasan Komputasi & Uji Signifikansi McNemar", "Alternatif tabel aksesibel dan analisis trade-off")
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

    cont = cmp["contingency"]
    mc1, mc2 = st.columns([1.15, 1.0])
    with mc1:
        st.markdown(
            f"""
            **Interpretasi Statistik & Error:**
            - **Keunggulan Signifikan:** DistilBERT unggul **+3.80% Accuracy** (`75.34%` vs `71.54%`), **+3.45% Macro-F1** (`75.23%` vs `71.78%`), dan **+2.36% ROC-AUC** (`90.45%` vs `88.09%`).
            - **Uji McNemar:** $\\chi^2 = {cmp['mcnemar_test']['chi2_statistic']:.2f}$, $p < 0.001$ (sangat signifikan). Kesepakatan prediksi kedua model **{cmp['prediction_agreement_rate']*100:.2f}%**, dengan DistilBERT memperbaiki **{cont['distilbert_only_correct']:,}** kesalahan Bi-LSTM (vs {cont['bilstm_only_correct']:,} sebaliknya).
            - **Pola Confusion Matrix:** Pemisahan pertanyaan berkualitas tinggi (`HQ`) sangat kuat (DistilBERT F1 **87.51%**, AUC **96.68%**), sedangkan tumpang tindih utama berada antara `LQ_EDIT` dan `LQ_CLOSE` (~32%) yang sama-sama pertanyaan berkualitas rendah.
            - **Trade-off Deployment:** Bi-LSTM **11.9× lebih cepat di CPU** (`17.79 ms`) dan **6.2× lebih ringan** (`20.67 MB`), sementara DistilBERT memberikan presisi tertinggi.
            """
        )
    with mc2:
        vals_c = [cont["both_correct"], cont["distilbert_only_correct"], cont["bilstm_only_correct"], cont["both_wrong"]]
        fig_cont = go.Figure(go.Bar(
            x=["Keduanya Benar", "DistilBERT Benar", "Bi-LSTM Benar", "Keduanya Salah"],
            y=vals_c,
            marker=dict(
                color=["#0F172A", "#1E3A5F", "#64748B", "#CBD5E1"],
                pattern=dict(shape=["", "", "/", "x"], fgcolor="#FFFFFF", solidity=0.25),
            ),
            text=[f"{v:,}" for v in vals_c],
            textposition="outside",
        ))
        fig_cont.update_layout(**PLOTLY_BASE_LAYOUT, title="Kesepakatan Prediksi (15.000 Data Uji)", yaxis=dict(title="Jumlah Sampel", range=[0, max(vals_c)*1.18]), height=320)
        st.plotly_chart(style_plotly_axes(fig_cont), use_container_width=True)

    with st.expander("Grafik Evaluasi Resolusi Tinggi (300 DPI dari Colab)"):
        for fname, caption in [
            ("05_confusion_matrices_comparison.png", "Confusion Matrix Side-by-Side (15.000 Data Uji)"),
            ("06_roc_curves_comparison.png", "Kurva ROC-AUC Multi-Kelas (One-vs-Rest)"),
            ("04_training_curves_comparison.png", "Kurva Loss & Macro-F1 Training vs Validation"),
            ("07_model_benchmark_comparison.png", "Ringkasan Perbandingan Metrik & Per-Class F1"),
        ]:
            fpath = FIGURES_DIR / fname
            if fpath.exists():
                st.image(str(fpath), caption=caption, use_container_width=True)


# ============================================================================
# PAGE 4: DATASET & ANTI-LEAKAGE AUDIT
# ============================================================================
def page_dataset(artifacts: Dict[str, Any]) -> None:
    render_section_bar(
        "Eksplorasi Dataset & Audit Anti-Leakage",
        "60k Stack Overflow Questions with Quality Rating (imoore/60k-stack-overflow-questions-with-quality-rate)",
    )
    eda = artifacts["eda"]
    if not eda:
        st.error("File `artifacts/metrics/eda_stats.json` tidak ditemukan.")
        return

    render_mono_kpis([
        ("Total Pertanyaan", f"{eda['total_rows']:,}", "Lolos syarat minimal 50.000 teks · 0% augmentasi", True),
        ("Split Train / Val / Test", "40.5k / 4.5k / 15k", "Stratified — bebas kebocoran data", False),
        ("Keseimbangan Kelas", "20k : 20k : 20k", "Seimbang sempurna 1:1:1 (HQ, LQ_EDIT, LQ_CLOSE)", False),
        ("Median Panjang Teks", f"{int(eda['overall_word_count_percentiles']['p50'])} kata", f"P90 = {int(eda['overall_word_count_percentiles']['p90'])} kata · MAX_LEN = 256", True),
    ])

    leak = eda["html_leakage_audit_pct"]
    a1, a2 = st.columns([1.15, 1.0])
    with a1:
        before_y = [leak["before_cleaning"][c] for c in LABEL_LIST]
        after_y = [leak["after_cleaning"][c] for c in LABEL_LIST]
        fig_leak = go.Figure()
        fig_leak.add_trace(go.Bar(
            name="Sebelum Cleaning (Arsir)", x=LABEL_LIST, y=before_y,
            text=[f"{v:.1f}%" for v in before_y], textposition="outside",
            marker=dict(color=CHART_COLORS["citation_gold"], pattern=dict(shape="/", fgcolor="#FFFFFF", solidity=0.3)),
        ))
        fig_leak.add_trace(go.Bar(
            name="Sesudah Unified Cleaning (Solid)", x=LABEL_LIST, y=after_y,
            text=[f"{v:.2f}%" for v in after_y], textposition="outside",
            marker=dict(color=CHART_COLORS["primary_navy"]),
        ))
        fig_leak.update_layout(**PLOTLY_BASE_LAYOUT, barmode="group", title="Audit Tag HTML Mentah Sebelum vs Sesudah Cleaning", yaxis=dict(title="% Baris Mengandung Tag HTML", range=[0, 118]), height=360, legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1))
        st.plotly_chart(style_plotly_axes(fig_leak), use_container_width=True)

    with a2:
        st.markdown(
            """
            **Temuan Kritis Audit Format Dataset**

            Pada dataset mentah Kaggle, audit kami menemukan ketimpangan format markup yang berisiko memicu *shortcut learning*:
            - **Sebelum Cleaning:** `100.0%` pertanyaan **`HQ`** dan **`LQ_CLOSE`** tersimpan sebagai HTML ter-render (`<p>`, `<pre><code>`), sementara **`LQ_EDIT`** hanya `8.05%` (sebagian besar Markdown mentah).
            - **Risiko:** Tanpa normalisasi simetris, model bisa menebak `LQ_EDIT` hanya dari ketiadaan tag `<p>`—menghasilkan akurasi offline semu namun gagal saat dipakai pelajar mengetik teks polos di web.
            - **Solusi:** Pipeline *Unified HTML + Markdown Cleaning* menghapus tag markup Stack Overflow sebelum `html.unescape()` sehingga sintaks kode (`std::vector<int>`) tetap aman, menurunkan deteksi HTML menjadi `4.32%–4.75%` (sisa ~4% murni contoh kode HTML/CSS).
            """
        )

    t1, t2 = st.columns([1.2, 1.0])
    with t1:
        tags_df = pd.DataFrame(eda["top_20_tags"][:15]).iloc[::-1]
        fig_tags = go.Figure(go.Bar(
            x=tags_df["count"], y=tags_df["tag"], orientation="h",
            text=[f"{c:,}" for c in tags_df["count"]], textposition="outside",
            marker_color=CHART_COLORS["distilbert"],
        ))
        fig_tags.update_layout(**PLOTLY_BASE_LAYOUT, title="Top 15 Tag Pemrograman pada Dataset 60k", xaxis_title="Frekuensi", yaxis_title="", height=410)
        fig_tags.update_xaxes(gridcolor="#E2E8F0", range=[0, max(tags_df["count"]) * 1.16])
        fig_tags.update_yaxes(showgrid=False)
        st.plotly_chart(fig_tags, use_container_width=True)

    with t2:
        wc_rows = [
            {"Kelas": c, "Rata-rata": eda["word_count_stats"][c]["mean"], "Median": int(eda["word_count_stats"][c]["median"]), "P90": eda["word_count_stats"][c]["p90"], "Maks": eda["word_count_stats"][c]["max"]}
            for c in LABEL_LIST
        ]
        st.markdown("**Statistik Panjang Pertanyaan per Kelas (Kata)**")
        st.dataframe(pd.DataFrame(wc_rows), use_container_width=True, hide_index=True)
        st.markdown(
            '<div class="mono-callout"><strong>Temuan Edukasi:</strong> Pertanyaan <strong>HQ</strong> memiliki median <strong>111 kata</strong> '
            '(vs <code>LQ_EDIT</code> 91 kata dan <code>LQ_CLOSE</code> 81 kata), menunjukkan bahwa pelajar yang menyertakan konteks masalah, '
            'potongan kode, dan pesan error menghasilkan pertanyaan jauh lebih berkualitas.</div>',
            unsafe_allow_html=True,
        )
        st.markdown(f"Sumber resmi Kaggle: [{eda['kaggle_slug']}]({eda['kaggle_url']})")

    with st.expander("Grafik EDA Resolusi Tinggi (300 DPI)"):
        for fname, caption in [
            ("01_eda_class_distribution.png", "Distribusi Kelas dan Split Stratified 60.000 Data"),
            ("02_eda_html_leakage_audit.png", "Audit Anti-Leakage HTML vs Markdown"),
            ("03_eda_text_length_and_tags.png", "Distribusi Panjang Kata & Top 15 Tag Pemrograman"),
        ]:
            fpath = FIGURES_DIR / fname
            if fpath.exists():
                st.image(str(fpath), caption=caption, use_container_width=True)

    if artifacts["pred_sample_df"] is not None:
        with st.expander("Eksplorasi 1.000 Sampel Prediksi Test Set"):
            df_p = artifacts["pred_sample_df"]
            filter_cls = st.multiselect("Filter True Label", LABEL_LIST, default=LABEL_LIST)
            only_disagree = st.checkbox("Tampilkan hanya kasus ketika Bi-LSTM & DistilBERT berbeda prediksi", value=False)
            view_df = df_p[df_p["True_Label"].isin(filter_cls)]
            if only_disagree:
                view_df = view_df[view_df["BiLSTM_Pred"] != view_df["DistilBERT_Pred"]]
            st.dataframe(view_df.head(100), use_container_width=True, hide_index=True)


# ============================================================================
# PAGE 5: XAI LIME GALLERY, ERROR ANALYSIS & ASSISTANT Q&A
# ============================================================================
def page_xai_and_qa(artifacts: Dict[str, Any]) -> None:
    render_section_bar(
        "Galeri Perbandingan LIME & Analisis Error",
        "Garis solid biru (+) = mendukung prediksi · Garis putus-putus amber (−) = melemahkan prediksi",
    )
    lime_samples = artifacts["lime_samples"]
    error_samples = artifacts["error_samples"]

    if lime_samples:
        role_labels = {
            f"0{i+1} · {s['role'].replace('_', ' ').upper()} — {s['title'][:68]}": s
            for i, s in enumerate(lime_samples)
        }
        chosen_key = st.selectbox(
            "Pilih Kasus Uji LIME (3 konsensus kelas + 3 kasus DistilBERT mengoreksi Bi-LSTM)",
            options=list(role_labels.keys()),
        )
        sample = role_labels[chosen_key]

        st.markdown(
            f'<div class="coach-summary">'
            f'<div style="font-size:0.82rem; color:#475569; margin-bottom:6px;">'
            f'Stack Overflow <strong>#{sample["id"]}</strong> &middot; True Label: '
            f'<strong style="color:{QUALITY_META[sample["true_label"]]["color"]};">{sample["true_label"]}</strong> &middot; '
            f'Tags: <code>{html.escape(sample["tags"])}</code></div>'
            f'<div style="font-family:Crimson Pro,Georgia,serif; font-size:1.3rem; font-weight:700; color:#0F172A; margin-bottom:6px;">{html.escape(sample["title"])}</div>'
            f'<div style="font-size:0.88rem; color:#334155; line-height:1.55;">{html.escape(sample["body"][:460])}{"..." if len(sample["body"]) > 460 else ""}</div>'
            f'</div>',
            unsafe_allow_html=True,
        )

        lc1, lc2 = st.columns(2)
        for col, m_key, m_title in [(lc1, "bilstm", "Bi-LSTM + Attention"), (lc2, "distilbert", "DistilBERT (Fine-Tuned)")]:
            m_data = sample[m_key]
            pred_lbl = m_data["predicted_label"]
            conf = m_data["probabilities"][pred_lbl] * 100
            correct = pred_lbl == sample["true_label"]
            pill_cls = "pill-pass" if correct else "pill-fail"
            pill_txt = "BENAR" if correct else "KELIRU"
            with col:
                st.markdown(
                    f'<div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:8px;">'
                    f'<span style="font-weight:700; font-size:0.96rem; color:#0F172A;">{m_title} &middot; <code>{pred_lbl}</code> ({conf:.1f}%)</span>'
                    f'<span class="status-pill {pill_cls}">{pill_txt}</span></div>',
                    unsafe_allow_html=True,
                )
                st.markdown(render_highlighted_text_html(sample["combined_text"], m_data["top_features_for_predicted"]), unsafe_allow_html=True)
                st.plotly_chart(make_lime_bar_chart(m_data["top_features_for_predicted"], f"Top-10 Bobot LIME ({m_title})"), use_container_width=True)

    with st.expander("Grafik Ringkasan LIME 3 Kelas (300 DPI dari Colab)"):
        fpath = FIGURES_DIR / "08_lime_bilstm_vs_distilbert.png"
        if fpath.exists():
            st.image(str(fpath), caption="Perbandingan Kontribusi Kata LIME: Bi-LSTM vs DistilBERT (LQ_CLOSE, LQ_EDIT, HQ)", use_container_width=True)

    if error_samples:
        render_section_bar("Studi Kasus Error Analysis", "Perbedaan prediksi Bi-LSTM dan DistilBERT pada Test Set")
        cat_map = {
            "distilbert_fixes_bilstm": "DistilBERT Memperbaiki Bi-LSTM",
            "bilstm_fixes_distilbert": "Bi-LSTM Memperbaiki DistilBERT",
            "both_misclassified": "Kasus Ambigu (Keduanya Keliru)",
        }
        chosen_cat = st.radio("Filter Kategori", options=list(cat_map.keys()), format_func=lambda k: cat_map[k], horizontal=True)
        cards = []
        for err in [e for e in error_samples if e["category"] == chosen_cat]:
            true_c = QUALITY_META[err["true_label"]]["color"]
            cards.append(
                f'<article class="case-tile">'
                f'<div style="font-size:0.95rem; font-weight:700; color:#0F172A; line-height:1.35;">#{err["id"]} — {html.escape(err["title"])}</div>'
                f'<div style="font-size:0.82rem; color:#334155;">True: <strong style="color:{true_c};">{err["true_label"]}</strong> &middot; '
                f'Bi-LSTM: <code>{err["bilstm_pred"]}</code> ({err["bilstm_conf"]*100:.1f}%) &middot; '
                f'DistilBERT: <code>{err["distilbert_pred"]}</code> ({err["distilbert_conf"]*100:.1f}%)</div>'
                f'<div style="font-size:0.78rem; color:#475569;">Tags: <code>{html.escape(err["tags"])}</code></div>'
                f'<div style="font-size:0.84rem; color:#334155; line-height:1.52; overflow-wrap:anywhere;">{html.escape(err["body_excerpt"])}...</div>'
                f'</article>'
            )
        st.markdown(f'<div class="case-grid">{"".join(cards)}</div>', unsafe_allow_html=True)

    render_section_bar("Persiapan Tanya-Jawab Asisten", "Jawaban ringkas untuk pertanyaan teknis presentasi UAP")
    qa_items = [
        (
            "01 · Mengapa akurasi tidak 95%+ seperti beberapa notebook Kaggle biasa?",
            "Karena kami menjalankan **Audit Anti-Leakage**. Pada dataset mentah Kaggle, 100% kelas `HQ` dan `LQ_CLOSE` mengandung tag HTML (`<p>`), sedangkan `LQ_EDIT` hanya 8.05% (sebagian besar Markdown mentah). Model yang tidak menormalisasi HTML akan melakukan *shortcut learning* sehingga akurasi offline tampak tinggi secara semu tetapi gagal saat pelajar mengetik teks polos di web. Skor `75.34%` (DistilBERT) dan ROC-AUC `90.45%` mencerminkan pemahaman kualitas bahasa yang jujur."
        ),
        (
            "02 · Mengapa DistilBERT mengungguli Bi-LSTM secara signifikan (+3.80% Accuracy, +3.45% Macro-F1)?",
            "Bi-LSTM mempelajari embedding kata dari nol terbatas pada 35.000 kata di Train Set sehingga rentan terhadap istilah library atau error baru (*Out-of-Vocabulary*). DistilBERT membawa representasi kontekstual dari *pretraining* dan tokenisasi subword WordPiece, sehingga langsung memahami istilah seperti `React Native`, `Safe navigation operator (&.)`, dan `ImportError` (signifikan menurut uji McNemar $\\chi^2 = 108.14, p < 0.001$)."
        ),
        (
            "03 · Mengapa kesalahan terbanyak berada di batas LQ_EDIT dan LQ_CLOSE?",
            "Secara semantik keduanya sama-sama pertanyaan **berkualitas rendah**. Apakah sebuah pertanyaan buruk berakhir disunting komunitas (`LQ_EDIT`) atau langsung ditutup (`LQ_CLOSE`) sebagian bergantung pada dinamika moderator setelah diposting. Sebaliknya, identifikasi pertanyaan **Berkualitas Tinggi (`HQ`)** sangat akurat (DistilBERT Recall **88.32%**, F1 **87.51%**, ROC-AUC **96.68%**)."
        ),
        (
            "04 · Bagaimana cara kerja LIME dan manfaat edukatifnya bagi pelajar?",
            "LIME (*Local Interpretable Model-agnostic Explanations*) bekerja secara *model-agnostic* dengan membuat ratusan perturbasi teks pertanyaan (menghapus kata secara acak), mengamati perubahan probabilitas model, lalu melatih model regresi linear lokal untuk mengukur bobot tiap kata. Bagi pelajar, sorotan ini langsung memperlihatkan bahwa kata teknis spesifik (`Pandas`, `read_html`, `ImportError`) menaikkan skor `HQ`, sedangkan kata memohon seperti `please` dan `help` justru menurunkan skor."
        ),
    ]
    for q, ans in qa_items:
        with st.expander(q):
            st.markdown(ans)


# ============================================================================
# MAIN ROUTER
# ============================================================================
def main() -> None:
    if "active_page" not in st.session_state:
        st.session_state["active_page"] = "overview"

    artifacts = load_all_artifacts()
    bilstm = get_bilstm_predictor()

    with st.sidebar:
        st.markdown(f'<div class="top-brand-serif" style="margin-bottom:6px;">EDUASK {PEN_NIB_SVG}</div>', unsafe_allow_html=True)
        st.caption("Konfigurasi bobot live & presisi LIME")

        bi_dot = "#166534" if bilstm is not None else "#B91C1C"
        bi_txt = "Aktif · 20.7 MB" if bilstm is not None else "Tidak Ditemukan"
        st.markdown(
            f'<div class="sb-status-row"><span><span class="sb-dot" style="background:{bi_dot};" aria-hidden="true"></span><strong>Bi-LSTM</strong></span><span style="color:#475569;">{bi_txt}</span></div>',
            unsafe_allow_html=True,
        )

        default_hf = get_secret_hf_repo()
        custom_hf_repo = st.text_input(
            "Hugging Face Repo DistilBERT (Opsional)",
            value=default_hf,
            placeholder="username/distilbert-so-quality",
            help="Kosongkan jika bobot lokal ada di artifacts/distilbert_model/ atau uap_distilbert_model.zip.",
        )

        distilbert_src = resolve_distilbert_source(custom_hf_repo)
        distilbert = get_distilbert_predictor(distilbert_src) if distilbert_src else None

        if distilbert is not None:
            src_label = "Lokal" if Path(distilbert_src).exists() else "HF Hub"
            dt_dot, dt_txt = "#166534", f"Aktif · {src_label}"
        else:
            dt_dot, dt_txt = "#B45309", "Menunggu Bobot"
        st.markdown(
            f'<div class="sb-status-row"><span><span class="sb-dot" style="background:{dt_dot};" aria-hidden="true"></span><strong>DistilBERT</strong></span><span style="color:#475569;">{dt_txt}</span></div>',
            unsafe_allow_html=True,
        )
        if distilbert is None and st.session_state.get("distilbert_load_error"):
            st.caption(f"Error: {st.session_state['distilbert_load_error'][:100]}")

        st.markdown("---")
        st.caption("PRESISI XAI LIME")
        lime_num_features = st.slider("Jumlah Kata Kunci Top-K", min_value=5, max_value=15, value=10)
        lime_num_samples_bilstm = st.slider("Sampel Perturbasi Bi-LSTM", min_value=60, max_value=300, value=150, step=30)
        lime_num_samples_bert = st.slider("Sampel Perturbasi DistilBERT", min_value=40, max_value=200, value=80, step=20)

    render_top_navbar(bilstm_ok=bilstm is not None, distilbert_ok=distilbert is not None)

    page = st.session_state["active_page"]
    if page == "overview":
        page_overview(artifacts)
    elif page == "analyzer":
        page_analyzer(
            bilstm=bilstm,
            distilbert=distilbert,
            lime_num_features=lime_num_features,
            lime_num_samples_bilstm=lime_num_samples_bilstm,
            lime_num_samples_bert=lime_num_samples_bert,
        )
    elif page == "benchmark":
        page_benchmark(artifacts)
    elif page == "dataset":
        page_dataset(artifacts)
    else:
        page_xai_and_qa(artifacts)


if __name__ == "__main__":
    main()
