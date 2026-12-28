---
name: create-post
description: "Turn a person's own account of their real experience into a LinkedIn or X post in their words, with an optional image, ready for them to publish. Use when asked to write, draft or improve a post for a named person or brand."
---

# Create post

The agent interviews, arranges and flags. The person supplies the words and publishes. Readers who use AI daily spot model-written text, and LinkedIn says it limits generic posts, so the agent adds no claims, opinions or first-person sentences of its own.

Read `strategy/_core-principles.md` and `strategy/_platform-rules.md` first. The full craft rules and the slop checklist are in `references/writing-craft.md`.

## 1. Load context

- `personas/<name>/strategy/active/_persona.md`: voice and audience
- `personas/<name>/strategy/active/facts.md`: the only source of personal facts
- `personas/<name>/feedback/learnings.md`: apply every "Use now" rule and voice correction
- `personas/<name>/strategy/active/topic-test.md`, if present: which topic and format is next
- the last three files in `personas/<name>/feedback/posts/`, to avoid repeating a shape

## 2. Agree the point

One sentence: what the reader will know or believe afterwards. Then a hypothesis: what this post tests and what result would disprove it.

If no topic is given, propose three from the persona's topic, recent work in `facts.md`, or current news. Use the open web for news. Don't browse X or LinkedIn feeds.

## 3. Interview

Get the person's account in their own words, by chat or a pasted voice transcript. Save it under "Raw material" in the post's file. Ask a few questions at a time:

- What were you doing, what did you expect, and what happened instead?
- What is the date, the tool, the number, the error?
- Who should read this, and what do they believe now?
- What do you think that a respected peer would dispute?
- What did you get wrong, and what did it cost?
- How would you explain it to a friend outside the field?

Keep asking "so what?" until the answer names a consequence for the reader. If there is no real event, number or disputed claim, say so and pick another topic.

## 4. Assemble

Build the draft from the person's sentences. Order, trim and join them. Where a gap remains, leave `[ask: ...]`.

- Open with a specific fact or moment the reader can place. No teaser and no engagement prompt.
- Concrete case first, then the general idea, then the technical name only if needed.
- For non-engineers, replace jargon with a plain description. For peers, keep exact terms.
- Stop when the point is made.
- LinkedIn: about 600–1,300 characters, up to 3 hashtags. X: under 280 characters, or a thread through the `thread` skill.

| Shape | Use when |
|---|---|
| Story | Something happened and it taught a lesson |
| How-to | The reader can copy a method |
| Opinion | The person disagrees with a common view and has a reason |
| Result | There is a number, test or comparison to show |

## 5. Flag, and let the person fix

Give the draft back with a list of flags. The person rewrites each one in their own words. Don't supply replacement wording unless they ask for options.

Flag:
- general statements with no instance, number or name
- terms a newcomer would not know
- sentences the reader would not miss
- anything on the slop checklist in `references/writing-craft.md`
- the last test: could someone else in the field have posted this unchanged?

Ask the person to read it aloud once. Then run the `claim-check` skill.

## 6. Image, only if it adds information

Use an image for a chart, comparison, screenshot or diagram the text doesn't contain. Skip it for stories and opinions.

1. Pick a layout from `assets/linkedin/index.md` and copy that HTML into `personas/<name>/content/images/YYYY-MM-DD-slug.html`.
2. Replace **all** sample text, the handle and the source line. Keep the CSS. See `references/design-system.md`.
3. Render it:

```bash
python3 skills/post-image/scripts/render.py personas/<name>/content/images/YYYY-MM-DD-slug.html
```

4. Open the PNG and check for clipped text, wrong numbers and leftover sample text.

For photos and other people's images, see `references/images.md`.

## 7. Hand over

Give the person the final text, the image path, the hypothesis and any open `[ask]` items. They post it.

When they confirm it is published, run the `feedback-loop` skill to record it.
