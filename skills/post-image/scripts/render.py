#!/usr/bin/env python3
"""Render an HTML or SVG file to PNG or PDF with a locally installed Chrome, Chromium or Edge.

Examples:
  render.py card.html --preset portrait
  render.py card.html --brand personas/me/strategy/active/brand-kit.md
  render.py deck.html --slides            one PNG per element with class "slide"
  render.py deck.html --pdf               one PDF, one page per slide (LinkedIn document)
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

CANDIDATES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "microsoft-edge",
]
PRESETS = {
    "square": (1080, 1080),
    "portrait": (1080, 1350),
    "landscape": (1200, 675),
    "link": (1200, 627),
    "story": (1080, 1920),
    "pin": (1000, 1500),
    "yt-thumb": (1280, 720),
}
MAX_SIDE = 4000
KIT_VARS = ["bg", "surface", "text", "muted", "accent", "on-accent", "font-heading", "font-body"]


def find_browser():
    env = os.environ.get("CHROME_PATH")
    for c in ([env] if env else []) + CANDIDATES:
        path = c if os.path.isfile(c) else shutil.which(c)
        if path:
            return path
    sys.exit("No Chrome, Chromium or Edge found. Install one, or set CHROME_PATH to the browser binary.")


def body_size(html):
    body = re.search(r"body\s*\{([^}]*)\}", html)
    if body:
        w = re.search(r"(?<![-\w])width:\s*(\d+)px", body.group(1))
        h = re.search(r"(?<![-\w])height:\s*(\d+)px", body.group(1))
        if w and h:
            return int(w.group(1)), int(h.group(1))
    return None


def kit_css(path):
    text = Path(path).read_text(encoding="utf-8")
    block = re.search(r"```kit\n(.*?)```", text, re.S)
    if not block:
        sys.exit(f"{path}: no ```kit block found")
    kit = {}
    for line in block.group(1).splitlines():
        if ":" in line and not line.strip().startswith("#"):
            k, v = line.split(":", 1)
            kit[k.strip().lower()] = v.strip()
    rules = [f"--{k}: {kit[k]};" for k in KIT_VARS if kit.get(k)]
    for k in ("name", "handle", "tagline"):
        if kit.get(k):
            rules.append("--%s: \"%s\";" % (k, kit[k].replace("\\", "\\\\").replace('"', '\\"')))
    return ":root{" + " ".join(rules) + "}"


def inject(html, css):
    tag = f"<style data-render>{css}</style>"
    if "</head>" in html:
        return html.replace("</head>", tag + "</head>", 1)
    return tag + html


def run(browser, args, target, out):
    with tempfile.TemporaryDirectory() as profile:
        cmd = [browser, "--headless=new", "--hide-scrollbars", "--no-first-run", "--disable-extensions",
               f"--user-data-dir={profile}", "--virtual-time-budget=8000", *args, target.resolve().as_uri()]
        try:
            r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        except subprocess.TimeoutExpired:
            sys.exit("The browser did not finish within 120 seconds.")
    if r.returncode != 0 or not out.is_file() or out.stat().st_size == 0:
        sys.exit(f"Render failed:\n{r.stderr.strip()[-800:]}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("source", type=Path, help="an .html or .svg file")
    p.add_argument("-o", "--output", type=Path, help="output file, or folder with --slides")
    p.add_argument("--preset", choices=sorted(PRESETS), help="named size")
    p.add_argument("--size", help="WIDTHxHEIGHT; default: the preset, else the body CSS, else 1080x1080")
    p.add_argument("--scale", type=float, default=1, help="pixel density, for example 2")
    p.add_argument("--brand", type=Path, help="brand-kit.md whose colours and fonts become CSS variables")
    p.add_argument("--slides", action="store_true", help="one PNG per element with class \"slide\"")
    p.add_argument("--pdf", action="store_true", help="print to PDF; page size comes from the size")
    a = p.parse_args()
    if not a.source.is_file():
        sys.exit(f"{a.source} not found")
    if a.slides and a.pdf:
        sys.exit("Use --slides or --pdf, not both.")
    html = a.source.read_text(encoding="utf-8")
    if a.size:
        if not re.fullmatch(r"\d+x\d+", a.size):
            sys.exit("--size must look like 1080x1080")
        w, h = map(int, a.size.split("x"))
    elif a.preset:
        w, h = PRESETS[a.preset]
    else:
        w, h = body_size(html) or (1080, 1080)
    if a.scale <= 0 or max(w, h) * a.scale > MAX_SIDE or min(w, h) < 1:
        sys.exit(f"Output would be {int(w * a.scale)}x{int(h * a.scale)}. Keep each side between 1 and {MAX_SIDE}px.")

    css = f"html,body{{width:{w}px;height:{h}px;margin:0}} :root{{--w:{w}px;--h:{h}px}}"
    if a.source.suffix.lower() == ".svg":
        css = ""
    if a.brand:
        if not a.brand.is_file():
            sys.exit(f"{a.brand} not found")
        css += kit_css(a.brand)
    browser = find_browser()
    shot = [f"--window-size={w},{h}", f"--force-device-scale-factor={a.scale}"]
    made = []
    temps = []

    def temp_copy(extra, tag):
        if a.source.suffix.lower() == ".svg" and not (css or extra):
            return a.source
        t = a.source.with_name(f".{a.source.stem}.{tag}.render{a.source.suffix}")
        t.write_text(inject(html, css + extra), encoding="utf-8")
        temps.append(t)
        return t

    try:
        if a.pdf:
            out = (a.output or a.source.with_suffix(".pdf")).resolve()
            extra = (f"@page{{size:{w}px {h}px;margin:0}} html,body{{height:auto}} "
                     f".slide{{width:{w}px;height:{h}px;break-after:page;page-break-after:always;overflow:hidden}} "
                     "*{-webkit-print-color-adjust:exact;print-color-adjust:exact}")
            run(browser, ["--no-pdf-header-footer", f"--print-to-pdf={out}"], temp_copy(extra, "pdf"), out)
            made.append(f"{out} ({w}x{h} pages)")
        elif a.slides:
            count = len(re.findall(r"class=\"[^\"]*\bslide\b[^\"]*\"", re.sub(r"<!--.*?-->", "", html, flags=re.S)))
            if not count:
                sys.exit("No element with class \"slide\" found.")
            folder = (a.output or a.source.parent).resolve()
            folder.mkdir(parents=True, exist_ok=True)
            for i in range(1, count + 1):
                out = folder / f"{a.source.stem}-{i:02d}.png"
                extra = f".slide{{display:none !important}} .slide:nth-of-type({i}){{display:flex !important}}"
                run(browser, shot + [f"--screenshot={out}"], temp_copy(extra, f"s{i}"), out)
                made.append(f"{out} ({int(w * a.scale)}x{int(h * a.scale)})")
        else:
            out = (a.output or a.source.with_suffix(".png")).resolve()
            run(browser, shot + [f"--screenshot={out}"], temp_copy("", "png"), out)
            made.append(f"{out} ({int(w * a.scale)}x{int(h * a.scale)})")
    finally:
        for t in temps:
            t.unlink(missing_ok=True)
    print("\n".join(made))


if __name__ == "__main__":
    main()
