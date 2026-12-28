---
name: video-edit
description: "Cut the account owner's own footage into a short vertical, square or landscape video with captions, by editing the transcript. Use for talking-head clips, screen recordings, podcast or talk clips, and turning a long video into shorts."
---

# Video edit

**Read first:** `strategy/_core-principles.md`, `strategy/_platform-rules.md`, and in `personas/<name>/strategy/active/`: `_persona.md`, `facts.md` and `brand-kit.md`.

Real footage of the person beats generated video on trust and costs nothing. This skill edits by reading the transcript; you never need to watch the video.

## Needs

FFmpeg (`ffmpeg` and `ffprobe`) installed. The scripts stop with instructions if it is missing.

## Rules

- Only footage the person owns or has rights to. Never remove another platform's watermark.
- Cut for clarity, never to change what someone said. Do not splice words into a sentence the person did not say.
- Captions are always on.
- One native cut per platform. No batch of near-identical clips from a template; platforms demote mass-produced video.
- Music only from sources listed in `brand-kit.md`.

## Steps

1. **Get a transcript with word timings** as JSON: a list of `{"word", "start", "end"}` in seconds. The person can export one from their recorder or a transcription tool. If they have none, ask which transcription tool they use; do not upload their footage to a service they have not chosen.
2. **Read the transcript and choose what to keep.** Find the one point. Keep the sentence that states it first. Remove restarts, filler and tangents. Show the person the kept text and the planned length, and wait for a yes.
3. **Write `edl.json`** next to the source:
   ```json
   {"source": "raw.mp4", "format": "vertical", "fit": "crop", "loudness": true,
    "captions": "captions.srt",
    "segments": [{"start": 12.4, "end": 31.0}, {"start": 45.2, "end": 58.9}]}
   ```
   Cut on word boundaries with about 0.1s of room. `fit: crop` fills the frame; `fit: blur` keeps the whole picture over a blurred copy, which suits screen recordings.
4. **Make captions that follow the cut:**
   ```bash
   python3 skills/video-edit/scripts/captions.py words.json --edl edl.json -o captions.srt
   ```
   Read the SRT and fix names and terms.
5. **Render:**
   ```bash
   python3 skills/video-edit/scripts/video_cut.py edl.json -o out.mp4
   ```
   Use `--plan` to print the FFmpeg command without running it. If the script says captions were not burned in, this FFmpeg build lacks the `subtitles` filter: give the person the SRT to upload as a caption file.
6. **Check:**
   ```bash
   python3 skills/post-image/scripts/check_media.py out.mp4 --platform youtube-shorts
   ```
7. Hand over with `publish-handoff`, with a title, description and the caption file.

Details on sizes, safe areas and limits: `skills/video-edit/references/video-specs.md`.
