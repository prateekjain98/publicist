#!/usr/bin/env python3
"""Ledger for the self-improve loop: log a test with a prediction, see how each test is doing, score it.

Run `status` every time a post's results come in. Several tests run side by side, one per lane
(the part of a post the test varies), so results stay attributable.

  improve.py status personas/<name>/feedback
  improve.py add    personas/<name>/feedback --kind persona --lane opening --target FILE --change TEXT
                    --because TEXT --metric saves --prediction TEXT --after-posts 4
  improve.py score  personas/<name>/feedback C3 held|failed|unclear --result TEXT [--posts id,id]

A post carries a test when its hypothesis starts with the test's id, and is that test's control when
the id is followed by x. One post may carry tests from different lanes: "C3+C5x: decision-first opening".
"""
import argparse
import csv
import datetime
import re
import statistics
import sys
from pathlib import Path

FIELDS = ["id", "opened", "kind", "lane", "target", "change", "because", "metric", "prediction",
          "after_posts", "status", "scored", "result", "posts"]
KINDS = {"persona", "skill", "agent", "strategy", "loop"}
METRICS = {"saves", "sends", "followers_gained", "peer_responses", "impressions", "comments", "hit_rate"}
OUTCOMES = {"held", "failed", "unclear"}
REVIEW_EVERY = 4
LANES = {"material", "opening", "format", "voice", "platform", "timing", "follow-through", "loop"}
MAX_OPEN = 3   # more tests than this at once and a small account cannot tell them apart


def load(folder):
    path = Path(folder) / "changes.csv"
    if not path.exists():
        return path, []
    with path.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for i, r in enumerate(rows, 2):
        r.setdefault("lane", "")   # ledgers written before lanes existed
        missing = [k for k in FIELDS if k not in r]
        if missing:
            sys.exit(f"{path}: line {i} is missing columns: {', '.join(missing)}")
    return path, rows


def save(path, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)


def tags(hypothesis):
    """'C3+C5x: text' -> {'C3': 'test', 'C5': 'control'}."""
    head = (hypothesis or "").split(":", 1)[0] if ":" in (hypothesis or "") else ""
    out = {}
    for part in head.upper().replace(" ", "").split("+"):
        m = re.fullmatch(r"(C\d+)(X?)", part)
        if m:
            out[m.group(1)] = "control" if m.group(2) else "test"
    return out


