import unittest

from Project_A_BaselineDiscussion.src.service import BaselineDiscussionService


class BaselineServiceTests(unittest.TestCase):
    def setUp(self):
        self.service = BaselineDiscussionService()

    def test_no_comments_when_include_insights_false(self):
        resp, metrics = self.service.handle_request({
            "postId": "post-001",
            "includeInsights": False,
        })
        self.assertEqual(resp.get("status"), "ok")
        self.assertNotIn("comments", resp)
        self.assertEqual(metrics.get("request_count"), 1)


if __name__ == "__main__":
    unittest.main()
