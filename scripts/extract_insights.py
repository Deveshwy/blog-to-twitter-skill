#!/usr/bin/env python3
"""
Extract valuable insights from blog posts for Twitter conversion.
Analyzes markdown files and identifies high-value content.
"""

import re
import sys
from pathlib import Path


def extract_frontmatter_stats(content):
    """Extract statistics from YAML frontmatter."""
    stats = []
    # Look for statistics section
    stats_match = re.search(r"statistics:\s*\n((?:  - .+\n?)+)", content)
    if stats_match:
        stats_section = stats_match.group(1)
        # Extract individual stat items
        stat_items = re.findall(
            r'  - value: "?([^"\n]+)"?\s*\n    label: "?([^"\n]+)"?', stats_section
        )
        for value, label in stat_items:
            stats.append(f"{value} {label}")
    return stats


def extract_dollar_amounts(content):
    """Extract dollar amounts and financial figures."""
    # Match patterns like $7.5M, $10,000, $1.2 million
    patterns = [
        r"\$[\d,]+(?:\.\d+)?(?:M|K|k| million| billion)?",
        r"\$[\d,]+(?:\.\d+)?(?:\s*(?:million|billion|thousand))",
    ]
    amounts = []
    for pattern in patterns:
        matches = re.findall(pattern, content, re.IGNORECASE)
        amounts.extend(matches)
    return list(set(amounts))  # Remove duplicates


def extract_percentages(content):
    """Extract percentage figures."""
    pattern = r"\d+(?:\.\d+)?%"
    return list(set(re.findall(pattern, content)))


def extract_timeframes(content):
    """Extract time-based achievements."""
    patterns = [
        r"(?:in|within|over|after)\s+(?:\d+|\w+)\s+(?:days?|weeks?|months?|years?)",
        r"\d+\s+(?:days?|weeks?|months?|years?)\s+(?:to|of)",
        r"(?:age|by)\s+\d+",
    ]
    timeframes = []
    for pattern in patterns:
        matches = re.findall(pattern, content, re.IGNORECASE)
        timeframes.extend(matches)
    return list(set(timeframes))


def extract_numbers(content):
    """Extract standalone significant numbers."""
    # Look for numbers with context (preceded by words like "built", "created", "earned")
    pattern = r"(?:built|created|earned|made|generated|grew|increased|decreased)\s+(?:to\s+)?([\d,]+(?:\.\d+)?)\s"
    return list(set(re.findall(pattern, content, re.IGNORECASE)))


def analyze_blog_post(filepath):
    """Analyze a blog post and extract key insights."""
    content = Path(filepath).read_text()

    # Remove YAML frontmatter for content analysis
    content_body = re.sub(r"^---\s*\n.*?\n---\s*\n", "", content, flags=re.DOTALL)

    print("=" * 60)
    print(f"ANALYSIS: {filepath}")
    print("=" * 60)

    # Extract frontmatter stats
    stats = extract_frontmatter_stats(content)
    if stats:
        print("\n📊 FRONTMATTER STATISTICS:")
        for stat in stats[:5]:  # Limit to first 5
            print(f"  • {stat}")

    # Extract financial figures
    amounts = extract_dollar_amounts(content_body)
    if amounts:
        print("\n💰 FINANCIAL FIGURES:")
        for amount in amounts[:8]:
            print(f"  • {amount}")

    # Extract percentages
    percentages = extract_percentages(content_body)
    if percentages:
        print("\n📈 PERCENTAGES:")
        for pct in percentages[:5]:
            print(f"  • {pct}")

    # Extract timeframes
    timeframes = extract_timeframes(content_body)
    if timeframes:
        print("\n⏱️ TIMEFRAMES:")
        for tf in timeframes[:5]:
            print(f"  • {tf}")

    # Extract significant numbers
    numbers = extract_numbers(content_body)
    if numbers:
        print("\n🔢 KEY NUMBERS:")
        for num in numbers[:5]:
            print(f"  • {num}")

    print("\n" + "=" * 60)
    print("💡 TIP: Look for the most specific, surprising, or counter-intuitive")
    print("   insights with real numbers. These perform best on Twitter.")
    print("=" * 60)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python extract_insights.py <path-to-blog-post.md>")
        print("\nExample:")
        print("  python extract_insights.py content/blog/my-post.md")
        sys.exit(1)

    filepath = sys.argv[1]
    analyze_blog_post(filepath)
