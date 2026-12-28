#!/usr/bin/env python3
"""Create and check a hand-over packet: everything the account owner needs to publish one post by hand.

  handoff.py new <persona> <platform> <slug>     creates personas/<persona>/content/<date>-<slug>/post.md
  handoff.py check <packet folder>               stops the hand-over if anything is missing

The packet never publishes anything. It is a folder of files for a person to read and post.
"""
import argparse
import datetime
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PLATFORMS = ["x", "linkedin", "instagram", "facebook", "threads", "tiktok", "youtube", "youtube-shorts", "reddit",
             "pinterest", "bluesky", "mastodon", "whatsapp-channel", "telegram", "newsletter", "medium",
             "google-business-profile"]
ORIGINS = {"own": "the owner's photo, screenshot or recording",
           "rendered": "made from HTML or SVG by this repo",
           "stock": "licensed stock; name the source in Notes",
           "generated": "made by an image or video model, not photorealistic",
           "generated-realistic": "made by a model and could pass as a real photo or recording"}
MEDIA_LIMITS = {"x", "instagram", "threads", "pinterest", "youtube-shorts"}
TEMPLATE = """---
persona: {persona}
platform: {platform}
date: {date}
claim_check:
publish_by:
route: manual
ai_label: no
---

## Post

(the final text, exactly as it should be published)

## Media

| File | Alt text | Origin |
|---|---|---|

## Notes

(first comment, link to add, stock source, anything the owner should know)
"""


def parse(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not m:
        sys.exit(f"{path}: no frontmatter block")
    meta = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    sections = {}
    for part in re.split(r"^## ", m.group(2), flags=re.M)[1:]:
        title, _, body = part.partition("\n")
        sections[title.strip().lower()] = body.strip()
    return meta, sections


def media_rows(table):
    rows = []
    for line in table.splitlines():
        cells = [c.strip().strip("`").strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 3 and cells[0] and cells[0].lower() != "file" and not set(cells[0]) <= {"-", ":"}:
            rows.append(cells[:3])
    return rows


def check(folder):
    post = folder / "post.md"
    if not post.is_file():
        sys.exit(f"{post} not found")
    meta, sec = parse(post)
    problems, notes = [], []
    for key in ("persona", "platform", "date", "route", "ai_label"):
        if not meta.get(key):
            problems.append(f"frontmatter '{key}' is empty")
    platform = meta.get("platform", "")
    if platform and platform not in PLATFORMS:
        problems.append(f"unknown platform '{platform}'; use one of: {', '.join(PLATFORMS)}")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", meta.get("claim_check", "")):
        problems.append("claim_check must hold the date the claim-check skill passed this draft")
    publish_by = meta.get("publish_by", "")
    if publish_by:
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", publish_by):
            problems.append("publish_by must be a date like 2026-12-31")
        elif publish_by < datetime.date.today().isoformat():
            problems.append(f"the claim check expired on {publish_by}; the text needs a new check")
    route = meta.get("route", "")
    if route and route != "manual" and not route.startswith("draft:"):
        problems.append("route must be 'manual' or 'draft:<tool>' (for example draft:buffer)")
    text = sec.get("post", "")
    if not text or text.startswith("(the final text"):
        problems.append("the Post section is empty")
    if re.search(r"\b(TODO|TBD|lorem ipsum)\b|\[[A-Z ]{3,}\]", text):
        problems.append("the post still contains a placeholder")
    realistic = False
    for name, alt, origin in media_rows(sec.get("media", "")):
        f = folder / name
        if not f.is_file():
            problems.append(f"media file missing: {name}")
            continue
        if len(alt) < 10:
            problems.append(f"{name}: write alt text that says what the image or video shows")
        elif len(alt) > 1000:
            problems.append(f"{name}: alt text is over 1,000 characters")
        if origin not in ORIGINS:
            problems.append(f"{name}: origin must be one of: {', '.join(ORIGINS)}")
        realistic |= origin == "generated-realistic"
        if origin == "stock" and len(sec.get("notes", "")) < 10:
            problems.append(f"{name}: name the stock source and licence in Notes")
        if platform in MEDIA_LIMITS and f.suffix.lower() in {".png", ".jpg", ".jpeg", ".gif", ".webp", ".mp4", ".mov"}:
            is_video = f.suffix.lower() in {".mp4", ".mov"}
            if is_video and platform not in {"threads", "youtube-shorts"}:
                continue
            if not is_video and platform == "youtube-shorts":
                continue
            r = subprocess.run([sys.executable, str(ROOT / "skills/post-image/scripts/check_media.py"),
                                str(f), "--platform", platform], capture_output=True, text=True)
            for line in r.stdout.splitlines():
                if line.startswith("FAIL"):
                    problems.append(f"{name}: {line[4:].strip()}")
            if r.returncode not in (0, 1):
                notes.append(f"{name}: could not be measured ({(r.stderr or r.stdout).strip()[-120:]})")
    if realistic and meta.get("ai_label") != "yes":
        problems.append("a realistic generated file is listed, so ai_label must be 'yes' "
                        "and the owner must switch on the platform's AI label")
    for p in problems:
        print(f"FAIL  {p}")
    for n in notes:
        print(f"note  {n}")
    if problems:
        print(f"{len(problems)} problem(s). Not ready to hand over.")
        return 1
    how = "post it by hand in the app" if route == "manual" else f"review the draft in {route[6:]} and publish it there"
    print(f"Ready. {meta['persona']} on {platform}: {len(text.split())} words, "
          f"{len(media_rows(sec.get('media', '')))} media file(s). The owner should {how}.")
    if publish_by:
        print(f"Publish by {publish_by}; after that the claim check no longer holds.")
    if meta.get("ai_label") == "yes":
        print("Remind the owner to switch on the platform's AI label when posting.")
    return 0


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    n = sub.add_parser("new")
    n.add_argument("persona")
    n.add_argument("platform", choices=PLATFORMS)
    n.add_argument("slug")
    c = sub.add_parser("check")
    c.add_argument("folder", type=Path)
    a = p.parse_args()
    if a.cmd == "check":
        sys.exit(check(a.folder))
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", a.slug):
        sys.exit("slug must be lowercase letters, digits and hyphens")
    persona_dir = ROOT / "personas" / a.persona
    if not persona_dir.is_dir():
        sys.exit(f"{persona_dir} not found. Create the persona first.")
    today = datetime.date.today().isoformat()
    folder = persona_dir / "content" / f"{today}-{a.slug}"
    if folder.exists():
        sys.exit(f"{folder} already exists")
    folder.mkdir(parents=True)
    (folder / "post.md").write_text(TEMPLATE.format(persona=a.persona, platform=a.platform, date=today), encoding="utf-8")
    print(folder / "post.md")


if __name__ == "__main__":
    main()
