#!/usr/bin/env python3
"""Assemble the Dream Girl intro poster finale v2.
Same structure as v1 (assemble.py in the v1 workdir), with two changes:
1. The two redone beats are swapped in: ozzie-zombie-entrance-v2 + tammy-finale-entrance-v3.
   All other beats, slots, timing, masthead, and logo ending are identical to v1.
2. REVEAL CROSSFADE (the v1 logo-cut pop fix): after the 274 assembled frames,
   10 frames blend the last assembled frame -> the logo clip's first frame
   (the full poster), then the 72 logo frames play as-is. Total 356f / 14.83s.
   This is a title-card reveal transition, NOT an entrance fade — disclosed.
- Background: flat pink #FFDCE9 (1240x1754) + masthead (real files, static upright).
- Each character's entrance clip is chroma-keyed (flat pink), scaled/positioned
  into their poster slot per geometry_v2.json, chained in order; each character's
  final frame is held after their beat. Terico + Ozzie-zombie are desaturated
  AFTER keying (Terico to B&W to match the poster; zombie so the blood reads black).
  Quezada slides in from the left edge during his beat.
- Output: intro-poster-finale-v2.mp4 (1240x1754, 24fps, 356f).
"""
import cv2, numpy as np, json, subprocess, sys
from PIL import Image

W, H = 1240, 1754
FPS = 24
PINK_RGB = np.array([255, 220, 233], dtype=np.float32)  # #FFDCE9
WORK = "/home/hatch/workspace/_intro-poster-finale-v2-20261112/"
V1WORK = "/home/hatch/workspace/_intro-poster-finale-20261112/"
GEO = json.load(open(WORK + "geometry_v2.json"))

CLIPS = {
    "quezada": "/home/hatch/workspace/_intro-poster-finale-quezada-20261112/quezada-entrance-v1.mp4",
    "terico": "/home/hatch/workspace/_intro-poster-finale-terico-boochie-20261112/terico-entrance.mp4",
    "ozzie_base": "/home/hatch/workspace/_intro-poster-finale-ozzie-20261112/ozzie-base-entrance-v4.mp4",
    "ozzie_zombie": "/home/hatch/workspace/_intro-poster-finale-v2-zombie-20261112/ozzie-zombie-entrance-v2.mp4",
    "boochie": "/home/hatch/workspace/_intro-poster-finale-terico-boochie-20261112/boochie-entrance.mp4",
    "janae": "/home/hatch/workspace/_intro-poster-finale-janae-20261112/janae-finale-entrance.mp4",
    "tammy": "/home/hatch/workspace/_intro-poster-finale-v2-tammy-20261112/proof/tammy-finale-entrance-v3.mp4",
}
LOGO = "/home/hatch/workspace/_intro-poster-finale-logo-20261112/dream-girl-intro-logo-ending-v1.mp4"
BEATS = [("quezada", 36), ("terico", 36), ("ozzie_base", 34), ("ozzie_zombie", 36),
         ("boochie", 36), ("janae", 48), ("tammy", 48)]
LOGO_FRAMES = 72
CROSSFADE_FRAMES = 10  # reveal blend: last assembled frame -> poster
DESAT = {"terico", "ozzie_zombie"}  # desaturate AFTER keying
SLIDE = {"quezada": 400.0}  # slide in from this many px left during the beat

# ---- base frame: flat pink + masthead (real files, static upright) ----
base = np.zeros((H, W, 3), dtype=np.float32)
base[:, :] = PINK_RGB[::-1]  # BGR for cv2/ffmpeg: pink = (233,220,255)
mh = np.array(Image.open("/home/hatch/workspace/_intro-poster-finale-logo-20261112/masthead-no-mark.png").convert("RGBA")).astype(np.float32)
mh_rgb = mh[:, :, :3][:, :, ::-1]  # to BGR
mh_a = (mh[:, :, 3:4] / 255.0)
base = mh_rgb * mh_a + base * (1 - mh_a)
mark = Image.open("/home/hatch/workspace/dream-girl/designs/logo/mark-a-ring.png").convert("RGBA").resize((168, 168), Image.LANCZOS)
mark = np.array(mark).astype(np.float32)
mark_rgb = mark[:, :, :3][:, :, ::-1]
mark_a = (mark[:, :, 3:4] / 255.0)
y0, x0 = 30, 18
base[y0:y0+168, x0:x0+168] = mark_rgb * mark_a + base[y0:y0+168, x0:x0+168] * (1 - mark_a)
base_u8 = np.clip(base, 0, 255).astype(np.uint8)
print("base frame built (pink + masthead)")

def key_frame(bgr, desat=False):
    """Chroma-key flat pink -> RGBA float32 (BGR + alpha 0..1)."""
    rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB).astype(np.float32)
    dist = np.sqrt(((rgb - PINK_RGB) ** 2).sum(axis=2))
    alpha = np.clip((dist - 12.0) / 16.0, 0.0, 1.0)  # transparent <12, opaque >28
    if desat:
        lum = (0.299 * rgb[:, :, 0] + 0.587 * rgb[:, :, 1] + 0.114 * rgb[:, :, 2])
        rgb = np.stack([lum, lum, lum], axis=2)
    bgr_f = rgb[:, :, ::-1]
    return bgr_f, alpha

