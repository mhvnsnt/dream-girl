#!/usr/bin/env python3
"""Build both nightlife demos — QUOTA-SAFE version.

Problem: /home/hatch (btrfs) is at its quota wall (121G/150G, EDQUOT
Errno 122 on even 1KB python writes and even `touch`, flickering on
minute timescales). /tmp is tmpfs (512M, 486M free) and writes there WORK.
So: ALL intermediate frames live in /tmp only; frames are STREAMED
to ffmpeg via stdin (no intermediate PNGs for the clips); only the
small final deliverables (2 mp4s + 5 stills + JSONs) are copied into
the workspace, with a retry loop that waits out the quota flicker.
Source frames are read straight from the mp4 with cv2 (no extraction).
Base frames (88 PNGs ~130MB) + masks are cached in /tmp only.
"""
import os, sys, json, subprocess, math, time, shutil
import numpy as np
import cv2
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nightlife_demo import parse_cube, base_frame, rim, to_u8, haze_shafts_alpha, cut_geometry, LUT_PATH

WD = os.path.expanduser("~/workspace/_nightlife-demo-20261112")
TMP = "/tmp/nd-demo"
BASE_D = os.path.join(TMP, "base"); MASK_D = os.path.join(TMP, "mask")
MASKF_D = os.path.join(TMP, "mask_full")
STILL_D = os.path.join(TMP, "stills"); OUT_D = os.path.join(TMP, "out")
SRC = os.path.expanduser("~/workspace/_valerie-007-clips2-20261112/finals/valerie-007-r2-clip1-rooftop.mp4")
CHECK_FLASH = os.path.expanduser("~/workspace/_photosensitivity-safety-20261112/check_flash.py")
FPS = 24; N_SRC = 88
BAR_S = 240 / 124.0; BEAT_S = 60 / 124.0
CLIP2_S = 4 * BAR_S
PINK = np.array([1.0, 46 / 255.0, 158 / 255.0], dtype=np.float32)
CYAN = np.array([0.0, 229 / 255.0, 1.0], dtype=np.float32)
PINK_RGB = (255, 46, 158); CYAN_RGB = (0, 229, 255); GOLD_RGB = (255, 180, 80)

def save_png_retry(img, path, attempts=8):
    IEND = b"\x00\x00\x00\x00IEND\xaeB\x60\x82"
    tmp = path + ".tmp"
    for att in range(1, attempts + 1):
        try:
            img.save(tmp, format="PNG")
            data = open(tmp, "rb").read()
            if not data.endswith(IEND):
                raise IOError("missing IEND tail")
            Image.open(tmp).load()
            os.replace(tmp, path)
            return
        except Exception as e:
            print(f"  save attempt {att}/{attempts} failed for {path}: {e}", flush=True)
            try: os.remove(tmp)
            except OSError: pass
            time.sleep(5)
    raise IOError(f"save_png_retry: {path} failed after {attempts} attempts")

def read_src_frames():
    cap = cv2.VideoCapture(SRC)
    frames = []
    while True:
        ok, f = cap.read()
        if not ok: break
        frames.append(cv2.cvtColor(f, cv2.COLOR_BGR2RGB))
    cap.release()
    assert len(frames) == N_SRC, f"expected {N_SRC} frames, got {len(frames)}"
    return frames

def build_base(log):
    for d in (BASE_D, MASK_D, MASKF_D, STILL_D, OUT_D):
        os.makedirs(d, exist_ok=True)
    lut, size = parse_cube(LUT_PATH)
    shafts = haze_shafts_alpha(1280, 1280)
    src = read_src_frames()
    save_png_retry(Image.fromarray(src[12]), os.path.join(STILL_D, "night-shot-before.png"))
    for i, rgb in enumerate(src):
        name = f"f{i+1:03d}.png"
        if os.path.exists(os.path.join(BASE_D, name)):
            continue
        arr, mask, mask_full, info = base_frame(rgb, lut, size, shafts)
        save_png_retry(Image.fromarray(to_u8(arr)), os.path.join(BASE_D, name))
        save_png_retry(Image.fromarray((mask * 255).astype(np.uint8)), os.path.join(MASK_D, name))
        save_png_retry(Image.fromarray((mask_full * 255).astype(np.uint8)), os.path.join(MASKF_D, name))
        log.setdefault("base_frames", {})[name] = info
        if (i + 1) % 22 == 0:
            print(f"base {i+1}/{N_SRC} skin {info['skin_before']} -> {info['skin_after']}", flush=True)
    print("base done")

