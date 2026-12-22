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

from src.preprocessing import LABEL_LIST

_TOKEN_SPLIT_RE = re.compile(r"([A-Za-z0-9_+#.-]+)")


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
    features = [{"word": w, "weight": round(float(wt), 5)} for w, wt in raw_features]
    return {
        "target_label": LABEL_LIST[target_label_id],
        "features": features,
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

        intensity = min(0.32, 0.14 + 0.18 * (abs(wt) / max_abs))
        if wt > 0:
            # Dark Observability: state-reserved signal emerald + solid underline + (+) cue
            bg = f"rgba(34, 197, 94, {intensity:.2f})"
            border_style = "2px solid #4ADE80"
            color = "#DCFCE7"
            sign = "+"
            marker = '<sup style="font-size:0.65em; font-weight:700; color:#4ADE80; margin-left:2px;" aria-hidden="true">+</sup>'
        else:
            # Dark Observability: state-reserved signal amber/coral + dashed underline + (-) cue
            bg = f"rgba(245, 158, 11, {intensity:.2f})"
            border_style = "2px dashed #FBBF24"
            color = "#FEF3C7"
            sign = ""
            marker = '<sup style="font-size:0.65em; font-weight:700; color:#FBBF24; margin-left:2px;" aria-hidden="true">&minus;</sup>'

        rendered.append(
            f'<span title="Kontribusi LIME: {sign}{wt:.4f}" '
            f'style="background:{bg}; border-bottom:{border_style}; color:{color}; '
            f'padding:2px 6px; border-radius:5px; font-weight:600;">{escaped}{marker}</span>'
        )

    return (
        '<div role="region" aria-label="Sorotan kata berpengaruh LIME" '
        'style="background:#0D121C; border:1px solid #243047; border-radius:10px; '
        'padding:16px 18px; line-height:2.0; font-size:0.93rem; color:#E2E8F0; '
        'font-family:Fira Sans,sans-serif; word-wrap:break-word; overflow-wrap:anywhere;">'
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
