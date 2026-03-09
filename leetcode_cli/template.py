from datetime import date
from markdownify import markdownify


def _html_to_md(html: str) -> str:
    return markdownify(html, heading_style="ATX", bullets="-").strip()


def _format_tags(topic_tags: list[dict]) -> str:
    lines = []
    for tag in topic_tags:
        lines.append(f"  - programming/{tag['name'].lower().replace(' ', '-')}")
    lines.append("  - programming/practice")
    lines.append("  - leetcode/problem")
    return "\n".join(lines)


def _format_hints(hints: list[str]) -> str:
    if not hints:
        return ""
    lines = []
    for i, hint in enumerate(hints, 1):
        lines.append(f"**Hint {i}:** {_html_to_md(hint)}")
    return "\n\n".join(lines)


def render(question: dict) -> str:
    today = date.today().strftime("%Y-%m-%d")
    problem_id = question["questionId"]
    title = question["title"]
    slug = question["titleSlug"]
    difficulty = question["difficulty"]
    link = f"https://leetcode.com/problems/{slug}/"
    tags_yaml = _format_tags(question.get("topicTags", []))
    problem_md = _html_to_md(question.get("content") or "")
    hints_md = _format_hints(question.get("hints") or [])

    return f"""---
created: {today}
modified:
completed: false
leetcode-index: {problem_id}
link: {link}
difficulty: {difficulty}
tags:
{tags_yaml}
summary: ""
---
# {title}

## Problem Statement
{problem_md}

## Hints
{hints_md}

## Approach

-

## Solution

## Complexity Analysis

- Time complexity:
- Space complexity:

## Reflections
-
"""