def ffmpeg_pipe(out_path):
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", "1280x1280", "-r", str(FPS), "-i", "-",
           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20",
           "-movflags", "+faststart", out_path]
    return subprocess.Popen(cmd, stdin=subprocess.PIPE)

def load_base(i):
    arr = np.array(Image.open(os.path.join(BASE_D, f"f{i+1:03d}.png")).convert("RGB")).astype(np.float32) / 255.0
    mask = np.array(Image.open(os.path.join(MASK_D, f"f{i+1:03d}.png")).convert("L")) > 127
    mask_full = np.array(Image.open(os.path.join(MASKF_D, f"f{i+1:03d}.png")).convert("L")) > 127
    return arr, mask, mask_full

def build_d1():
    out_path = os.path.join(OUT_D, "night-shot.mp4")
    p = ffmpeg_pipe(out_path)
    for i in range(N_SRC):
        arr, mask, _ = load_base(i)
        out = rim(arr, mask, GOLD_RGB, CYAN_RGB, gain=0.9, cut=cut_geometry(mask))
        p.stdin.write(to_u8(out).tobytes())
        if i == 12:
            save_png_retry(Image.fromarray(to_u8(out)), os.path.join(STILL_D, "night-shot-after.png"))
        if (i + 1) % 22 == 0:
            print(f"d1 {i+1}/{N_SRC}", flush=True)
    p.stdin.close(); p.wait()
    assert p.returncode == 0, f"ffmpeg d1 failed rc={p.returncode}"
    print("d1 done ->", out_path, os.path.getsize(out_path), "bytes")

def smoothstep(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)

