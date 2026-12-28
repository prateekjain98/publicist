---
name: post-image
description: "Make a single image for a post: stat card, quote card, diagram, thumbnail or illustration, sized for the platform and on brand. Use when a post needs an image, or when asked for a graphic, card, thumbnail or cover."
---

# Post image

**Read first:** `strategy/_core-principles.md`, `strategy/_platform-rules.md`, and in `personas/<name>/strategy/active/`: `_persona.md`, `facts.md` and `brand-kit.md`.

## Rules

- **Words and numbers are rendered, never generated.** Image models misspell and misplace text. Anything with a word or a number on it is built as HTML or SVG and screenshotted.
- **The best image is the person's own:** a screenshot, a photo they took, a chart of their data. Ask for one first.
- A number on an image carries its source on the image.
- Nothing that could pass as a photo of a real person, place or product is generated without the person's say-so, and it is logged (see `media-disclosure`).
- No one else's logo, photo or chart without a licence.

## Which route

| The image is | Route |
|---|---|
| A number, quote, list, comparison, steps | HTML template, rendered |
| A chart of data | `chart` skill |
| Several numbers with context | `infographic` skill |
| A screenshot or photo the person has | Use it; crop, and remove private data |
| A background or illustration with no text | Generated only if the brand kit allows it; otherwise CSS shapes, gradients or a licensed stock photo |

## Steps

1. Agree the one thing the image must say. If it needs two ideas, it is two images or a carousel.
2. Copy a template from `skills/post-image/assets/templates/` (`stat-card.html`, `quote-card.html`, `infographic.html`, `carousel.html`) together with `_base.css` into `personas/<name>/content/<date>-<slug>/`. Older LinkedIn layouts are in `skills/create-post/assets/linkedin/`.
3. Replace the sample text with the person's words. Keep type large: body text of 28px or more on a 1080px canvas, margins of 60px or more. These sizes are convention, not a platform rule.
4. Render with the brand kit:
   ```bash
   python3 skills/post-image/scripts/render.py personas/<name>/content/<date>-<slug>/card.html --preset portrait --brand personas/<name>/strategy/active/brand-kit.md
   ```
   Presets: `square` 1080×1080, `portrait` 1080×1350, `landscape` 1200×675, `link` 1200×627, `story` 1080×1920, `pin` 1000×1500, `yt-thumb` 1280×720. See `skills/post-image/references/platform-sizes.md`.
5. **Look at the PNG yourself.** Check for clipped text, overflow, weak contrast and typos. Fix and render again.
6. Check the file against the platform:
   ```bash
   python3 skills/post-image/scripts/check_media.py personas/<name>/content/<date>-<slug>/card.png --platform linkedin
   ```
7. Write alt text: what the image shows and any number on it, in one or two sentences.
8. Hand over with `publish-handoff`.

## Generated images

Allowed only when `brand-kit.md` says so. Before any paid call, tell the person the model, the number of images and the provider's listed price, and wait for a yes. Reuse the kit's style paragraph word for word. Generate the background only, then place text and logo over it in HTML. Record the file in the packet as `generated` or `generated-realistic`. This repo ships no script that calls a paid image API; use a tool the person has connected.
