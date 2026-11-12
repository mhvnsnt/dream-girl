"""Blender-side: render frames to one temp JPEG and pipe to ffmpeg H.264. No PNG sequence."""
from __future__ import annotations
import subprocess, sys, time
from pathlib import Path
import bpy

def _args():
    argv = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    out = {"start": 1, "end": 480, "width": 1280, "height": 720, "fps": 24, "out": "/tmp/out.mp4"}
    i = 0
    while i < len(argv):
        k = argv[i].lstrip("-")
        if k in out and i + 1 < len(argv):
            val = argv[i + 1]
            out[k] = int(val) if k != "out" else val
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
scene.render.image_settings.quality = 95
scene.render.use_file_extension = True
tmp = Path("/tmp/_cut_pipe_frame.jpg")
scene.render.filepath = str(tmp.with_suffix(""))
silent = Path(a["out"])
silent.parent.mkdir(parents=True, exist_ok=True)
if silent.exists():
    silent.unlink()

ffmpeg = "/usr/bin/ffmpeg"
cmd = [
    ffmpeg, "-y",
    "-f", "image2pipe", "-framerate", str(a["fps"]), "-vcodec", "mjpeg", "-i", "-",
    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "veryfast",
    "-movflags", "+faststart", str(silent),
]
proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
t0 = time.time()
n = 0
start, end = int(a["start"]), int(a["end"])
try:
    for fr in range(start, end + 1):
        scene.frame_set(fr)
        bpy.ops.render.render(write_still=True)
        frame_path = tmp if tmp.exists() else Path(str(tmp) + ".jpg")
        if not frame_path.exists():
            hits = sorted(Path("/tmp").glob("_cut_pipe_frame*"), key=lambda p: p.stat().st_mtime, reverse=True)
            frame_path = hits[0] if hits else None
        if frame_path is None or not frame_path.exists():
            raise FileNotFoundError(f"no still for frame {fr}")
        proc.stdin.write(frame_path.read_bytes())
        n += 1
        if n <= 3 or fr % 24 == 0 or fr == end:
            elapsed = time.time() - t0
            remain = (elapsed / n) * (end - start + 1 - n)
            print(f"PROGRESS frame={fr} done={n}/{end-start+1}  {elapsed/n:.2f}s/f  eta={remain:.0f}s", flush=True)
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
