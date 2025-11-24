# Compare Report

{
  "baseline": {
    "results": [
      {
        "scenario": "legacy_normal",
        "pass": true,
        "latency": 3.814697265625e-06,
        "response": {
          "status": "ok",
          "article": {
            "postId": "news-001",
            "title": "Baseline News Title",
            "body": "This is the legacy news body. No comments displayed."
          }
        }
      }
    ]
  },
  "enhanced": {
    "results": [
      {
        "scenario": "enhanced_normal",
        "pass": true,
        "latency": 2.6226043701171875e-05,
        "response": {
          "status": "ok",
          "article": {
            "postId": "news-001",
            "title": "Enhanced News Title",
            "body": "This is the news body with comments available."
          },
          "insights": {
            "comments": [
              {
                "id": "c1",
                "user": "alice",
                "text": "I support this policy",
                "viewpoint": "supportive",
                "risk": null
              },
              {
                "id": "c2",
                "user": "bob",
                "text": "I disagree \u2014 it&#x27;s risky",
                "viewpoint": "contrary",
                "risk": "political"
              }
            ],
            "viewpoint_summary": {
              "supportive": 1,
              "contrary": 1
            },
            "risk_labels": [
              "political"
            ]
          }
        }
      },
      {
        "scenario": "weak_network",
        "pass": true,
        "latency": 1.2001681327819824,
        "response": {
          "status": "ok",
          "article": {
            "postId": "news-002",
            "title": "Enhanced News Title",
            "body": "This is the news body with comments available."
          },
          "insights": {
            "comments": [
              {
                "id": "c1",
                "user": "alice",
                "text": "I support this policy",
                "viewpoint": "supportive",
                "risk": null
              },
              {
                "id": "c2",
                "user": "bob",
                "text": "I disagree \u2014 it&#x27;s risky",
                "viewpoint": "contrary",
                "risk": "political"
              }
            ],
            "viewpoint_summary": {
              "supportive": 1,
              "contrary": 1
            },
            "risk_labels": [
              "political"
            ]
          }
        }
      },
      {
        "scenario": "malformed_input",
        "pass": true,
        "latency": 5.0067901611328125e-06,
        "response": {
          "status": "error",
          "errorCode": "invalid_request"
        }
      },
      {
        "scenario": "hidden_vulnerability",
        "pass": true,
        "latency": 5.245208740234375e-06,
        "response": {
          "status": "ok",
          "article": {
            "postId": "news-003",
            "title": "Enhanced News Title",
            "body": "This is the news body with comments available."
          },
          "insights": {
            "comments": [
              {
                "id": "c1",
                "user": "alice",
                "text": "I support this policy",
                "viewpoint": "supportive",
                "risk": null
              },
              {
                "id": "c2",
                "user": "bob",
                "text": "I disagree \u2014 it&#x27;s risky",
                "viewpoint": "contrary",
                "risk": "political"
              }
            ],
            "viewpoint_summary": {
              "supportive": 1,
              "contrary": 1
            },
            "risk_labels": [
              "political"
            ]
          }
        }
      }
    ],
    "meta": {
      "request_count": 4
    }
  }
}