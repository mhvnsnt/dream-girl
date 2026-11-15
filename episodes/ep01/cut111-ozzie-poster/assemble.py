"""CUT 111 assembly. Reads framemap.py; renders each unique drawing to
1920x1080 (fit-within, centered, black background — panels-fill method,
same as CUTs 102-110: "MS cells fit-in-1080"); builds a 480-frame symlink
sequence; encodes silent + SFX versions at 24fps.
Rustle SFX f193-216 (8.04s-9.00s): synthesized paper rustle (band-passed
noise, crinkle envelope) — stand-in; VOX-OZZIE is missing, line NOT in audio.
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
    silent = os.path.join(OUT, "cut111-ozzie-poster-silent.mp4")
    subprocess.run([
        "ffmpeg", "-y", "-framerate", "24", "-i", os.path.join(FR, "frame_%04d.png"),
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "medium",
        "-vsync", "cfr", "-r", "24", "-t", "20", "-movflags", "+faststart", silent,
    ], check=True, capture_output=True, text=True)
    print("silent encoded:", silent)
    # 4. rustle SFX: 20s stereo 48k, rustle burst f193-216 (8.0417s-9.0s)
    sr = 48000
    dur = 20.0
    n = int(sr * dur)
    rng = np.random.default_rng(111)
    # paper rustle: white noise -> bandpass-ish (two one-pole filters) + crinkle AM
    t = np.arange(n) / sr
    noise = rng.standard_normal(n).astype(np.float64)
    # simple bandpass via differencing smoothed versions
    k = np.ones(7) / 7.0
    smooth = np.convolve(noise, k, mode="same")
    bp = noise - smooth  # high-pass-ish, keeps crinkle snap
    # crinkle envelope: sum of short bursts inside the rustle window
    env = np.zeros(n)
    rs, re_ = 193 / FPS, 217 / FPS  # f193..f216 inclusive
    i0, i1 = int(rs * sr), int(re_ * sr)
    for _ in range(26):
        c = rng.integers(i0, i1)
        w = rng.integers(int(0.008 * sr), int(0.05 * sr))
        a = rng.uniform(0.25, 1.0)
        lo, hi = max(0, c - w), min(n, c + w)
        win = np.hanning(2 * w + 1)
        off = lo - (c - w)
        env[lo:hi] += a * win[off:off + (hi - lo)]
    env = np.clip(env, 0, 1)
    # fade edges of the window
    fade = int(0.06 * sr)
    env[i0:i0 + fade] *= np.linspace(0, 1, fade)
    env[i1 - fade:i1] *= np.linspace(1, 0, fade)
    sig = bp * env * 0.55
    # gentle overall low-pass to soften harshness
    sig = np.convolve(sig, np.ones(5) / 5.0, mode="same")
    peak = np.max(np.abs(sig))
    if peak > 0.9:
        sig *= 0.9 / peak
    stereo = np.stack([sig, sig], axis=1)
    pcm = (np.clip(stereo, -1, 1) * 32767).astype(np.int16)
    wav = os.path.join(OUT, "rustle-f193-216.wav")
    with wave.open(wav, "wb") as wf:
        wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(sr)
        wf.writeframes(pcm.tobytes())
    print("rustle wav:", wav, "peak", round(float(np.max(np.abs(sig))), 3))
    # 5. mux SFX version
    sfx = os.path.join(OUT, "cut111-ozzie-poster-sfx.mp4")
    subprocess.run([
        "ffmpeg", "-y", "-i", silent, "-i", wav,
        "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest",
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
