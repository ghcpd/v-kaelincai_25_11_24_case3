from __future__ import annotations
import json
import re
from typing import Any, List, Tuple

import bleach

SCRIPT_PATTERN = re.compile(r"<\s*script", re.IGNORECASE)


def sanitize_content(content: Any) -> Tuple[str, List[str]]:
    risk_tags: List[str] = []

    if not isinstance(content, str):
        risk_tags.append("non_string_content")
        try:
            content_str = json.dumps(content, ensure_ascii=False)
        except Exception:
            content_str = repr(content)
    else:
        content_str = content

    if SCRIPT_PATTERN.search(content_str):
        risk_tags.append("script_injection")

    clean = bleach.clean(content_str, tags=[], attributes={}, strip=True)
    return clean, risk_tags
