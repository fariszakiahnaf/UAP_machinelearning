"""
Code-Preserving Indonesian-to-English Translator for EduAsk (Zero Extra Dependencies).

Why this exists:
- Both Bi-LSTM (30k English vocab) and DistilBERT (distilbert-base-uncased) were trained on
  60,000 English Stack Overflow questions.
- Everyday Indonesian students can ask questions in Bahasa Indonesia; this module detects
  Indonesian prose, protects code blocks/inline code/tracebacks untouched, translates natural
  language ID -> EN via lightweight stdlib HTTPS (with LRU caching & graceful offline fallback),
  and returns full transparency metadata so the UI shows what was fed to the AI & LIME.
"""

from __future__ import annotations

import json
import re
import urllib.parse
import urllib.request
from functools import lru_cache
from typing import Any, Dict, List, Tuple

_ID_CUE_WORDS = {
    "yang", "dan", "di", "ke", "dari", "untuk", "dengan", "tidak", "gak", "ga", "nggak",
    "bisa", "saya", "aku", "bagaimana", "gimana", "kenapa", "mengapa", "tolong", "bantu",
    "muncul", "saat", "ketika", "sudah", "belum", "ingin", "mau", "cara", "apakah",
    "padahal", "tetapi", "tapi", "namun", "jadi", "hasilnya", "seharusnya", "mencoba",
    "coba", "berikut", "karena", "kalau", "jika", "kode", "pertanyaan", "errornya",
    "kodenya", "selalu", "masih", "gagal", "pakai", "menggunakan", "seperti", "pada",
    "adalah", "buat", "membuat", "jalankan", "dijalankan", "mengalami", "ketemu",
    "punya", "kasus", "masalah", "soal", "tugas", "kuliah", "tetap", "kosong", "keluar",
    "malah", "error", "ngoding", "bahasa", "hanya", "saat", "setelah", "sebelum",
}

_EN_CUE_WORDS = {
    "the", "how", "what", "why", "when", "where", "which", "this", "that", "these",
    "those", "with", "from", "into", "have", "has", "had", "does", "doesn", "dont",
    "cannot", "cant", "could", "would", "should", "trying", "tried", "using", "instead",
    "expected", "getting", "throws", "raises", "despite", "without", "between", "after",
    "before", "gives", "returns", "want", "need", "please", "help", "order", "given",
}

_FENCED_CODE_RE = re.compile(r"```[\s\S]*?```")
_INLINE_CODE_RE = re.compile(r"`[^`\n]+`")
_CODE_LINE_RE = re.compile(
    r"^\s*(?:import |from |def |class |return |SELECT |INSERT |UPDATE |DELETE |CREATE |"
    r"const |let |var |function |public |private |#include|print\(|console\.log|"
    r"Traceback\s*\(|File\s+\"|^\$[a-zA-Z_]|//|--|/\*|\}|\{)",
    flags=re.IGNORECASE,
)


def _strip_code_for_detection(text: str) -> str:
    no_fenced = _FENCED_CODE_RE.sub(" ", text or "")
    no_inline = _INLINE_CODE_RE.sub(" ", no_fenced)
    prose_lines = [ln for ln in no_inline.splitlines() if not _CODE_LINE_RE.match(ln)]
    return " ".join(prose_lines)


def looks_indonesian(title: str, body: str) -> bool:
    """Detect whether the natural-language prose (excluding code) is written in Indonesian."""
    prose = _strip_code_for_detection(f"{title} {body}").lower()
    words = re.findall(r"[a-z]+", prose)
    if not words:
        return False

    id_hits = sum(1 for w in words if w in _ID_CUE_WORDS and w != "error")
    en_hits = sum(1 for w in words if w in _EN_CUE_WORDS)

    if id_hits >= 2 and id_hits >= en_hits:
        return True
    if id_hits >= 3:
        return True
    if len(words) <= 10 and id_hits >= 1 and en_hits == 0:
        return True
    return False


def _protect_code_segments(text: str) -> Tuple[str, List[str]]:
    """Replace fenced code, inline code, and obvious code lines with safe ASCII markers."""
    preserved: List[str] = []

    def _stash(match: re.Match[str]) -> str:
        idx = len(preserved)
        preserved.append(match.group(0))
        return f"ZXCODETOKEN{idx}XZ"

    step1 = _FENCED_CODE_RE.sub(_stash, text or "")
    step2 = _INLINE_CODE_RE.sub(_stash, step1)

    out_lines: List[str] = []
    for line in step2.splitlines():
        if _CODE_LINE_RE.match(line) and "ZXCODETOKEN" not in line:
            idx = len(preserved)
            preserved.append(line)
            out_lines.append(f"ZXCODETOKEN{idx}XZ")
        else:
            out_lines.append(line)

    return "\n".join(out_lines), preserved


