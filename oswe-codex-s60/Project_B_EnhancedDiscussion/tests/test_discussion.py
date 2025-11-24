import unittest

from Project_B_EnhancedDiscussion.src.service import EnhancedDiscussionService


class EnhancedServiceTests(unittest.TestCase):
    def setUp(self):
        self.service = EnhancedDiscussionService()

    def test_include_insights_returns_comments(self):
        resp, metrics = self.service.handle_request({
            "postId": "post-001",
            "includeInsights": True,
        })
        self.assertEqual(resp.get("status"), "ok")
        insights = resp.get("data", {}).get("insights")
        self.assertIsNotNone(insights)
        self.assertTrue(len(insights.get("comments", [])) >= 1)
        self.assertEqual(metrics.get("request_count"), 1)


if __name__ == "__main__":
    unittest.main()
