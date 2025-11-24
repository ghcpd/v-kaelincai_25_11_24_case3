from __future__ import annotations
import time
from typing import Any, Dict, Tuple

from . import data


class BaselineDiscussionService:
    """
    Legacy discussion service: returns article only. Does not support inline includeInsights.
    Simulates multiple endpoints when includeInsights=True, increasing latency and request count.
    """

    def __init__(self, weak_network_delay_ms: int = 600):
        # Base delay per request under weak network; normal network is much lower.
        self.weak_network_delay_ms = weak_network_delay_ms

    def _simulate_fetch(self, network: str | None) -> None:
        if network == "weak":
            time.sleep(self.weak_network_delay_ms / 1000.0)
        else:
            time.sleep(0.1)  # 100ms default fetch time

    def handle_request(self, req: Dict[str, Any]) -> Tuple[Dict[str, Any], Dict[str, Any]]:
        t0 = time.perf_counter()
        request_count = 0
        risk_signals = []

        post_id = req.get("postId")
        network = req.get("network")
        include_insights = bool(req.get("includeInsights", False))

        # Validate postId
        if not isinstance(post_id, str):
            latency_ms = int((time.perf_counter() - t0) * 1000)
            return (
                {
                    "status": "error",
                    "error_code": "invalid_post_id",
                    "message": "postId must be a string",
                    "risk_signals": ["invalid_post_id"],
                },
                {
                    "latency_ms": latency_ms,
                    "request_count": request_count,
                },
            )

        # Fetch article (single endpoint)
        self._simulate_fetch(network)
        request_count += 1
        post = data.get_post(post_id)
        if not post:
            latency_ms = int((time.perf_counter() - t0) * 1000)
            return (
                {
                    "status": "error",
                    "error_code": "not_found",
                    "message": f"post {post_id} not found",
                    "risk_signals": [],
                },
                {
                    "latency_ms": latency_ms,
                    "request_count": request_count,
                },
            )

        # Legacy path: if includeInsights is requested, simulate an extra round trip to fetch comments separately
        if include_insights:
            self._simulate_fetch(network)
            request_count += 1
            # Legacy endpoint returns comments separately; we ignore them here to reflect no inline comments

        latency_ms = int((time.perf_counter() - t0) * 1000)
        response = {
            "status": "ok",
            "data": {
                "postId": post["id"],
                "title": post["title"],
                "body": post["body"],
                "tags": post.get("tags", []),
            },
            "risk_signals": risk_signals,
        }
        metrics = {
            "latency_ms": latency_ms,
            "request_count": request_count,
        }
        return response, metrics
