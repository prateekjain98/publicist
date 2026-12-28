---
name: infographic
description: "Build an infographic from sourced numbers, rendered exactly from HTML so no figure is wrong. Use when asked for an infographic, a visual summary, or a data-led explainer image."
---

# Infographic

**Read first:** `strategy/_core-principles.md`, `strategy/_platform-rules.md`, and in `personas/<name>/strategy/active/`: `_persona.md`, `facts.md` and `brand-kit.md`.

## Rules

- Never ask an image model for an infographic. In the one public benchmark (IGenBench, 2026) the best model got a whole infographic right about half the time. Render from HTML.
- Every number has a source the person can open. No source, no number.
- One finding per infographic, stated as a sentence in the title. Four to six supporting rows at most.

## Steps

1. **Collect the claims** in a table: number, what it measures, source, date, link. Run the `claim-check` skill on the table before designing anything.
2. **Write the title** as the finding. Order rows so the most important comes first.
3. **Copy** `skills/post-image/assets/templates/infographic.html` and `_base.css` from the same folder into `personas/<name>/content/<date>-<slug>/`, then fill it. For a chart inside the infographic, make it with the `chart` skill and embed the SVG with an `<img>` tag.
4. **Render and look:**
   ```bash
   python3 skills/post-image/scripts/render.py personas/<name>/content/<date>-<slug>/infographic.html --preset portrait --brand personas/<name>/strategy/active/brand-kit.md
   ```
   Compare every number on the image with the claims table, one by one.
5. **Sources:** name each on its row. Put the full links in the post text or first comment.
6. **Alt text:** the title and each number with what it measures.
7. Hand over with `publish-handoff`.
