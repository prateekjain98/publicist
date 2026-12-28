#!/usr/bin/env python3
"""Cut and reframe a video from an edit list, using FFmpeg.

  video_cut.py edl.json -o out.mp4            render
  video_cut.py edl.json --plan                print the FFmpeg command and stop

edl.json:
  {
    "source": "raw.mp4",
    "format": "vertical",            vertical 1080x1920 | square 1080x1080 | landscape 1920x1080 | source
    "fit": "blur",                   crop (fill the frame) | blur (whole picture over a blurred copy)
    "segments": [{"start": 12.4, "end": 31.0}, {"start": 45.2, "end": 58.9}],
    "captions": "captions.srt",      optional; burned in when this FFmpeg build can, else left as a sidecar
    "loudness": true                 optional; one-pass loudness normalisation to -14 LUFS
  }
Paths are relative to the edl file. The source file is never changed.
"""
import argparse
import json
import shlex
import shutil
import subprocess
import sys
from pathlib import Path

FORMATS = {"vertical": (1080, 1920), "square": (1080, 1080), "landscape": (1920, 1080)}


def need(tool):
    if not shutil.which(tool):
        sys.exit(f"{tool} not found. Install FFmpeg (for example: brew install ffmpeg) and run again.")


def probe(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height:format=duration",
                        "-of", "json", str(path)], capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"ffprobe could not read {path}: {r.stderr.strip()[-300:]}")
    d = json.loads(r.stdout)
    video = next((s for s in d["streams"] if s["codec_type"] == "video"), None)
    if not video:
        sys.exit(f"{path} has no video stream")
    return dict(w=video["width"], h=video["height"], duration=float(d["format"]["duration"]),
                audio=any(s["codec_type"] == "audio" for s in d["streams"]))


def has_filter(name):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-filters"], capture_output=True, text=True)
    return any(line.split()[1:2] == [name] for line in r.stdout.splitlines() if len(line.split()) > 2)


def load(path):
    try:
        edl = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        sys.exit(f"{path} is not valid JSON: {e}")
    for key in ("source", "segments"):
        if key not in edl:
            sys.exit(f"{path}: missing '{key}'")
    edl.setdefault("format", "vertical")
    edl.setdefault("fit", "crop")
    if edl["format"] not in list(FORMATS) + ["source"]:
        sys.exit(f"format must be one of: {', '.join(FORMATS)}, source")
    if edl["fit"] not in ("crop", "blur"):
        sys.exit("fit must be crop or blur")
    return edl


def build(edl, base, out, burn):
    src = (base / edl["source"]).resolve()
    if not src.is_file():
        sys.exit(f"{src} not found")
    info = probe(src)
    segs = edl["segments"]
    if not segs:
        sys.exit("segments is empty")
    last = -1.0
    for i, s in enumerate(segs, 1):
        try:
            a, b = float(s["start"]), float(s["end"])
        except (KeyError, TypeError, ValueError):
            sys.exit(f"segment {i} needs numeric start and end")
        if not 0 <= a < b <= info["duration"] + 0.05:
            sys.exit(f"segment {i} ({a}-{b}) is outside the source (0-{info['duration']:.2f}s) or reversed")
        if a < last:
            sys.exit(f"segment {i} starts before the previous one ends; keep segments in order")
        last = b
    parts = []
    for i, s in enumerate(segs):
        parts.append(f"[0:v]trim=start={s['start']}:end={s['end']},setpts=PTS-STARTPTS[v{i}]")
        if info["audio"]:
            parts.append(f"[0:a]atrim=start={s['start']}:end={s['end']},asetpts=PTS-STARTPTS[a{i}]")
    n = len(segs)
    parts.append("".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[vc]")
    if info["audio"]:
        parts.append("".join(f"[a{i}]" for i in range(n)) + f"concat=n={n}:v=0:a=1[ac]")
    vlabel = "vc"
    if edl["format"] != "source":
        w, h = FORMATS[edl["format"]]
        if edl["fit"] == "crop":
            parts.append(f"[vc]scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},setsar=1[vf]")
        else:
            parts.append(f"[vc]split[b0][f0];[b0]scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},"
                         f"boxblur=24:4[bg];[f0]scale={w}:{h}:force_original_aspect_ratio=decrease[fg];"
                         f"[bg][fg]overlay=(W-w)/2:(H-h)/2,setsar=1[vf]")
        vlabel = "vf"
    notes = []
    caps = edl.get("captions")
    if caps:
        cap_path = (base / caps).resolve()
        if not cap_path.is_file():
            sys.exit(f"{cap_path} not found")
        if burn:
            esc = str(cap_path).replace("\\", "\\\\").replace(":", "\\:").replace("'", "\\'")
            style = "FontSize=13,Outline=2,Shadow=0,MarginV=70,Alignment=2"
            parts.append(f"[{vlabel}]subtitles='{esc}':force_style='{style}'[vs]")
            vlabel = "vs"
        else:
            notes.append(f"This FFmpeg build has no 'subtitles' filter, so captions were not burned in. "
                         f"Upload {cap_path.name} as a caption file, or install an FFmpeg build with libass.")
    alabel = None
    if info["audio"]:
        alabel = "ac"
        if edl.get("loudness"):
            parts.append("[ac]loudnorm=I=-14:TP=-1.5:LRA=11[al]")
            alabel = "al"
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(src),
           "-filter_complex", ";".join(parts), "-map", f"[{vlabel}]"]
    if alabel:
        cmd += ["-map", f"[{alabel}]", "-c:a", "aac", "-b:a", "160k", "-ar", "48000"]
    cmd += ["-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-r", "30",
            "-movflags", "+faststart", str(out)]
    return cmd, notes, sum(float(s["end"]) - float(s["start"]) for s in segs)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("edl", type=Path)
    p.add_argument("-o", "--output", type=Path, help="default: the edl path with .mp4")
    p.add_argument("--plan", action="store_true", help="print the FFmpeg command and stop")
    a = p.parse_args()
    if not a.edl.is_file():
        sys.exit(f"{a.edl} not found")
    need("ffmpeg")
    need("ffprobe")
    edl = load(a.edl)
    out = (a.output or a.edl.with_suffix(".mp4")).resolve()
    if out == (a.edl.parent / edl["source"]).resolve():
        sys.exit("The output would overwrite the source. Choose another output path.")
    cmd, notes, total = build(edl, a.edl.parent, out, has_filter("subtitles"))
    if a.plan:
        print(shlex.join(cmd))
    else:
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode != 0 or not out.is_file():
            sys.exit(f"FFmpeg failed:\n{r.stderr.strip()[-1200:]}")
        info = probe(out)
        print(f"{out} ({info['w']}x{info['h']}, {info['duration']:.1f}s from {len(edl['segments'])} segment(s), planned {total:.1f}s)")
    for n in notes:
        print(f"Note: {n}")


if __name__ == "__main__":
    main()
