---
name: google-business-profile
description: "Write updates, offers and event posts for a Google Business Profile, and draft replies to reviews for the owner to send. Use for a local business's Google listing."
---

# Google Business Profile

**Read first:** `strategy/_core-principles.md`, `strategy/_platform-rules.md`, and in `personas/<name>/strategy/active/`: `_persona.md`, `facts.md` and `brand-kit.md`. Never add a story, number or credential those files don't support.

## What fits here

- People see these posts when they search for the business or find it on Maps, often when deciding whether to visit or call. Be concrete: what, when, where, how much.
- Post types the official API lists: an update with a call to action, an event with dates, and an offer.
- One clear photo the business took itself. No stock photos of other places, and no generated images of the premises, food or staff: they would mislead customers.
- Keep opening hours, address and phone on the profile itself correct; a post cannot fix a wrong profile.

## Review replies

Draft a reply for the owner to send. Thank the person, answer the specific point, and offer a way to put things right. Never write, request or reward a review, and never reply for the owner.

## Rules

- The owner posts by hand in the Business Profile manager, or reviews a draft in a connected scheduler.

## Making the post

1. Draft the text with `create-post`, built from the person's own words.
2. Make media with `post-image`, `chart`, `infographic`, `carousel` or `video-edit`.
3. Check facts with `claim-check` and media with `media-disclosure`.
4. Hand over with `publish-handoff`. The route for this platform is in `skills/publish-handoff/references/routes.md`.
5. After the owner publishes, run `feedback-loop`.

Limits such as character counts were not verified on the platform's own page. Have the owner check the current help page before relying on a number.
