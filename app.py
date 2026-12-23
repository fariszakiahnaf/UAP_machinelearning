"""
EduAsk — Question Quality Intelligence Agent (Jockey Polarity Architecture) on Streamlit.

Architecture:
- Serves the pre-built React 19 + Tailwind v4 + Three.js WebGL + Lenis + Recharts
  frontend (`frontend/dist/`) directly via Streamlit's official
  `st.components.v1.declare_component` (100% compatible with Streamlit Community Cloud).
- Preserves 100% of trained model weights (`artifacts/bilstm_model/` + optional `DistilBERT`),
  Unified Anti-Leakage preprocessing (`src/preprocessing.py`), LIME Explainable AI
  (`src/xai_lime.py`), MCVE Coaching Rubric (`src/coaching.py`), and all 60k/15k Colab metrics.
"""

from __future__ import annotations

import io
import re
import time
from pathlib import Path
from typing import Any, Dict, List, Optional

import numpy as np
import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

from src.coaching import evaluate_question_rubric
from src.inference import (
    BILSTM_DIR,
    DEVICE,
    METRICS_DIR,
    BiLSTMPredictor,
    DistilBertPredictor,
    load_json_artifact,
    resolve_distilbert_source,
)
from src.preprocessing import ID2LABEL, LABEL_LIST, build_combined_text
from src.translator import prepare_text_for_english_model
from src.ui_styles import HQ_REVISION_DEMO, PRESET_QUESTIONS, QUALITY_META
from src.xai_lime import explain_question_with_lime, summarize_lime_educationally

PROJECT_ROOT = Path(__file__).resolve().parent
FRONTEND_DIST = PROJECT_ROOT / "frontend" / "dist"

MCVE_RULE_CODES = [
    "MCVE §1.1 · TITLE",
    "MCVE §1.2 · REPRO CODE",
    "MCVE §1.3 · TRACEBACK",
    "MCVE §1.4 · EFFORT",
    "MCVE §1.5 · TAG TAXONOMY",
    "MCVE §1.6 · TONE",
]

FIGURES_META = [
    ("01_eda_class_distribution.png", "Sebaran 60.000 Pertanyaan & Pembagian Data Latih/Uji", "Data"),
    ("02_eda_html_leakage_audit.png", "Bukti Pembersihan Tag HTML Sebelum vs Sesudah", "Data"),
    ("03_eda_text_length_and_tags.png", "Panjang Kata & 15 Topik Pemrograman Terpopuler", "Data"),
    ("04_training_curves_comparison.png", "Grafik Perkembangan Belajar Bi-LSTM vs DistilBERT", "Perbandingan"),
    ("05_confusion_matrices_comparison.png", "Tabel Ketepatan Tebakan Bi-LSTM vs DistilBERT (15.000 Soal)", "Perbandingan"),
    ("06_roc_curves_comparison.png", "Grafik Kemampuan Membedakan 3 Kategori Kualitas", "Perbandingan"),
    ("07_model_benchmark_comparison.png", "Ringkasan Skor Akhir Bi-LSTM vs DistilBERT", "Perbandingan"),
    ("08_lime_bilstm_vs_distilbert.png", "Perbandingan Kata Penentu LIME: Bi-LSTM vs DistilBERT", "LIME"),
]

# Full-viewport iframe shell CSS — eliminates Streamlit outer padding/header chrome so the
# React + GSAP + Lenis + Canvas workbench owns 100vw x 100dvh natively without scroll conflicts.
FULL_VIEWPORT_CSS = """
<style>
  html, body, .stApp, [data-testid="stAppViewContainer"] {
    margin: 0 !important;
    padding: 0 !important;
    overflow: hidden !important;
    height: 100dvh !important;
    background: #000000 !important;
  }
  header[data-testid="stHeader"],
  footer,
  [data-testid="stToolbar"],
  [data-testid="stDecoration"],
  [data-testid="stStatusWidget"],
  [data-testid="stSidebarCollapsedControl"],
  section[data-testid="stSidebar"] {
    display: none !important;
  }
  [data-testid="stMainBlockContainer"],
  .block-container {
    padding: 0 !important;
    margin: 0 !important;
    max-width: 100vw !important;
    width: 100vw !important;
    height: 100dvh !important;
  }
  iframe[title*="eduask_workbench"],
  section.stMain iframe,
  [data-testid="stCustomComponentV1"] iframe {
    position: fixed !important;
    inset: 0 !important;
    width: 100vw !important;
    height: 100dvh !important;
    min-height: 100dvh !important;
    border: none !important;
    display: block !important;
    z-index: 9999 !important;
  }
</style>
"""

