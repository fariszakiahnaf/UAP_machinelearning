"""
Unified HTML + Markdown text preprocessing for Stack Overflow Question Quality Classification.

Why this module exists:
In the Kaggle '60k Stack Overflow Questions with Quality Rating' dataset, HQ and LQ_EDIT bodies
are stored as rendered HTML (e.g. <p>...</p><pre><code>...</code></pre>), whereas LQ_CLOSE bodies
are stored as raw Markdown/plain text. Naive preprocessing leaves HTML tag leakage that inflates
offline metrics while breaking live predictions on plain-text student questions.

Both the Colab training notebook and the Streamlit web app MUST use this exact logic so training
and live inference share an identical text distribution.
"""

from __future__ import annotations

import html
import math
import re
from typing import List

# Label mapping used consistently across training, evaluation, and deployment
LABEL_LIST: List[str] = ["LQ_CLOSE", "LQ_EDIT", "HQ"]
LABEL2ID = {label: idx for idx, label in enumerate(LABEL_LIST)}
ID2LABEL = {idx: label for idx, label in enumerate(LABEL_LIST)}

LABEL_DESCRIPTIONS_ID = {
    "HQ": "High Quality (Pertanyaan Berkualitas Tinggi)",
    "LQ_EDIT": "Low Quality - Needs Edit (Perlu Perbaikan Struktur/Kejelasan)",
    "LQ_CLOSE": "Low Quality - Likely Closed (Kualitas Rendah / Berisiko Ditutup)",
}

# Curated HTML tags found in Stack Overflow rendered posts.
# Stripping only real HTML tags avoids deleting code generics like vector<int> or List<String>.
_HTML_TAG_RE = re.compile(
    r"</?(?:p|br|div|span|pre|code|a|img|ul|ol|li|strong|em|b|i|u|s|del|ins|"
    r"h[1-6]|blockquote|hr|table|thead|tbody|tfoot|tr|td|th|sup|sub|kbd|dl|dt|dd|"
    r"details|summary|figure|figcaption|small|mark|abbr|cite|q|var|samp)\b[^>]*>",
    flags=re.IGNORECASE,
)
_HTML_COMMENT_RE = re.compile(r"<!--.*?-->", flags=re.DOTALL)
_HTML_IMG_RE = re.compile(r"<img\b[^>]*>", flags=re.IGNORECASE)
_HTML_LINK_RE = re.compile(r"<a\b[^>]*>(.*?)</a>", flags=re.IGNORECASE | re.DOTALL)
_MD_IMG_RE = re.compile(r"!\[([^\]]*)\]\([^)]+\)")
_MD_LINK_RE = re.compile(r"\[([^\]]+)\]\((https?://[^)]+)\)")
_URL_RE = re.compile(r"https?://\S+|www\.\S+", flags=re.IGNORECASE)
_DUP_URLTOKEN_RE = re.compile(r"(?:\burltoken\b\s*){2,}")
_DUP_IMGTOKEN_RE = re.compile(r"(?:\bimagetoken\b\s*){2,}")
_MD_FENCE_RE = re.compile(r"```[a-zA-Z0-9_+#.-]*")
_MD_HEADER_RE = re.compile(r"(?m)^\s{0,3}#{1,6}\s+")
_MD_QUOTE_RE = re.compile(r"(?m)^\s{0,3}>\s?")
_MD_HR_RE = re.compile(r"(?m)^\s{0,3}(?:[-*_]\s*){3,}$")
_MD_BULLET_RE = re.compile(r"(?m)^\s*[-*+]\s+")
_MD_EMPHASIS_RE = re.compile(r"(\*\*|__)")
_WHITESPACE_RE = re.compile(r"\s+")
_TAG_BRACKET_RE = re.compile(r"<([^>]+)>")

# Tokenizer for Bi-LSTM preserving programming tokens (c++, c#, node.js, utf-8, foo_bar)
_BILSTM_TOKEN_RE = re.compile(
    r"[a-z]+\+\+|[a-z]+#|[a-z0-9]+(?:[+._-][a-z0-9]+)*|[?!]",
    flags=re.IGNORECASE,
)

