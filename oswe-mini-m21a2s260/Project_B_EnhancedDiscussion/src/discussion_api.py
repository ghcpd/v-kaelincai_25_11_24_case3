import time
import json
from html import escape

_COMMENTS_CACHE = {}

def _sanitize_text(val):
    if not isinstance(val, str):
        return str(val)
    # Basic escape and remove script tags
    sanitized = escape(val)
    sanitized = sanitized.replace('<script>', '').replace('</script>', '')
    return sanitized

def get_news_enhanced(postId, userId, includeInsights=False, simulateLatencyMs=0, payload=None):
    # Validate inputs strictly
    if not isinstance(postId, str) or not isinstance(userId, str):
        return {"status":"error","errorCode":"invalid_request"}
    if simulateLatencyMs:
        time.sleep(simulateLatencyMs/1000.0)
    # Use caching to avoid duplicate comment parsing
    cache_key = f"{postId}:{includeInsights}"
    if cache_key in _COMMENTS_CACHE:
        cached = _COMMENTS_CACHE[cache_key]
    else:
        # Simulate comment generation and viewpoint extraction
        comments = [
            {"id":"c1","user":"alice","text":_sanitize_text("I support this policy"),"viewpoint":"supportive","risk":None},
            {"id":"c2","user":"bob","text":_sanitize_text("I disagree — it's risky"),"viewpoint":"contrary","risk":"political"}
        ]
        cached = {"comments":comments, "metrics":{"viewpoints_extracted":2}}
        _COMMENTS_CACHE[cache_key] = cached
    article = {"postId": postId, "title": "Enhanced News Title", "body":"This is the news body with comments available."}
    result = {"status":"ok","article":article}
    if includeInsights:
        # Augment with insights: comments, viewpoints, risk tags, quoted context
        result.update({
            "insights": {
                "comments": cached['comments'],
                "viewpoint_summary": {"supportive":1, "contrary":1},
                "risk_labels": ["political"]
            }
        })
    return result