st.set_page_config(
    page_title="EduAsk — Cek Kualitas Pertanyaan Pemrograman (Bi-LSTM & DistilBERT + LIME)",
    page_icon=None,
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Register pre-built frontend component once at module import
if FRONTEND_DIST.exists() and (FRONTEND_DIST / "index.html").exists():
    _eduask_component = components.declare_component(
        "eduask_workbench",
        path=str(FRONTEND_DIST),
    )
else:
    _eduask_component = None


@st.cache_resource(show_spinner=False)
def get_bilstm_predictor() -> Optional[BiLSTMPredictor]:
    try:
        return BiLSTMPredictor(BILSTM_DIR)
    except Exception:
        return None


@st.cache_resource(show_spinner=False)
def get_distilbert_predictor(source: str) -> Optional[DistilBertPredictor]:
    try:
        return DistilBertPredictor(source)
    except Exception as exc:
        st.session_state["distilbert_load_error"] = str(exc)
        return None


def get_secret_hf_repo() -> str:
    try:
        return str(st.secrets.get("DISTILBERT_MODEL_SOURCE", "")).strip()
    except Exception:
        return ""


@st.cache_data(show_spinner=False)
def build_static_payload() -> Dict[str, Any]:
    """Load and sanitize all JSON/CSV Colab artifacts once for zero-rerun client analytics."""
    pred_csv_path = METRICS_DIR / "test_predictions_sample.csv"
    pred_records: List[Dict[str, Any]] = []
    if pred_csv_path.exists():
        df = pd.read_csv(pred_csv_path)
        df = df.replace({np.nan: None})
        pred_records = df.to_dict(orient="records")

    presets_list = [
        {"key": key, **val} for key, val in PRESET_QUESTIONS.items()
    ]

    figures_list = [
        {
            "filename": fname,
            "src": f"./figures/{fname}",
            "title": title,
            "category": cat,
        }
        for fname, title, cat in FIGURES_META
    ]

    return {
        "results": load_json_artifact("results_summary.json"),
        "eda": load_json_artifact("eda_stats.json"),
        "bilstmHistory": load_json_artifact("bilstm_history.json") or [],
        "distilbertHistory": load_json_artifact("distilbert_history.json") or [],
        "limeSamples": load_json_artifact("lime_samples.json") or [],
        "errorSamples": load_json_artifact("error_analysis_samples.json") or [],
        "predSample1k": pred_records,
        "presets": presets_list,
        "hqRevisionDemo": HQ_REVISION_DEMO,
        "qualityMeta": QUALITY_META,
        "figures": figures_list,
    }


def _clean_plain_summary(markdown_text: str) -> str:
    """Convert light Markdown emphasis in LIME summary to crisp plain text for React <p>."""
    cleaned = markdown_text.replace("**", "").replace("`", "")
    cleaned = re.sub(r"_(.*?)_", r"\1", cleaned)
    return cleaned


def _attach_mcve_codes(rubric: Dict[str, Any]) -> Dict[str, Any]:
    checks = []
    for idx, chk in enumerate(rubric.get("checks", [])):
        code = MCVE_RULE_CODES[idx] if idx < len(MCVE_RULE_CODES) else f"MCVE §1.{idx + 1}"
        checks.append({"code": code, **chk})
    return {**rubric, "checks": checks}


def handle_component_action(
    event: Dict[str, Any],
    bilstm: Optional[BiLSTMPredictor],
    distilbert: Optional[DistilBertPredictor],
) -> None:
    """Execute live PyTorch inference, LIME XAI, batch CSV, or DistilBERT mount actions."""
    action = str(event.get("action", ""))
    req_id = str(event.get("reqId", ""))

    if action == "predict_only":
        title = str(event.get("title", ""))
        body = str(event.get("body", ""))
        tags = str(event.get("tags", ""))
        mode = str(event.get("modelMode", "bilstm"))
        auto_translate = bool(event.get("autoTranslate", True))

        # Evaluate 6-criteria rubric on user's ORIGINAL text (supports Indonesian & English!)
        rubric = _attach_mcve_codes(evaluate_question_rubric(title, body, tags))

        # Option 2: Smart ID -> EN code-preserving translation for English-trained AI models
        tr_meta = prepare_text_for_english_model(title, body, auto_translate=auto_translate)
        model_title = str(tr_meta["modelTitle"])
        model_body = str(tr_meta["modelBody"])
        cleaned = build_combined_text(model_title, model_body, tags)

        preds: List[Dict[str, Any]] = []
        error_msg: Optional[str] = None

        try:
            if mode in ("bilstm", "both") and bilstm is not None:
                res_bi = bilstm.predict_single(model_title, model_body, tags)
                preds.append({"model_key": "bilstm", **res_bi})
            if mode in ("distilbert", "both") and distilbert is not None:
                res_dt = distilbert.predict_single(model_title, model_body, tags)
                preds.append({"model_key": "distilbert", **res_dt})
            if not preds and bilstm is not None:
                res_bi = bilstm.predict_single(model_title, model_body, tags)
                preds.append({"model_key": "bilstm", **res_bi})
        except Exception as exc:
            error_msg = str(exc)

        st.session_state["predict_response"] = {
            "reqId": req_id,
            "cleanedText": cleaned,
            "predictions": preds,
            "rubric": rubric,
            "detectedIndonesian": bool(tr_meta["detectedIndonesian"]),
            "translatedUsed": bool(tr_meta["translatedUsed"]),
            "translatedTitle": model_title if tr_meta["translatedUsed"] else "",
            "translatedBody": model_body if tr_meta["translatedUsed"] else "",
            "translationNote": tr_meta["translationNote"],
            "error": error_msg,
        }
        return

    if action == "run_lime":
        title = str(event.get("title", ""))
        body = str(event.get("body", ""))
        tags = str(event.get("tags", ""))
        model_key = str(event.get("modelKey", "bilstm"))
        target_id = int(event.get("targetLabelId", 0))
        num_features = max(5, min(15, int(event.get("numFeatures", 10))))
        num_samples = max(40, min(300, int(event.get("numSamples", 150))))
        auto_translate = bool(event.get("autoTranslate", True))

        tr_meta = prepare_text_for_english_model(title, body, auto_translate=auto_translate)
        model_title = str(tr_meta["modelTitle"])
        model_body = str(tr_meta["modelBody"])
        display_fallback = " — ".join([p for p in [model_title.strip(), model_body.strip()] if p])
        predictor = distilbert if (model_key == "distilbert" and distilbert is not None) else bilstm
        actual_key = "distilbert" if (predictor is distilbert and distilbert is not None) else "bilstm"
        model_name = "DistilBERT (Fine-Tuned)" if actual_key == "distilbert" else "Bi-LSTM + Attention"

        if predictor is None:
            st.session_state["lime_response"] = {
                "reqId": req_id,
                "modelKey": actual_key,
                "modelName": model_name,
                "targetLabel": ID2LABEL.get(target_id, "HQ"),
                "features": [],
                "summaryId": "Model belum tersedia untuk menjalankan LIME.",
                "combinedText": display_fallback,
                "localPred": None,
                "intercept": 0.0,
                "latencyMs": 0.0,
                "error": "Predictor tidak aktif.",
            }
            return

        t0 = time.perf_counter()
        try:
            lime_out = explain_question_with_lime(
                title=model_title,
                body=model_body,
                tags=tags,
                predict_proba_fn=predictor.predict_proba,
                target_label_id=target_id,
                num_features=num_features,
                num_samples=num_samples,
            )
            elapsed_ms = round((time.perf_counter() - t0) * 1000, 1)
            summary_md = summarize_lime_educationally(lime_out["target_label"], lime_out["features"])
            st.session_state["lime_response"] = {
                "reqId": req_id,
                "modelKey": actual_key,
                "modelName": model_name,
                "targetLabel": lime_out["target_label"],
                "features": lime_out["features"],
                "summaryId": _clean_plain_summary(summary_md),
                "combinedText": lime_out["display_text"],
                "localPred": lime_out["local_pred"],
                "intercept": lime_out["intercept"],
                "latencyMs": elapsed_ms,
                "error": None,
            }
        except Exception as exc:
            st.session_state["lime_response"] = {
                "reqId": req_id,
                "modelKey": actual_key,
                "modelName": model_name,
                "targetLabel": ID2LABEL.get(target_id, "HQ"),
                "features": [],
                "summaryId": "",
                "combinedText": display_fallback,
                "localPred": None,
                "intercept": 0.0,
                "latencyMs": 0.0,
                "error": str(exc),
            }
        return

    if action == "batch_csv":
        csv_content = str(event.get("csvContent", ""))
        model_key = str(event.get("modelKey", "bilstm"))
        predictor = distilbert if (model_key == "distilbert" and distilbert is not None) else bilstm
        model_name = "DistilBERT (Fine-Tuned)" if (predictor is distilbert and distilbert is not None) else "Bi-LSTM + Attention"

        t0 = time.perf_counter()
        try:
            df_in = pd.read_csv(io.StringIO(csv_content)).head(200)
            col_map = {c.lower().strip(): c for c in df_in.columns}
            title_col = col_map.get("title")
            body_col = col_map.get("body")
            tags_col = col_map.get("tags")

            if not title_col and not body_col:
                raise ValueError("CSV harus memiliki minimal kolom 'Title' atau 'Body'.")

            titles = df_in[title_col].fillna("").astype(str).tolist() if title_col else [""] * len(df_in)
            bodies = df_in[body_col].fillna("").astype(str).tolist() if body_col else [""] * len(df_in)
            tags_list = df_in[tags_col].fillna("").astype(str).tolist() if tags_col else [""] * len(df_in)

            combined_texts = [
                build_combined_text(t, b, tg) for t, b, tg in zip(titles, bodies, tags_list)
            ]
            if predictor is None:
                raise RuntimeError("Model Bi-LSTM tidak ditemukan.")

            probs = predictor.predict_proba(combined_texts)
            dist = {"HQ": 0, "LQ_EDIT": 0, "LQ_CLOSE": 0}
            rows_out: List[Dict[str, Any]] = []
            pred_labels: List[str] = []
            confs: List[float] = []

            for i in range(len(combined_texts)):
                p = probs[i]
                pid = int(np.argmax(p))
                lbl = ID2LABEL[pid]
                conf = float(p[pid])
                dist[lbl] += 1
                pred_labels.append(lbl)
                confs.append(round(conf, 4))
                rows_out.append({
                    "index": i,
                    "title": titles[i] or bodies[i][:80],
                    "tags": tags_list[i],
                    "predicted_label": lbl,
                    "confidence": round(conf, 4),
                    "prob_hq": round(float(p[LABEL_LIST.index("HQ")]), 4),
                    "prob_lq_edit": round(float(p[LABEL_LIST.index("LQ_EDIT")]), 4),
                    "prob_lq_close": round(float(p[LABEL_LIST.index("LQ_CLOSE")]), 4),
                })

            df_out = df_in.copy()
            df_out["Predicted_Label"] = pred_labels
            df_out["Confidence"] = confs
            csv_out = df_out.to_csv(index=False)
            elapsed_ms = round((time.perf_counter() - t0) * 1000, 1)

            st.session_state["batch_response"] = {
                "reqId": req_id,
                "modelName": model_name,
                "totalRows": len(rows_out),
                "distribution": dist,
                "rows": rows_out,
                "csvText": csv_out,
                "latencyMs": elapsed_ms,
                "error": None,
            }
        except Exception as exc:
            st.session_state["batch_response"] = {
                "reqId": req_id,
                "modelName": model_name,
                "totalRows": 0,
                "distribution": {"HQ": 0, "LQ_EDIT": 0, "LQ_CLOSE": 0},
                "rows": [],
                "csvText": "",
                "latencyMs": 0.0,
                "error": str(exc),
            }
        return

    if action == "mount_distilbert":
        repo = str(event.get("repoOrPath", "")).strip()
        st.session_state["custom_hf_repo"] = repo
        st.session_state["distilbert_load_error"] = None
        src = resolve_distilbert_source(repo)
        loaded_pred = get_distilbert_predictor(src) if src else None
        st.session_state["mount_response"] = {
            "reqId": req_id,
            "loaded": loaded_pred is not None,
            "source": src,
            "error": st.session_state.get("distilbert_load_error"),
        }


def main() -> None:
    if _eduask_component is None:
        st.error(
            "Bundle frontend belum dibangun (`frontend/dist/index.html` tidak ditemukan). "
            "Jalankan `cd frontend && npm install && npm run build` terlebih dahulu."
        )
        return

    if hasattr(st, "html"):
        st.html(FULL_VIEWPORT_CSS)
    else:
        st.markdown(FULL_VIEWPORT_CSS, unsafe_allow_html=True)

    bilstm = get_bilstm_predictor()
    default_hf = get_secret_hf_repo()
    custom_hf = st.session_state.get("custom_hf_repo", default_hf)
    distilbert_src = resolve_distilbert_source(custom_hf)
    distilbert = get_distilbert_predictor(distilbert_src) if distilbert_src else None

    engine_status = {
        "bilstmReady": bilstm is not None,
        "distilbertReady": distilbert is not None,
        "distilbertSource": distilbert_src,
        "distilbertError": st.session_state.get("distilbert_load_error"),
        "device": str(DEVICE),
        "defaultHfRepo": custom_hf,
    }

    static_data = build_static_payload()

    event = _eduask_component(
        engineStatus=engine_status,
        staticData=static_data,
        predictResponse=st.session_state.get("predict_response"),
        limeResponse=st.session_state.get("lime_response"),
        batchResponse=st.session_state.get("batch_response"),
        mountResponse=st.session_state.get("mount_response"),
        key="eduask_workbench_v2",
        default=None,
    )

    if (
        isinstance(event, dict)
        and event.get("reqId")
        and event["reqId"] != st.session_state.get("last_req_id")
    ):
        st.session_state["last_req_id"] = event["reqId"]
        handle_component_action(event, bilstm, distilbert)
        st.rerun()


if __name__ == "__main__":
    main()
