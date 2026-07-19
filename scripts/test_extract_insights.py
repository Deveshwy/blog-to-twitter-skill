#!/usr/bin/env python3

import unittest

import extract_insights


class ExtractInsightsTest(unittest.TestCase):
    def test_percentages_keep_source_order_and_remove_duplicates(self):
        content = "Revenue grew 25%, then 10%, while the 25% result held."

        self.assertEqual(
            extract_insights.extract_percentages(content),
            ["25%", "10%"],
        )

    def test_dollar_amounts_keep_source_order_and_remove_duplicates(self):
        content = "The first plan costs $300, the second $2,000, then $300 again."

        self.assertEqual(
            extract_insights.extract_dollar_amounts(content),
            ["$300", "$2,000"],
        )

    def test_unique_in_order_keeps_first_occurrence(self):
        self.assertEqual(
            extract_insights.unique_in_order(["first", "second", "first"]),
            ["first", "second"],
        )


if __name__ == "__main__":
    unittest.main()
