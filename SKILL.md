---
name: blog-to-twitter
description: This skill extracts valuable content from blog posts and converts them into long-form Twitter/X posts (300-500 words) using a specific formatting style - short punchy lines, lots of white space, and conversational tone. Use when asked to create Twitter content from blog posts, repurpose blog content for social media, or convert articles into tweet threads.
---

# Blog To Twitter

## Overview

Transform blog posts into engaging, long-form Twitter/X content. Extract the most valuable insights and rewrite them using a specific formatting style: short punchy lines, strategic white space, and a conversational yet authoritative voice. Target length: 300-500 words.

Optional Hermes Tweet / Xquik research can add live X context before drafting.
Use it when the post needs current language, objections, examples, or proof
points from active X discussions.

## When to Use This Skill

- Converting blog posts into Twitter/X content
- Repurposing long-form articles for social media
- Creating tweet threads from blog content
- Extracting multiple insights for comprehensive posts
- Generating opinion-driven content from blog insights

## The Twitter Format

Based on high-performing long-form tweets, use this structure:

### Visual Formatting Rules

**Line Breaks:**
- One sentence per line maximum
- Use line breaks to create rhythm and visual breathing room
- Never write walls of text
- Paragraphs should be 1-3 lines max

**Bullet Styles:**
- Use ">" for process breakdowns and step-by-step guides
- Use "•" or "-" for simple lists
- Use "1. 2. 3." for ordered sequences
- Mix bullet styles within a post for visual variety

**White Space:**
- Add blank lines between sections
- Separate ideas with visual breaks
- Let the content breathe

### Content Structure

**The Hook (1-3 lines):**
- Lead with a bold statement, contrarian take, or intriguing question
- Make people stop scrolling
- Examples:
  - "If I were starting a home service biz today, the only 3 I would NOT start are:"
  - "8 months ago i'd never written a single tweet in my life"
  - "context rot is the silent killer of AI output quality..."

**The Setup (2-5 lines):**
- Briefly establish credibility or context
- Tell them why they should listen
- Example: "today my DMs are full of people messaging me about my content..."

**The Core Content (60-70% of the post):**
- Break down the main insights from the blog
- Use the ">" format for actionable frameworks:
  
  "> it needs to be genuinely valuable"
  "> it needs to be immediately actionable"
  
- Extract 3-5 key points from the blog
- For each point:
  - State the insight in one line
  - Explain it in 2-4 short lines
  - Give a concrete example if possible

**Supporting Evidence:**
- Include specific numbers and statistics
- Reference real examples from the blog
- Use before/after comparisons
- Add timeline-based achievements

**The Conclusion/CTA (3-6 lines):**
- Summarize the key takeaway
- End with a strong statement or question
- Include link to full blog post
- Make the CTA feel natural, not forced

## Writing Voice Guidelines

**Tone:**
- Conversational but authoritative
- Write like you're talking to a smart friend
- Confident without being arrogant
- Use contractions and casual language

**Language:**
- Simple words over complex ones
- "use" not "utilize"
- "help" not "facilitate"
- "get better" not "optimize performance"
- If your 14-year-old cousin wouldn't understand it, simplify it

**Patterns to Use:**
- "here's why:"
- "the secret?"
- "let me tell you something"
- "what most people get wrong:"
- "the truth about"
- Start sentences with "But" or "And" for emphasis

**Contrarian Takes:**
- Challenge conventional wisdom
- Take clear positions that invite discussion
- Use phrases like "everyone tells you to X, but..."

## Workflow

### Step 1: Analyze the Blog Post

Read the full blog post and identify:

**Core Insights (extract 3-5):**
- The main argument or thesis
- Counter-intuitive findings
- Step-by-step processes
- Specific numbers and data
- Before/after transformations
- Lessons learned or mistakes made

**Quotable Moments:**
- Punchy one-liners
- Bold claims backed by evidence
- Memorable analogies or metaphors

**Optional Live X Context:**
- If `XQUIK_API_KEY` is available, run `scripts/research_x_context.py`
- Compare the blog's strongest claims against current X discussions
- Look for active objections, examples, and phrasing patterns
- Keep the blog as the source of truth
- Never copy live posts verbatim

