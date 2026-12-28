#!/usr/bin/env python3
"""Check an image or video file against a platform's published limits.

  check_media.py image.png --platform instagram
  check_media.py clip.mp4 --platform youtube-shorts

Limits marked "official" were read on the platform's own page in December 2026.
Others are convention and only produce a note. Video needs ffprobe (part of FFmpeg).
"""
import argparse
import json
import shutil
import struct
import subprocess
import sys
from pathlib import Path

MB = 1024 * 1024
# max_mb, formats, ratio range (width/height), source
IMAGE = {
    "x": dict(max_mb=5, formats={"png", "jpeg", "gif", "webp"}, src="official"),
    "linkedin": dict(max_mb=None, formats={"png", "jpeg", "gif"}, src="convention"),
    "instagram": dict(max_mb=8, formats={"jpeg", "png"}, ratio=(0.8, 1.91), width=(320, 1440), src="official (API)",
                      note={"png": "Instagram's API accepts JPEG only. PNG is fine when posting by hand in the app."}),
    "threads": dict(max_mb=8, formats={"jpeg", "png"}, src="official (API)"),
    "facebook": dict(max_mb=None, formats={"png", "jpeg"}, src="convention"),
    "pinterest": dict(max_mb=None, formats={"png", "jpeg"}, ratio=(0.6, 0.72), src="official (2:3 recommended)"),
    "youtube-thumb": dict(max_mb=50, formats={"png", "jpeg"}, ratio=(1.7, 1.8), width=(640, 3840), src="official"),
}
VIDEO = {
    "youtube-shorts": dict(max_s=180, ratio=(0.5, 1.01), src="official: up to 3 minutes, square or vertical"),
    "threads": dict(max_s=300, max_mb=1024, src="official (API)"),
    "vertical": dict(ratio=(0.55, 0.57), src="convention: 1080x1920 master"),
}


def image_info(path):
    data = path.read_bytes()[:65536 * 4]
    if data[:8] == b"\x89PNG\r\n\x1a\n":
        w, h = struct.unpack(">II", data[16:24])
        return "png", w, h
    if data[:6] in (b"GIF87a", b"GIF89a"):
        w, h = struct.unpack("<HH", data[6:10])
        return "gif", w, h
    if data[:4] == b"RIFF" and data[8:12] == b"WEBP":
        return "webp", None, None
    if data[:2] == b"\xff\xd8":
        i = 2
        while i + 9 < len(data):
            if data[i] != 0xFF:
                i += 1
                continue
            marker = data[i + 1]
            if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
                h, w = struct.unpack(">HH", data[i + 5:i + 9])
                return "jpeg", w, h
            i += 2 + struct.unpack(">H", data[i + 2:i + 4])[0]
        return "jpeg", None, None
    return None, None, None


def video_info(path):
    if not shutil.which("ffprobe"):
        sys.exit("ffprobe not found. Install FFmpeg to check video files.")
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                        "stream=width,height,codec_name:format=duration", "-of", "json", str(path)],
                       capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"ffprobe could not read {path}: {r.stderr.strip()[-300:]}")
    d = json.loads(r.stdout)
    s = d["streams"][0]
    return s.get("codec_name"), s["width"], s["height"], float(d["format"]["duration"])


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("file", type=Path)
    p.add_argument("--platform", required=True, choices=sorted(set(IMAGE) | set(VIDEO)))
    a = p.parse_args()
    if not a.file.is_file():
        sys.exit(f"{a.file} not found")
    size_mb = a.file.stat().st_size / MB
    problems = []
    is_video = a.file.suffix.lower() in {".mp4", ".mov", ".m4v", ".webm"}
    if is_video:
        rule = VIDEO.get(a.platform)
        if not rule:
            sys.exit(f"No video limits recorded for {a.platform}. Check the platform's help page.")
        codec, w, h, dur = video_info(a.file)
        print(f"{a.file.name}: {codec}, {w}x{h}, {dur:.1f}s, {size_mb:.1f} MB")
        if rule.get("max_s") and dur > rule["max_s"]:
            problems.append(f"{dur:.0f}s is longer than {rule['max_s']}s")
    else:
        rule = IMAGE.get(a.platform)
        if not rule:
            sys.exit(f"No image limits recorded for {a.platform}. Check the platform's help page.")
        fmt, w, h = image_info(a.file)
        if not fmt:
            sys.exit(f"{a.file} is not a PNG, JPEG, GIF or WebP image")
        print(f"{a.file.name}: {fmt}, {w}x{h}, {size_mb:.2f} MB" if w else f"{a.file.name}: {fmt}, {size_mb:.2f} MB")
        if fmt not in rule["formats"]:
            problems.append(f"{fmt} is not accepted; use {', '.join(sorted(rule['formats']))}")
        lo_hi = rule.get("width")
        if w and lo_hi and not lo_hi[0] <= w <= lo_hi[1]:
            problems.append(f"width {w}px is outside {lo_hi[0]}-{lo_hi[1]}px")
    if rule.get("max_mb") and size_mb > rule["max_mb"]:
        problems.append(f"{size_mb:.1f} MB is over the {rule['max_mb']} MB limit")
    if w and h and rule.get("ratio"):
        ratio = w / h
        lo, hi = rule["ratio"]
        if not lo <= ratio <= hi:
            problems.append(f"aspect ratio {ratio:.2f} is outside {lo}-{hi}")
    print(f"Rule source for {a.platform}: {rule['src']}")
    if not is_video and rule.get("note", {}).get(fmt):
        print(f"note  {rule['note'][fmt]}")
    for pr in problems:
        print(f"FAIL  {pr}")
    print("Fits." if not problems else f"{len(problems)} problem(s).")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
