---
name: youtube
description: "Plan long-form YouTube videos: title, thumbnail, description, chapters and script outline. Use for full-length YouTube videos. For videos under three minutes in vertical format, use youtube-shorts."
---

# YouTube (long-form)

**Read first:** `strategy/_core-principles.md`, `strategy/_platform-rules.md`, and in `personas/<name>/strategy/active/`: `_persona.md`, `facts.md` and `brand-kit.md`. Never add a story, number or credential those files don't support.

## What fits here

- A video that answers one question fully. Say what the viewer will get in the first sentences, then deliver it.
- **Title and thumbnail are one unit.** Write the title as the promise; the thumbnail shows the subject and at most three or four words. Render thumbnails with the `yt-thumb` preset (16:9; 3840×2160 recommended, minimum width 640, under 50 MB, official).
- Description: two sentences on what the video covers, then links and sources. Add chapters with timestamps.
- Script with `video-script`; edit with `video-edit` using `format: landscape`.

## Rules

- YouTube asks creators to disclose realistic altered or synthetic content in Studio. AI-made thumbnails are exempt. Disclosure alone does not limit reach.
- Its monetisation policy excludes mass-produced, templated videos. Do not produce a series from one template with the topic swapped.
- Uploads through the API are public unless privacy is set. If a tool uploads for the owner, it must set the video to private.

## Making the post

1. Draft the text with `create-post`, built from the person's own words.
2. Make media with `post-image`, `chart`, `infographic`, `carousel` or `video-edit`.
3. Check facts with `claim-check` and media with `media-disclosure`.
4. Hand over with `publish-handoff`. The route for this platform is in `skills/publish-handoff/references/routes.md`.
5. After the owner publishes, run `feedback-loop`.

Limits such as character counts were not verified on the platform's own page. Have the owner check the current help page before relying on a number.
