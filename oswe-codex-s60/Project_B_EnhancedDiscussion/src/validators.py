from __future__ import annotations
import re
import html
from typing import Any, Dict, List, Optional, Tuple

NESTING_PATTERN = re.compile(r">{4,}")  # sequences of 4 or more '>'


def detect_nesting_level(content: str) -> int:
    """
    Approximate nesting by longest run of '>' characters. Handles HTML-escaped sequences.
    """
    text = html.unescape(content)
    max_depth = 0
    for match in NESTING_PATTERN.finditer(text):
        depth = len(match.group())
        if depth > max_depth:
            max_depth = depth
    return max_depth


def validate_request(req: Dict[str, Any]) -> Tuple[Optional[str], bool, Optional[str], List[str]]:
    errors: List[str] = []
    post_id = req.get("postId")
    include_insights = bool(req.get("includeInsights", False))
    network = req.get("network")

    if not isinstance(post_id, str):
        errors.append("invalid_post_id")
        post_id = None

    if network is not None and network not in {"weak", "normal"}:
        errors.append("invalid_network_flag")
        network = None

    return post_id, include_insights, network, errors
