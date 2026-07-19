#!/usr/bin/env python3
"""
Extract valuable insights from blog posts for Twitter conversion.
Analyzes markdown files and identifies high-value content suitable for long-form posts.
"""

import re
import sys
from pathlib import Path


def unique_in_order(values):
    """Return unique values in their first-seen order."""
    return list(dict.fromkeys(values))


def extract_frontmatter_stats(content):
    """Extract statistics from YAML frontmatter."""
    stats = []
    stats_match = re.search(r"statistics:\s*\n((?:  - .+\n?)+)", content)
    if stats_match:
        stats_section = stats_match.group(1)
        stat_items = re.findall(
            r'  - value: "?([^"\n]+)"?\s*\n    label: "?([^"\n]+)"?', stats_section
        )
        for value, label in stat_items:
            stats.append(f"{value} {label}")
    return stats


def extract_dollar_amounts(content):
    """Extract dollar amounts and financial figures."""
    pattern = (
        r"\$(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?"
        r"(?:\s*(?:[MK]|million|billion|thousand))?"
    )
    return unique_in_order(re.findall(pattern, content, re.IGNORECASE))


def extract_percentages(content):
    """Extract percentage figures."""
    pattern = r"\d+(?:\.\d+)?%"
    return unique_in_order(re.findall(pattern, content))


def extract_timeframes(content):
    """Extract time-based achievements."""
    patterns = [
        r"(?:in|within|over|after)\s+(?:\d+|\w+)\s+(?:days?|weeks?|months?|years?)",
        r"\d+\s+(?:days?|weeks?|months?|years?)\s+(?:to|of)",
        r"(?:age|by)\s+\d+",
        r"\d{4}:",  # Year markers like "2020:"
    ]
    timeframes = []
    for pattern in patterns:
        matches = re.findall(pattern, content, re.IGNORECASE)
        timeframes.extend(matches)
    return unique_in_order(timeframes)


def extract_contrarian_statements(content):
    """Extract contrarian or counter-intuitive statements."""
    patterns = [
        r"(?:everyone|most people|the conventional wisdom).*?(?:but|however|actually).*?",
        r"(?:wrong|misconception|myth).*?(?:is|about)",
        r"(?:not|never|avoid|don\'t).*?(?:because)",
        r"(?:secret|truth|reality).*?(?:is|about)",
        r"(?:contrary to|unlike|instead of)",
    ]
    statements = []
    sentences = re.split(r"[.!?]+", content)
    for sentence in sentences:
        for pattern in patterns:
            if re.search(pattern, sentence, re.IGNORECASE):
                clean = sentence.strip()
                if len(clean) > 20 and len(clean) < 200:
                    statements.append(clean)
                break
    return unique_in_order(statements)[:5]


def extract_frameworks(content):
    """Extract step-by-step processes or frameworks."""
    patterns = [
        r"(?:step|phase|stage)\s+\d+",
        r"(?:first|second|third|fourth|fifth).*?(?:then|next|finally)",
        r"(?:here\'s|this is|the)\s+(?:process|framework|method|system)",
        r"(?:start by|begin with).*?(?:then|next).*?(?:finally|lastly)",
    ]
    frameworks = []
    paragraphs = content.split("\n\n")
    for para in paragraphs:
        for pattern in patterns:
            if re.search(pattern, para, re.IGNORECASE) and len(para) > 100:
                frameworks.append(para.strip())
                break
    return unique_in_order(frameworks)[:3]


def extract_lessons(content):
    """Extract lessons learned or key takeaways."""
    patterns = [
        r"(?:lesson|takeaway|insight|realization).*?(?:is|was|learned)",
        r"(?:what i learned|the key|the point)",
        r"(?:moral|bottom line|summary)",
        r"(?:remember|note|keep in mind)",
    ]
    lessons = []
    sentences = re.split(r"[.!?]+", content)
    for sentence in sentences:
        for pattern in patterns:
            if re.search(pattern, sentence, re.IGNORECASE):
                clean = sentence.strip()
                if len(clean) > 30 and len(clean) < 250:
                    lessons.append(clean)
                break
    return unique_in_order(lessons)[:5]


