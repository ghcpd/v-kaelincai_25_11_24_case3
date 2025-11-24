from __future__ import annotations
from typing import Any, Dict, List

# Shared mock dataset for baseline (article only) but includes comments for reference.
POSTS: Dict[str, Dict[str, Any]] = {
    "post-001": {
        "id": "post-001",
        "title": "Climate Policy Update",
        "body": "The government announced new measures to reduce emissions...",
        "tags": ["climate", "policy"],
        "comments": [
            {
                "commentId": "c-001",
                "userId": "user-101",
                "content": "I support this policy; it's overdue.",
                "viewpoint": "supportive",
            },
            {
                "commentId": "c-002",
                "userId": "user-102",
                "content": "This will hurt small businesses.",
                "viewpoint": "critical",
            },
        ],
    },
    "post-002": {
        "id": "post-002",
        "title": "Infrastructure Investment Delayed",
        "body": "Delays are expected due to budget constraints...",
        "tags": ["infrastructure", "economy"],
        "comments": [
            {
                "commentId": "c-003",
                "userId": "user-201",
                "content": "More delays, zero accountability.",
                "viewpoint": "critical",
            }
        ],
    },
    "post-003": {
        "id": "post-003",
        "title": "Security Advisory",
        "body": "Users should update their devices.",
        "tags": ["security"],
        "comments": [
            {
                "commentId": "c-004",
                "userId": "user-301",
                "content": "<script>alert('x')</script>This looks risky.",
                "viewpoint": "critical",
            }
        ],
    },
    "post-004": {
        "id": "post-004",
        "title": "Debate Highlights",
        "body": "Panelists discussed future strategies.",
        "tags": ["debate"],
        "comments": [
            {
                "commentId": "c-005",
                "userId": "user-401",
                "content": "Quoted: >>>>>> nested quote level 6 >>>>>> original",  # Simulates deep nesting
                "viewpoint": "neutral",
            }
        ],
    },
    "post-005": {
        "id": "post-005",
        "title": "Tech Launch",
        "body": "New gadget announced.",
        "tags": ["tech"],
        "comments": [
            {
                "commentId": "c-006",
                "userId": "user-501",
                "content": {"text": "Not impressed"},  # Non-string content
                "viewpoint": "neutral",
            }
        ],
    },
}


def get_post(post_id: str) -> Dict[str, Any] | None:
    return POSTS.get(post_id)
