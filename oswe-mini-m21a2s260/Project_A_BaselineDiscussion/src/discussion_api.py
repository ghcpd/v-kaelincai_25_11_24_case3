import time
import json
from html import escape

def get_news_baseline(postId, userId, includeInsights=False, simulateLatencyMs=0, payload=None):
    # Baseline: ignore insights; simply return article only
    if not isinstance(postId, str) or not isinstance(userId, str):
        return {"status":"error","errorCode":"invalid_request"}
    if simulateLatencyMs:
        time.sleep(simulateLatencyMs/1000.0)
    article = {
        "postId": postId,
        "title": "Baseline News Title",
        "body": "This is the legacy news body. No comments displayed.",
    }
    return {"status":"ok","article":article}
