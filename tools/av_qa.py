"""Pre-release audio/visual QA of a rendered video: catches the defect classes Gemini found in Uno Ep1/Ep2 (2026-12-15).

Checks (FAIL = fix before upload, WARN = look at it):
  TTSCAPS  FAIL  all-caps everyday word in the spoken English text (HIGH, LOW, ON...): the TTS spells it letter by letter
                  or garbles it (Uno Ep1 06:03 "I-H-I-E-H"). Write it lowercase in "text" (keep caps only in on-screen text).
  ACRONYM  WARN  other all-caps tokens in spoken text (USB, LED, SG90): fine if spelled on purpose; listen once.
  EDGE     FAIL  a coloured label/pill touches the frame edge on a dark 2D/IDE frame (Uno Ep1 02:20 "BOLD = CONNECT").
  SILENCE  WARN  audio gap > 1.5 s. Thinking pauses are wanted (lesson_lint QUESTION) but must not be dead air:
                  put a soft tick or a low music bed under them.
  FREEZE   WARN  picture static > 6 s.
It does NOT see overlaps between labels, hidden parts or off-screen demo payoffs: those stay on the human/Gemini checklist
(video/PRODUCTION_GUIDELINES.md section 14).

Usage: python tools/av_qa.py <video.mp4> [script.json] [--shots=<dir>]   (--shots saves every EDGE frame as png)
"""
import json
import re
import subprocess
import sys

import numpy as np

EVERYDAY = {"HIGH", "LOW", "ON", "OFF", "INPUT", "OUTPUT", "OK", "AND", "OR", "NOT", "TRUE", "FALSE", "PULLUP", "DONE",
            "READ", "WRITE", "UP", "DOWN", "START", "STOP", "OPEN", "CLOSE", "RESULT", "STEP", "NEXT", "FAST", "SLOW"}


def mmss(t):
    return f"{int(t // 60):02d}:{t % 60:04.1f}"


def tts_caps(script):
    d = json.load(open(script, encoding="utf-8"))
    out = []
    for s in d.get("segments", []):
        for w in sorted(set(re.findall(r"\b[A-Z][A-Z0-9]+\b", s.get("text", "")))):
            out.append(("FAIL" if w in EVERYDAY else "WARN", "TTSCAPS" if w in EVERYDAY else "ACRONYM", f"{s['id']}: {w}"))
    return out


def ff_events(video):
    log = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", video, "-af", "silencedetect=noise=-35dB:d=1.5",
                          "-vf", "scale=320:-1,freezedetect=n=0.003:d=6", "-f", "null", "-"],
                         capture_output=True, text=True, errors="replace").stderr
    out = []
    for a, b in re.findall(r"silence_start: ([\d.]+).*?silence_duration: ([\d.]+)", log, re.S):
        out.append(("WARN", "SILENCE", f"{mmss(float(a))} {float(b):.1f} s"))
    for a, b in re.findall(r"freeze_start: ([\d.]+).*?freeze_duration: ([\d.]+)", log, re.S):
        out.append(("WARN", "FREEZE", f"{mmss(float(a))} {float(b):.1f} s"))
    return out


def edges(video, fps=2, shots=None):
    """Saturated, bright pixels in the outer 3 px of dark frames = a label running off the frame."""
    dims = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                                    "-of", "csv=p=0", video], text=True).strip().split(",")
    vertical = int(dims[1]) > int(dims[0])
    W, H = (360, 640) if vertical else (640, 360)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", video, "-vf", f"fps={fps},scale={W}:{H}", "-f", "rawvideo",
                          "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    out, last, i = [], -9.0, 0
    while True:
        buf = p.stdout.read(W * H * 3)
        if len(buf) < W * H * 3:
            break
        t, i = i / fps, i + 1
        f = np.frombuffer(buf, np.uint8).reshape(H, W, 3).astype(np.int16)
        if f.mean() > 70:  # bright 3D frames: props may legitimately leave the frame
            continue
        mx, mn = f.max(2), f.min(2)
        pill = (mx > 170) & (mx - mn > 90) & (f[..., 2] < mx)  # orange/green/red pills; blue = IDE buttons, skipped
        sides = [("right", pill[:, -3:].any(1)), ("left", pill[:, :3].any(1)), ("bottom", pill[-3:].any(0))]
        if not vertical:  # Shorts: the top edge holds our progress bar on purpose
            sides.append(("top", pill[:3].any(0)))
        for name, strip in sides:
            run = np.diff(np.flatnonzero(np.diff(np.r_[0, strip.astype(np.int8), 0])))[::2]
            if run.size and run.max() >= 12 and t - last > 1.5:
                out.append(("FAIL", "EDGE", f"{mmss(t)} {name} edge ({run.max()} px)"))
                last = t
                if shots:
                    from PIL import Image
                    Image.fromarray(f.astype(np.uint8)).save(f"{shots}/edge_{int(t * 10):05d}.png")
    p.wait()
    return out


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--shots=")]
    shots = next((a[8:] for a in sys.argv[1:] if a.startswith("--shots=")), None)
    video, script = args[0], (args[1] if len(args) > 1 else None)
    res = (tts_caps(script) if script else []) + edges(video, shots=shots) + ff_events(video)
    for lvl, kind, msg in sorted(res, key=lambda r: (r[0] != "FAIL", r[1])):
        print(f"{lvl:4} {kind:8} {msg}")
    fails = sum(r[0] == "FAIL" for r in res)
    print(f"-- {fails} FAIL, {len(res) - fails} WARN")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
