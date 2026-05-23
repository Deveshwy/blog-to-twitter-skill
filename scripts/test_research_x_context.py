#!/usr/bin/env python3

import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

import research_x_context


class ResearchXContextTest(unittest.TestCase):
    def test_build_query_uses_frontmatter_title(self):
        content = "---\ntitle: AI Agents for Revenue Teams\n---\n\nBody text"

        self.assertEqual(
            research_x_context.build_query(content),
            "AI Agents for Revenue Teams",
        )

    def test_extract_terms_ignores_markdown_noise(self):
        content = "# Launch Notes\n\nUse [this link](https://example.com) for product launch positioning."

        self.assertIn("launch", research_x_context.extract_terms(content))

    def test_build_headers_supports_xquik_key_and_bearer(self):
        self.assertEqual(
            research_x_context.build_headers("xq_test")["x-api-key"],
            "xq_test",
        )
        self.assertEqual(
            research_x_context.build_headers("other")["authorization"],
            "Bearer other",
        )

    def test_normalizes_nested_tweets(self):
        payload = {
            "data": {
                "tweets": [
                    {
                        "id": "1",
                        "text": "launch thread",
                        "author": {"username": "founder"},
                        "metrics": {"likes": 9},
                    }
                ]
            }
        }

        result = research_x_context.make_payload("launch", "Latest", 1, payload)

        self.assertEqual(result["posts"][0]["author"], "founder")
        self.assertEqual(result["posts"][0]["metrics"]["likes"], 9)

    def test_dry_run_writes_no_key_material(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            blog_path = Path(tmpdir) / "post.md"
            output_path = Path(tmpdir) / "context.json"
            blog_path.write_text("# Market Timing\n\nProduct launch timing notes.", encoding="utf-8")
            previous_key = os.environ.get("XQUIK_API_KEY")
            os.environ["XQUIK_API_KEY"] = "xq_test"

            try:
                exit_code = research_x_context.main(
                    [str(blog_path), "--dry-run", "--output", str(output_path)]
                )
            finally:
                if previous_key is None:
                    os.environ.pop("XQUIK_API_KEY", None)
                else:
                    os.environ["XQUIK_API_KEY"] = previous_key

            payload = json.loads(output_path.read_text(encoding="utf-8"))
            self.assertEqual(exit_code, 0)
            self.assertEqual(payload["query"], "Market Timing")
            self.assertTrue(payload["api_key_configured"])
            self.assertNotIn("xq_test", json.dumps(payload))


if __name__ == "__main__":
    unittest.main()
