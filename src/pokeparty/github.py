"""Fetch rolling 12-month GitHub contribution statistics."""

from __future__ import annotations

import html
import json
import re
import sys
import urllib.request
from dataclasses import dataclass
from typing import Optional


GRAPHQL_URL = "https://api.github.com/graphql"
CONTRIBUTIONS_HTML_URL = "https://github.com/users/{username}/contributions"

GRAPHQL_QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            date
            contributionCount
            contributionLevel
          }
        }
      }
    }
  }
}
"""


@dataclass(frozen=True)
class ContributionStats:
    username: str
    total_contributions: int
    active_days: int


def _fetch_graphql(username: str, token: str) -> ContributionStats:
    payload = json.dumps({"query": GRAPHQL_QUERY, "variables": {"login": username}}).encode("utf-8")
    req = urllib.request.Request(
        GRAPHQL_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "pokeparty-generator",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    if "errors" in data:
        raise RuntimeError(f"GitHub GraphQL error: {data['errors']}")

    user = data.get("data", {}).get("user")
    if not user:
        raise RuntimeError(f"GitHub user '{username}' not found.")

    cal = user["contributionsCollection"]["contributionCalendar"]
    total = int(cal["totalContributions"])
    active = sum(
        1
        for week in cal["weeks"]
        for day in week["contributionDays"]
        if int(day["contributionCount"]) > 0
    )
    return ContributionStats(username=username, total_contributions=total, active_days=active)


def _fetch_public_html(username: str) -> ContributionStats:
    url = CONTRIBUTIONS_HTML_URL.format(username=username)
    req = urllib.request.Request(url, headers={"User-Agent": "pokeparty-generator"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        body = resp.read().decode("utf-8", errors="replace")

    total = 0
    total_match = re.search(
        r"([\d,]+)\s+contributions?\s+in\s+the\s+last\s+year", body, re.IGNORECASE
    )
    if total_match:
        total = int(total_match.group(1).replace(",", ""))

    active = 0
    for m in re.finditer(r'class="ContributionCalendar-day"[^>]*data-level="(\d)"', body):
        if int(m.group(1)) > 0:
            active += 1

    if total == 0 and active == 0:
        # Fallback if attribute order differs in HTML
        for m in re.finditer(r"<td\b[^>]*ContributionCalendar-day[^>]*>", body):
            lm = re.search(r'data-level="(\d)"', m.group(0))
            if lm and int(lm.group(1)) > 0:
                active += 1

    if total == 0 and active > 0:
        for m in re.finditer(r"<tool-tip[^>]*>(.*?)</tool-tip>", body, re.DOTALL):
            text = html.unescape(m.group(1)).strip()
            nm = re.match(r"(\d+)\s+contribution", text)
            if nm:
                total += int(nm.group(1))

    return ContributionStats(username=username, total_contributions=total, active_days=active)


def fetch_contributions(username: str, token: Optional[str] = None) -> ContributionStats:
    """Fetch 12-month contribution totals via GraphQL when a token is available, else public HTML."""
    if token:
        try:
            return _fetch_graphql(username, token)
        except Exception as exc:
            print(
                f"[pokeparty] GraphQL fetch failed ({exc}); falling back to public HTML.",
                file=sys.stderr,
            )
    return _fetch_public_html(username)