def build_d2(log):
    out_path = os.path.join(OUT_D, "beat-sync-club.mp4")
    n_out = int(round(CLIP2_S * FPS))  # 186
    order = list(range(N_SRC)) + list(range(N_SRC - 2, 0, -1)) + list(range(12))
    order = order[:n_out]
    assert len(order) == n_out
    xfade_c, xfade_w = 2 * BAR_S, 0.5
    p = ffmpeg_pipe(out_path)
    for fi in range(n_out):
        si = order[fi]
        arr, mask, mask_full = load_base(si)
        t = fi / FPS
        mix = smoothstep((t - (xfade_c - xfade_w / 2)) / xfade_w)
        phase = (t % BEAT_S) / BEAT_S
        pulse = 1.0 + 0.15 * math.sin(2 * math.pi * phase)
        wash_col = PINK * (1 - mix) + CYAN * mix
        H, W, _ = arr.shape
        a = 0.16 * pulse
        arr = arr * (1 - a) + (1.0 - (1.0 - arr) * (1.0 - np.tile(wash_col, (H, W, 1)))) * a
        outer_c = np.array(CYAN_RGB, dtype=float) * (1 - mix) + np.array(PINK_RGB, dtype=float) * mix
        arr = rim(arr, mask, tuple(int(round(v)) for v in (wash_col * 255)),
                  tuple(int(round(v)) for v in outer_c), gain=0.9, cut=cut_geometry(mask))
        cx = W * (0.15 + 0.70 * (t / CLIP2_S))
        xs = np.arange(W)[None, :]
        beam = np.exp(-((xs - cx) ** 2) / (2 * 90.0 ** 2))
        beam = np.tile(beam, (H, 1))
        slant = np.clip(1.0 - np.arange(H)[:, None] / H * 0.3, 0.7, 1.0)
        ba = beam * slant * 0.10 * (~mask_full).astype(np.float32)
        arr = arr * (1 - ba[..., None]) + (1.0 - (1.0 - arr) * (1.0 - np.tile(wash_col, (H, W, 1)))) * ba[..., None]
        u8 = to_u8(arr)
        p.stdin.write(u8.tobytes())
        if fi == 24:
            save_png_retry(Image.fromarray(u8), os.path.join(STILL_D, "club-pink-t1.0s.png"))
        if fi == 93:
            save_png_retry(Image.fromarray(u8), os.path.join(STILL_D, "club-crossfade-t3.87s.png"))
        if fi == 144:
            save_png_retry(Image.fromarray(u8), os.path.join(STILL_D, "club-cyan-t6.0s.png"))
        if (fi + 1) % 31 == 0:
            print(f"d2 {fi+1}/{n_out} t={t:.2f}s mix={mix:.2f} pulse={pulse:.2f}", flush=True)
    p.stdin.close(); p.wait()
    assert p.returncode == 0, f"ffmpeg d2 failed rc={p.returncode}"
    log["beat_sync"] = {
        "bpm": 124, "bar_s": BAR_S, "beat_s": BEAT_S, "duration_s": CLIP2_S,
        "frames": n_out, "fps": FPS,
        "timeline": [
            {"start_bar": 1, "bars": 2, "start_s": 0.0, "key": "PINK",
             "transition": {"type": "crossfade", "duration_s": 0.5},
             "wash": "PINK", "moving_heads": "PINK beam sweep left->right",
             "strobe": "off", "practicals": "steady (pink sky)", "ao": "constant"},
            {"start_bar": 3, "bars": 2, "start_s": 2 * BAR_S, "key": "CYAN",
             "transition": {"type": "crossfade", "duration_s": 0.5},
             "wash": "CYAN", "moving_heads": "CYAN beam sweep left->right",
             "strobe": "off", "practicals": "steady (pink sky)", "ao": "constant"}],
        "colour_changes": 1, "colour_change_rate_per_s": round(1 / CLIP2_S, 4),
        "source_order": "ping-pong loop of valerie-007-r2-clip1-rooftop (88 frames): 0..87, 86..1, 0..11 — no hard jump cut; set + character constant, only light moves",
        "invariants": ["no segment shorter than 1 bar", "no colour change mid-bar",
                       "colour-change rate 0.129/s <= 0.5/s", "no strobe", "no white hit",
                       "no red", "AO constant (same base layer every frame)", "practicals steady"]}
    print("d2 done ->", out_path, os.path.getsize(out_path), "bytes")

def safety():
    import subprocess as sp
    res = {}
    for name in ("night-shot.mp4", "beat-sync-club.mp4"):
        path = os.path.join(OUT_D, name)
        r = sp.run([sys.executable, CHECK_FLASH, path, "--json", os.path.join(OUT_D, name.replace(".mp4", "-safety.json"))],
                   capture_output=True, text=True)
        print(f"--- {name} check_flash exit={r.returncode}")
        print(r.stdout[-1500:])
        if r.returncode not in (0, 1):
            print("STDERR:", r.stderr[-1000:])
        res[name] = json.load(open(os.path.join(OUT_D, name.replace(".mp4", "-safety.json"))))[0]
    return res

