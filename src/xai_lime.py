"""
Explainable AI (XAI) module built on LIME (LimeTextExplainer).

Provides on-demand LIME text explanations, HTML color-coded token highlighting,
and natural-language educational interpretations in Bahasa Indonesia.
"""

from __future__ import annotations

import html
import re
from typing import Any, Callable, Dict, List

import numpy as np
from lime.lime_text import LimeTextExplainer

from src.preprocessing import LABEL_LIST, build_combined_text, clean_body_or_title, clean_tags

_TOKEN_SPLIT_RE = re.compile(r"([A-Za-z0-9_+#.-]+)")
_FIELD_SEP = "\u2029"


def explain_with_lime(
    combined_text: str,
    predict_proba_fn: Callable[[List[str]], np.ndarray],
    target_label_id: int,
    num_features: int = 10,
    num_samples: int = 120,
    seed: int = 42,
) -> Dict[str, Any]:
    """Run LimeTextExplainer on a single combined question string."""
    explainer = LimeTextExplainer(class_names=LABEL_LIST, random_state=seed)
    exp = explainer.explain_instance(
        combined_text,
        predict_proba_fn,
        num_features=num_features,
        num_samples=num_samples,
        labels=(target_label_id,),
    )
    raw_features = exp.as_list(label=target_label_id)
    features = [{"word": str(w), "weight": round(float(wt), 5)} for w, wt in raw_features]
    return {
        "target_label": LABEL_LIST[target_label_id],
        "features": features,
        "local_pred": round(float(exp.local_pred[0]), 4) if hasattr(exp, "local_pred") and len(exp.local_pred) else None,
        "intercept": round(float(exp.intercept[target_label_id]), 4),
    }


def explain_question_with_lime(
    title: str,
    body: str,
    tags: str,
    predict_proba_fn: Callable[[List[str]], np.ndarray],
    target_label_id: int,
    num_features: int = 10,
    num_samples: int = 120,
    seed: int = 42,
) -> Dict[str, Any]:
    """
    Field-anchored LIME explainer:
    - Keeps structural headers ('Title:', 'Tags:', 'Body:') FIXED inside the wrapped
      predict_proba_fn so Bi-LSTM / DistilBERT always receive their exact training format.
    - Perturbs ONLY genuine words written by the user, preventing synthetic labels
      ('Title', 'Tags', 'Body') from ever polluting LIME token weights.
    """
    clean_t = clean_body_or_title(title).replace(_FIELD_SEP, " ")
    clean_tg = clean_tags(tags).replace(_FIELD_SEP, " ")
    clean_b = clean_body_or_title(body).replace(_FIELD_SEP, " ")

    user_doc = f"{clean_t}{_FIELD_SEP}{clean_tg}{_FIELD_SEP}{clean_b}"

    def _anchored_predict_proba(perturbed_docs: List[str]) -> np.ndarray:
        rebuilt_batch: List[str] = []
        for doc in perturbed_docs:
            parts = doc.split(_FIELD_SEP)
            p_t = parts[0] if len(parts) > 0 else ""
            p_tg = parts[1] if len(parts) > 1 else ""
            p_b = parts[2] if len(parts) > 2 else ""
            rebuilt_batch.append(build_combined_text(p_t, p_b, p_tg))
        return predict_proba_fn(rebuilt_batch)

    explainer = LimeTextExplainer(class_names=LABEL_LIST, random_state=seed)
    exp = explainer.explain_instance(
        user_doc,
        _anchored_predict_proba,
        num_features=num_features,
        num_samples=num_samples,
        labels=(target_label_id,),
    )
    raw_features = exp.as_list(label=target_label_id)
    features = [{"word": str(w), "weight": round(float(wt), 5)} for w, wt in raw_features]

    display_parts = [p for p in [clean_t, clean_b] if p]
    display_text = " — ".join(display_parts) if display_parts else clean_tg

    return {
        "target_label": LABEL_LIST[target_label_id],
        "features": features,
        "display_text": display_text,
        "local_pred": round(float(exp.local_pred[0]), 4) if hasattr(exp, "local_pred") and len(exp.local_pred) else None,
        "intercept": round(float(exp.intercept[target_label_id]), 4),
    }


