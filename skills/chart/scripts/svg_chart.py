#!/usr/bin/env python3
"""Draw a bar or line chart as SVG from a CSV file. No model is involved, so every value is exact.

  svg_chart.py data.csv --type bar --title "Saves per post" --source "LinkedIn export, Dec 2026"
  svg_chart.py data.csv --type line --brand personas/me/strategy/active/brand-kit.md -o chart.svg

The CSV needs a header row. The first column holds labels; each other column is a series of numbers.
Render the SVG to PNG with skills/post-image/scripts/render.py.
"""
import argparse
import csv
import math
import re
import sys
from html import escape
from pathlib import Path

DEFAULT = {"bg": "#0E1116", "surface": "#171B22", "text": "#F2F4F7", "muted": "#A6AEBB", "accent": "#5FC9A8",
           "font-body": "Helvetica Neue, Arial, sans-serif"}
SERIES = ["#5FC9A8", "#7AA4E8", "#E8A854", "#D97BB6"]


def kit(path):
    text = Path(path).read_text(encoding="utf-8")
    block = re.search(r"```kit\n(.*?)```", text, re.S)
    if not block:
        sys.exit(f"{path}: no ```kit block found")
    out = dict(DEFAULT)
    for line in block.group(1).splitlines():
        if ":" in line and not line.strip().startswith("#"):
            k, v = line.split(":", 1)
            if v.strip():
                out[k.strip().lower()] = v.strip()
    return out


def read(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = [r for r in csv.reader(f) if any(c.strip() for c in r)]
    if len(rows) < 2 or len(rows[0]) < 2:
        sys.exit("The CSV needs a header row, a label column and at least one number column.")
    names = [c.strip() for c in rows[0][1:]]
    labels, series = [], [[] for _ in names]
    for n, r in enumerate(rows[1:], 2):
        if len(r) != len(rows[0]):
            sys.exit(f"Row {n} has {len(r)} cells; the header has {len(rows[0])}.")
        labels.append(r[0].strip())
        for i, cell in enumerate(r[1:]):
            try:
                series[i].append(float(cell.replace(",", "")))
            except ValueError:
                sys.exit(f"Row {n}, column '{names[i]}': '{cell}' is not a number.")
    return labels, names, series


def nice_ticks(lo, hi, count=5):
    span = hi - lo or 1
    step = 10 ** math.floor(math.log10(span / count))
    for m in (1, 2, 2.5, 5, 10):
        if span / (step * m) <= count:
            step *= m
            break
    start = math.floor(lo / step) * step
    ticks = []
    v = start
    while v < hi + step * 0.999:
        ticks.append(round(v, 10))
        v += step
    return ticks


def fmt(v):
    if abs(v) >= 1000:
        return f"{v:,.0f}"
    return f"{v:.2f}".rstrip("0").rstrip(".") if v % 1 else f"{v:.0f}"


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("csv", type=Path)
    p.add_argument("--type", choices=["bar", "line"], default="bar")
    p.add_argument("--title", default="")
    p.add_argument("--source", default="", help="shown under the chart; say where the numbers come from")
    p.add_argument("--size", default="1200x675")
    p.add_argument("--brand", type=Path)
    p.add_argument("-o", "--output", type=Path)
    a = p.parse_args()
    if not a.csv.is_file():
        sys.exit(f"{a.csv} not found")
    if not re.fullmatch(r"\d+x\d+", a.size):
        sys.exit("--size must look like 1200x675")
    if not a.source:
        print("Note: no --source given. Name where the numbers come from before publishing.", file=sys.stderr)
    W, H = map(int, a.size.split("x"))
    c = kit(a.brand) if a.brand else dict(DEFAULT)
    colours = [c["accent"]] + [s for s in SERIES if s.lower() != c["accent"].lower()]
    labels, names, series = read(a.csv)
    if len(names) > len(colours):
        sys.exit(f"At most {len(colours)} series fit on one chart.")
    values = [v for s in series for v in s]
    lo = min(0, min(values))
    ticks = nice_ticks(lo, max(values))
    lo, hi = ticks[0], ticks[-1]
    left, right, top, bottom = 110, 50, (130 if a.title else 60), 130
    pw, ph = W - left - right, H - top - bottom

    def y(v):
        return top + ph - (v - lo) / (hi - lo) * ph

    font = escape(c["font-body"], quote=True)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         f'font-family="{font}" role="img" aria-label="{escape(a.title or "Chart", quote=True)}">',
         f'<rect width="{W}" height="{H}" fill="{c["bg"]}"/>']
    if a.title:
        o.append(f'<text x="{left}" y="72" font-size="40" font-weight="700" fill="{c["text"]}">{escape(a.title)}</text>')
    for t in ticks:
        o.append(f'<line x1="{left}" x2="{W - right}" y1="{y(t):.1f}" y2="{y(t):.1f}" stroke="{c["muted"]}" stroke-opacity="0.22"/>')
        o.append(f'<text x="{left - 16}" y="{y(t) + 8:.1f}" font-size="22" text-anchor="end" fill="{c["muted"]}">{fmt(t)}</text>')
    n = len(labels)
    slot = pw / n
    every = max(1, math.ceil(n / 12))
    for i, lab in enumerate(labels):
        if i % every == 0:
            o.append(f'<text x="{left + slot * (i + 0.5):.1f}" y="{top + ph + 36}" font-size="22" text-anchor="middle" fill="{c["muted"]}">{escape(lab)}</text>')
    if a.type == "bar":
        group = slot * 0.7
        bw = group / len(series)
        for si, s in enumerate(series):
            for i, v in enumerate(s):
                x = left + slot * i + (slot - group) / 2 + bw * si
                y0, y1 = y(max(v, 0)), y(min(v, 0))
                o.append(f'<rect x="{x:.1f}" y="{y0:.1f}" width="{bw - 4:.1f}" height="{max(y1 - y0, 1):.1f}" rx="6" fill="{colours[si]}"/>')
                if len(series) == 1 and n <= 12:
                    o.append(f'<text x="{x + (bw - 4) / 2:.1f}" y="{y0 - 10:.1f}" font-size="22" font-weight="600" text-anchor="middle" fill="{c["text"]}">{fmt(v)}</text>')
    else:
        for si, s in enumerate(series):
            pts = " ".join(f"{left + slot * (i + 0.5):.1f},{y(v):.1f}" for i, v in enumerate(s))
            o.append(f'<polyline points="{pts}" fill="none" stroke="{colours[si]}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>')
            for i, v in enumerate(s):
                o.append(f'<circle cx="{left + slot * (i + 0.5):.1f}" cy="{y(v):.1f}" r="6" fill="{colours[si]}"/>')
    if len(names) > 1:
        x = left
        for si, name in enumerate(names):
            o.append(f'<rect x="{x}" y="{H - 62}" width="20" height="20" rx="4" fill="{colours[si]}"/>')
            o.append(f'<text x="{x + 30}" y="{H - 45}" font-size="22" fill="{c["text"]}">{escape(name)}</text>')
            x += 60 + 13 * len(name)
    if a.source:
        o.append(f'<text x="{W - right}" y="{H - 24}" font-size="20" text-anchor="end" fill="{c["muted"]}">Source: {escape(a.source)}</text>')
    o.append("</svg>")
    out = a.output or a.csv.with_suffix(".svg")
    out.write_text("\n".join(o) + "\n", encoding="utf-8")
    print(f"{out} ({W}x{H}, {n} points, {len(names)} series)")


if __name__ == "__main__":
    main()
