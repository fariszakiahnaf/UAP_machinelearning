"""
Unified inference engine for Bi-LSTM + Attention and Fine-Tuned DistilBERT models.

Supports:
- Local Bi-LSTM checkpoint (`artifacts/bilstm_model/`)
- Local DistilBERT checkpoint (`artifacts/distilbert_model/`), auto-extraction from
  `uap_distilbert_model.zip` if dropped in project root, OR automatic download from
  Hugging Face Hub via `DISTILBERT_MODEL_SOURCE` (ideal for Streamlit Community Cloud).
"""

from __future__ import annotations

import json
import os
import time
import zipfile
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import numpy as np
import torch

from src.bilstm_model import BiLSTMAttentionClassifier, encode_texts_for_bilstm
from src.preprocessing import ID2LABEL, LABEL_LIST, build_combined_text

PROJECT_ROOT = Path(__file__).resolve().parent.parent
ARTIFACTS_DIR = PROJECT_ROOT / "artifacts"
BILSTM_DIR = ARTIFACTS_DIR / "bilstm_model"
DISTILBERT_DIR = ARTIFACTS_DIR / "distilbert_model"
METRICS_DIR = ARTIFACTS_DIR / "metrics"
FIGURES_DIR = ARTIFACTS_DIR / "figures"

DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")


def maybe_extract_distilbert_zip() -> bool:
    """Auto-extract uap_distilbert_model.zip from workspace root if DistilBERT folder is missing."""
    if (DISTILBERT_DIR / "config.json").exists():
        return True
    zip_candidates = [
        PROJECT_ROOT / "uap_distilbert_model.zip",
        ARTIFACTS_DIR / "uap_distilbert_model.zip",
    ]
    for zpath in zip_candidates:
        if zpath.exists() and zpath.is_file():
            ARTIFACTS_DIR.mkdir(parents=True, exist_ok=True)
            with zipfile.ZipFile(zpath, "r") as zf:
                zf.extractall(ARTIFACTS_DIR)
            if (DISTILBERT_DIR / "config.json").exists():
                return True
    return False


def resolve_distilbert_source(custom_hf_repo: str = "") -> Optional[str]:
    """
    Resolve where to load fine-tuned DistilBERT from:
    1. Explicit user-provided Hugging Face Hub repo ID (from UI sidebar)
    2. Local folder `artifacts/distilbert_model/` (including auto-extracted zip)
    3. Environment variable `DISTILBERT_MODEL_SOURCE`
    """
    if custom_hf_repo and custom_hf_repo.strip():
        return custom_hf_repo.strip()

    if maybe_extract_distilbert_zip() and (DISTILBERT_DIR / "config.json").exists():
        return str(DISTILBERT_DIR)

    env_src = os.environ.get("DISTILBERT_MODEL_SOURCE", "").strip()
    if env_src:
        return env_src

    return None


