---
name: self-improve
description: "Run the improvement loop that changes the team's own rules, skills and agents from results: observe, diagnose, open tests side by side with written predictions, compare them on real posts, score each prediction, keep or revert, and review the loop itself. Use every time a post's results come in, after feedback-loop, when the owner asks why growth is slow or what to change, or after a benchmark read of outside posts."
---

# Self-improve

`feedback-loop` learns what an account's posts did. This skill changes how the team works because of it, and checks whether each change was right. It runs every time a post's results come in, not on a calendar, and it keeps several tests going at once. The loop also scores itself and changes its own steps the same way.

```
results come in -> observe -> score what is due -> diagnose -> open a test in a free lane + prediction -> owner publishes -> repeat
every 4 scored tests: review the loop
```

Every test is a row in `personas/<name>/feedback/changes.csv`. A test without a prediction that can fail is not allowed.

## Lanes: how tests run side by side

A lane is the part of a post a test varies. One test per lane, up to three tests at once, so a result can be traced to one cause.

| Lane | What the test varies |
|---|---|
| `material` | What the post is about: something done, found or decided, against a topic |
| `opening` | The first line or first frame |
| `format` | Text, image, carousel, video |
| `voice` | Wording and length |
| `platform` | Which platform, or how the post is fitted to it |
| `timing` | Day, hour and how often |
| `follow-through` | Profile, pinned post, the link or the next post |

A post may carry one test from each of several lanes. Each test is compared with posts that did not carry it: its controls. Posts on a feed are not shown to matched audiences, so this is a structured comparison, not a laboratory A/B test: it can show a clear winner, not a small difference. Say so when reporting.

## 1. Observe

- **Own results:** run `feedback-loop` part C first. Use its medians by topic and format.
- **Outside posts:** read `strategy/_what-works.md` and the newest file in `strategy/benchmarks/`. A new benchmark read happens only under "Benchmark read" below.
- Run `python3 skills/self-improve/scripts/improve.py status personas/<name>/feedback` to see each open test with its running numbers against its controls, which tests are due for scoring, which lanes are free, and the loop's hit rate.
- Score what is due (step 5) before opening anything new.

## 2. Diagnose

For each free lane, ask whether its stage is holding results back, with the evidence. Rank them and take the strongest first:

| Stage | Sign |
|---|---|
| Material | Posts are about topics, not about something the owner did, found or decided |
| Opening | Impressions are normal but saves, sends and replies are low |
| Format | One format's median is well under the others for the same topic |
| Voice | The owner rewrites the same kind of sentence in every draft |
| Platform fit | The same idea does well on one platform and nothing on another |
| Cadence | Results fall as posting rises, or weeks pass with nothing published |
| Follow-through | Posts do well and followers do not move: the profile or the next post fails to convert |

If fewer than four posts have results, say there is too little data and take tests from `strategy/_what-works.md` rows marked `seen`.

## 3. Open a test in a free lane, with a prediction

Whenever a lane is free and the diagnosis points at it, open a test there. Do not wait for a weekly review. One change per test, one test per lane, three tests at most. Pick the smallest change that addresses the diagnosis.

| Kind | Where it goes | Who approves |
|---|---|---|
| `persona` | `personas/<name>/feedback/learnings.md` under "Testing next" | None needed |
| `skill`, `agent`, `strategy` | The file itself, on a branch, never on the default branch | The owner, before it merges |
| `loop` | This file or its script, on a branch | The owner, before it merges |

Log it:

```bash
python3 skills/self-improve/scripts/improve.py add personas/<name>/feedback \
  --kind persona --lane opening --target personas/<name>/feedback/learnings.md \
  --change "Open with something the owner did or decided" \
  --because "benchmark 2026-12-29; saves low on topic-led posts" \
  --metric saves --prediction "median saves of the next 4 posts at least 1.5x the previous 4" \
  --after-posts 4
```

The script refuses a second test in a lane that already has one, and a fourth test (a `loop` test about the loop itself is counted separately). A prediction names a metric from `posts.csv`, a number, and how many posts decide it. Use saves, sends, followers gained or peer responses. Never likes alone.

The six rules in `AGENTS.md` are not changeable by this loop. A change that would need invented facts, hidden AI use, posting for the owner or fake engagement is refused, whatever the numbers say.

## 4. Test

Tell the manager which posts carry each test and which are its controls, and alternate them so both groups cover the same days and topics. A post's `hypothesis` in `posts.csv` starts with the ids: `C3:` carries test C3, `C3x:` is a control for it, and `C3+C5x:` carries C3 while being a control for C5.

## 5. Score

`status` shows running numbers after every measured post. They are for watching, not deciding: a test is scored only when it has the posts its prediction named. When `status` lists a test as due:

1. Compare the result with the prediction, using the posts that carried the test and its controls.
2. Record it:

```bash
python3 skills/self-improve/scripts/improve.py score personas/<name>/feedback C3 held \
  --result "median saves 41 vs 22 over 4 posts" --posts 2027-01-06-a,2027-01-09-b
```

3. **held:** keep it. A persona rule moves to "Use now" as `likely`. Held twice on new posts: `solid`, and if it came from `strategy/_what-works.md`, mark that row `tested`.
4. **failed:** revert the edit, move the rule to "Retired" with the numbers, and mark the `_what-works.md` row `retired` if two personas or two tests failed it.
5. **unclear:** extend once by the same number of posts. Unclear twice counts as failed.

Never rescue a prediction by changing the metric after the results are in.

## 6. Review the loop, every 4 scored changes

`status` prints the hit rate: held divided by scored.

- **Under 40%:** the loop is guessing. Find which step is wrong (usually the diagnosis, or changes too small to measure) and log one `loop` change to fix it.
- **Over 80%:** the changes are too safe. Take the next one from a bigger stage: material, platform, or cadence.
- Check that followers gained per post is rising over the last 8 posts. If saves rise and followers do not, the next change targets follow-through.
- A `loop` change is scored like any other: its prediction is about the hit rate of the next 4 changes.

## Benchmark read

Outside evidence goes stale. Refresh it when the owner asks, or when two `seen` rows in `strategy/_what-works.md` have failed.

- Preferred: the owner pastes posts or links, or shares an export.
- Reading a platform in a browser is allowed only when the owner asks for it in that session and signs in themselves. Read-only: no like, follow, reply, repost, message or post. Human pace, at most 30 page views a platform, and stop at the first error page, redirect or challenge.
- Save what was read, its limits and the counts to `strategy/benchmarks/<date>-<slug>.md`. Summarise posts; do not copy them.
- Update `strategy/_what-works.md` on a branch. New rows start as `seen`.

## Report to the owner

Four lines: what was scored and how it came out, the tests now running with their lanes and predictions, the loop's hit rate, and what is still unknown.
