---
name: video-generate
description: "Plan a generated or motion-graphics video: storyboard, prompts, cost estimate and disclosure, for the owner to approve before any paid generation. Use when asked for AI video, an explainer animation, b-roll, or an avatar or voiceover video."
---

# Video generate

**Read first:** `strategy/_core-principles.md`, `strategy/_platform-rules.md`, and in `personas/<name>/strategy/active/`: `_persona.md`, `facts.md` and `brand-kit.md`.

Prefer the `video-edit` skill. Generated video costs money per second, needs a label when realistic, and audiences trust it less. Use this skill when there is no footage to shoot or record.

## Rules

- Generation is allowed only if `brand-kit.md` says so, within its spending limit.
- **Before every paid call:** state the tool, seconds, resolution and the provider's listed price per second, and wait for a yes. Never rely on a price from memory; read the provider's price page that day.
- No likeness or voice of anyone but the account owner, and only with the consent record in the brand kit.
- No series made from one template with the nouns changed.
- Never strip watermarks or provenance metadata.
- This repo ships no script that calls a paid video API. Use a tool the person has connected, and never submit a timed-out job again without checking its status, to avoid paying twice.

## Choose the cheapest route that works

| Need | Route |
|---|---|
| Explain an idea with text, charts or diagrams | Motion graphics from HTML: slides from `post-image` and `chart`, shown in sequence with a voiceover the owner records |
| Show a product or screen | Screen recording, then `video-edit` |
| A few seconds of atmosphere between real shots | One generated clip, drafted at the lowest tier |
| Whole video generated | Last resort; storyboard first |

Model names and prices changed several times in 2026 (for example, OpenAI's Sora API closed on 24 September 2026). Check what the person's tool offers today.

## Steps

1. **Script** with the `video-script` skill, in the person's words. Get sign-off on the script before anything visual.
2. **Storyboard** as a table: shot number, seconds, what is seen, what is heard, source (own footage, screen, rendered, generated), on-screen text.
3. **Estimate cost** for the generated rows only: seconds × listed price, times the number of takes you expect. Show the total and wait for a yes.
4. **Prompt skeleton** for each generated shot: subject, action, setting, camera, light, then the brand kit's style paragraph word for word. Supply reference stills from the kit.
5. **Draft at the cheapest tier.** Show the person. Re-render only the chosen take at full quality.
6. **Assemble** with `video-edit`: all text, captions and the logo are added there, not by the model.
7. **Disclose** with `media-disclosure`, then hand over with `publish-handoff`.
