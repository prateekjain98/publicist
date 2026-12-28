---
name: facebook
description: "Write and package posts for a Facebook Page or profile. Use for Facebook posts, Page updates, events or Reels on Facebook."
---

# Facebook

**Read first:** `strategy/_core-principles.md`, `strategy/_platform-rules.md`, and in `personas/<name>/strategy/active/`: `_persona.md`, `facts.md` and `brand-kit.md`. Never add a story, number or credential those files don't support.

## What fits here

- Posts for people who already know the brand: updates, events, local news, behind-the-scenes photos.
- Native photos and short video. A square 1080×1080 image is the safe size (third-party guidance).
- Write to one reader, in plain sentences. Put the point in the first line.

## Rules

- A Page post can be created as an unpublished scheduled post through Meta's official API or a connected scheduler, for the owner to review. Never publish directly.
- Meta labels AI media it detects and asks people to label realistic AI content.

## Making the post

1. Draft the text with `create-post`, built from the person's own words.
2. Make media with `post-image`, `chart`, `infographic`, `carousel` or `video-edit`.
3. Check facts with `claim-check` and media with `media-disclosure`.
4. Hand over with `publish-handoff`. The route for this platform is in `skills/publish-handoff/references/routes.md`.
5. After the owner publishes, run `feedback-loop`.

Limits such as character counts were not verified on the platform's own page. Have the owner check the current help page before relying on a number.
