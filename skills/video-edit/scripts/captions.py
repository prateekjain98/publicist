#!/usr/bin/env python3
"""Turn a word-level transcript into an SRT caption file, optionally re-timed to an edit list.

  captions.py words.json -o captions.srt
  captions.py words.json --edl edl.json -o captions.srt      times follow the cut video

words.json is a list of {"word": "Hello", "start": 0.42, "end": 0.71} (seconds in the source video).
Words outside every kept segment are dropped. Captions never run across a cut.
"""
import argparse
import json
import sys
from pathlib import Path


def stamp(t):
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def load_words(path):
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        sys.exit(f"{path} is not valid JSON: {e}")
    if isinstance(data, dict):
        data = data.get("words", [])
    words = []
    for i, w in enumerate(data, 1):
        try:
            text = str(w["word"]).strip()
            start, end = float(w["start"]), float(w["end"])
        except (KeyError, TypeError, ValueError):
            sys.exit(f"word {i} needs 'word', 'start' and 'end'")
        if text and end >= start:
            words.append((text, start, end))
    if not words:
        sys.exit("No words found.")
    return sorted(words, key=lambda w: w[1])


def retime(words, segments):
    """Map source times onto the cut timeline; tag each word with its segment."""
    out, offset = [], 0.0
    for si, seg in enumerate(segments):
        a, b = float(seg["start"]), float(seg["end"])
        for text, s, e in words:
            mid = (s + e) / 2
            if a <= mid < b:
                out.append((text, max(s, a) - a + offset, min(e, b) - a + offset, si))
        offset += b - a
    return out


def group(words, max_chars, max_seconds, gap):
    cues, cur = [], []
    for w in words:
        if cur:
            length = len(" ".join(x[0] for x in cur)) + 1 + len(w[0])
            too_long = length > max_chars or w[2] - cur[0][1] > max_seconds
            pause = w[1] - cur[-1][2] > gap
            cut = w[3] != cur[-1][3]
            ended = cur[-1][0][-1] in ".?!"
            if too_long or pause or cut or ended:
                cues.append(cur)
                cur = []
        cur.append(w)
    if cur:
        cues.append(cur)
    return cues


def two_lines(text, max_chars):
    if len(text) <= max_chars // 2:
        return text
    words = text.split()
    best, best_diff = text, None
    for i in range(1, len(words)):
        a, b = " ".join(words[:i]), " ".join(words[i:])
        diff = abs(len(a) - len(b))
        if best_diff is None or diff < best_diff:
            best, best_diff = f"{a}\n{b}", diff
    return best


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("words", type=Path)
    p.add_argument("--edl", type=Path, help="edit list used by video_cut.py")
    p.add_argument("-o", "--output", type=Path)
    p.add_argument("--max-chars", type=int, default=56, help="per caption, split over two lines")
    p.add_argument("--max-seconds", type=float, default=4.0)
    p.add_argument("--gap", type=float, default=0.6, help="a pause this long starts a new caption")
    a = p.parse_args()
    if not a.words.is_file():
        sys.exit(f"{a.words} not found")
    words = load_words(a.words)
    if a.edl:
        if not a.edl.is_file():
            sys.exit(f"{a.edl} not found")
        segments = json.loads(a.edl.read_text(encoding="utf-8")).get("segments", [])
        if not segments:
            sys.exit(f"{a.edl} has no segments")
        timed = retime(words, segments)
        if not timed:
            sys.exit("No words fall inside the kept segments.")
    else:
        timed = [(t, s, e, 0) for t, s, e in words]
    cues = group(timed, a.max_chars, a.max_seconds, a.gap)
    lines = []
    for i, cue in enumerate(cues, 1):
        start, end = cue[0][1], max(cue[-1][2], cue[0][1] + 0.3)
        if i < len(cues):
            end = min(end, cues[i][0][1])
        text = two_lines(" ".join(w[0] for w in cue), a.max_chars)
        lines.append(f"{i}\n{stamp(start)} --> {stamp(end)}\n{text}\n")
    out = a.output or a.words.with_suffix(".srt")
    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"{out} ({len(cues)} captions, {len(timed)} of {len(words)} words kept)")


if __name__ == "__main__":
    main()
