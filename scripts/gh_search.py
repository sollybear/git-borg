#!/usr/bin/env python3
"""Search GitHub repositories for one or more terms, sorted by stars.

Usage:
  python3 -I gh_search.py --per-term 30 "term one" "term two" > results.json

Auth: uses GITHUB_TOKEN if set, otherwise `gh auth token`. Unauthenticated
search works but is rate-limited to 10 requests a minute.
Output: JSON list of unique repos with the fields needed for ranking.
"""
import argparse, json, os, subprocess, sys, time, urllib.parse, urllib.request
from datetime import datetime, timezone

API = "https://api.github.com/search/repositories"


def token():
    t = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if t:
        return t
    try:
        return subprocess.run(["gh", "auth", "token"], capture_output=True,
                              text=True, timeout=10).stdout.strip() or None
    except Exception:
        return None


def search(term, per_term, tok):
    q = urllib.parse.urlencode({"q": f"{term} fork:false archived:false",
                                "sort": "stars", "order": "desc",
                                "per_page": min(per_term, 100)})
    req = urllib.request.Request(f"{API}?{q}", headers={
        "Accept": "application/vnd.github+json", "User-Agent": "git-borg"})
    if tok:
        req.add_header("Authorization", f"Bearer {tok}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r).get("items", [])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("terms", nargs="+")
    ap.add_argument("--per-term", type=int, default=30)
    ap.add_argument("--max-age-days", type=int, default=365,
                    help="drop repos with no push in this many days")
    a = ap.parse_args()
    tok = token()
    now = datetime.now(timezone.utc)
    seen = {}
    for term in a.terms:
        try:
            items = search(term, a.per_term, tok)
        except Exception as e:
            print(f"search failed for {term!r}: {e}", file=sys.stderr)
            continue
        for it in items:
            if not it.get("pushed_at"):
                continue  # empty repo, nothing ever pushed
            pushed = datetime.fromisoformat(it["pushed_at"].replace("Z", "+00:00"))
            if (now - pushed).days > a.max_age_days:
                continue
            name = it["full_name"]
            rec = seen.setdefault(name, {
                "full_name": name,
                "url": it["html_url"],
                "description": it.get("description") or "",
                "stars": it["stargazers_count"],
                "forks": it["forks_count"],
                "open_issues": it["open_issues_count"],
                "pushed_at": it["pushed_at"],
                "license": (it.get("license") or {}).get("spdx_id") or "NONE",
                "language": it.get("language") or "",
                "size_kb": it.get("size", 0),
                "topics": it.get("topics", []),
                "matched_terms": [],
            })
            rec["matched_terms"].append(term)
        if not tok:
            time.sleep(6)  # stay under the unauthenticated rate limit
    out = sorted(seen.values(), key=lambda r: r["stars"], reverse=True)
    json.dump(out, sys.stdout, indent=1)


if __name__ == "__main__":
    main()
