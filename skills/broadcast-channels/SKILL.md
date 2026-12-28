---
name: broadcast-channels
description: "Write updates for a WhatsApp Channel or Telegram channel: short one-way broadcasts to people who chose to follow. Use for WhatsApp Channels or Telegram channel posts."
---

# Broadcast channels (WhatsApp and Telegram)

**Read first:** `strategy/_core-principles.md`, `strategy/_platform-rules.md`, and in `personas/<name>/strategy/active/`: `_persona.md`, `facts.md` and `brand-kit.md`. Never add a story, number or credential those files don't support.

## What fits here

- One-way updates to people who opted in, read on a phone between messages from friends. Keep each update short and complete in itself.
- Post only when there is something worth an interruption. WhatsApp's own guidance warns against too many or low-quality updates.
- Lead with the news. One link at most. An image or short video should make sense with the sound off.
- Telegram allows longer, formatted posts and files; WhatsApp Channels suit a few lines and one image.

## Rules

- We found no official posting API for WhatsApp Channels. Unofficial gateways and browser automation risk the account: the owner posts by hand.
- Telegram has a Bot API, but its channel rules were not verified. The owner posts by hand.
- Never add people to a channel or message them directly.

## Making the post

1. Draft the text with `create-post`, built from the person's own words.
2. Make media with `post-image`, `chart`, `infographic`, `carousel` or `video-edit`.
3. Check facts with `claim-check` and media with `media-disclosure`.
4. Hand over with `publish-handoff`. The route for this platform is in `skills/publish-handoff/references/routes.md`.
5. After the owner publishes, run `feedback-loop`.

Limits such as character counts were not verified on the platform's own page. Have the owner check the current help page before relying on a number.
