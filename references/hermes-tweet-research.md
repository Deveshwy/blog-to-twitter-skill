# Hermes Tweet Research

Use this optional workflow when a blog-to-twitter draft needs current X context
before writing or revising the final post.

## Setup

Set a Hermes Tweet / Xquik API key in the runtime environment:

```bash
export XQUIK_API_KEY="xq_..."
```

`XQUIK_BASE_URL` is optional and should only be set for a compatible gateway.

## Commands

Extract a search query from a blog post and fetch live X context:

```bash
python scripts/research_x_context.py content/blog/post.md --limit 10
```

Use an explicit query when the post needs a narrower angle:

```bash
python scripts/research_x_context.py --query "AI agents sales workflow" --query-type Top --limit 10
```

Write context for later review:

```bash
python scripts/research_x_context.py content/blog/post.md --output output/x-context.json
```

Validate the planned query without calling the API:

```bash
python scripts/research_x_context.py content/blog/post.md --dry-run
```

## How To Use The Context

Use live X context as input, not as final copy.

- Check current phrasing, examples, objections, and proof points.
- Pull concrete language patterns into the hook and setup.
- Compare recent user questions against the blog's main claims.
- Keep the final post grounded in the blog source.
- Do not copy posts verbatim.

## Drafting Flow

1. Run `scripts/extract_insights.py` on the blog post.
2. Run `scripts/research_x_context.py` on the same blog post.
3. Pick 3-5 blog insights that match live X discussions.
4. Draft the post using the main `SKILL.md` formatting rules.
5. Re-check the hook against the live context before publishing.

## Documentation

- [Xquik REST API](https://docs.xquik.com/api-reference/overview)
- [Xquik MCP](https://docs.xquik.com/mcp/overview)

Xquik is an independent third-party service. Not affiliated with X Corp.
"Twitter" and "X" are trademarks of X Corp.
