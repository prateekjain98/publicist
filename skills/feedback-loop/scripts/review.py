#!/usr/bin/env python3
"""Show posts awaiting results and compare results by topic and format."""
import argparse
import csv
import sys
from datetime import date
from pathlib import Path
from statistics import median

COUNTS = ["impressions", "saves", "sends", "followers_gained", "peer_responses", "likes", "comments"]
FIELDS = ["id", "published", "platform", "topic", "format", "hypothesis", "url", "checked"] + COUNTS


def load(path):
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        missing = [c for c in FIELDS if c not in (reader.fieldnames or [])]
        if missing:
            sys.exit(f"{path}: missing columns: {', '.join(missing)}")
        rows, errors, seen = [], [], set()
        for n, row in enumerate(reader, 2):
            if None in row or None in row.values():
                errors.append(f"line {n}: wrong number of columns (quote text containing commas)")
                continue
            for c in ("id", "platform", "topic", "format"):
                if not row[c].strip():
                    errors.append(f"line {n}: {c} is empty")
            if row["id"] in seen:
                errors.append(f"line {n}: duplicate id {row['id']}")
            seen.add(row["id"])
            for c in ("published", "checked"):
                try:
                    row[c] = date.fromisoformat(row[c]) if row[c] or c == "published" else None
                except ValueError:
                    errors.append(f"line {n}: {c} must be YYYY-MM-DD")
            for c in COUNTS:
                try:
                    row[c] = int(row[c]) if row[c].strip() else None
                    if row[c] is not None and row[c] < 0:
                        raise ValueError
                except ValueError:
                    errors.append(f"line {n}: {c} must be a whole number or blank")
            rows.append(row)
    if errors:
        sys.exit("\n".join(errors))
    return rows


def rate(row, *cols):
    if not row["impressions"] or any(row[c] is None for c in cols):
        return None
    return 1000 * sum(row[c] for c in cols) / row["impressions"]


def mid(values):
    values = [v for v in values if v is not None]
    return f"{median(values):.1f} ({len(values)})" if values else "-"


def compare(rows, key):
    groups = {}
    for r in rows:
        groups.setdefault((r["platform"], r[key]), []).append(r)
    print(f"\n## By {key}\nMiddle result, with the number of posts that had data in brackets.\n")
    print(f"| platform | {key} | posts | peer responses | saves+sends /1k | followers /1k | impressions |")
    print("|---|---|---|---|---|---|---|")
    for (platform, name), g in sorted(groups.items()):
        print(f"| {platform} | {name} | {len(g)} | {mid(r['peer_responses'] for r in g)} "
              f"| {mid(rate(r, 'saves', 'sends') for r in g)} "
              f"| {mid(rate(r, 'followers_gained') for r in g)} | {mid(r['impressions'] for r in g)} |")
    if any(len(g) < 3 for g in groups.values()):
        print("\nGroups with fewer than 3 posts are hunches, not findings.")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", type=Path, help="personas/<name>/feedback")
    p.add_argument("--today", type=date.fromisoformat, default=date.today())
    p.add_argument("--days", type=int, default=7, help="days before results are due")
    a = p.parse_args()
    path = a.folder / "posts.csv"
    if not path.exists():
        sys.exit(f"{path} not found. Copy personas/_template/feedback first.")
    rows = load(path)
    waiting = [r for r in rows if not r["checked"]]
    due = [r for r in waiting if (a.today - r["published"]).days >= a.days]
    done = [r for r in rows if r["checked"]]
    print(f"{len(rows)} posts: {len(done)} measured, {len(due)} due, {len(waiting) - len(due)} too recent")
    for r in due:
        print(f"- DUE {r['id']} ({r['platform']}) {r['url']}")
    early = [r["id"] for r in done if (r["checked"] - r["published"]).days < a.days]
    if early:
        print("Left out, measured too early: " + ", ".join(early))
    done = [r for r in done if r["id"] not in early]
    if done:
        compare(done, "topic")
        compare(done, "format")
    else:
        print("\nNo results to compare yet.")


if __name__ == "__main__":
    main()
