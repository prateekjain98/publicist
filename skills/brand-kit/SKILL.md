---
name: brand-kit
description: "Set up or update a persona's brand kit: colours, fonts, logo rules, handles and AI-media rules that every image, chart, carousel and video reads. Use when starting a new brand, when visuals look inconsistent, or before the first image or video for a persona."
---

# Brand kit

One file per persona, `personas/<name>/strategy/active/brand-kit.md`, holds how the brand looks. Every visual skill reads it, so a person sets their look once.

## Rules

- Ask the person. Never invent a brand colour, handle or logo.
- The logo is placed from its file. A model never draws or redraws it.
- A kit that fails the contrast check is not finished.

## Steps

1. **Copy the template** from `skills/brand-kit/assets/brand-kit.md` to `personas/<name>/strategy/active/brand-kit.md` if the persona has none.
2. **Interview**, a few questions at a time:
   - Name and handle as shown on each platform they use.
   - Existing colours, or a website or logo to take them from. If they have none, offer three palettes built around one accent colour and let them choose.
   - Fonts they already use. If none, keep the default stack; it needs no download.
   - Logo files for light and dark backgrounds. SVG is best.
   - Three to five images they like the look of, and things they never want shown.
   - Whether generated images or video are allowed at all, and a spending limit if so.
3. **Fill the `kit` block** with their answers. Keep the key names as they are; scripts read them.
4. **Check it:**
   ```bash
   python3 skills/brand-kit/scripts/kit.py check personas/<name>/strategy/active/brand-kit.md
   ```
   Each text and background pair must reach 4.5:1 (3:1 for large accent text). If one fails, propose the nearest colour that passes and ask before changing it. `kit.py ratio '#hex' '#hex'` measures any pair.
5. **Render a sample** so the person sees it:
   ```bash
   python3 skills/post-image/scripts/render.py skills/post-image/assets/templates/stat-card.html --preset square --brand personas/<name>/strategy/active/brand-kit.md -o personas/<name>/content/brand-sample.png
   ```
   Look at the image yourself, then show it and ask what to change.
6. **Write the rest of the file** in their words: tone words, the style paragraph, alt-text style, AI-media rules.

## For a likeness or voice

Only the account owner's face or voice may be cloned, and only with a consent record in the kit: who agreed, the date, and what it may be used for. Without that record, refuse.
