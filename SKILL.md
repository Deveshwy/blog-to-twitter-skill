---
name: blog-to-twitter
description: This skill extracts valuable content from blog posts (numbers, insights, key takeaways) and converts them into engaging Twitter/X posts (max 200 words) with a CTA to the full blog post. Use when asked to create Twitter content from blog posts, extract tweetable insights, or repurpose blog content for social media.
---

# Blog To Twitter

## Overview

Convert blog posts into engaging Twitter/X posts that highlight the most valuable insights. Extract key statistics, surprising numbers, actionable takeaways, and contrarian viewpoints. Create posts under 200 words with a clear call-to-action to read the full blog post.

## When to Use This Skill

- Converting blog posts into Twitter/X content
- Extracting tweetable insights from long-form content
- Creating social media snippets from articles
- Repurposing blog content for Twitter threads or single posts
- Generating promotional tweets for blog posts

## Workflow

### Step 1: Read and Analyze the Blog Post

Read the provided blog post file. Analyze it for:

**High-Value Content Types:**
- Specific numbers and statistics (revenue, savings, percentages, dollar amounts)
- Counter-intuitive or contrarian insights
- Step-by-step actionable advice
- Real-world examples and case studies
- Before/after comparisons
- Timeline-based achievements ("in X days/weeks/months")
- Breaking points or pivotal moments

**Content to Avoid:**
- Generic advice without specifics
- Introduction fluff or filler content
- Overly technical jargon without context
- Repetitive information

### Step 2: Extract Key Insights

Identify 1-3 high-impact insights that would resonate on Twitter:

1. **The Hook** - Most surprising or counter-intuitive fact
2. **The Proof** - Specific numbers or results
3. **The Lesson** - Actionable takeaway readers can apply

### Step 3: Craft the Twitter Post

Structure the post (maximum 200 words):

```
[Hook - 1-2 sentences with the most compelling insight]

[Supporting detail with specific numbers/data]

[Actionable takeaway or lesson]

Read the full breakdown: [blog post URL]
```

**Formatting Guidelines:**
- Use line breaks for readability
- Include specific numbers (dollar amounts, percentages, timeframes)
- Lead with the most surprising or valuable insight
- Keep sentences punchy and direct
- End with a clear CTA and URL

**Tone Guidelines:**
- Confident but not arrogant
- Educational but conversational
- Specific, not vague
- Value-first (give the insight, then ask for the click)

### Step 4: Validate Length

Count the words in the post (excluding the CTA URL). Ensure it's under 200 words. If over, trim:
- Remove adjectives and adverbs
- Shorten examples
- Combine sentences
- Cut secondary points

## Example Transformation

**Blog Post Insight:**
"By age 30, I had built 13 different income streams, starting from zero at age 26. The total portfolio value reached $7.5M in real estate alone, plus additional revenue from YouTube, digital products, and investments. The key wasn't doing everything at once—it was stacking one stream at a time, with each new stream funding the next."

**Twitter Post:**
```
At 26, I had $0 and zero income streams.

By 30, I built 13 streams and $7.5M in real estate.

The secret? Don't try to build them all at once.

Stack them:
• Year 1: W2 income
• Year 2: First rental  
• Year 3: Airbnb arbitrage
• Year 4: YouTube + digital products

Each stream funded the next.

Full breakdown of all 13 streams:
https://legacyinvestingshow.com/blog/13-income-streams
```

**Word count:** 54 words (well under 200 limit)

## Output Format

Provide:
1. The crafted Twitter post (copy-paste ready)
2. Word count
3. Brief explanation of why these insights were chosen

## Resources

- `scripts/extract_insights.py` - Python script to analyze markdown blog posts and extract key statistics and insights
- `references/twitter-best-practices.md` - Guidelines for high-performing tweets
