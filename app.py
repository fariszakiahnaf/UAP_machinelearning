"""
EduAsk LMS — Platform Evaluasi Kualitas Pertanyaan Pemrograman Pelajar
Menggunakan Perbandingan Bi-LSTM dan DistilBERT Berbasis LIME.

Built cleanly from scratch using the ui-ux-pro-max skill:
- Product Type: LMS (Learning Management System) — Education Analytics Dashboard
- Style: Flat Design + Accessible & Ethical
- Colors: Education Teal (#0D9488 / #0F766E) + Course Amber (#D97706) on Soft Mint (#F0FDFA)
- Typography: Space Grotesk + DM Sans + JetBrains Mono (tabular-nums)
- Accessibility: WCAG 2.2 AA/AAA contrast, 44px touch targets, colorblind-safe charts, reduced-motion.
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
# PAGE CONFIG & FLAT LMS DESIGN SYSTEM
# ============================================================================
st.set_page_config(
    page_title="EduAsk LMS — Lab Kualitas Pertanyaan Pemrograman (Bi-LSTM vs DistilBERT + LIME)",
    page_icon=None,
    layout="wide",
    initial_sidebar_state="expanded",
)
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

ASSETS_DIR = PROJECT_ROOT / "assets"

PLOTLY_BASE_LAYOUT = dict(
    font=dict(family="DM Sans, sans-serif", color="#0F172A", size=13),
    paper_bgcolor="#FFFFFF",
    plot_bgcolor="#FFFFFF",
    margin=dict(l=24, r=24, t=48, b=36),
)

LMS_MODULES = [
    ("lab", "01 · Lab Uji & LIME"),
    ("benchmark", "02 · Perbandingan Model"),
    ("dataset", "03 · Eksplorasi Dataset 60k"),
    ("xai_gallery", "04 · Galeri LIME & Error"),
    ("guide", "05 · Panduan & Tanya-Jawab"),
]

# Crisp decorative vector icons (aria-hidden="true" per ui-ux-pro-max)
LMS_LOGO_SVG = (
    '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="2" '
    'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">'
    '<path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/>'
    '<path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/>'
    '</svg>'
)

ICON_CHECK_SVG = (
    '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#0D9488" stroke-width="2" '
    'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">'
    '<path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><polyline points="22 4 12 14.01 9 11.01"/></svg>'
)

ICON_BOLT_SVG = (
    '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#D97706" stroke-width="2" '
    'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">'
    '<polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg>'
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


# ============================================================================
# FLAT LMS REUSABLE COMPONENTS
# ============================================================================
def render_section_head(title: str, subtitle: str = "") -> None:
    sub_html = f"<span>{html.escape(subtitle)}</span>" if subtitle else ""
    st.markdown(f'<div class="lms-section-head"><h2>{html.escape(title)}</h2>{sub_html}</div>', unsafe_allow_html=True)


def render_lms_kpis(items: List[Tuple[str, str, str, bool]]) -> None:
    """Flat LMS KPI grid. is_amber=True uses Course Amber accent border."""
    cards = []
    for label, value, sub, is_amber in items:
        cls = "lms-kpi-card lms-kpi-amber" if is_amber else "lms-kpi-card"
        icon = ICON_BOLT_SVG if is_amber else ICON_CHECK_SVG
        cards.append(
            f'<article class="{cls}">'
            f'<div class="lms-kpi-head"><span class="lms-kpi-lbl">{html.escape(label)}</span>{icon}</div>'
            f'<div class="lms-kpi-val">{html.escape(value)}</div>'
            f'<div class="lms-kpi-sub">{html.escape(sub)}</div>'
            f'</article>'
        )
    st.markdown(f'<div class="lms-kpi-grid">{"".join(cards)}</div>', unsafe_allow_html=True)


def render_verdict_cards(results: List[Dict[str, Any]]) -> None:
    cards = []
    for res in results:
        lbl = res["predicted_label"]
        meta = QUALITY_META[lbl]
        conf_pct = res["confidence"] * 100
        cards.append(
            f'<article class="verdict-card" style="background:{meta["bg"]}; border-color:{meta["border"]};">'
            f'<div class="verdict-top">'
            f'<span class="verdict-model">{html.escape(res["model_name"])} &middot; <strong>{meta["code"]}</strong></span>'
            f'<span class="verdict-latency">{res["latency_ms"]:.1f} ms</span></div>'
            f'<div class="verdict-badge" style="color:{meta["color"]};">{html.escape(meta["badge"])}</div>'
            f'<div><div style="display:flex; justify-content:space-between; font-size:0.83rem; color:#334155; margin-bottom:4px;">'
            f'<span>Keyakinan Prediksi</span><strong style="color:{meta["color"]}; font-family:JetBrains Mono,monospace; font-variant-numeric:tabular-nums;">{conf_pct:.2f}%</strong></div>'
            f'<div class="progress-track" role="progressbar" aria-valuenow="{conf_pct:.0f}" aria-valuemin="0" aria-valuemax="100">'
            f'<div class="progress-fill" style="width:{min(100.0, conf_pct):.1f}%; background:{meta["bar"]};"></div></div></div>'
            f'<div style="font-size:0.85rem; color:#334155; line-height:1.5;">{html.escape(meta["summary"])}</div>'
            f'</article>'
        )
    st.markdown(f'<div class="verdict-grid">{"".join(cards)}</div>', unsafe_allow_html=True)


def render_coaching_panel(rubric: Dict[str, Any]) -> None:
    score = rubric["score"]
    tier_color = rubric["tier_color"]
    st.markdown(
        f'<div class="lms-panel">'
        f'<div style="display:flex; justify-content:space-between; align-items:baseline; flex-wrap:wrap; gap:8px; margin-bottom:8px;">'
        f'<div><div class="lms-kpi-lbl">Rubrik Edukasi Bertanya (MCVE)</div>'
        f'<div style="font-family:Space Grotesk,sans-serif; font-size:1.2rem; font-weight:700; color:#134E4A;">{html.escape(rubric["tier"])}</div></div>'
        f'<div style="font-family:JetBrains Mono,monospace; font-variant-numeric:tabular-nums; font-size:1.45rem; font-weight:700; color:{tier_color};">{score}<span style="font-size:0.88rem; color:#475569;">/100</span></div>'
        f'</div>'
        f'<div class="progress-track" role="progressbar" aria-valuenow="{score}" aria-valuemin="0" aria-valuemax="100" style="margin-bottom:8px;">'
        f'<div class="progress-fill" style="width:{score}%; background:{tier_color};"></div></div>'
        f'<div style="font-size:0.84rem; color:#475569;">Terpenuhi <strong>{rubric["passed_count"]} dari {rubric["total_checks"]}</strong> kriteria &middot; {rubric["word_count"]} kata &middot; {rubric["tag_count"]} tag pemrograman</div>'
        f'</div>',
        unsafe_allow_html=True,
    )
    tiles = []
    for chk in rubric["checks"]:
        pill_cls = "pill-pass" if chk["passed"] else "pill-warn"
        pill_txt = f"LULUS · {chk['points']}/{chk['max_points']}" if chk["passed"] else f"REVISI · {chk['points']}/{chk['max_points']}"
        tiles.append(
            f'<article class="coach-card">'
            f'<div class="coach-head"><span class="coach-title">{html.escape(chk["criterion"])}</span>'
            f'<span class="status-pill {pill_cls}">{pill_txt}</span></div>'
            f'<div style="font-size:0.84rem; color:#475569; line-height:1.5;">{html.escape(chk["advice"])}</div>'
            f'</article>'
        )
    st.markdown(f'<div class="coach-grid">{"".join(tiles)}</div>', unsafe_allow_html=True)


def style_plotly_axes(fig: go.Figure) -> go.Figure:
    fig.update_xaxes(showgrid=False, linecolor="#CBD5E1", tickfont=dict(color="#475569"))
    fig.update_yaxes(gridcolor="#E2E8F0", zerolinecolor="#CBD5E1", tickfont=dict(color="#475569"))
    return fig


def make_probability_chart(results: List[Dict[str, Any]]) -> go.Figure:
    fig = go.Figure()
    for res in results:
        probs = [res["probabilities"][c] * 100 for c in LABEL_LIST]
        is_bilstm = "Bi-LSTM" in res["model_name"]
        marker_cfg = (
            dict(color=CHART_COLORS["bilstm"], pattern=dict(shape="/", fgcolor="#FFFFFF", solidity=0.35))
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
                marker=marker_cfg,
            )
        )
    fig.update_layout(
        **PLOTLY_BASE_LAYOUT,
        barmode="group",
        title="Distribusi Probabilitas Kelas (%)",
        yaxis=dict(title="Probabilitas (%)", range=[0, 115]),
        xaxis=dict(title="Kelas Kualitas"),
        height=315,
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
    )
    return style_plotly_axes(fig)


def make_lime_bar_chart(features: List[Dict[str, Any]], title: str) -> go.Figure:
    """Colorblind-safe LIME chart: Education Teal (+) solid vs Course Amber (-) diagonal hatch."""
    ordered = list(reversed(features))
    words = [f["word"] for f in ordered]
    weights = [f["weight"] for f in ordered]
    colors = [CHART_COLORS["distilbert"] if w >= 0 else CHART_COLORS["amber"] for w in weights]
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
    fig.add_vline(x=0, line_width=1.4, line_color="#134E4A")
    fig.update_layout(
        **PLOTLY_BASE_LAYOUT,
        title=title,
        xaxis_title="Bobot LIME (+ Mendukung [Teal] / - Menolak [Amber Bergaris])",
        yaxis_title="",
        height=330,
    )
    fig.update_xaxes(gridcolor="#E2E8F0", zeroline=False, tickfont=dict(color="#475569"))
    fig.update_yaxes(showgrid=False, tickfont=dict(color="#0F172A"))
    return fig


# ============================================================================
# MODULE 1: LMS DASHBOARD & INTERACTIVE QUESTION QUALITY LAB (LANDING VIEW)
# ============================================================================
def page_lab_dashboard(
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

    art_uri = load_image_data_uri("lms_banner_art.jpg")
    art_html = (
        f'<div class="lms-art-box"><img src="{art_uri}" alt="Ilustrasi flat-design ruang belajar pemrograman dan analitik edukasi"/></div>'
        if art_uri
        else ""
    )

    # 1. Flat LMS Welcome Header Card
    st.markdown(
        '<section class="lms-welcome-card" aria-label="Ringkasan Platform EduAsk LMS">'
        '<div>'
        '<div class="lms-course-badge">UAP PEMBELAJARAN MESIN &middot; TEMA EDUCATION &middot; UMM</div>'
        '<h1 class="lms-welcome-title">Lab Evaluasi Kualitas Pertanyaan Pemrograman Pelajar</h1>'
        '<p class="lms-welcome-desc">Uji pertanyaan pemrograman secara langsung menggunakan perbandingan '
        '<strong>Bi-LSTM + Attention</strong> dan <strong>Fine-Tuned DistilBERT</strong>, lengkap dengan sorotan kata '
        '<strong>Explainable AI (LIME)</strong> serta umpan balik edukatif berbasis rubrik <strong>MCVE</strong>.</p>'
        '<div class="lms-welcome-pills">'
        '<span class="lms-info-chip">60.000 Data Stack Overflow</span>'
        '<span class="lms-info-chip">0% Augmentasi</span>'
        '<span class="lms-info-chip">Anti-Leakage HTML+MD</span>'
        '<span class="lms-info-chip">Explainable AI: LIME</span>'
        '</div>'
        '</div>'
        f'{art_html}'
        '</section>',
        unsafe_allow_html=True,
    )

    # 2. Course Analytics KPI Row
    render_lms_kpis([
        ("DistilBERT Accuracy", f"{dt['accuracy']*100:.2f}%", f"+{(dt['accuracy']-bi['accuracy'])*100:.2f}% di atas Bi-LSTM ({bi['accuracy']*100:.2f}%)", False),
        ("DistilBERT ROC-AUC", f"{dt['roc_auc_macro']*100:.2f}%", "Kelas HQ mencapai ROC-AUC 96.68% (F1 87.51%)", False),
        ("Bi-LSTM CPU Speed", f"{bi['cpu_latency_ms']} ms", f"11.9× lebih cepat dari DistilBERT ({dt['cpu_latency_ms']} ms)", True),
        ("Signifikansi McNemar", "p < 0.001", "χ² = 108.14 pada 15.000 data hold-out Test Set", True),
    ])

    # 3. Immediate Interactive Question Quality Lab (Right on Page 1!)
    render_section_head(
        "Uji Langsung Pertanyaan Pemrograman",
        "Pilih contoh cepat di bawah atau ketik pertanyaan Anda sendiri untuk mendapatkan skor kualitas & LIME",
    )

    for k, default in [("input_title", ""), ("input_tags", ""), ("input_body", ""), ("analysis_history", [])]:
        if k not in st.session_state:
            st.session_state[k] = default

    # One-click quick preset buttons
    preset_keys = list(PRESET_QUESTIONS.keys())
    p_cols = st.columns(len(preset_keys), gap="small")
    for col, pk in zip(p_cols, preset_keys):
        item = PRESET_QUESTIONS[pk]
        with col:
            if st.button(item["short_label"], key=f"quick_preset_{pk}", type="secondary", use_container_width=True):
                st.session_state["input_title"] = item["title"]
                st.session_state["input_tags"] = item["tags"]
                st.session_state["input_body"] = item["body"]
                st.session_state["preset_hint"] = item["hint"]
                st.rerun()

    if st.session_state.get("preset_hint"):
        st.markdown(
            f'<div class="lms-callout"><strong>Info Contoh Uji:</strong> {html.escape(st.session_state["preset_hint"])}</div>',
            unsafe_allow_html=True,
        )

    col_left, col_right = st.columns([1.15, 1.0], gap="large")
    submitted = False
    results: List[Dict[str, Any]] = []
    lime_outputs: Dict[str, Dict[str, Any]] = {}
    combined_clean = ""

    with col_left:
        with st.form("lms_question_lab_form", clear_on_submit=False):
            title_in = st.text_input(
                "Judul Pertanyaan (Title) *",
                value=st.session_state["input_title"],
                placeholder="Contoh: KeyError when merging two Pandas DataFrames on datetime column",
                help="Ringkas inti masalah dan teknologi utama dalam 4–20 kata.",
            )
            tags_in = st.text_input(
                "Tag Pemrograman (Tags)",
                value=st.session_state["input_tags"],
                placeholder="python, pandas, dataframe",
                help="Masukkan 1–5 tag bahasa/library dipisahkan koma atau spasi.",
            )
            body_in = st.text_area(
                "Isi Pertanyaan, Potongan Kode & Pesan Error (Body) *",
                value=st.session_state["input_body"],
                height=190,
                placeholder="Sertakan potongan kode minimal (MCVE), pesan error/traceback, dan langkah pemecahan yang sudah dicoba...",
                help="Mendukung teks polos, Markdown, dan HTML — otomatis dinormalisasi secara simetris.",
            )
            model_choice = st.radio(
                "Pilih Model Evaluasi",
                options=[
                    "Bandingkan Keduanya (Bi-LSTM vs DistilBERT)",
                    "Bi-LSTM + Attention (Cepat)",
                    "DistilBERT (Fine-Tuned)",
                ],
                horizontal=False,
            )
            enable_lime = st.checkbox("Aktifkan Penjelasan Explainable AI (LIME)", value=True)
            submitted = st.form_submit_button("Evaluasi Pertanyaan Sekarang", type="primary", use_container_width=True)

    with col_right:
        if not submitted:
            st.markdown(
                '<div class="lms-panel">'
                '<div class="lms-kpi-lbl">PANDUAN CEPAT PELAJAR</div>'
                '<div style="font-family:Space Grotesk,sans-serif; font-size:1.18rem; font-weight:700; color:#134E4A; margin:4px 0 8px 0;">Siap Mengevaluasi Pertanyaan Anda</div>'
                '<p style="font-size:0.88rem; color:#475569; line-height:1.6; margin:0 0 10px 0;">'
                'Klik salah satu tombol contoh di atas atau ketik pertanyaan Anda di formulir sebelah kiri, lalu tekan '
                '<strong>Evaluasi Pertanyaan Sekarang</strong> untuk melihat:</p>'
                '<ul style="font-size:0.86rem; color:#334155; padding-left:18px; line-height:1.7; margin:0;">'
                '<li>Klasifikasi kualitas <strong>HQ</strong>, <strong>LQ_EDIT</strong>, atau <strong>LQ_CLOSE</strong>.</li>'
                '<li>Sorotan kata berpengaruh berbasis <strong>LIME</strong> (+ teal / &minus; amber).</li>'
                '<li>Checklist perbaikan mandiri <strong>Rubrik MCVE (0&ndash;100)</strong>.</li>'
                '</ul></div>',
                unsafe_allow_html=True,
            )
            if st.session_state["input_title"] or st.session_state["input_body"]:
                render_coaching_panel(
                    evaluate_question_rubric(
                        st.session_state["input_title"],
                        st.session_state["input_body"],
                        st.session_state["input_tags"],
                    )
                )
        else:
            st.session_state["input_title"] = title_in
            st.session_state["input_tags"] = tags_in
            st.session_state["input_body"] = body_in

            if not title_in.strip() and not body_in.strip():
                st.markdown(
                    '<div class="error-alert-box" role="alert"><strong>Input masih kosong:</strong> '
                    'Mohon isi minimal <strong>Judul Pertanyaan</strong> atau <strong>Isi Pertanyaan</strong>, '
                    'atau klik salah satu tombol contoh cepat di atas.</div>',
                    unsafe_allow_html=True,
                )
            else:
                run_bilstm = model_choice in ("Bandingkan Keduanya (Bi-LSTM vs DistilBERT)", "Bi-LSTM + Attention (Cepat)")
                run_bert = model_choice in ("Bandingkan Keduanya (Bi-LSTM vs DistilBERT)", "DistilBERT (Fine-Tuned)")
                combined_clean = build_combined_text(title_in, body_in, tags_in)

                if run_bilstm:
                    if bilstm is None:
                        st.error("Model Bi-LSTM tidak ditemukan di `artifacts/bilstm_model/`.")
                    else:
                        res_bi = bilstm.predict_single(title_in, body_in, tags_in)
                        results.append(res_bi)
                        if enable_lime:
                            with st.spinner(f"Menghitung LIME Bi-LSTM ({lime_num_samples_bilstm} sampel)..."):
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
                            '<div class="lms-callout" role="status"><strong>DistilBERT Live Belum Terpasang:</strong> letakkan '
                            '<code>uap_distilbert_model.zip</code> di folder root proyek atau masukkan Hugging Face Repo ID di Sidebar kiri. '
                            'Seluruh metrik &amp; galeri LIME DistilBERT Colab tetap tersedia lengkap pada modul <strong>02</strong> &amp; <strong>04</strong>.</div>',
                            unsafe_allow_html=True,
                        )
                    else:
                        res_dt = distilbert.predict_single(title_in, body_in, tags_in)
                        results.append(res_dt)
                        if enable_lime:
                            with st.spinner(f"Menghitung LIME DistilBERT ({lime_num_samples_bert} sampel)..."):
                                lime_outputs["DistilBERT (Fine-Tuned)"] = explain_with_lime(
                                    combined_clean,
                                    distilbert.predict_proba,
                                    res_dt["predicted_id"],
                                    num_features=lime_num_features,
                                    num_samples=lime_num_samples_bert,
                                )

                if results:
                    hist_entry = {"Judul": title_in[:60] + ("..." if len(title_in) > 60 else ""), "Tag": tags_in or "-"}
                    for r in results:
                        short_key = "Bi-LSTM" if "Bi-LSTM" in r["model_name"] else "DistilBERT"
                        hist_entry[short_key] = f"{r['predicted_label']} ({r['confidence']*100:.1f}%)"
                    st.session_state["analysis_history"].insert(0, hist_entry)
                    st.session_state["analysis_history"] = st.session_state["analysis_history"][:10]

                    if len(results) == 2:
                        if results[0]["predicted_label"] == results[1]["predicted_label"]:
                            lbl = results[0]["predicted_label"]
                            st.markdown(
                                f'<div class="lms-callout" role="status" style="border-left-color:#15803D; background:#F0FDF4;">'
                                f'<strong>Konsensus Model:</strong> Kedua model sepakat memprediksi <strong>{lbl}</strong> ({QUALITY_META[lbl]["short_id"]}).</div>',
                                unsafe_allow_html=True,
                            )
                        else:
                            st.markdown(
                                f'<div class="lms-callout" role="status" style="border-left-color:#D97706; background:#FFFBEB;">'
                                f'<strong>Perbedaan Prediksi:</strong> Bi-LSTM <strong>{results[0]["predicted_label"]}</strong> vs DistilBERT <strong>{results[1]["predicted_label"]}</strong>.</div>',
                                unsafe_allow_html=True,
                            )

                    render_verdict_cards(results)
                    st.plotly_chart(make_probability_chart(results), use_container_width=True)
                    with st.expander("Pratinjau Teks Hasil Unified Preprocessing"):
                        st.code(combined_clean, language="text")

    # Full-width LIME & MCVE Student Coach below the split lab after Submit
    if submitted and results:
        if enable_lime and lime_outputs:
            render_section_head(
                "Penjelasan Explainable AI (LIME)",
                "Garis solid teal (+) = mendukung prediksi · Garis putus-putus amber (−) = melemahkan prediksi",
            )
            lime_cols = st.columns(len(lime_outputs))
            for col, (m_name, lime_res) in zip(lime_cols, lime_outputs.items()):
                with col:
                    st.markdown(f"**{m_name}** · Target `{lime_res['target_label']}`")
                    st.markdown(render_highlighted_text_html(combined_clean, lime_res["features"]), unsafe_allow_html=True)
                    st.plotly_chart(
                        make_lime_bar_chart(lime_res["features"], f"Top-{len(lime_res['features'])} Kontribusi Kata ({m_name})"),
                        use_container_width=True,
                    )
                    st.markdown(summarize_lime_educationally(lime_res["target_label"], lime_res["features"]))

        render_section_head("Umpan Balik Edukasi Pertanyaan", "Checklist 6 kriteria bertanya pemrograman efektif (MCVE)")
        render_coaching_panel(evaluate_question_rubric(title_in, body_in, tags_in))

    st.markdown('<div style="height:10px;"></div>', unsafe_allow_html=True)
    if st.session_state["analysis_history"]:
        with st.expander(f"Riwayat Uji Sesi Ini ({len(st.session_state['analysis_history'])} pertanyaan)"):
            st.dataframe(pd.DataFrame(st.session_state["analysis_history"]), use_container_width=True, hide_index=True)

    with st.expander("Evaluasi Batch CSV (Untuk Pengajar / Asisten — Unggah Daftar Pertanyaan Kelas)"):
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
                if st.button("Jalankan Evaluasi Batch", type="primary"):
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
                        "Unduh Hasil Evaluasi Batch (.csv)",
                        data=batch_df.to_csv(index=False).encode("utf-8"),
                        file_name="hasil_klasifikasi_pertanyaan_pelajar.csv",
                        mime="text/csv",
                    )


# ============================================================================
# MODULE 2: MODEL BENCHMARK ANALYTICS
# ============================================================================
def page_benchmark(artifacts: Dict[str, Any]) -> None:
    render_section_head(
        "Perbandingan Model: Bi-LSTM vs DistilBERT",
        "Official Hold-Out Test Set: 15.000 pertanyaan Stack Overflow yang tidak terlihat saat training",
    )
    res = artifacts["results"]
    if not res:
        st.error("File `artifacts/metrics/results_summary.json` tidak ditemukan.")
        return

    bi, dt, cmp = res["bilstm"], res["distilbert"], res["comparison"]
    speedup = dt["cpu_latency_ms"] / max(bi["cpu_latency_ms"], 0.01)

    render_lms_kpis([
        ("Accuracy · DistilBERT", f"{dt['accuracy']*100:.2f}%", f"+{cmp['accuracy_diff']*100:.2f}% dibanding Bi-LSTM ({bi['accuracy']*100:.2f}%)", False),
        ("Macro F1-Score", f"{dt['f1_macro']*100:.2f}%", f"+{cmp['f1_macro_diff']*100:.2f}% dibanding Bi-LSTM ({bi['f1_macro']*100:.2f}%)", False),
        ("ROC-AUC OvR Macro", f"{dt['roc_auc_macro']*100:.2f}%", f"Bi-LSTM: {bi['roc_auc_macro']*100:.2f}% · HQ AUC: {dt['roc_auc_per_class']['HQ']*100:.2f}%", False),
        ("Kecepatan CPU Bi-LSTM", f"{speedup:.1f}×", f"{bi['cpu_latency_ms']} ms vs {dt['cpu_latency_ms']} ms · McNemar p < 0.001", True),
    ])

    bi_marker = dict(color=CHART_COLORS["bilstm"], pattern=dict(shape="/", fgcolor="#FFFFFF", solidity=0.35))
    dt_marker = dict(color=CHART_COLORS["distilbert"])

    c1, c2 = st.columns(2)
    with c1:
        overall_metrics = ["Accuracy", "Macro-F1", "Precision", "Recall", "ROC-AUC"]
        bi_vals = [bi["accuracy"]*100, bi["f1_macro"]*100, bi["precision_macro"]*100, bi["recall_macro"]*100, bi["roc_auc_macro"]*100]
        dt_vals = [dt["accuracy"]*100, dt["f1_macro"]*100, dt["precision_macro"]*100, dt["recall_macro"]*100, dt["roc_auc_macro"]*100]
        fig_ov = go.Figure()
        fig_ov.add_trace(go.Bar(name="Bi-LSTM + Attention (Arsir)", x=overall_metrics, y=bi_vals, text=[f"{v:.2f}%" for v in bi_vals], textposition="outside", marker=bi_marker))
        fig_ov.add_trace(go.Bar(name="DistilBERT (Solid Teal)", x=overall_metrics, y=dt_vals, text=[f"{v:.2f}%" for v in dt_vals], textposition="outside", marker=dt_marker))
        fig_ov.update_layout(**PLOTLY_BASE_LAYOUT, barmode="group", title="Metrik Keseluruhan (15.000 Data Uji)", yaxis=dict(title="Skor (%)", range=[0, 112]), height=365, legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1))
        st.plotly_chart(style_plotly_axes(fig_ov), use_container_width=True)

    with c2:
        bi_cls = [bi["classification_report"][c]["f1-score"] * 100 for c in LABEL_LIST]
        dt_cls = [dt["classification_report"][c]["f1-score"] * 100 for c in LABEL_LIST]
        fig_cls = go.Figure()
        fig_cls.add_trace(go.Bar(name="Bi-LSTM + Attention (Arsir)", x=LABEL_LIST, y=bi_cls, text=[f"{v:.2f}%" for v in bi_cls], textposition="outside", marker=bi_marker))
        fig_cls.add_trace(go.Bar(name="DistilBERT (Solid Teal)", x=LABEL_LIST, y=dt_cls, text=[f"{v:.2f}%" for v in dt_cls], textposition="outside", marker=dt_marker))
        fig_cls.update_layout(**PLOTLY_BASE_LAYOUT, barmode="group", title="F1-Score per Kelas Kualitas", yaxis=dict(title="F1-Score (%)", range=[0, 112]), height=365, legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1))
        st.plotly_chart(style_plotly_axes(fig_cls), use_container_width=True)

    hist_bi, hist_dt = artifacts["bilstm_history"], artifacts["distilbert_history"]
    if hist_bi and hist_dt:
        render_section_head("Kurva Pembelajaran", "Train (solid, lingkaran) vs Validation (putus-putus, belah ketupat) Macro-F1")
        lc1, lc2 = st.columns(2)
        df_bi, df_dt = pd.DataFrame(hist_bi), pd.DataFrame(hist_dt)
        with lc1:
            fig_l1 = go.Figure()
            fig_l1.add_trace(go.Scatter(x=df_bi["epoch"], y=df_bi["train_f1_macro"]*100, mode="lines+markers", name="Train Macro-F1", marker=dict(symbol="circle", size=7), line=dict(color=CHART_COLORS["pine"], width=2.2)))
            fig_l1.add_trace(go.Scatter(x=df_bi["epoch"], y=df_bi["val_f1_macro"]*100, mode="lines+markers", name="Val Macro-F1", marker=dict(symbol="diamond", size=8), line=dict(color=CHART_COLORS["amber"], width=2.2, dash="dash")))
            fig_l1.update_layout(**PLOTLY_BASE_LAYOUT, title="Bi-LSTM + Attention (Best Val: Epoch 7 · 71.57%)", xaxis_title="Epoch", yaxis_title="Macro-F1 (%)", height=320)
            st.plotly_chart(style_plotly_axes(fig_l1), use_container_width=True)
        with lc2:
            fig_l2 = go.Figure()
            fig_l2.add_trace(go.Scatter(x=df_dt["epoch"], y=df_dt["train_f1_macro"]*100, mode="lines+markers", name="Train Macro-F1", marker=dict(symbol="circle", size=7), line=dict(color=CHART_COLORS["distilbert"], width=2.2)))
            fig_l2.add_trace(go.Scatter(x=df_dt["epoch"], y=df_dt["val_f1_macro"]*100, mode="lines+markers", name="Val Macro-F1", marker=dict(symbol="diamond", size=8), line=dict(color=CHART_COLORS["amber"], width=2.2, dash="dash")))
            fig_l2.update_layout(**PLOTLY_BASE_LAYOUT, title="DistilBERT Fine-Tuned (Best Val: Epoch 3 · 75.47%)", xaxis_title="Epoch", yaxis_title="Macro-F1 (%)", xaxis=dict(dtick=1), height=320)
            st.plotly_chart(style_plotly_axes(fig_l2), use_container_width=True)

    render_section_head("Ringkasan Komputasi & Uji Signifikansi McNemar", "Alternatif tabel aksesibel dan analisis trade-off")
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
            **Interpretasi Statistik & Analisis Error:**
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
                color=[CHART_COLORS["grade_green"], CHART_COLORS["distilbert"], CHART_COLORS["amber"], CHART_COLORS["bilstm"]],
                pattern=dict(shape=["", "", "/", "x"], fgcolor="#FFFFFF", solidity=0.25),
            ),
            text=[f"{v:,}" for v in vals_c],
            textposition="outside",
        ))
        fig_cont.update_layout(**PLOTLY_BASE_LAYOUT, title="Kesepakatan Prediksi (15.000 Data Uji)", yaxis=dict(title="Jumlah Sampel", range=[0, max(vals_c)*1.18]), height=320)
        st.plotly_chart(style_plotly_axes(fig_cont), use_container_width=True)

    with st.expander("Grafik Evaluasi Resolusi Tinggi (300 DPI dari Eksperimen Colab)"):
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
# MODULE 3: DATASET 60K & ANTI-LEAKAGE AUDIT
# ============================================================================
def page_dataset(artifacts: Dict[str, Any]) -> None:
    render_section_head(
        "Eksplorasi Dataset 60k & Audit Anti-Leakage",
        "60k Stack Overflow Questions with Quality Rating (imoore/60k-stack-overflow-questions-with-quality-rate)",
    )
    eda = artifacts["eda"]
    if not eda:
        st.error("File `artifacts/metrics/eda_stats.json` tidak ditemukan.")
        return

    render_lms_kpis([
        ("Total Pertanyaan", f"{eda['total_rows']:,}", "Lolos syarat minimal 50.000 teks · 0% augmentasi", False),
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
            marker=dict(color=CHART_COLORS["amber"], pattern=dict(shape="/", fgcolor="#FFFFFF", solidity=0.3)),
        ))
        fig_leak.add_trace(go.Bar(
            name="Sesudah Unified Cleaning (Solid)", x=LABEL_LIST, y=after_y,
            text=[f"{v:.2f}%" for v in after_y], textposition="outside",
            marker=dict(color=CHART_COLORS["distilbert"]),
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
            marker_color=CHART_COLORS["pine"],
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
            '<div class="lms-callout"><strong>Temuan Edukasi:</strong> Pertanyaan <strong>HQ</strong> memiliki median <strong>111 kata</strong> '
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
# MODULE 4: LIME XAI GALLERY & ERROR ANALYSIS
# ============================================================================
def page_xai_gallery(artifacts: Dict[str, Any]) -> None:
    render_section_head(
        "Galeri Perbandingan LIME & Analisis Error",
        "Garis solid teal (+) = mendukung prediksi · Garis putus-putus amber (−) = melemahkan prediksi",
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
            f'<div class="lms-panel">'
            f'<div style="font-size:0.82rem; color:#475569; margin-bottom:6px;">'
            f'Stack Overflow <strong>#{sample["id"]}</strong> &middot; True Label: '
            f'<strong style="color:{QUALITY_META[sample["true_label"]]["color"]};">{sample["true_label"]}</strong> &middot; '
            f'Tags: <code>{html.escape(sample["tags"])}</code></div>'
            f'<div style="font-family:Space Grotesk,sans-serif; font-size:1.2rem; font-weight:700; color:#134E4A; margin-bottom:6px;">{html.escape(sample["title"])}</div>'
            f'<div style="font-size:0.87rem; color:#334155; line-height:1.55;">{html.escape(sample["body"][:460])}{"..." if len(sample["body"]) > 460 else ""}</div>'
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
                    f'<span style="font-weight:700; font-size:0.95rem; color:#134E4A;">{m_title} &middot; <code>{pred_lbl}</code> ({conf:.1f}%)</span>'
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
        render_section_head("Studi Kasus Error Analysis", "Perbedaan prediksi Bi-LSTM dan DistilBERT pada Test Set")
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
                f'<article class="case-card">'
                f'<div style="font-size:0.94rem; font-weight:700; color:#0F172A; line-height:1.35;">#{err["id"]} — {html.escape(err["title"])}</div>'
                f'<div style="font-size:0.81rem; color:#334155;">True: <strong style="color:{true_c};">{err["true_label"]}</strong> &middot; '
                f'Bi-LSTM: <code>{err["bilstm_pred"]}</code> ({err["bilstm_conf"]*100:.1f}%) &middot; '
                f'DistilBERT: <code>{err["distilbert_pred"]}</code> ({err["distilbert_conf"]*100:.1f}%)</div>'
                f'<div style="font-size:0.78rem; color:#475569;">Tags: <code>{html.escape(err["tags"])}</code></div>'
                f'<div style="font-size:0.83rem; color:#475569; line-height:1.5; overflow-wrap:anywhere;">{html.escape(err["body_excerpt"])}...</div>'
                f'</article>'
            )
        st.markdown(f'<div class="case-grid">{"".join(cards)}</div>', unsafe_allow_html=True)


# ============================================================================
# MODULE 5: ARCHITECTURE, UAP CHECKLIST & ASSISTANT Q&A
# ============================================================================
def page_guide() -> None:
    render_section_head("Arsitektur Model & Kepatuhan Modul UAP", "Ringkasan teknis untuk laporan dan presentasi asisten")

    st.markdown(
        '<div class="verdict-grid">'
        '<article class="lms-panel" style="border-top:4px solid #64748B;">'
        '<div class="lms-kpi-lbl">Model 01 &middot; Recurrent Deep Learning</div>'
        '<div style="font-family:Space Grotesk,sans-serif; font-size:1.25rem; font-weight:700; color:#134E4A; margin:4px 0 8px 0;">Bi-LSTM + Masked Self-Attention</div>'
        '<div style="font-size:0.87rem; color:#334155; line-height:1.65;">'
        '<strong>Backbone:</strong> Embedding (35k vocab Train-only) &rarr; SpatialDropout1D &rarr; 2-Layer Packed Bi-LSTM (hidden 128&times;2).<br>'
        '<strong>Pooling:</strong> Masked Additive Self-Attention + Masked Global Max Pooling (512-d) &rarr; LayerNorm &rarr; GELU.<br>'
        '<strong>Profil:</strong> 5,24M parameter &middot; 20.67 MB &middot; <strong>17.79 ms CPU</strong> &middot; Accuracy 71.54% &middot; ROC-AUC 88.09%.</div>'
        '</article>'
        '<article class="lms-panel" style="border-top:4px solid #0D9488;">'
        '<div class="lms-kpi-lbl" style="color:#0F766E;">Model 02 &middot; Pretrained Transformer (Terbaik)</div>'
        '<div style="font-family:Space Grotesk,sans-serif; font-size:1.25rem; font-weight:700; color:#134E4A; margin:4px 0 8px 0;">Fine-Tuned DistilBERT (distilbert-base-uncased)</div>'
        '<div style="font-size:0.87rem; color:#334155; line-height:1.65;">'
        '<strong>Backbone:</strong> 6 Transformer Encoder layers hasil knowledge distillation BERT, 12 heads, WordPiece subword.<br>'
        '<strong>Optimasi:</strong> Dynamic Batch Padding, AdamW, Cosine Warmup 10%, Label Smoothing 0.05, FP16 Safetensors.<br>'
        '<strong>Profil:</strong> 66,96M parameter &middot; 128.40 MB &middot; <strong>Accuracy 75.34%</strong> &middot; <strong>ROC-AUC 90.45%</strong>.</div>'
        '</article>'
        '</div>',
        unsafe_allow_html=True,
    )

    checklist_df = pd.DataFrame([
        {"Kriteria Modul UAP": "Tipe Data Teks (min. 50.000 data)", "Implementasi Proyek": "60.000 pertanyaan Stack Overflow (train 45k + valid 15k) — 0% augmentasi", "Status": "Terpenuhi"},
        {"Kriteria Modul UAP": "Minimal 2 Model Deep Learning", "Implementasi Proyek": "Bi-LSTM + Masked Self-Attention vs Fine-Tuned DistilBERT", "Status": "Terpenuhi"},
        {"Kriteria Modul UAP": "Perbandingan & Analisis Metrik", "Implementasi Proyek": "Accuracy, Macro/Weighted F1, Precision, Recall, ROC-AUC, Confusion Matrix, McNemar Test, Latensi CPU", "Status": "Terpenuhi"},
        {"Kriteria Modul UAP": "Creative Web AI + XAI (LIME)", "Implementasi Proyek": "EduAsk LMS Flat UI + Live LIME + Rubrik Edukasi MCVE + Batch CSV", "Status": "Terpenuhi"},
        {"Kriteria Modul UAP": "Accuracy Improvement & Anti-Leakage", "Implementasi Proyek": "Unified HTML+MD Cleaning, OneCycleLR, Cosine Warmup, Label Smoothing, Dynamic Padding", "Status": "Terpenuhi"},
        {"Kriteria Modul UAP": "Dokumentasi, PDM & GitHub", "Implementasi Proyek": "README.md 5 bagian wajib, pyproject.toml (PDM), requirements.txt, Live Streamlit Cloud", "Status": "Terpenuhi"},
    ])
    st.dataframe(checklist_df, use_container_width=True, hide_index=True)

    render_section_head("Persiapan Tanya-Jawab Asisten", "Jawaban ringkas untuk pertanyaan teknis presentasi UAP")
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
# MAIN LMS SHELL ROUTER
# ============================================================================
def main() -> None:
    if "active_module" not in st.session_state:
        st.session_state["active_module"] = "lab"

    artifacts = load_all_artifacts()
    bilstm = get_bilstm_predictor()

    with st.sidebar:
        st.markdown(
            f'<div class="lms-brand">'
            f'<div class="lms-brand-icon">{LMS_LOGO_SVG}</div>'
            f'<div><div class="lms-brand-title">EduAsk LMS</div><div class="lms-brand-sub">Programming Question Lab</div></div>'
            f'</div>',
            unsafe_allow_html=True,
        )

        st.markdown('<div class="sb-section-tag">MODUL PEMBELAJARAN</div>', unsafe_allow_html=True)
        for mod_key, mod_label in LMS_MODULES:
            btn_type = "primary" if st.session_state["active_module"] == mod_key else "secondary"
            if st.button(mod_label, key=f"sb_nav_{mod_key}", type=btn_type, use_container_width=True):
                st.session_state["active_module"] = mod_key
                st.rerun()

        st.markdown('<div class="sb-section-tag">STATUS MODEL LIVE</div>', unsafe_allow_html=True)
        bi_dot = "#15803D" if bilstm is not None else "#DC2626"
        bi_txt = "Aktif · 20.7 MB" if bilstm is not None else "Tidak Ada"
        st.markdown(
            f'<div class="sb-status-card"><span><span class="sb-dot" style="background:{bi_dot};" aria-hidden="true"></span><strong>Bi-LSTM</strong></span><span style="color:#475569;">{bi_txt}</span></div>',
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
            dt_dot, dt_txt = "#15803D", f"Aktif · {src_label}"
        else:
            dt_dot, dt_txt = "#D97706", "Menunggu Bobot"
        st.markdown(
            f'<div class="sb-status-card"><span><span class="sb-dot" style="background:{dt_dot};" aria-hidden="true"></span><strong>DistilBERT</strong></span><span style="color:#475569;">{dt_txt}</span></div>',
            unsafe_allow_html=True,
        )
        if distilbert is None and st.session_state.get("distilbert_load_error"):
            st.caption(f"Error: {st.session_state['distilbert_load_error'][:100]}")

        st.markdown('<div class="sb-section-tag">PENGATURAN LIME</div>', unsafe_allow_html=True)
        lime_num_features = st.slider("Jumlah Kata Kunci Top-K", min_value=5, max_value=15, value=10)
        lime_num_samples_bilstm = st.slider("Sampel Perturbasi Bi-LSTM", min_value=60, max_value=300, value=150, step=30)
        lime_num_samples_bert = st.slider("Sampel Perturbasi DistilBERT", min_value=40, max_value=200, value=80, step=20)

    active = st.session_state["active_module"]
    if active == "lab":
        page_lab_dashboard(
            artifacts=artifacts,
            bilstm=bilstm,
            distilbert=distilbert,
            lime_num_features=lime_num_features,
            lime_num_samples_bilstm=lime_num_samples_bilstm,
            lime_num_samples_bert=lime_num_samples_bert,
        )
    elif active == "benchmark":
        page_benchmark(artifacts)
    elif active == "dataset":
        page_dataset(artifacts)
    elif active == "xai_gallery":
        page_xai_gallery(artifacts)
    else:
        page_guide()


if __name__ == "__main__":
    main()
