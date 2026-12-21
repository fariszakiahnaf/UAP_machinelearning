"""
Educational Question Quality Coaching Engine (MCVE Rubric for Programming Students).

Complements Deep Learning + LIME predictions with actionable pedagogical feedback so
students learn *how* to revise low-quality questions into clear, reproducible HQ questions.
"""

from __future__ import annotations

import re
from typing import Any, Dict, List

_CODE_SIGNAL_RE = re.compile(
    r"```|`[^`]+`|\b(?:def |class |import |from |function |const |let |var |public |private |"
    r"SELECT |INSERT |UPDATE |#include|console\.log|print\(|return |=>|==|!=|\{\s*\n)\b",
    flags=re.IGNORECASE,
)
_ERROR_SIGNAL_RE = re.compile(
    r"\b(?:error|exception|traceback|stack\s*trace|warning|failed|crash|syntaxerror|typeerror|"
    r"keyerror|valueerror|indexerror|importerror|nullpointer|undefined|nan|404|500|segfault|"
    r"errno|cannot read|not found)\b",
    flags=re.IGNORECASE,
)
_ATTEMPT_SIGNAL_RE = re.compile(
    r"\b(?:tried|attempt|already|expected|instead|however|currently|so far|debug|checked|"
    r"tested|mencoba|sudah|harapan|seharusnya|hasilnya|tetapi|namun)\b",
    flags=re.IGNORECASE,
)
_VAGUE_BEGGING_RE = re.compile(
    r"\b(?:plz|pls|please\s+help|urgent|homework|assignment|do\s+my|give\s+me\s+code|"
    r"write\s+code\s+for\s+me|tolong\s+buatin|tugas\s+kuliah|urgent|asap)\b",
    flags=re.IGNORECASE,
)


def evaluate_question_rubric(title: str, body: str, tags: str) -> Dict[str, Any]:
    """Evaluate a student's programming question against 6 MCVE educational best practices."""
    title_clean = (title or "").strip()
    body_clean = (body or "").strip()
    tags_list = [t.strip() for t in re.split(r"[,;\s<>]+", (tags or "").strip()) if t.strip()]
    body_words = len(body_clean.split())
    title_words = len(title_clean.split())

    checks: List[Dict[str, Any]] = []

    # 1. Title Specificity
    title_ok = 4 <= title_words <= 22 and len(title_clean) >= 20
    checks.append({
        "criterion": "Judul Spesifik & Informatif",
        "passed": title_ok,
        "points": 20 if title_ok else (10 if title_words >= 3 else 0),
        "max_points": 20,
        "advice": (
            "Judul sudah ringkas dan menggambarkan inti masalah."
            if title_ok
            else "Buat judul lebih spesifik (4–20 kata), cantumkan teknologi + masalah utama (hindari judul generik seperti 'Help python error')."
        ),
    })

    # 2. Reproducible Code Snippet
    has_code = bool(_CODE_SIGNAL_RE.search(body_clean))
    checks.append({
        "criterion": "Potongan Kode Minimal (MCVE)",
        "passed": has_code,
        "points": 20 if has_code else 0,
        "max_points": 20,
        "advice": (
            "Potongan kode terdeteksi — memudahkan pengajar/komunitas mereproduksi masalah."
            if has_code
            else "Sertakan potongan kode minimal yang menyebabkan masalah agar penjawab bisa langsung men-debug."
        ),
    })

    # 3. Error / Actual vs Expected Output
    has_error = bool(_ERROR_SIGNAL_RE.search(title_clean + " " + body_clean))
    checks.append({
        "criterion": "Pesan Error / Traceback / Gejala Spesifik",
        "passed": has_error,
        "points": 20 if has_error else 0,
        "max_points": 20,
        "advice": (
            "Pesan error atau perilaku spesifik sudah dicantumkan."
            if has_error
            else "Tempel pesan error lengkap (traceback/exception) atau jelaskan perbedaan antara output aktual vs output yang diharapkan."
        ),
    })

    # 4. Attempt & Context Clarity
    has_attempt = bool(_ATTEMPT_SIGNAL_RE.search(body_clean)) and body_words >= 25
    checks.append({
        "criterion": "Konteks & Usaha Pemecahan Mandiri",
        "passed": has_attempt,
        "points": 15 if has_attempt else (7 if body_words >= 25 else 0),
        "max_points": 15,
        "advice": (
            "Konteks masalah dan langkah yang sudah dicoba terlihat jelas."
            if has_attempt
            else "Jelaskan apa yang sudah Anda coba (mis. dokumentasi yang dibaca atau variasi kode yang diuji) dengan deskripsi minimal ~30 kata."
        ),
    })

    # 5. Relevant Tags
    tags_ok = 1 <= len(tags_list) <= 5
    checks.append({
        "criterion": "Tag Pemrograman Tepat (1–5 Tag)",
        "passed": tags_ok,
        "points": 15 if tags_ok else 0,
        "max_points": 15,
        "advice": (
            f"Tag terdeteksi dengan baik ({', '.join(tags_list[:5])})."
            if tags_ok
            else "Tambahkan 1–5 tag relevan (bahasa, framework, library, versi), misalnya: `python, pandas, dataframe`."
        ),
    })

    # 6. Free of Vague / Begging Phrases
    has_vague = bool(_VAGUE_BEGGING_RE.search(title_clean + " " + body_clean))
    checks.append({
        "criterion": "Bahasa Profesional (Bebas Frasa Memohon/Tugas)",
        "passed": not has_vague,
        "points": 10 if not has_vague else 0,
        "max_points": 10,
        "advice": (
            "Gaya bahasa teknis sudah profesional dan fokus pada masalah."
            if not has_vague
            else "Hindari frasa seperti 'pls help', 'urgent', 'homework', atau 'give me code'—berdasarkan analisis LIME, kata seperti ini menurunkan skor kualitas!"
        ),
    })

    total_score = sum(c["points"] for c in checks)
    passed_count = sum(1 for c in checks if c["passed"])
    if total_score >= 80:
        tier = "Siap Dipublikasikan"
        tier_color = "#166534"
    elif total_score >= 55:
        tier = "Perlu Revisi Ringan"
        tier_color = "#B45309"
    else:
        tier = "Perlu Perbaikan Besar"
        tier_color = "#B91C1C"

    return {
        "score": total_score,
        "passed_count": passed_count,
        "total_checks": len(checks),
        "tier": tier,
        "tier_color": tier_color,
        "checks": checks,
        "word_count": body_words,
        "tag_count": len(tags_list),
    }
