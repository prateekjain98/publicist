---
name: bluesky
description: "Write short posts and threads for Bluesky. Use for Bluesky content or when adapting an X post for Bluesky."
---

# Bluesky

**Read first:** `strategy/_core-principles.md`, `strategy/_platform-rules.md`, and in `personas/<name>/strategy/active/`: `_persona.md`, `facts.md` and `brand-kit.md`. Never add a story, number or credential those files don't support.

## What fits here

- Short, conversational posts to a smaller, more technical and more sceptical audience than X. Write as a person, not a brand.
- People choose their own feeds, so there is no single ranking to aim at. Being useful in a topic's custom feeds matters more than timing.
- Alt text on images is expected by the community. Always write it.
- Do not paste an X post unchanged; rewrite it for the conversation here.

## Rules

- The protocol is open, but automated posting without a clear bot label is unwelcome, and whether a label is required was not resolved in our reading. The owner posts by hand, or reviews a draft in a connected scheduler.

## Making the post

1. Draft the text with `create-post`, built from the person's own words.
2. Make media with `post-image`, `chart`, `infographic`, `carousel` or `video-edit`.
3. Check facts with `claim-check` and media with `media-disclosure`.
4. Hand over with `publish-handoff`. The route for this platform is in `skills/publish-handoff/references/routes.md`.
5. After the owner publishes, run `feedback-loop`.

Limits such as character counts were not verified on the platform's own page. Have the owner check the current help page before relying on a number.