def post_rows(folder, change_id):
    """This test's posts: (carrying it, its controls), each a list of posts.csv rows."""
    path = Path(folder) / "posts.csv"
    test, control = [], []
    if path.exists():
        with path.open(newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                role = tags(r.get("hypothesis")).get(change_id.upper())
                if role:
                    (test if role == "test" else control).append(r)
    return test, control


def posts_for(folder, change_id):
    """Ids of the posts carrying the test, split into measured and waiting for results."""
    test, _ = post_rows(folder, change_id)
    done = lambda r: bool((r.get("checked") or "").strip())
    return [r.get("id", "?") for r in test if done(r)], [r.get("id", "?") for r in test if not done(r)]


def median_of(rows, metric):
    vals = []
    for r in rows:
        if (r.get("checked") or "").strip() and (r.get(metric) or "").strip():
            try:
                vals.append(float(r[metric]))
            except ValueError:
                pass
    return (statistics.median(vals), len(vals)) if vals else (None, 0)


def status(folder):
    _, rows = load(folder)
    if not rows:
        print("No changes logged yet. Start with one change and a prediction (see SKILL.md, step 3).")
        return
    testing = [r for r in rows if r["status"] == "testing"]
    scored = [r for r in rows if r["status"] in OUTCOMES - {"unclear"}]
    print(f"{len(rows)} change(s): {len(testing)} testing, {len(scored)} scored.")
    for r in testing:
        measured, waiting = posts_for(folder, r["id"])
        need = int(r["after_posts"] or 0)
        state = "DUE for scoring" if need and len(measured) >= need else f"{len(measured)}/{need} posts measured"
        extra = f", {len(waiting)} published and waiting for results" if waiting else ""
        print(f"  {r['id']} [{r['kind']}, lane {r['lane'] or 'not set'}] {r['change']}\n      predicts: {r['prediction']}\n      {state}{extra}")
        test, control = post_rows(folder, r["id"])
        mt, nt = median_of(test, r["metric"])
        mc, nc = median_of(control, r["metric"])
        if nt:
            line = f"      so far: median {r['metric']} {mt:g} over {nt} post(s) carrying it"
            if nc:
                line += f", {mc:g} over {nc} control post(s)"
            print(line + ". A running number, not a verdict.")
    if scored:
        held = sum(1 for r in scored if r["status"] == "held")
        rate = held / len(scored)
        print(f"Hit rate: {held}/{len(scored)} held ({rate:.0%}).")
        if len(scored) % REVIEW_EVERY == 0:
            if rate < 0.4:
                print("Loop review due: under 40%. The loop is guessing; fix the diagnosis step or make changes large enough to measure.")
            elif rate > 0.8:
                print("Loop review due: over 80%. Changes are too safe; take the next one from material, platform or cadence.")
            else:
                print("Loop review due: hit rate is in range. Check followers gained per post over the last 8 posts.")
    else:
        print("Hit rate: nothing scored yet.")
    lanes = {}
    for r in testing:
        lanes.setdefault(r["lane"] or "not set", []).append(r["id"])
    for lane, ids in lanes.items():
        if len(ids) > 1 and lane != "loop":
            print(f"Warning: {', '.join(ids)} are testing in the same lane ({lane}). Their results cannot be told apart.")
    free = sorted(LANES - {"loop"} - set(lanes))
    if len(testing) < MAX_OPEN and free:
        print(f"Room for {MAX_OPEN - len(testing)} more test(s). Free lanes: {', '.join(free)}.")


def add(folder, a):
    if a.kind not in KINDS:
        sys.exit(f"--kind must be one of: {', '.join(sorted(KINDS))}")
    if a.metric not in METRICS:
        sys.exit(f"--metric must be one of: {', '.join(sorted(METRICS))}. Likes alone never decide a change.")
    if a.lane not in LANES:
        sys.exit(f"--lane must be one of: {', '.join(sorted(LANES))}")
    if (a.kind == "loop") != (a.lane == "loop"):
        sys.exit("A loop change uses --kind loop with --lane loop, and nothing else does.")
    if a.after_posts < 2:
        sys.exit("--after-posts must be at least 2. One post proves nothing.")
    if not any(ch.isdigit() for ch in a.prediction):
        sys.exit("--prediction needs a number, so it can fail. Example: 'median saves of the next 4 posts at least 1.5x the previous 4'.")
    path, rows = load(folder)
    if a.kind != "loop" and not (Path.cwd() / a.target).exists():
        sys.exit(f"--target {a.target} does not exist (paths are relative to the repo root).")
    testing = [r for r in rows if r["status"] == "testing"]
    clash = [r["id"] for r in testing if r["lane"] == a.lane]
    if clash:
        sys.exit(f"{clash[0]} is already testing in the {a.lane} lane. One test per lane; score it first or pick another lane.")
    if len([r for r in testing if r["kind"] != "loop"]) >= MAX_OPEN and a.kind != "loop":
        sys.exit(f"{MAX_OPEN} tests are already running. Score one before opening another.")
    nums = [int(r["id"][1:]) for r in rows if r["id"][1:].isdigit()]
    cid = f"C{max(nums, default=0) + 1}"
    rows.append({"id": cid, "opened": datetime.date.today().isoformat(), "kind": a.kind, "lane": a.lane, "target": a.target,
                 "change": a.change, "because": a.because, "metric": a.metric, "prediction": a.prediction,
                 "after_posts": str(a.after_posts), "status": "testing", "scored": "", "result": "", "posts": ""})
    save(path, rows)
    print(f"{cid} logged in the {a.lane} lane. Start the hypothesis of each post that carries it with '{cid}:', "
          f"and of each comparison post without it with '{cid}x:'. Join tests from different lanes with +.")


def score(folder, a):
    if a.outcome not in OUTCOMES:
        sys.exit(f"outcome must be one of: {', '.join(sorted(OUTCOMES))}")
    path, rows = load(folder)
    row = next((r for r in rows if r["id"].upper() == a.id.upper()), None)
    if row is None:
        sys.exit(f"No change with id {a.id}.")
    if row["status"] != "testing":
        sys.exit(f"{row['id']} is already scored as {row['status']}. A scored prediction is not rescored.")
    measured, _ = posts_for(folder, row["id"])
    need = int(row["after_posts"] or 0)
    if a.outcome != "unclear" and len(measured) < need and row["kind"] != "loop":
        sys.exit(f"{row['id']} has {len(measured)} measured post(s) and needs {need}. Collect results first.")
    if a.outcome == "unclear" and row["result"].startswith("extended once"):
        a.outcome = "failed"
        print("Unclear twice counts as failed.")
    if a.outcome == "unclear":
        row.update(status="testing", after_posts=str(need * 2), result=f"extended once: {a.result}")
    else:
        row.update(status=a.outcome, scored=datetime.date.today().isoformat(), result=a.result,
                   posts=a.posts or ",".join(measured))
    save(path, rows)
    nxt = {"held": "Keep it. Move a persona rule to 'Use now'.",
           "failed": f"Revert the edit to {row['target']} and move the rule to 'Retired' with the numbers.",
           "unclear": f"Extended to {row['after_posts']} posts. It is listed as testing again."}[a.outcome]
    print(f"{row['id']} scored {a.outcome}. {nxt}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("status"); s.add_argument("folder")
    s = sub.add_parser("add"); s.add_argument("folder")
    for flag in ("kind", "lane", "target", "change", "because", "metric", "prediction"):
        s.add_argument(f"--{flag}", required=True)
    s.add_argument("--after-posts", type=int, default=4)
    s = sub.add_parser("score"); s.add_argument("folder"); s.add_argument("id"); s.add_argument("outcome")
    s.add_argument("--result", required=True); s.add_argument("--posts", default="")
    a = p.parse_args()
    {"status": lambda: status(a.folder), "add": lambda: add(a.folder, a), "score": lambda: score(a.folder, a)}[a.cmd]()


if __name__ == "__main__":
    main()
