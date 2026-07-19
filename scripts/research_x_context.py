#!/usr/bin/env python3
"""
Fetch optional live X context for blog-to-twitter drafts with Hermes Tweet.

The script extracts a compact query from a markdown blog post, or accepts an
explicit query, then reads recent X posts through a Hermes Tweet / Xquik
compatible API. It never writes API key values to output.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen


DEFAULT_BASE_URL = "https://xquik.com"
SEARCH_PATH = "/api/v1/x/tweets/search"
DEFAULT_LIMIT = 10
DEFAULT_QUERY_TYPE = "Latest"
STOP_WORDS = {
    "about",
    "after",
    "again",
    "also",
    "because",
    "before",
    "being",
    "between",
    "could",
    "every",
    "from",
    "have",
    "into",
    "more",
    "most",
    "only",
    "over",
    "should",
    "that",
    "their",
    "there",
    "these",
    "they",
    "this",
    "through",
    "with",
    "would",
    "your",
}


class ContextError(RuntimeError):
    """Raised when live X context cannot be fetched."""


def strip_frontmatter(content: str) -> str:
    return re.sub(r"^---\s*\n.*?\n---\s*\n", "", content, flags=re.DOTALL)


def extract_title(content: str) -> str:
    frontmatter_title = re.search(r"^title:\s*[\"']?(.+?)[\"']?\s*$", content, re.MULTILINE)
    if frontmatter_title:
        return frontmatter_title.group(1).strip()

    heading = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
    if heading:
        return heading.group(1).strip()

    return ""


def clean_markdown(content: str) -> str:
    content = strip_frontmatter(content)
    content = re.sub(r"```.*?```", " ", content, flags=re.DOTALL)
    content = re.sub(r"`[^`]+`", " ", content)
    content = re.sub(r"https?://\S+", " ", content)
    content = re.sub(r"!\[[^\]]*\]\([^)]+\)", " ", content)
    content = re.sub(r"\[[^\]]+\]\([^)]+\)", " ", content)
    content = re.sub(r"[#>*_~|]", " ", content)
    return content


def extract_terms(content: str, limit: int = 6) -> list[str]:
    cleaned = clean_markdown(content)
    words = re.findall(r"[A-Za-z][A-Za-z0-9_-]{3,}", cleaned.lower())
    counts = Counter(word for word in words if word not in STOP_WORDS)
    return [word for word, _ in counts.most_common(limit)]


def build_query(content: str, explicit_query: str | None = None) -> str:
    if explicit_query:
        return explicit_query.strip()

    title = extract_title(content)
    if title and len(title) <= 90:
        return title

    terms = extract_terms(content)
    if terms:
        return " ".join(terms[:5])

    raise ContextError("Provide a blog post with text or pass --query.")


def build_headers(api_key: str) -> dict[str, str]:
    if api_key.startswith("xq_"):
        return {"x-api-key": api_key, "accept": "application/json"}
    return {"authorization": f"Bearer {api_key}", "accept": "application/json"}


def build_search_url(base_url: str, query: str, limit: int, query_type: str) -> str:
    params = urlencode({"q": query, "limit": str(limit), "queryType": query_type})
    return f"{base_url.rstrip('/')}{SEARCH_PATH}?{params}"


def request_json(url: str, api_key: str) -> dict[str, Any]:
    request = Request(url, headers=build_headers(api_key), method="GET")
    try:
        with urlopen(request, timeout=20) as response:
            return json.loads(response.read().decode("utf-8"))
    except HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        try:
            payload = json.loads(detail)
        except json.JSONDecodeError:
            payload = {"detail": detail}
        raise ContextError(payload.get("detail") or payload.get("error") or f"HTTP {exc.code}") from exc
    except URLError as exc:
        raise ContextError(str(exc.reason)) from exc
    except json.JSONDecodeError as exc:
        raise ContextError("API returned invalid JSON.") from exc


def find_posts(payload: Any) -> list[dict[str, Any]]:
    if isinstance(payload, list):
        return [item for item in payload if isinstance(item, dict)]

    if not isinstance(payload, dict):
        return []

    candidates = [
        payload.get("data"),
        payload.get("tweets"),
        payload.get("results"),
        payload.get("posts"),
    ]
    data = payload.get("data")
    if isinstance(data, dict):
        candidates.extend([data.get("tweets"), data.get("results"), data.get("posts")])

    for candidate in candidates:
        if isinstance(candidate, list):
            return [item for item in candidate if isinstance(item, dict)]

    return []


def normalize_post(post: dict[str, Any]) -> dict[str, Any]:
    author = post.get("author")
    if not isinstance(author, dict):
        author = post.get("user") if isinstance(post.get("user"), dict) else {}

    metrics = post.get("metrics") if isinstance(post.get("metrics"), dict) else {}
    return {
        "id": post.get("id") or post.get("tweet_id") or post.get("rest_id"),
        "author": author.get("username") or author.get("screen_name") or post.get("username"),
        "text": post.get("text") or post.get("full_text") or post.get("content"),
        "created_at": post.get("created_at") or post.get("createdAt"),
        "url": post.get("url"),
        "metrics": {
            "likes": metrics.get("likes") or post.get("like_count"),
            "replies": metrics.get("replies") or post.get("reply_count"),
            "retweets": metrics.get("retweets") or post.get("retweet_count"),
        },
    }


def make_payload(query: str, query_type: str, limit: int, payload: Any) -> dict[str, Any]:
    posts = [normalize_post(post) for post in find_posts(payload)]
    return {
        "fetched_at": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        "query": query,
        "query_type": query_type,
        "limit": limit,
        "posts": posts,
    }


def write_payload(payload: dict[str, Any], output_path: str | None) -> None:
    encoded = json.dumps(payload, indent=2, ensure_ascii=False)
    if output_path:
        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(encoded + "\n", encoding="utf-8")
        print(f"Wrote {len(payload.get('posts', []))} posts to {path}")
        return

    print(encoded)


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Fetch live X context for blog-to-twitter drafts via Hermes Tweet."
    )
    parser.add_argument("blog_path", nargs="?", help="Markdown blog post path")
    parser.add_argument("--query", help="Explicit X search query")
    parser.add_argument("--limit", type=int, default=DEFAULT_LIMIT)
    parser.add_argument("--query-type", default=DEFAULT_QUERY_TYPE, choices=["Latest", "Top"])
    parser.add_argument("--output", help="Optional JSON output path")
    parser.add_argument("--dry-run", action="store_true", help="Print the planned query without calling the API")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv or sys.argv[1:])
    content = ""
    if args.blog_path:
        content = Path(args.blog_path).read_text(encoding="utf-8")

    try:
        query = build_query(content, args.query)
    except ContextError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    base_url = os.getenv("XQUIK_BASE_URL", DEFAULT_BASE_URL)
    api_key = os.getenv("XQUIK_API_KEY", "")
    url = build_search_url(base_url, query, args.limit, args.query_type)

    if args.dry_run:
        write_payload(
            {
                "query": query,
                "query_type": args.query_type,
                "limit": args.limit,
                "base_url": base_url.rstrip("/"),
                "api_key_configured": bool(api_key),
            },
            args.output,
        )
        return 0

    if not api_key:
        print("Error: XQUIK_API_KEY is not configured.", file=sys.stderr)
        return 1

    try:
        payload = request_json(url, api_key)
        write_payload(make_payload(query, args.query_type, args.limit, payload), args.output)
        return 0
    except ContextError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
