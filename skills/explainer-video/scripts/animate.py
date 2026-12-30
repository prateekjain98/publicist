#!/usr/bin/env python3
"""Render an animated HTML page to an MP4, frame by frame, with a local Chrome and FFmpeg.

The page is never played in real time. Every CSS and Web Animations animation is paused,
then set to the time of each frame and photographed, so the result is identical on every run.

Examples:
  animate.py scene.html -o demo.mp4                    length from <meta name="duration">
  animate.py scene.html -o demo.mp4 --seconds 12 --fps 30 --size 1080x1080
  animate.py scene.html --still 4.5 -o frame.png        one frame, to check a moment
  animate.py scene.html --sheet 6 -o sheet.png          six evenly spaced frames side by side

Page contract:
  - <meta name="duration" content="12"> gives the length in seconds.
  - body is the exact frame size (default 1080x1080), overflow hidden.
  - Motion is CSS animations or element.animate(). Do not use setTimeout, setInterval or video.
  - Optional window.seek = (seconds) => {...} for anything CSS cannot do (typed text, counters).
"""
import argparse
import base64
import fcntl
import json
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
SEEK = """(async (t) => {
  if (!window.__anims) {
    await document.fonts.ready;
    window.__anims = document.getAnimations();
    window.__anims.forEach(a => a.pause());
  }
  window.__anims.forEach(a => { a.currentTime = t * 1000; });
  if (typeof window.seek === 'function') await window.seek(t);
  await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
  return window.__anims.length;
})(%s)"""


def find_browser():
    env = os.environ.get("CHROME_PATH")
    for c in ([env] if env else []) + CANDIDATES:
        path = c if os.path.isfile(c) else shutil.which(c)
        if path:
            return path
    sys.exit("No Chrome, Chromium or Edge found. Install one, or set CHROME_PATH to the browser binary.")


class Browser:
    """Chrome driven over --remote-debugging-pipe: JSON messages ended by a zero byte."""

    def __init__(self, width, height):
        to_r, to_w = os.pipe()
        from_r, from_w = os.pipe()
        hi_r = fcntl.fcntl(to_r, fcntl.F_DUPFD, 20)
        hi_w = fcntl.fcntl(from_w, fcntl.F_DUPFD, 20)
        self.profile = tempfile.mkdtemp(prefix="animate-")

        def wire():
            os.dup2(hi_r, 3)
            os.dup2(hi_w, 4)

        self.proc = subprocess.Popen(
            [find_browser(), "--headless=new", "--remote-debugging-pipe", "--no-first-run", "--hide-scrollbars",
             "--mute-audio", "--force-device-scale-factor=1", f"--window-size={width},{height}",
             f"--user-data-dir={self.profile}", "about:blank"],
            preexec_fn=wire, pass_fds=(3, 4), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        for fd in (to_r, from_w, hi_r, hi_w):
            os.close(fd)
        self.out, self.inp, self.buf, self.n, self.session = to_w, from_r, b"", 0, None

    def call(self, method, **params):
        self.n += 1
        msg = {"id": self.n, "method": method, "params": params}
        if self.session:
            msg["sessionId"] = self.session
        os.write(self.out, json.dumps(msg).encode() + b"\0")
        while True:
            reply = self.read()
            if reply.get("id") == self.n:
                if "error" in reply:
                    raise RuntimeError(f"{method}: {reply['error'].get('message')}")
                return reply.get("result", {})

    def read(self):
        while b"\0" not in self.buf:
            chunk = os.read(self.inp, 1 << 20)
            if not chunk:
                raise RuntimeError("The browser closed before the render finished.")
            self.buf += chunk
        raw, self.buf = self.buf.split(b"\0", 1)
        return json.loads(raw)

    def wait_for(self, method):
        while True:
            if self.read().get("method") == method:
                return

    def close(self):
        try:
            self.session = None
            self.call("Browser.close")
        except Exception:
            pass
        try:
            self.proc.wait(timeout=10)
        except subprocess.TimeoutExpired:
            self.proc.kill()
        shutil.rmtree(self.profile, ignore_errors=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("page")
    ap.add_argument("-o", "--output", required=True)
    ap.add_argument("--seconds", type=float)
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--size", default="1080x1080", help="WIDTHxHEIGHT, default 1080x1080")
    ap.add_argument("--still", type=float, help="write one PNG frame at this second")
    ap.add_argument("--sheet", type=int, help="write a contact sheet of this many frames")
    ap.add_argument("--audio", help="sound file to lay under the video")
    a = ap.parse_args()

    page = Path(a.page).resolve()
    if not page.is_file():
        sys.exit(f"No such page: {page}")
    w, h = (int(x) for x in a.size.lower().split("x"))
    seconds = a.seconds
    if seconds is None:
        m = re.search(r'<meta\s+name="duration"\s+content="([\d.]+)"', page.read_text(encoding="utf-8"))
        if not m:
            sys.exit('Give --seconds, or add <meta name="duration" content="12"> to the page.')
        seconds = float(m.group(1))
    if not 0 < seconds <= 180:
        sys.exit("Length must be between 0 and 180 seconds.")
    if not a.still and not shutil.which("ffmpeg"):
        sys.exit("FFmpeg is not installed. Install it, or use --still to render single frames.")

    b = Browser(w, h)
    try:
        target = b.call("Target.createTarget", url="about:blank")["targetId"]
        b.session = b.call("Target.attachToTarget", targetId=target, flatten=True)["sessionId"]
        b.call("Emulation.setDeviceMetricsOverride", width=w, height=h, deviceScaleFactor=1, mobile=False)
        b.call("Page.enable")
        b.call("Page.navigate", url=page.as_uri())
        b.wait_for("Page.loadEventFired")

        def frame(t):
            r = b.call("Runtime.evaluate", expression=SEEK % json.dumps(t), awaitPromise=True, returnByValue=True)
            if "exceptionDetails" in r:
                raise RuntimeError("The page threw an error: " + str(r["exceptionDetails"].get("text")))
            return base64.b64decode(b.call("Page.captureScreenshot", format="png")["data"])

        if a.still is not None:
            Path(a.output).write_bytes(frame(min(a.still, seconds)))
            print(f"Wrote {a.output} at {a.still}s")
            return
        if a.sheet:
            tmp = Path(tempfile.mkdtemp(prefix="sheet-"))
            times = [seconds * (i + 0.5) / a.sheet for i in range(a.sheet)]
            for i, t in enumerate(times):
                (tmp / f"{i:02d}.png").write_bytes(frame(t))
            cols = min(a.sheet, 3)
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(tmp / "%02d.png"), "-vf",
                            f"scale={w // 2}:-1,tile={cols}x{-(-a.sheet // cols)}", "-frames:v", "1", a.output], check=True)
            shutil.rmtree(tmp, ignore_errors=True)
            print(f"Wrote {a.output}: frames at " + ", ".join(f"{t:.1f}s" for t in times))
            return

        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(a.fps), "-c:v", "png", "-i", "-"]
        if a.audio:
            cmd += ["-i", a.audio, "-c:a", "aac", "-shortest"]
        cmd += ["-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-movflags", "+faststart", a.output]
        enc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        total = round(seconds * a.fps)
        for i in range(total):
            enc.stdin.write(frame(i / a.fps))
        enc.stdin.close()
        if enc.wait() != 0:
            sys.exit("FFmpeg failed to encode the video.")
        print(f"Wrote {a.output}: {total} frames, {seconds:g}s at {a.fps} fps, {w}x{h}")
    finally:
        b.close()


if __name__ == "__main__":
    main()
