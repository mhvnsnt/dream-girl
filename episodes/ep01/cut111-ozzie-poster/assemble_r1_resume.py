"""CUT 111 ROUND 1 assembly — RESUME. Skips existing VALID u*.png frames
(u000–u139 verified 140/140, 1920x1080, PIL-loadable 2026-11-15 ~07:05 CT);
renders ONLY missing u140–u249. Per-write retry on Errno 122 (quota-wall
flicker). Then builds the 480-frame symlink sequence and encodes silent +
SFX exactly as assemble_r1.py (12px PNG trim, CRF 18, -vsync cfr -r 24,
-t 20; SFX mux reuses rustle-f193-216.wav, -shortest on the mux only).
"""
import os, subprocess, time, errno
from PIL import Image
import framemap

W = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(W, "assembly")
UQ = os.path.join(OUT, "frames_unique")
FR = os.path.join(OUT, "frames")
TRIM = 12

def valid_png(p):
    try:
        im = Image.open(p); im.load()
        return im.size == (1920, 1080)
    except Exception:
        return False

def save_with_retry(im, dst, tries=12):
    """canvas.save with backoff retry on Errno 122 (quota-wall flicker)."""
    for attempt in range(1, tries + 1):
        try:
            im.save(dst, "PNG")
            return
        except OSError as e:
            if e.errno == errno.EDQUOT and attempt < tries:
                wait = min(5 * attempt, 60)
                print(f"  EDQUOT saving {os.path.basename(dst)} attempt {attempt}/{tries} — retry in {wait}s", flush=True)
                time.sleep(wait)
                continue
            raise
    raise OSError(errno.EDQUOT, f"quota wall did not lift after {tries} attempts: {dst}")

def fit1080(src, dst):
    im = Image.open(src).convert("RGB")
    if src.lower().endswith(".png") and TRIM:
        w, h = im.size
        im = im.crop((TRIM, TRIM, w - TRIM, h - TRIM))
    w, h = im.size
    s = min(1920 / w, 1080 / h)
    nw, nh = max(1, round(w * s)), max(1, round(h * s))
    im = im.resize((nw, nh), Image.LANCZOS)
    canvas = Image.new("RGB", (1920, 1080), (0, 0, 0))
    canvas.paste(im, ((1920 - nw) // 2, (1080 - nh) // 2))
    save_with_retry(canvas, dst)

def main():
    os.makedirs(UQ, exist_ok=True)
    os.makedirs(FR, exist_ok=True)
    uniq = {}
    skipped, rendered = 0, 0
    for i, (f, src) in enumerate(framemap.DRAWINGS):
        dst = os.path.join(UQ, f"u{i:03d}.png")
        if os.path.exists(dst) and valid_png(dst):
            skipped += 1
        else:
            if os.path.exists(dst):
                os.unlink(dst)
            fit1080(os.path.join(W, src), dst)
            rendered += 1
            if rendered % 10 == 0:
                print(f"  rendered {rendered} new (u{i:03d})", flush=True)
        uniq[f] = dst
    print(f"unique frames: skipped-valid {skipped}, newly rendered {rendered}, total {len(uniq)}")
    starts = [f for f, _ in framemap.DRAWINGS]
    for frame in range(1, 481):
        idx = max(i for i, s in enumerate(starts) if s <= frame)
        link = os.path.join(FR, f"frame_{frame:04d}.png")
        target = os.path.relpath(uniq[starts[idx]], FR)
        if os.path.islink(link) or os.path.exists(link):
            os.unlink(link)
        os.symlink(target, link)
    print("480 frame links built")
    silent = os.path.join(OUT, "cut111-ozzie-poster-silent.mp4")
    subprocess.run([
        "ffmpeg", "-y", "-framerate", "24", "-i", os.path.join(FR, "frame_%04d.png"),
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "medium",
        "-vsync", "cfr", "-r", "24", "-t", "20", "-movflags", "+faststart", silent,
    ], check=True, capture_output=True, text=True)
    print("silent encoded:", silent)
    wav = os.path.join(W, "rustle-f193-216.wav")
    assert os.path.exists(wav), "rustle wav missing"
    sfx = os.path.join(OUT, "cut111-ozzie-poster-sfx.mp4")
    subprocess.run([
        "ffmpeg", "-y", "-i", silent, "-i", wav,
        "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest",
        "-movflags", "+faststart", sfx,
    ], check=True, capture_output=True, text=True)
    print("sfx muxed:", sfx)
    for f in (silent, sfx):
        p = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0",
                            "-show_entries", "stream=nb_frames,width,height,r_frame_rate,duration",
                            "-show_entries", "format=duration", "-of", "default=nw=1", f],
                           capture_output=True, text=True)
        print("---", os.path.basename(f)); print(p.stdout.strip())

if __name__ == "__main__":
    main()