def scale_rgba(bgr_f, alpha, scale):
    h, w = alpha.shape
    nw, nh = max(1, int(round(w * scale))), max(1, int(round(h * scale)))
    bgr_s = cv2.resize(bgr_f, (nw, nh), interpolation=cv2.INTER_LANCZOS4)
    a_s = cv2.resize(alpha, (nw, nh), interpolation=cv2.INTER_LINEAR)
    return bgr_s, a_s

def composite(dst_bgr_f, src_bgr_f, src_a, px, py):
    """Alpha-composite src (float32 BGR + alpha 0..1) onto dst at integer pos."""
    sh, sw = src_a.shape
    x0, y0 = int(round(px)), int(round(py))
    sx0, sy0 = max(0, -x0), max(0, -y0)
    sx1, sy1 = min(sw, W - x0), min(sh, H - y0)
    if sx1 <= sx0 or sy1 <= sy0:
        return
    dx0, dy0 = x0 + sx0, y0 + sy0
    dx1, dy1 = x0 + sx1, y0 + sy1
    a = src_a[sy0:sy1, sx0:sx1, None]
    dst_bgr_f[dy0:dy1, dx0:dx1] = (src_bgr_f[sy0:sy1, sx0:sx1] * a +
                                    dst_bgr_f[dy0:dy1, dx0:dx1] * (1 - a))

# ---- timeline ----
starts, t = {}, 0
for name, n in BEATS:
    starts[name] = (t, t + n)
    t += n
ASSEMBLED_FRAMES = t  # 274
TOTAL = ASSEMBLED_FRAMES + CROSSFADE_FRAMES + LOGO_FRAMES  # 356
print("assembled frames:", ASSEMBLED_FRAMES, "crossfade:", CROSSFADE_FRAMES, "total:", TOTAL)

# logo clip's first frame (the full poster) — read once for the crossfade target
lcap0 = cv2.VideoCapture(LOGO)
assert lcap0.isOpened()
ok, poster_bgr = lcap0.read()
assert ok, "cannot read logo frame 0"
lcap0.release()
if poster_bgr.shape[1] != W or poster_bgr.shape[0] != H:
    poster_bgr = cv2.resize(poster_bgr, (W, H), interpolation=cv2.INTER_LANCZOS4)
poster_f = poster_bgr.astype(np.float32)
print("poster frame (logo frame 0) read for crossfade target")

caps = {name: cv2.VideoCapture(path) for name, path in CLIPS.items()}
for name, cap in caps.items():
    assert cap.isOpened(), f"cannot open {name}"
last_scaled = {}  # name -> (bgr_f, alpha) of last frame, scaled

ff = subprocess.Popen([
    "ffmpeg", "-y", "-v", "error",
    "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
    "-i", "-",
    "-c:v", "libx264", "-crf", "10", "-preset", "slow", "-pix_fmt", "yuv420p",
    "-r", str(FPS), WORK + "intro-poster-finale-v2.mp4",
], stdin=subprocess.PIPE)

last_frame = None
for fi in range(ASSEMBLED_FRAMES):
    frame = base_u8.astype(np.float32)
    for name, n in BEATS:
        s, e = starts[name]
        if fi < s:
            continue
        g = GEO[name]
        scale, px, py = g["scale"], g["pos_x"], g["pos_y"]
        if fi < e:
            ok, bgr = caps[name].read()
            if not ok:
                print(f"WARNING: {name} ran out of frames at output {fi}", file=sys.stderr)
                if name in last_scaled:
                    bgr_f, a = last_scaled[name]
                else:
                    continue
            else:
                bgr_f, a = key_frame(bgr, desat=(name in DESAT))
                bgr_f, a = scale_rgba(bgr_f, a, scale)
                last_scaled[name] = (bgr_f, a)
            if name in SLIDE:
                prog = (fi - s + 1) / n
                px = px - (1 - prog) * SLIDE[name]
        else:
            bgr_f, a = last_scaled[name]
        composite(frame, bgr_f, a, px, py)
    out = np.clip(frame, 0, 255).astype(np.uint8)
    ff.stdin.write(out.tobytes())
    last_frame = frame  # keep the final assembled frame for the crossfade
    if fi % 50 == 0:
        print(f"assembled frame {fi}/{ASSEMBLED_FRAMES}")

# reveal crossfade: last assembled frame -> poster, 10 frames
for i in range(CROSSFADE_FRAMES):
    tt = (i + 1) / (CROSSFADE_FRAMES + 1)
    blended = last_frame * (1 - tt) + poster_f * tt
    ff.stdin.write(np.clip(blended, 0, 255).astype(np.uint8).tobytes())
print(f"crossfade frames written: {CROSSFADE_FRAMES}")

# logo ending: append its frames as-is
lcap = cv2.VideoCapture(LOGO)
assert lcap.isOpened()
li = 0
while True:
    ok, bgr = lcap.read()
    if not ok:
        break
    if bgr.shape[1] != W or bgr.shape[0] != H:
        bgr = cv2.resize(bgr, (W, H), interpolation=cv2.INTER_LANCZOS4)
    ff.stdin.write(bgr.tobytes())
    li += 1
print("logo frames appended:", li)
lcap.release()
for cap in caps.values():
    cap.release()
ff.stdin.close()
ff.wait()
print("ffmpeg exit:", ff.returncode)
print("done ->", WORK + "intro-poster-finale-v2.mp4")
