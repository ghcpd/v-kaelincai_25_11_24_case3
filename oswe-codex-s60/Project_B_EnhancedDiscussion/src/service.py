from __future__ import annotations
import time
from typing import Any, Dict, List, Tuple

from . import data
from .sanitizer import sanitize_content
from .validators import detect_nesting_level, validate_request

SUPPORTED_VIEWPOINTS = {"supportive", "critical", "neutral"}
DEEP_NESTING_THRESHOLD = 5  # sequences of > depth


class EnhancedDiscussionService:
    """
    Enhanced discussion service with includeInsights support, caching, sanitization, and risk tagging.
    """

    def __init__(self, weak_network_delay_ms: int = 600):
        self.weak_network_delay_ms = weak_network_delay_ms
        self.cache: Dict[Tuple[str, bool], Dict[str, Any]] = {}

    def _simulate_fetch(self, network: str | None) -> None:
        if network == "weak":
            time.sleep(self.weak_network_delay_ms / 1000.0)
        else:
            time.sleep(0.1)

    def _categorize_viewpoint(self, content: str, fallback: str | None = None) -> str:
        if fallback in SUPPORTED_VIEWPOINTS:
            return fallback
        lower = content.lower()
        if any(k in lower for k in ["support", "agree", "good move", "overdue"]):
            return "supportive"
        if any(k in lower for k in ["hurt", "delay", "accountability", "bad", "risky"]):
            return "critical"
        return "neutral"

    def _process_comments(self, comments: List[Dict[str, Any]]) -> Tuple[List[Dict[str, Any]], Dict[str, int], List[str], List[str]]:
        processed: List[Dict[str, Any]] = []
        summary = {"supportive": 0, "critical": 0, "neutral": 0}
        risk_signals: set[str] = set()
        edge_flags: set[str] = set()

        for comment in comments:
            try:
                comment_id = comment.get("commentId")
                user_id = comment.get("userId")
                raw_content = comment.get("content")
                fallback_view = comment.get("viewpoint") if isinstance(comment.get("viewpoint"), str) else None
                if not comment_id or not user_id:
                    risk_signals.add("invalid_comment_schema")
                    edge_flags.add("invalid_comment_schema")
                    continue

                clean_content, content_risks = sanitize_content(raw_content)
                risk_signals.update(content_risks)
                depth = detect_nesting_level(clean_content)
                if depth >= DEEP_NESTING_THRESHOLD:
                    risk_signals.add("deep_nesting")
                    edge_flags.add("deep_nesting")

                vp = self._categorize_viewpoint(clean_content, fallback=fallback_view)
                if vp not in SUPPORTED_VIEWPOINTS:
                    risk_signals.add("unknown_viewpoint")
                    vp = "neutral"

                summary[vp] += 1

                processed.append({
                    "commentId": comment_id,
                    "userId": user_id,
                    "content": clean_content,
                    "viewpoint": vp,
                    "risk_tags": sorted(set(content_risks) | ({"deep_nesting"} if depth >= DEEP_NESTING_THRESHOLD else set())),
                    "quote_depth": depth if depth else 0,
                })
            except Exception as e:
                risk_signals.add("comment_processing_error")
                edge_flags.add("comment_processing_error")

        return processed, summary, sorted(risk_signals), sorted(edge_flags)

    def handle_request(self, req: Dict[str, Any]) -> Tuple[Dict[str, Any], Dict[str, Any]]:
        t0 = time.perf_counter()
        post_id, include_insights, network, validation_errors = validate_request(req)
        request_count = 0
        cache_hit = False

        if validation_errors:
            latency_ms = int((time.perf_counter() - t0) * 1000)
            return (
                {
                    "status": "error",
                    "error_code": validation_errors[0],
                    "risk_signals": validation_errors,
                },
                {
                    "latency_ms": latency_ms,
                    "request_count": request_count,
                    "cache_hit": cache_hit,
                },
            )

        # post_id is non-None when no validation errors
        from typing import cast
        post_id_str = cast(str, post_id)
        cache_key = (post_id_str, include_insights)
        if include_insights and cache_key in self.cache:
            # Serve from cache
            cache_hit = True
            cached_response = self.cache[cache_key]
            latency_ms = int((time.perf_counter() - t0) * 1000)  # effectively near-zero
            return cached_response, {
                "latency_ms": latency_ms,
                "request_count": 1,
                "cache_hit": cache_hit,
            }

        # Simulate single fetch for article + insights
        self._simulate_fetch(network)
        request_count += 1
        post = data.get_post(post_id_str)
        if not post:
            latency_ms = int((time.perf_counter() - t0) * 1000)
            return (
                {
                    "status": "error",
                    "error_code": "not_found",
                    "risk_signals": [],
                },
                {
                    "latency_ms": latency_ms,
                    "request_count": request_count,
                    "cache_hit": cache_hit,
                },
            )

        # Backward-compatible default path
        if not include_insights:
            latency_ms = int((time.perf_counter() - t0) * 1000)
            resp = {
                "status": "ok",
                "data": {
                    "postId": post["id"],
                    "title": post["title"],
                    "body": post["body"],
                    "tags": post.get("tags", []),
                },
                "risk_signals": [],
            }
            return resp, {
                "latency_ms": latency_ms,
                "request_count": request_count,
                "cache_hit": cache_hit,
            }

        # includeInsights path
        comments = post.get("comments", []) or []
        processed_comments, summary, risk_signals, edge_flags = self._process_comments(comments)

        resp = {
            "status": "ok",
            "data": {
                "postId": post["id"],
                "title": post["title"],
                "body": post["body"],
                "tags": post.get("tags", []),
                "insights": {
                    "comments": processed_comments,
                    "viewpoint_summary": summary,
                    "risk_signals": risk_signals,
                    "edge_case_flags": edge_flags,
                },
            },
            "risk_signals": risk_signals,
        }

        latency_ms = int((time.perf_counter() - t0) * 1000)

        # Cache the response for subsequent calls
        self.cache[cache_key] = resp

        return resp, {
            "latency_ms": latency_ms,
            "request_count": request_count,
            "cache_hit": cache_hit,
        }
