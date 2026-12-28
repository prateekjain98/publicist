---
name: mastodon
description: "Write posts for Mastodon and the wider fediverse, following the home server's rules. Use for Mastodon content or when adapting a post for the fediverse."
---

# Mastodon

**Read first:** `strategy/_core-principles.md`, `strategy/_platform-rules.md`, and in `personas/<name>/strategy/active/`: `_persona.md`, `facts.md` and `brand-kit.md`. Never add a story, number or credential those files don't support.

## What fits here

- Each server has its own rules and culture. **Read the home server's rules page first**; some servers ban AI-generated posts or AI-only accounts.
- No ranking algorithm: posts appear in time order and spread by boosts. Hashtags are how posts get found, so use a few accurate ones, written in CamelCase so screen readers can read them.
- Alt text on every image is a strong community norm.
- Use a content warning where the server's rules ask for one.

## Rules

- A post can be created as a scheduled status the owner can cancel, through the server's official API or a connected scheduler. The owner must see it before its time comes.

## Making the post

1. Draft the text with `create-post`, built from the person's own words.
2. Make media with `post-image`, `chart`, `infographic`, `carousel` or `video-edit`.
3. Check facts with `claim-check` and media with `media-disclosure`.
4. Hand over with `publish-handoff`. The route for this platform is in `skills/publish-handoff/references/routes.md`.
5. After the owner publishes, run `feedback-loop`.

Limits such as character counts were not verified on the platform's own page. Have the owner check the current help page before relying on a number.
