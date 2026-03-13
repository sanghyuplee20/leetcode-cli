import os
import requests

GRAPHQL_URL = "https://leetcode.com/graphql"

QUERY = """
query getQuestionDetail($titleSlug: String!) {
  question(titleSlug: $titleSlug) {
    questionId
    title
    titleSlug
    content
    difficulty
    topicTags {
      name
    }
    hints
  }
}
"""

HEADERS = {
    "Content-Type": "application/json",
    "Referer": "https://leetcode.com",
    "User-Agent": "Mozilla/5.0",
}


def fetch_problem(slug: str) -> dict:
    payload = {"query": QUERY, "variables": {"titleSlug": slug}}
    headers = HEADERS.copy()
    session = os.environ.get("LEETCODE_SESSION")
    if session:
        headers["Cookie"] = f"LEETCODE_SESSION={session}"
    response = requests.post(GRAPHQL_URL, json=payload, headers=headers, timeout=15)
    response.raise_for_status()
    data = response.json()
    question = data.get("data", {}).get("question")
    if not question:
        raise ValueError(f"Problem '{slug}' not found on LeetCode.")
    return question
