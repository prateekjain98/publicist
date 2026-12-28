---
name: newsletter
description: "Write an email newsletter issue from the person's own material, with subject line and preview text. Use for Substack, beehiiv, Kit or any email newsletter, or when turning posts into an issue."
---

# Newsletter

**Read first:** `strategy/_core-principles.md`, `strategy/_platform-rules.md`, and in `personas/<name>/strategy/active/`: `_persona.md`, `facts.md` and `brand-kit.md`. Never add a story, number or credential those files don't support.

## What fits here

- Email is the one audience the person owns: no feed decides who sees it. Use social posts to earn subscribers, and the newsletter to keep them.
- One issue, one main idea. A reader should be able to say what it was about in a sentence.
- **Subject line:** say what is inside, plainly. No false urgency. **Preview text:** the second half of the thought, not a repeat.
- Write to one person. Open with the point or the story, not a greeting about the weather.
- Link out sparingly, and say why each link is worth a click.
- Every issue needs a working unsubscribe link and the sender's postal address where the law requires it; the newsletter tool adds these, so do not remove them.

## Rules

- Substack has no publishing API we could find: the owner pastes the issue in. beehiiv can receive an API draft on higher plans. Kit was not verified.
- Never add anyone to a list. People subscribe themselves.

## Making the post

1. Draft the text with `create-post`, built from the person's own words.
2. Make media with `post-image`, `chart`, `infographic`, `carousel` or `video-edit`.
3. Check facts with `claim-check` and media with `media-disclosure`.
4. Hand over with `publish-handoff`. The route for this platform is in `skills/publish-handoff/references/routes.md`.
5. After the owner publishes, run `feedback-loop`.

Limits such as character counts were not verified on the platform's own page. Have the owner check the current help page before relying on a number.
