#!/usr/bin/env python3
"""Read and check a persona's brand kit.

The kit is a markdown file with one fenced block marked ```kit that holds
`key: value` lines. Run `kit.py check <brand-kit.md>` to validate it and
measure colour contrast (WCAG 2.2: 4.5:1 for body text, 3:1 for large text).
"""
import argparse
import re
import sys
from pathlib import Path

REQUIRED = ["name", "bg", "text", "accent", "on-accent", "font-heading", "font-body"]
COLOURS = ["bg", "surface", "text", "muted", "accent", "on-accent"]
# (foreground, background, minimum ratio, what it is used for)
PAIRS = [
    ("text", "bg", 4.5, "body text"),
    ("muted", "bg", 4.5, "secondary text"),
    ("accent", "bg", 3.0, "large accent text and marks"),
    ("on-accent", "accent", 4.5, "text on accent blocks"),
    ("text", "surface", 4.5, "text on cards"),
]


def load(path):
    text = Path(path).read_text(encoding="utf-8")
    block = re.search(r"```kit\n(.*?)```", text, re.S)
    if not block:
        sys.exit(f"{path}: no ```kit block found")
    kit = {}
    for n, line in enumerate(block.group(1).splitlines(), 1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if ":" not in line:
            sys.exit(f"{path}: kit line {n} is not 'key: value': {line}")
        key, value = line.split(":", 1)
        kit[key.strip().lower()] = value.strip()
    return kit


def rgb(hex_colour):
    h = hex_colour.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def luminance(hex_colour):
    def channel(v):
        v /= 255
        return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (channel(v) for v in rgb(hex_colour))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    hi, lo = sorted((luminance(a), luminance(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def check(path):
    kit = load(path)
    problems = [f"missing '{k}'" for k in REQUIRED if not kit.get(k)]
    for k in COLOURS:
        v = kit.get(k)
        if v and not re.fullmatch(r"#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})", v):
            problems.append(f"'{k}' is not a hex colour: {v}")
    if problems:
        for p in problems:
            print(f"FAIL  {p}")
        return 1
    failed = 0
    for fg, bg, minimum, use in PAIRS:
        if not (kit.get(fg) and kit.get(bg)):
            continue
        ratio = int(contrast(kit[fg], kit[bg]) * 100) / 100  # WCAG: never round up
        ok = ratio >= minimum
        failed += not ok
        print(f"{'ok  ' if ok else 'FAIL'}  {fg} on {bg}: {ratio:.2f}:1 (needs {minimum}:1, {use})")
    for k in ("logo-light", "logo-dark"):
        v = kit.get(k)
        if v and not (Path(path).parent / v).is_file() and not Path(v).is_file():
            print(f"FAIL  {k} file not found: {v}")
            failed += 1
    print("Brand kit is valid." if not failed else f"{failed} problem(s). Fix them before rendering.")
    return 1 if failed else 0


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check", help="validate a kit and measure contrast")
    c.add_argument("kit")
    r = sub.add_parser("ratio", help="contrast ratio of two hex colours")
    r.add_argument("a")
    r.add_argument("b")
    a = p.parse_args()
    if a.cmd == "check":
        if not Path(a.kit).is_file():
            sys.exit(f"{a.kit} not found")
        sys.exit(check(a.kit))
    print(f"{int(contrast(a.a, a.b) * 100) / 100:.2f}:1")


if __name__ == "__main__":
    main()
