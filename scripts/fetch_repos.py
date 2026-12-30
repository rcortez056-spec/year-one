"""Write data.json: every public, non-fork repo with the day it was created."""

import json
import os
import sys
import urllib.request

USER = "rcortez056-spec"
LAST_DAY = "2026-12-31"  # this is a 2026 archive


def pick(repos):
    kept = [r for r in repos if not r.get("private") and not r.get("fork") and r["created_at"][:10] <= LAST_DAY]
    return sorted(
        (
            {
                "name": r["name"],
                "date": r["created_at"][:10],
                "about": r.get("description") or "",
                "language": r.get("language") or "",
                "url": r["html_url"],
            }
            for r in kept
        ),
        key=lambda r: (r["date"], r["name"]),
    )


def fetch():
    repos, page = [], 1
    while True:
        url = f"https://api.github.com/users/{USER}/repos?type=owner&per_page=100&page={page}"
        request = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json"})
        if os.environ.get("GITHUB_TOKEN"):
            request.add_header("Authorization", "Bearer " + os.environ["GITHUB_TOKEN"])
        with urllib.request.urlopen(request, timeout=30) as response:
            batch = json.load(response)
        repos += batch
        if len(batch) < 100:
            return repos
        page += 1


def main():
    repos = pick(fetch())
    if not repos:
        sys.exit("no repos returned; data.json left as it was")
    with open("data.json", "w", encoding="utf-8") as handle:
        json.dump(repos, handle, indent=1)
        handle.write("\n")
    print(f"wrote {len(repos)} repos")


if __name__ == "__main__":
    main()
