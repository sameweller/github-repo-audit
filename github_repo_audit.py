#!/usr/bin/env python3
"""Audit a GitHub account's public repositories using the GitHub API.

Usage:
    python3 github_repo_audit.py <username>

Checks each public repository for a description, topics, a license
and recent activity, then prints a short report. Uses only the
Python standard library and the public GitHub REST API. Set the
GITHUB_TOKEN environment variable to raise the rate limit.
"""

import json
import os
import sys
import urllib.request
from datetime import datetime, timezone


def api_get(path):
    request = urllib.request.Request(
        "https://api.github.com" + path,
        headers={"Accept": "application/vnd.github+json", "User-Agent": "github-repo-audit"},
    )
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        request.add_header("Authorization", "Bearer " + token)
    with urllib.request.urlopen(request, timeout=20) as response:
        return json.load(response)


def days_since(iso_date):
    then = datetime.fromisoformat(iso_date.replace("Z", "+00:00"))
    return (datetime.now(timezone.utc) - then).days


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    username = sys.argv[1]
    repos = api_get(f"/users/{username}/repos?per_page=100&sort=updated")
    print(f"{username}: {len(repos)} public repositories\n")
    for repo in repos:
        notes = []
        if not repo.get("description"):
            notes.append("no description")
        if not repo.get("topics"):
            notes.append("no topics")
        if not repo.get("license"):
            notes.append("no license")
        if repo.get("archived"):
            notes.append("archived")
        idle = days_since(repo["pushed_at"])
        if idle > 365:
            notes.append(f"no push in {idle} days")
        status = ", ".join(notes) if notes else "looks complete"
        print(f"- {repo['name']}: {status}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