```bash
python scripts/research_x_context.py content/blog/post.md --limit 10
python scripts/research_x_context.py --query "AI agents sales workflow" --query-type Top
```

### Step 2: Map Content to Twitter Format

For each key insight, determine:
1. What's the hook? (most controversial or surprising angle)
2. What evidence supports it? (numbers, examples, stories)
3. What's the actionable takeaway?
4. Does live X context confirm a current angle or objection?

### Step 3: Draft the Post

**Opening:**
Write a hook that grabs attention in the first 2 seconds.

**Body:**
- Present 3-5 key insights from the blog
- For each insight:
  - Lead with the headline (one line)
  - Explain in 2-4 short lines
  - Add evidence or examples
  - Use ">" format for frameworks/processes

**Flow:**
- Transition between sections with short bridge lines
- Vary sentence length for rhythm
- Mix bullet styles (>, •, 1. 2. 3.)

**Closing:**
- Tie insights together
- End with memorable final thought
- Add CTA with blog link

### Step 4: Format and Refine

**Check Formatting:**
- [ ] No paragraph longer than 3 lines
- [ ] Strategic use of white space
- [ ] Mix of bullet styles
- [ ] Numbers and data included
- [ ] Conversational tone throughout

**Check Length:**
- Target: 300-500 words
- If under 300: expand on examples, add more context
- If over 500: tighten explanations, remove redundancy

**Check Voice:**
- [ ] Sounds like a person, not a corporation
- [ ] Simple language throughout
- [ ] Confident but not arrogant
- [ ] Would you say this out loud?

## Example Transformation

**Blog Post Excerpt:**
"If I were starting a home service business today, there are three services I would absolutely avoid: pressure washing, window cleaning, and lawncare. These markets have become oversaturated with competition. In pressure washing and window cleaning, you're competing against internet-savvy 24-year-olds who learned every tactic from TikTok. They're hungry, unafraid to knock on doors, and not complacent. Plus, these are low-ticket services - driving 30 minutes for a $300 quote when other services command $3,000. On platforms like Angi and Thumbtack, you'll face 10 bidders for every job."

**Twitter Post:**
```
If I were starting a home service biz today, the only 3 I would NOT start are:

Pressure washing 
Window cleaning 
Lawncare  

Why?

Pressure washing & window cleaning:

> you're competing against internet savvy 24 year olds

They learned every trick on TikTok.

They're hungry.

Unafraid to knock doors.

And they aren't complacent.

I'd rather have 100 complacent competitors than 3 hungry ones.

> low ticket services

Why drive 30 minutes for a $300 quote when you could get $3,000?

The math doesn't work.

> supply/demand is broken

10 bidders for every single job on Angi.

You'd work too hard for too little money.

But why not lawncare?

Your competition is either:

• Jimmy, the 17 year old that Karens can't say no to
• Jose, the hard-working guy who charges almost nothing

Zero margin to hire a crew.

Broken equipment means waiting weeks for repairs.

Can you succeed in these businesses?

Of course.

But with hundreds of options in home services...

Pick the ones with the least brain damage.

Full breakdown:
[link to blog post]
```

**Word count:** 178 words (this is a shorter example - most should be 300-500)

## Content Types to Extract

**The Framework:**
Break down a process from the blog into steps using ">"

**The Contrarian Take:**
Present an unpopular opinion from the blog with evidence

**The Story:**
Extract a narrative or case study from the blog

**The List:**
Compile multiple insights into a numbered or bulleted list

**The Deep Dive:**
Take one insight from the blog and expand on it heavily

## Optional References

- `references/twitter-best-practices.md` - formatting and content patterns
- `references/hermes-tweet-research.md` - live X research workflow with Hermes Tweet

## Output Format

Provide:
1. **The Twitter Post** (copy-paste ready, properly formatted)
2. **Word Count** (should be 300-500 words)
3. **Brief Notes:** Which insights from the blog were used and why

## Resources

- `scripts/extract_insights.py` - Python script to analyze blog posts and extract key statistics, frameworks, and insights
- `scripts/research_x_context.py` - Optional Hermes Tweet / Xquik live X context research
- `references/twitter-best-practices.md` - Extended guidelines for Twitter content that converts
- `references/hermes-tweet-research.md` - Live X research workflow for current examples and objections