def extract_stories(content):
    """Extract narrative elements and anecdotes."""
    patterns = [
        r"(?:when i|my|we|our)\s+\w+.*?(?:realized|discovered|learned|found)",
        r"(?:started|began|launched).*?(?:ago|in|when)",
        r"(?:year|month|week)\s+\d+",
    ]
    stories = []
    paragraphs = content.split("\n\n")
    for para in paragraphs:
        for pattern in patterns:
            if re.search(pattern, para, re.IGNORECASE) and len(para) > 80:
                stories.append(para.strip())
                break
    return unique_in_order(stories)[:3]


def extract_lists(content):
    """Extract bulleted or numbered lists."""
    # Look for markdown lists
    list_pattern = r"(?:^|\n)(?:[-•*]|\d+\.)\s+.+?(?=\n\n|\Z)"
    matches = re.findall(list_pattern, content, re.MULTILINE | re.DOTALL)
    return [m.strip() for m in matches if len(m) > 50][:3]


def analyze_blog_post(filepath):
    """Analyze a blog post and extract key insights for long-form Twitter content."""
    content = Path(filepath).read_text(encoding="utf-8")

    # Remove YAML frontmatter for content analysis
    content_body = re.sub(r"^---\s*\n.*?\n---\s*\n", "", content, flags=re.DOTALL)

    print("=" * 70)
    print(f"ANALYSIS: {filepath}")
    print("=" * 70)

    print("\n📊 STATISTICS & NUMBERS")
    print("-" * 70)

    # Frontmatter stats
    stats = extract_frontmatter_stats(content)
    if stats:
        print("\nFrontmatter Stats:")
        for stat in stats[:5]:
            print(f"  • {stat}")

    # Dollar amounts
    amounts = extract_dollar_amounts(content_body)
    if amounts:
        print("\nFinancial Figures:")
        for amount in amounts[:8]:
            print(f"  • {amount}")

    # Percentages
    percentages = extract_percentages(content_body)
    if percentages:
        print("\nPercentages:")
        for pct in percentages[:5]:
            print(f"  • {pct}")

    # Timeframes
    timeframes = extract_timeframes(content_body)
    if timeframes:
        print("\nTimeframes:")
        for tf in timeframes[:5]:
            print(f"  • {tf}")

    print("\n\n💡 CONTENT INSIGHTS")
    print("-" * 70)

    # Contrarian statements
    contrarians = extract_contrarian_statements(content_body)
    if contrarians:
        print("\nContrarian/Provocative Statements:")
        for i, stmt in enumerate(contrarians[:3], 1):
            print(f"\n  {i}. {stmt}")

    # Frameworks
    frameworks = extract_frameworks(content_body)
    if frameworks:
        print("\n\nFrameworks/Processes:")
        for i, fw in enumerate(frameworks[:2], 1):
            preview = fw[:150] + "..." if len(fw) > 150 else fw
            print(f"\n  {i}. {preview}")

    # Lessons
    lessons = extract_lessons(content_body)
    if lessons:
        print("\n\nKey Lessons/Takeaways:")
        for i, lesson in enumerate(lessons[:3], 1):
            print(f"\n  {i}. {lesson}")

    # Stories
    stories = extract_stories(content_body)
    if stories:
        print("\n\nStories/Anecdotes:")
        for i, story in enumerate(stories[:2], 1):
            preview = story[:150] + "..." if len(story) > 150 else story
            print(f"\n  {i}. {preview}")

    # Lists
    lists = extract_lists(content_body)
    if lists:
        print("\n\nList Structures Found:")
        for i, lst in enumerate(lists[:2], 1):
            lines = lst.split("\n")
            print(f"\n  List {i} ({len(lines)} items):")
            for line in lines[:3]:
                print(f"    {line}")
            if len(lines) > 3:
                print(f"    ... and {len(lines) - 3} more")

    print("\n" + "=" * 70)
    print("✅ TWITTER POST RECOMMENDATIONS")
    print("=" * 70)
    print("\nBest content types for long-form Twitter posts:")
    print("  1. Contrarian statements (great hooks)")
    print("  2. Frameworks with 3-5 steps (use '>' bullets)")
    print("  3. Before/after comparisons with numbers")
    print("  4. Stories with timeline markers")
    print("  5. Lists that can be expanded with context")
    print("\nTarget: 300-500 words with short lines and white space")
    print("=" * 70)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python extract_insights.py <path-to-blog-post.md>")
        print("\nExample:")
        print("  python extract_insights.py content/blog/my-post.md")
        sys.exit(1)

    filepath = sys.argv[1]
    analyze_blog_post(filepath)
