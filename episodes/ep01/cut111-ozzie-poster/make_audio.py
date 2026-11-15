"""CUT 111 audio: rustle SFX f193-216 + mux onto the silent mp4.
Standalone (the silent encode already landed); same code as assemble.py steps 4-6.
"""
import os, subprocess, wave
import numpy as np

W = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(W, "assembly")
FPS = 24
silent = os.path.join(OUT, "cut111-ozzie-poster-silent.mp4")
sr = 48000
dur = 20.0
n = int(sr * dur)
rng = np.random.default_rng(111)
noise = rng.standard_normal(n).astype(np.float64)
k = np.ones(7) / 7.0
smooth = np.convolve(noise, k, mode="same")
bp = noise - smooth
env = np.zeros(n)
rs, re_ = 193 / FPS, 217 / FPS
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
fade = int(0.06 * sr)
env[i0:i0 + fade] *= np.linspace(0, 1, fade)
env[i1 - fade:i1] *= np.linspace(1, 0, fade)
sig = bp * env * 0.55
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
print("rustle wav:", wav, "peak", round(float(np.max(np.abs(sig))), 3),
      "rustle-window RMS", round(float(np.sqrt(np.mean(sig[i0:i1] ** 2))), 4))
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
