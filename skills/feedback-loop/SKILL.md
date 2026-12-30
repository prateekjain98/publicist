---
name: feedback-loop
description: "Record what was published, collect results after 7 days, review what worked and update the learnings every future draft reads. Use when the person says they posted something, shares post analytics, asks what is working, or wants a weekly review."
---

# Feedback loop

```
learnings.md -> draft -> person edits and publishes -> record -> results at 7 days -> review -> learnings.md
```

Files live in `personas/<name>/feedback/`: `posts.csv` (one row per post), `posts/<id>.md` (draft and published text) and `learnings.md`. If they are missing, copy `personas/_template/feedback/`. Read `strategy/_core-principles.md` first.

## A. Record, when something is published

1. Ask for the published text and link. Don't open X or LinkedIn yourself.
2. Create `posts/<id>.md`, with the id as `YYYY-MM-DD-slug`. Keep both the draft and the published version.
3. Compare them. Put any edit that shows a preference under "What changed and why".
4. Add a row to `posts.csv`. Leave results blank. `hypothesis` is a few words; `topic` and `format` must reuse existing labels.

## B. Collect, 7 days later

Run from the repo root:

```bash
python3 skills/feedback-loop/scripts/review.py personas/<name>/feedback
```

It lists posts that are due. Ask the person to paste the numbers or share a screenshot, then fill in the row and set `checked` to today. Leave unknown values blank: blank means unknown, 0 means zero.

`peer_responses` counts thoughtful comments or messages from the people the persona wants to reach. Praise and spam don't count.

## C. Review, each time results come in

1. Run the script and read its comparison by topic and format.
2. Compare each post with its hypothesis: supported, contradicted or unclear.
3. Read the best and worst posts by saves and sends. Suggest causes, and call them guesses.
4. Update `learnings.md`:
   - **hunch:** 1–2 posts. Worth testing.
   - **likely:** 3 or more posts agree, with none against.
   - **solid:** it held when tested on purpose in new posts.
   - Retire a rule when results contradict it. Don't quietly delete it.
   - Turn an edit the person makes twice into a voice correction.
5. Hand what to test next to `self-improve`, which runs tests side by side, one per lane.
6. Tell the person: what we learned, what is being tested now, what is still unknown. Three short lines.

After every review, run the `self-improve` skill to score the tests that are due and open new ones in free lanes.

Never infer a rule from likes alone, or from one lucky post. If there is too little data, say so and change nothing.