# Diagnostic regex to verify HTML leakage removal
RAW_HTML_CHECK_RE = re.compile(r"<(?:p|pre|code|div|br|a|ul|li)\b", flags=re.IGNORECASE)


def clean_tags(tags: object) -> str:
    """Normalize Stack Overflow tags from '<python><pandas>' or 'python, pandas' to 'python pandas'."""
    if tags is None or (isinstance(tags, float) and math.isnan(tags)):
        return ""
    text = str(tags).strip()
    if not text:
        return ""
    bracket_tags = _TAG_BRACKET_RE.findall(text)
    if bracket_tags:
        cleaned = [t.strip().lower() for t in bracket_tags if t.strip()]
    else:
        cleaned = [t.strip().lower() for t in re.split(r"[,;\s]+", text) if t.strip()]
    return " ".join(cleaned)


def clean_body_or_title(text: object) -> str:
    """
    Normalize both HTML (HQ/LQ_EDIT) and Markdown/plain text (LQ_CLOSE & live student inputs)
    into a clean, symmetric text representation without HTML tag leakage.
    """
    if text is None or (isinstance(text, float) and math.isnan(text)):
        return ""
    s = str(text)
    if not s:
        return ""

    # 1. Remove HTML comments
    s = _HTML_COMMENT_RE.sub(" ", s)

    # 2. Symmetrically normalize images (HTML <img> and Markdown ![alt](url))
    s = _HTML_IMG_RE.sub(" imagetoken ", s)
    s = _MD_IMG_RE.sub(r" \1 imagetoken ", s)

    # 3. Symmetrically normalize HTML <a href=...>label</a> and Markdown [label](url)
    s = _HTML_LINK_RE.sub(r" \1 urltoken ", s)
    s = _MD_LINK_RE.sub(r" \1 urltoken ", s)

    # 4. Strip Stack Overflow HTML tags BEFORE unescaping so escaped code like &lt;int&gt; survives
    s = _HTML_TAG_RE.sub(" ", s)

    # 5. Decode HTML entities (&lt;, &gt;, &amp;, &quot;, &#39;, etc.)
    s = html.unescape(s)

    # 6. Normalize remaining URLs symmetrically & deduplicate repeated placeholders
    s = _URL_RE.sub(" urltoken ", s)
    s = _DUP_URLTOKEN_RE.sub("urltoken ", s)
    s = _DUP_IMGTOKEN_RE.sub("imagetoken ", s)

    # 7. Strip Markdown formatting markers symmetrically (preserving actual code & words)
    s = _MD_FENCE_RE.sub(" ", s)
    s = s.replace("`", " ")
    s = _MD_HEADER_RE.sub(" ", s)
    s = _MD_QUOTE_RE.sub(" ", s)
    s = _MD_HR_RE.sub(" ", s)
    s = _MD_BULLET_RE.sub(" ", s)
    s = _MD_EMPHASIS_RE.sub(" ", s)

    # 8. Collapse whitespace
    s = _WHITESPACE_RE.sub(" ", s).strip()
    return s


def build_combined_text(title: object, body: object, tags: object = "") -> str:
    """Build the unified model input text from Title, Tags, and Body."""
    t = clean_body_or_title(title)
    tg = clean_tags(tags)
    b = clean_body_or_title(body)

    parts = []
    if t:
        parts.append(f"Title: {t}")
    if tg:
        parts.append(f"Tags: {tg}")
    if b:
        parts.append(f"Body: {b}")
    return " | ".join(parts)


def tokenize_for_bilstm(text: str) -> List[str]:
    """Tokenize cleaned text for the Bi-LSTM model while preserving programming identifiers."""
    if not text:
        return []
    return _BILSTM_TOKEN_RE.findall(text.lower())


def has_raw_html_tags(text: object) -> bool:
    """Return True if text contains typical Stack Overflow HTML markup tags."""
    if text is None:
        return False
    return bool(RAW_HTML_CHECK_RE.search(str(text)))