def render_highlighted_text_html(text: str, features: List[Dict[str, Any]]) -> str:
    """
    Highlight influential LIME tokens directly inside the question text using
    emerald-green (positive contribution) and coral-red (negative contribution) pills.
    """
    if not text:
        return ""
    weight_map: Dict[str, float] = {}
    for item in features:
        w_key = str(item["word"]).lower()
        weight_map[w_key] = float(item["weight"])

    max_abs = max((abs(v) for v in weight_map.values()), default=1e-6)
    max_abs = max(max_abs, 1e-6)

    parts = _TOKEN_SPLIT_RE.split(text)
    rendered = []
    for part in parts:
        if not part:
            continue
        escaped = html.escape(part)
        wt = weight_map.get(part.lower())
        if wt is None or abs(wt) < 1e-5:
            rendered.append(escaped)
            continue

        intensity = min(0.28, 0.11 + 0.17 * (abs(wt) / max_abs))
        if wt > 0:
            # Hybrid Heron AI + Cal.com: crisp semantic emerald (+) with solid underline
            bg = f"rgba(0, 165, 68, {intensity:.2f})"
            border_style = "2px solid #008A38"
            color = "#064E3B"
            sign = "+"
            marker = '<sup style="font-size:0.65em; font-weight:700; color:#008A38; margin-left:2px;" aria-hidden="true">+</sup>'
        else:
            # Hybrid Heron AI + Cal.com: Heron vermilion (#F15534) (-) with dashed underline
            bg = f"rgba(241, 85, 52, {intensity:.2f})"
            border_style = "2px dashed #CC4510"
            color = "#7C2D12"
            sign = ""
            marker = '<sup style="font-size:0.65em; font-weight:700; color:#CC4510; margin-left:2px;" aria-hidden="true">&minus;</sup>'

        rendered.append(
            f'<span title="Kontribusi LIME: {sign}{wt:.4f}" '
            f'style="background:{bg}; border-bottom:{border_style}; color:{color}; '
            f'padding:2px 6px; border-radius:4px; font-weight:600;">{escaped}{marker}</span>'
        )

    return (
        '<div role="region" aria-label="Inspektor sorotan kata LIME" '
        'style="background:#FFFFFF; border:1px solid #DEE1E6; border-radius:14px; '
        'box-shadow:0 0 0 1px rgba(15,35,75,0.06), 0 1px 2px rgba(15,35,75,0.04); '
        'padding:16px 18px; line-height:2.0; font-size:0.92rem; color:#242424; '
        'font-family:Inter,Plus Jakarta Sans,sans-serif; word-wrap:break-word; overflow-wrap:anywhere;">'
        '<div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:6px; '
        'font-family:IBM Plex Mono,monospace; font-size:0.69rem; font-weight:600; letter-spacing:0.06em; '
        'text-transform:uppercase; color:#6A6E78; padding-bottom:9px; margin-bottom:10px; '
        'border-bottom:1px dashed rgba(40,40,40,0.18);">'
        '<span><span style="color:#F15534;">[XAI]</span> LIME TOKEN DIAGNOSTIC</span>'
        '<span><span style="color:#008A38;">+ SUPPORT</span> &middot; <span style="color:#CC4510;">&minus; OPPOSE</span></span></div>'
        + "".join(rendered)
        + "</div>"
    )


def summarize_lime_educationally(predicted_label: str, features: List[Dict[str, Any]]) -> str:
    """Translate top LIME token weights into a readable Bahasa Indonesia summary for students."""
    pos = [f["word"] for f in features if f["weight"] > 0][:4]
    neg = [f["word"] for f in features if f["weight"] < 0][:4]

    pos_str = ", ".join(f"`{w}`" for w in pos) if pos else "_(tidak dominan)_"
    neg_str = ", ".join(f"`{w}`" for w in neg) if neg else "_(tidak dominan)_"

    if predicted_label == "HQ":
        return (
            f"Model menilai pertanyaan ini **Berkualitas Tinggi (`HQ`)** terutama karena kemunculan kata kunci "
            f"pendukung {pos_str}. Sementara itu, kata {neg_str} memberi bobot negatif ringan terhadap kelas `HQ`."
        )
    if predicted_label == "LQ_EDIT":
        return (
            f"Model mengklasifikasikan pertanyaan ini sebagai **Perlu Perbaikan (`LQ_EDIT`)** yang dipicu oleh "
            f"kata {pos_str}. Sebaliknya, kata {neg_str} sebenarnya membantu mendorong kualitas ke arah yang lebih baik."
        )
    return (
        f"Model mendeteksi risiko **Ditutup (`LQ_CLOSE`)** yang kuat pada kata {pos_str}. "
        f"Untuk meningkatkan kualitas, pertahankan konteks teknis seperti {neg_str} dan tambahkan kode minimal serta pesan error spesifik."
    )
