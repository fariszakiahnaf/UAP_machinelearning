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

        intensity = min(0.88, 0.48 + 0.40 * (abs(wt) / max_abs))
        if wt > 0:
            # Adyen BFCM Thermal Receipt: Electric Mint highlight + solid Adyen Green underline + (+) cue
            bg = f"rgba(45, 253, 150, {intensity:.2f})"
            border_style = "2px solid #007F41"
            color = "#001222"
            sign = "+"
            marker = '<sup style="font-size:0.65em; font-weight:700; color:#007F41; margin-left:2px;" aria-hidden="true">+</sup>'
        else:
            # Adyen BFCM Thermal Receipt: Warm butter/coral highlight + dashed red-orange underline + (-) cue
            bg = f"rgba(247, 63, 1, {min(0.26, 0.10 + 0.16 * (abs(wt) / max_abs)):.2f})"
            border_style = "2px dashed #CE3401"
            color = "#001222"
            sign = ""
            marker = '<sup style="font-size:0.65em; font-weight:700; color:#CE3401; margin-left:2px;" aria-hidden="true">&minus;</sup>'

        rendered.append(
            f'<span title="Kontribusi LIME: {sign}{wt:.4f}" '
            f'style="background:{bg}; border-bottom:{border_style}; color:{color}; '
            f'padding:1px 5px; border-radius:2px; font-weight:600;">{escaped}{marker}</span>'
        )

    return (
        '<div role="region" aria-label="Struk sorotan kata berpengaruh LIME" '
        'style="background:#F0FAFA; border:1px solid #001222; border-radius:0px; '
        'padding:16px 18px; line-height:1.95; font-size:0.90rem; color:#001222; '
        'font-family:IBM Plex Mono,ui-monospace,monospace; word-wrap:break-word; overflow-wrap:anywhere;">'
        '<div style="display:flex; justify-content:space-between; font-size:0.68rem; font-weight:600; '
        'letter-spacing:0.08em; text-transform:uppercase; color:#303E4B; '
        'padding-bottom:8px; margin-bottom:10px; border-bottom:1px dashed rgba(0,18,34,0.32);">'
        '<span>LIME TOKEN RECEIPT</span><span>+ SUPPORT / &minus; OPPOSE</span></div>'
        + "".join(rendered)
        + '<div style="margin-top:12px; padding-top:8px; border-top:1px dashed rgba(0,18,34,0.32); '
        'height:18px; background:repeating-linear-gradient(90deg,#001222 0 2px,transparent 2px 5px,'
        '#001222 5px 6px,transparent 6px 8px,#001222 8px 11px,transparent 11px 14px);"></div>'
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