class BiLSTMPredictor:
    """Loaded Bi-LSTM + Masked Self-Attention inference wrapper."""

    def __init__(self, model_dir: Path = BILSTM_DIR, device: torch.device = DEVICE) -> None:
        self.model_dir = Path(model_dir)
        self.device = device
        config_path = self.model_dir / "config.json"
        vocab_path = self.model_dir / "vocab.json"
        ckpt_path = self.model_dir / "bilstm_best.pt"

        if not (config_path.exists() and vocab_path.exists() and ckpt_path.exists()):
            raise FileNotFoundError(
                f"File model Bi-LSTM tidak lengkap di {self.model_dir}. "
                "Pastikan bilstm_best.pt, vocab.json, dan config.json tersedia."
            )

        self.config: Dict[str, Any] = json.loads(config_path.read_text(encoding="utf-8"))
        self.vocab: Dict[str, int] = json.loads(vocab_path.read_text(encoding="utf-8"))
        self.max_len: int = int(self.config.get("max_len", 256))
        self.labels: List[str] = list(self.config.get("label_list", LABEL_LIST))

        self.model = BiLSTMAttentionClassifier(
            vocab_size=int(self.config["vocab_size"]),
            embed_dim=int(self.config["embed_dim"]),
            hidden_dim=int(self.config["hidden_dim"]),
            num_layers=int(self.config["num_layers"]),
            num_classes=int(self.config["num_classes"]),
            embed_dropout=float(self.config.get("embed_dropout", 0.25)),
            lstm_dropout=float(self.config.get("lstm_dropout", 0.30)),
            fc_dropout=float(self.config.get("fc_dropout", 0.40)),
        )
        state = torch.load(ckpt_path, map_location=self.device, weights_only=True)
        self.model.load_state_dict(state)
        self.model.to(self.device).eval()

    def predict_proba(self, texts: List[str], batch_size: int = 64) -> np.ndarray:
        """LIME-compatible probability predictor returning shape (N, 3)."""
        if not texts:
            return np.zeros((0, len(self.labels)), dtype=np.float32)
        probs_all = []
        with torch.no_grad():
            for i in range(0, len(texts), batch_size):
                chunk = texts[i : i + batch_size]
                ids, lens = encode_texts_for_bilstm(chunk, self.vocab, max_len=self.max_len)
                ids = ids.to(self.device)
                lens = lens.to(self.device)
                logits = self.model(ids, lens)
                probs = torch.softmax(logits.float(), dim=-1).cpu().numpy()
                probs_all.append(probs)
        return np.vstack(probs_all)

    def predict_single(self, title: str, body: str, tags: str = "") -> Dict[str, Any]:
        combined = build_combined_text(title, body, tags)
        t0 = time.perf_counter()
        probs = self.predict_proba([combined])[0]
        latency_ms = round((time.perf_counter() - t0) * 1000, 2)
        pred_id = int(np.argmax(probs))
        return {
            "model_name": "Bi-LSTM + Attention",
            "combined_text": combined,
            "predicted_id": pred_id,
            "predicted_label": ID2LABEL[pred_id],
            "confidence": round(float(probs[pred_id]), 4),
            "probabilities": {LABEL_LIST[i]: round(float(probs[i]), 4) for i in range(len(LABEL_LIST))},
            "latency_ms": latency_ms,
        }


class DistilBertPredictor:
    """Loaded Fine-Tuned DistilBERT inference wrapper (local directory or Hugging Face Hub)."""

    def __init__(self, source: str, device: torch.device = DEVICE, max_len: int = 256) -> None:
        from transformers import AutoModelForSequenceClassification, AutoTokenizer

        self.source = source
        self.device = device
        self.max_len = max_len
        self.labels = LABEL_LIST

        is_local = Path(source).is_dir()
        self.tokenizer = AutoTokenizer.from_pretrained(source, local_files_only=is_local)
        # Always upcast to float32 on CPU to guarantee full compatibility with FP16 safetensors
        model = AutoModelForSequenceClassification.from_pretrained(
            source, local_files_only=is_local
        )
        if self.device.type == "cpu":
            model = model.float()
        self.model = model.to(self.device).eval()

    def predict_proba(self, texts: List[str], batch_size: int = 32) -> np.ndarray:
        """LIME-compatible probability predictor returning shape (N, 3)."""
        if not texts:
            return np.zeros((0, len(self.labels)), dtype=np.float32)
        probs_all = []
        with torch.no_grad():
            for i in range(0, len(texts), batch_size):
                chunk = texts[i : i + batch_size]
                enc = self.tokenizer(
                    chunk,
                    truncation=True,
                    max_length=self.max_len,
                    padding=True,
                    return_tensors="pt",
                )
                enc = {k: v.to(self.device) for k, v in enc.items()}
                logits = self.model(**enc).logits
                probs = torch.softmax(logits.float(), dim=-1).cpu().numpy()
                probs_all.append(probs)
        return np.vstack(probs_all)

    def predict_single(self, title: str, body: str, tags: str = "") -> Dict[str, Any]:
        combined = build_combined_text(title, body, tags)
        t0 = time.perf_counter()
        probs = self.predict_proba([combined])[0]
        latency_ms = round((time.perf_counter() - t0) * 1000, 2)
        pred_id = int(np.argmax(probs))
        return {
            "model_name": "DistilBERT (Fine-Tuned)",
            "combined_text": combined,
            "predicted_id": pred_id,
            "predicted_label": ID2LABEL[pred_id],
            "confidence": round(float(probs[pred_id]), 4),
            "probabilities": {LABEL_LIST[i]: round(float(probs[i]), 4) for i in range(len(LABEL_LIST))},
            "latency_ms": latency_ms,
        }


def load_json_artifact(filename: str) -> Any:
    """Safely load a JSON file from artifacts/metrics/."""
    path = METRICS_DIR / filename
    if not path.exists():
        return None
    return json.loads(path.read_text(encoding="utf-8"))