def _restore_code_segments(text: str, preserved: List[str]) -> str:
    restored = text
    for idx, original in enumerate(preserved):
        pattern = re.compile(rf"ZX\s*CODE\s*TOKEN\s*{idx}\s*XZ", flags=re.IGNORECASE)
        restored = pattern.sub(lambda _m, orig=original: orig, restored)
    return restored


def _translate_google_gtx(text: str, timeout: float = 5.0) -> str:
    query = urllib.parse.urlencode({
        "client": "gtx",
        "sl": "id",
        "tl": "en",
        "dt": "t",
        "q": text,
    })
    url = f"https://translate.googleapis.com/translate_a/single?{query}"
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 (compatible; EduAsk/1.0)"},
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        raw = resp.read().decode("utf-8")
    data = json.loads(raw)
    if not isinstance(data, list) or not data or not isinstance(data[0], list):
        raise ValueError("Unexpected Google Translate payload")
    parts = [seg[0] for seg in data[0] if isinstance(seg, list) and seg and seg[0]]
    result = "".join(parts).strip()
    if not result:
        raise ValueError("Empty translation result")
    return result


def _translate_mymemory(text: str, timeout: float = 5.0) -> str:
    query = urllib.parse.urlencode({
        "q": text[:490],
        "langpair": "id|en",
    })
    url = f"https://api.mymemory.translated.net/get?{query}"
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 (compatible; EduAsk/1.0)"},
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        raw = resp.read().decode("utf-8")
    data = json.loads(raw)
    translated = str(data.get("responseData", {}).get("translatedText", "")).strip()
    if not translated or "MYMEMORY WARNING" in translated.upper():
        raise ValueError("MyMemory unavailable")
    return translated


@lru_cache(maxsize=256)
def _translate_chunk_cached(masked_text: str) -> Tuple[str, bool, str]:
    """Translate masked prose chunk with caching + dual-provider fallback."""
    if not masked_text.strip():
        return masked_text, False, "empty"

    # Skip network call if chunk is purely code placeholders
    without_tokens = re.sub(r"ZXCODETOKEN\d+XZ", "", masked_text).strip()
    if not without_tokens:
        return masked_text, False, "code_only"

    try:
        return _translate_google_gtx(masked_text), True, "google"
    except Exception:
        pass

    try:
        return _translate_mymemory(masked_text), True, "mymemory"
    except Exception:
        return masked_text, False, "offline"


def prepare_text_for_english_model(
    title: str,
    body: str,
    auto_translate: bool = True,
) -> Dict[str, Any]:
    """
    Detect Bahasa Indonesia and optionally translate natural prose ID -> EN while
    keeping all code blocks, inline code, and traceback lines untouched.
    """
    raw_title = (title or "").strip()
    raw_body = (body or "").strip()
    detected_id = looks_indonesian(raw_title, raw_body)

    if not detected_id:
        return {
            "detectedIndonesian": False,
            "translatedUsed": False,
            "modelTitle": raw_title,
            "modelBody": raw_body,
            "translationNote": None,
        }

    if not auto_translate:
        return {
            "detectedIndonesian": True,
            "translatedUsed": False,
            "modelTitle": raw_title,
            "modelBody": raw_body,
            "translationNote": (
                "Terdeteksi Bahasa Indonesia, tetapi terjemahan otomatis sedang dimatikan. "
                "Aktifkan sakelar Terjemahkan Otomatis (ID → EN) atau tulis dalam Bahasa Inggris agar prediksi Bi-LSTM/DistilBERT lebih akurat."
            ),
        }

    masked_title, stash_title = _protect_code_segments(raw_title)
    masked_body, stash_body = _protect_code_segments(raw_body)

    tr_title, ok_t, src_t = _translate_chunk_cached(masked_title)
    tr_body, ok_b, src_b = _translate_chunk_cached(masked_body)

    final_title = _restore_code_segments(tr_title, stash_title) if ok_t else raw_title
    final_body = _restore_code_segments(tr_body, stash_body) if ok_b else raw_body

    if ok_t or ok_b:
        return {
            "detectedIndonesian": True,
            "translatedUsed": True,
            "modelTitle": final_title,
            "modelBody": final_body,
            "translationNote": (
                "Bahasa Indonesia terdeteksi — teks diterjemahkan otomatis ke Bahasa Inggris "
                "(kode & error tetap utuh) sebelum dinilai oleh AI agar hasilnya tetap akurat."
            ),
        }

    return {
        "detectedIndonesian": True,
        "translatedUsed": False,
        "modelTitle": raw_title,
        "modelBody": raw_body,
        "translationNote": (
            f"Layanan terjemahan otomatis sedang tidak terjangkau ({src_t}/{src_b}). "
            "Analisis tetap dijalankan memakai teks asli — untuk akurasi maksimal, coba tulis pertanyaan dalam Bahasa Inggris."
        ),
    }
