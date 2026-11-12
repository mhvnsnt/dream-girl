#!/usr/bin/env python3
"""Render CUT 101 v3: unique exposures only, reused for holds, piped to 1920x1080 mp4."""
from __future__ import annotations
import json, subprocess, sys, time
from pathlib import Path
import bpy

def _args():
    argv = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    out = {"start": 1, "end": 480, "width": 1920, "height": 1080, "fps": 24,
           "out": "", "exposures": ""}
    i = 0
    while i < len(argv):
        k = argv[i].lstrip("-")
        if k in out and i + 1 < len(argv):
            val = argv[i + 1]
            out[k] = int(val) if k not in ("out", "exposures") else val
            i += 2
        else:
            i += 1
    return out

a = _args()
scene = bpy.context.scene
scene.render.resolution_x = int(a["width"])
scene.render.resolution_y = int(a["height"])
scene.render.resolution_percentage = 100
scene.render.fps = int(a["fps"])
scene.frame_start = int(a["start"])
scene.frame_end = int(a["end"])
scene.render.image_settings.file_format = "JPEG"
scene.render.image_settings.quality = 92
scene.eevee.taa_render_samples = 2
if hasattr(scene.eevee, "use_shadows"):
    scene.eevee.use_shadows = False

tmp = Path("/tmp/_cut101_v3_pipe.jpg")
scene.render.filepath = str(tmp.with_suffix(""))
silent = Path(a["out"])
silent.parent.mkdir(parents=True, exist_ok=True)
if silent.exists():
    silent.unlink()

exp_path = Path(a["exposures"]) if a["exposures"] else silent.parent / "exposures.json"
unique = set()
if exp_path.exists():
    data = json.loads(exp_path.read_text())
    unique = set(int(x) for x in data.get("unique", []))
if not unique:
    unique = set(range(int(a["start"]), int(a["end"]) + 1, 2))
    unique.add(int(a["start"]))
    unique.add(int(a["end"]))

cmd = [
    "/usr/bin/ffmpeg", "-y",
    "-f", "image2pipe", "-framerate", str(a["fps"]), "-vcodec", "mjpeg", "-i", "-",
    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "veryfast",
    "-movflags", "+faststart", str(silent),
]
proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
t0 = time.time()
n = 0
start, end = int(a["start"]), int(a["end"])
last_bytes = None
last_unique = None
try:
    for fr in range(start, end + 1):
        is_unique = fr in unique or last_bytes is None
        if is_unique:
            scene.frame_set(fr)
            bpy.ops.render.render(write_still=True)
            frame_path = tmp if tmp.exists() else Path(str(tmp) + ".jpg")
            if not frame_path.exists():
                hits = sorted(Path("/tmp").glob("_cut101_v3_pipe*"), key=lambda p: p.stat().st_mtime, reverse=True)
                frame_path = hits[0] if hits else None
            if frame_path is None or not frame_path.exists():
                raise FileNotFoundError(f"no still for frame {fr}")
            last_bytes = frame_path.read_bytes()
            last_unique = fr
        proc.stdin.write(last_bytes)
        n += 1
        if n <= 3 or fr % 24 == 0 or fr == end:
            elapsed = time.time() - t0
            remain = (elapsed / n) * (end - start + 1 - n)
            print(f"PROGRESS frame={fr} unique={last_unique} done={n}/{end-start+1}  {elapsed/n:.2f}s/f  eta={remain:.0f}s", flush=True)
    proc.stdin.close()
    stdout, stderr = proc.communicate(timeout=180)
except Exception:
    try:
        proc.kill()
    except Exception:
        pass
    raise
print("FFMPEG_RC", proc.returncode, flush=True)
if proc.returncode != 0:
    raise SystemExit((stderr or b"").decode("utf-8", "replace")[-4000:])
print("RENDER_DONE", silent, silent.stat().st_size if silent.exists() else 0, flush=True)
