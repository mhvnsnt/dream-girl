"""CUT 111 ROUND 1 assembly. Reads framemap.py (R1); renders each unique
drawing to 1920x1080 (fit-within, centered, black background — panels-fill
method); builds a 480-frame symlink sequence; encodes silent + SFX at 24fps.

ROUND 1 vs v1 assemble.py:
 - TRIM: every PNG cell is trimmed 12px on all four sides before fit1080
   (white-strip fix: near-white grid-border band at the left edge of 14 v1
   cells — C1/D4/D5/D6 first columns, up to 10px; CUT 110 R1 precedent was
   14px). Keys (webp, single images, no grid crop) are NOT trimmed.
 - AUDIO: reuses the v1 rustle wav (rustle-f193-216.wav, deterministic seed
   111) instead of regenerating it — identical bytes, identical placement
   (silence 0-8s, rustle 8-9s, silence after). VOX-OZZIE still missing.
"""
import os, subprocess
from PIL import Image
import framemap

W = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(W, "assembly")
UQ = os.path.join(OUT, "frames_unique")
FR = os.path.join(OUT, "frames")
FPS = 24
TRIM = 12  # px per side, PNG cells only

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
    canvas.save(dst, "PNG")

def main():
    os.makedirs(UQ, exist_ok=True)
    os.makedirs(FR, exist_ok=True)
    uniq = {}
    for i, (f, src) in enumerate(framemap.DRAWINGS):
        dst = os.path.join(UQ, f"u{i:03d}.png")
        if os.path.exists(dst):
            os.unlink(dst)
        fit1080(os.path.join(W, src), dst)
        uniq[f] = dst
    print(f"unique rendered: {len(uniq)}")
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