def collect(log, safety_res):
    """Copy final deliverables from /tmp into the workspace, waiting out
    the quota flicker (small files; retry up to ~15 min)."""
    d1 = os.path.join(WD, "demo1-night-shot"); d2 = os.path.join(WD, "demo2-beat-sync-club")
    os.makedirs(d1, exist_ok=True); os.makedirs(d2, exist_ok=True)
    jobs = [
        (os.path.join(STILL_D, "night-shot-before.png"), os.path.join(d1, "night-shot-before.png")),
        (os.path.join(STILL_D, "night-shot-after.png"), os.path.join(d1, "night-shot-after.png")),
        (os.path.join(OUT_D, "night-shot.mp4"), os.path.join(d1, "night-shot.mp4")),
        (os.path.join(OUT_D, "night-shot-safety.json"), os.path.join(d1, "night-shot-safety.json")),
        (os.path.join(STILL_D, "club-pink-t1.0s.png"), os.path.join(d2, "club-pink-t1.0s.png")),
        (os.path.join(STILL_D, "club-crossfade-t3.87s.png"), os.path.join(d2, "club-crossfade-t3.87s.png")),
        (os.path.join(STILL_D, "club-cyan-t6.0s.png"), os.path.join(d2, "club-cyan-t6.0s.png")),
        (os.path.join(OUT_D, "beat-sync-club.mp4"), os.path.join(d2, "beat-sync-club.mp4")),
        (os.path.join(OUT_D, "beat-sync-club-safety.json"), os.path.join(d2, "beat-sync-club-safety.json")),
    ]
    docs = {
        os.path.join(d1, "night-shot.json"): {
            "demo": "night-shot", "plate": "valerie-007-r2-clip1-rooftop.mp4 t=0.5s (frame 13/88), 1280x1280",
            "clip_s": 3.667, "fps": 24, "frames": 88,
            "layers": ["F-I2 grade (0.85,0.95,1.2)", "PROVISIONAL LUT-12 33^3 (template, NOT final)",
                       "AO rooftop row: band 12px, contact 2px, 18%/25% multiply, + floor-join AO",
                       "pink sky steady practical (hot pink Screen 0.45 top-45%)",
                       "bloom brights-only (0.72) + hot core (0.88)", "haze: 2 parallel shafts (cyan 0.28 + pink 0.12, mask-interrupted) + veil",
                       "skin-protect (blue 30% toward original)", "rim V3 gold inner + cyan outer"],
            "safety": safety_res.get("night-shot.mp4", {}),
            "skin_patch_before_after": "see build-log.json (per-frame)"},
        os.path.join(d2, "beat-sync-club.json"): log.get("beat_sync", {}),
    }
    deadline = time.time() + 900
    pending = list(jobs)
    while pending and time.time() < deadline:
        nxt = []
        for srcp, dstp in pending:
            try:
                shutil.copyfile(srcp, dstp)
                print(f"collected {dstp} ({os.path.getsize(dstp)} bytes)")
            except OSError as e:
                nxt.append((srcp, dstp))
        pending = nxt
        if pending:
            print(f"quota wall still up for {len(pending)} files, waiting 30s...")
            time.sleep(30)
    for dstp, doc in docs.items():
        for att in range(20):
            try:
                with open(dstp, "w") as f:
                    json.dump(doc, f, indent=2)
                print(f"wrote {dstp}")
                break
            except OSError:
                time.sleep(30)
        else:
            print(f"FAILED to write {dstp} (quota wall held 10 min)")
    json.dump(log, open(os.path.join(TMP, "build-log.json"), "w"), indent=2)
    try:
        shutil.copyfile(os.path.join(TMP, "build-log.json"), os.path.join(WD, "build-log.json"))
        print("build-log.json collected")
    except OSError as e:
        print(f"build-log.json collect failed (quota): {e} — copy remains at {TMP}/build-log.json")
    if pending:
        print(f"COLLECT INCOMPLETE: {[d for _, d in pending]} still in {TMP}")
    else:
        print("COLLECT COMPLETE")

if __name__ == "__main__":
    stage = sys.argv[1] if len(sys.argv) > 1 else "all"
    logpath = os.path.join(TMP, "build-log.json")
    log = json.load(open(logpath)) if os.path.exists(logpath) else {}
    if stage in ("base", "all"):
        build_base(log)
    if stage in ("d1", "all"):
        build_d1()
    if stage in ("d2", "all"):
        build_d2(log)
    if stage in ("safety", "all"):
        res = safety()
        log["safety"] = res
        print("SAFETY:", {k: v.get("verdict") for k, v in res.items()})
    json.dump(log, open(logpath, "w"), indent=2)
    if stage in ("collect", "all"):
        collect(log, log.get("safety", {}))
    print("DONE", stage)
