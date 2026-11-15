"""CUT 112 audio: phone blips f96-288 (threes) + mux onto the silent mp4.
Standalone (the silent encode already landed); same code as assemble.py steps 4-6.
"""
import os, subprocess, wave
import numpy as np

W = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(W, "assembly")
FPS = 24
silent = os.path.join(OUT, "cut112-phone-screen-silent.mp4")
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
sfx = os.path.join(OUT, "cut112-phone-screen-sfx.mp4")
subprocess.run([
    "ffmpeg", "-y", "-i", silent, "-i", wav,
    "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-t", "20",
    "-movflags", "+faststart", sfx,
], check=True, capture_output=True, text=True)
print("sfx muxed:", sfx)
for f in (silent, sfx):
    p = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0",
                        "-show_entries", "stream=nb_frames,width,height,r_frame_rate,duration",
                        "-show_entries", "format=duration", "-of", "default=nw=1", f],
                       capture_output=True, text=True)
    print("---", os.path.basename(f)); print(p.stdout.strip())
