---
name: chart
description: "Draw an exact bar or line chart from a CSV file as SVG or PNG, on brand, with no image model involved. Use when a post, infographic or report needs a chart of real data."
---

# Chart

## Rules

- The data comes from a file the person supplied or exported. Never type numbers from memory.
- Name the source on the chart with `--source`.
- Start bar charts at zero; the script does this.
- One message per chart, said in the title.

## Steps

1. Put the data in a CSV: a header row, labels in the first column, one or more number columns (at most four series).
2. Draw it:
   ```bash
   python3 skills/chart/scripts/svg_chart.py data.csv --type bar --title "What the chart shows" --source "Where the numbers come from" --brand personas/<name>/strategy/active/brand-kit.md -o chart.svg
   ```
   Use `--type line` for change over time and `--size 1080x1080` for a square.
3. Turn it into a PNG and look at it:
   ```bash
   python3 skills/post-image/scripts/render.py chart.svg --size 1200x675
   ```
4. If one value dwarfs the rest, say so in the post or split the chart. Do not cut the axis.
5. Write alt text that gives the title and the main values.
