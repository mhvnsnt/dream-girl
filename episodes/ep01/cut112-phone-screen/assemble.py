"""CUT 112 assembly. Reads framemap.py; renders each unique drawing to
1920x1080 (fit-within, centered, black background — panels-fill method,
same as CUTs 102-111: "MS cells fit-in-1080"); builds a 480-frame symlink
sequence; encodes silent + SFX versions at 24fps.
Phone blips SFX f96-288 (4.0s-12.0s): 65 short sine blips at 3-frame
intervals, synthesized — stand-in. NO VOICE in this cut (the post is read,
not spoken); no VOX slot.
"""
import os, sys, math, subprocess, wave, struct
import numpy as np
from PIL import Image
import framemap

W = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(W, "assembly")
UQ = os.path.join(OUT, "frames_unique")
FR = os.path.join(OUT, "frames")
FPS = 24

def fit1080(src, dst):
    im = Image.open(src).convert("RGB")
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
    # 1. render unique drawings
    uniq = {}
    for i, (f, src) in enumerate(framemap.DRAWINGS):
        dst = os.path.join(UQ, f"u{i:03d}.png")
        if not os.path.exists(dst):
            fit1080(os.path.join(W, src), dst)
        uniq[f] = dst
    print(f"unique rendered: {len(uniq)}")
    # 2. 480-frame symlink sequence
    starts = [f for f, _ in framemap.DRAWINGS]
    for frame in range(1, 481):
        # drawing active at this frame = last start <= frame
        idx = max(i for i, s in enumerate(starts) if s <= frame)
        link = os.path.join(FR, f"frame_{frame:04d}.png")
        target = os.path.relpath(uniq[starts[idx]], FR)
        if os.path.islink(link) or os.path.exists(link):
            os.unlink(link)
        os.symlink(target, link)
    print("480 frame links built")
    # 3. encode silent
    silent = os.path.join(OUT, "cut112-phone-screen-silent.mp4")
    subprocess.run([
        "ffmpeg", "-y", "-framerate", "24", "-i", os.path.join(FR, "frame_%04d.png"),
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "medium",
        "-vsync", "cfr", "-r", "24", "-t", "20", "-movflags", "+faststart", silent,
    ], check=True, capture_output=True, text=True)
    print("silent encoded:", silent)
    # 4. phone blips SFX: 20s stereo 48k, blips at f96,99,...,288 (3-frame
    # intervals, 65 blips) — short sine blips ~1200 Hz, 0.05s each, quick decay.
    sr = 48000
    dur = 20.0
    n = int(sr * dur)
    sig = np.zeros(n)
    blip_frames = list(range(96, 289, 3))
    assert len(blip_frames) == 65, f"expected 65 blips, got {len(blip_frames)}"
    blen = int(0.05 * sr)
    for bf in blip_frames:
        t0 = int((bf - 1) / FPS * sr)
        tt = np.arange(blen) / sr
        envb = np.exp(-tt / 0.012)
        sig[t0:t0 + blen] += 0.55 * np.sin(2 * np.pi * 1200 * tt) * envb
    peak = np.max(np.abs(sig))
    if peak > 0.9:
        sig *= 0.9 / peak
    stereo = np.stack([sig, sig], axis=1)
    pcm = (np.clip(stereo, -1, 1) * 32767).astype(np.int16)
    wav = os.path.join(OUT, "blips-f96-288.wav")
    with wave.open(wav, "wb") as wf:
        wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(sr)
        wf.writeframes(pcm.tobytes())
    i0, i1 = int(95 / FPS * sr), int(288 / FPS * sr)
    print("blips wav:", wav, "peak", round(float(np.max(np.abs(sig))), 3),
          "blip-window RMS", round(float(np.sqrt(np.mean(sig[i0:i1] ** 2))), 4))
    # 5. mux SFX version (-t 20, NO -shortest: CUT 104 caught -shortest trimming
    # the video to a short audio track)
    sfx = os.path.join(OUT, "cut112-phone-screen-sfx.mp4")
    subprocess.run([
        "ffmpeg", "-y", "-i", silent, "-i", wav,
        "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-t", "20",
        "-movflags", "+faststart", sfx,
    ], check=True, capture_output=True, text=True)
    print("sfx muxed:", sfx)
    # 6. probe both
    for f in (silent, sfx):
        p = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0",
                            "-show_entries", "stream=nb_frames,width,height,r_frame_rate,duration",
                            "-show_entries", "format=duration", "-of", "default=nw=1", f],
                           capture_output=True, text=True)
        print("---", os.path.basename(f)); print(p.stdout.strip())

if __name__ == "__main__":
    main()
