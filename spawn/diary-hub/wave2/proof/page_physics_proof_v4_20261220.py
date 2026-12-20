#!/usr/bin/env python3
"""Wave 2 page-physics proof: simulates the exact diary.js spring
(K=38, C=11, tab boost v0=1.2, crackle thresholds f=.18/.5/.82) and the
book.js curl (radius=h*2.6*mix(1.35,.78,h), bend shade + sheen), warping
the shipped contents page (wave1b hub capture, art unchanged) over the
Tammy spread. Proof-only overlay strip shows t/v/bend + crackle times;
the game itself has no HUD. Shipped crackle uses the existing Spawn
paper sfx; this video is silent timing/geometry proof, not shipped audio.
"""
import json, math, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw

K, C, BOOST, CRACKLE = 38.0, 11.0, 1.2, [0.18, 0.5, 0.82]
FPS, DUR, HOLD = 24, 3.0, 0.45
BOX = (760, 205, 1305, 855)  # right page in wave1b hub captures (1600x900)

def simulate():
    dt = 1 / 240.0
    t, v, time, rows, fired = 0.0, BOOST, 0.0, [], []
    while time < 2.0:
        v += (K * (1 - t) - C * v) * dt; t += v * dt; time += dt
        f = min(1.0, max(0.0, t * t * (3 - 2 * t)))
        while len(fired) < len(CRACKLE) and f >= CRACKLE[len(fired)]:
            fired.append({"f": CRACKLE[len(fired)], "time_s": round(time, 3),
                          "gain": round(min(0.6, 0.16 + 0.11 * abs(v)), 3)})
        rows.append((time, t, v, f))
        if abs(1 - t) < 0.001 and abs(v) < 0.02:
            break
    return rows, fired

def state_at(rows, time):
    if time <= 0: return 0.0, BOOST, 0.0
    for r in rows:
        if r[0] >= time: return r[1], r[2], r[3]
    return 1.0, 0.0, 1.0

def render(base, under, page, f):
    img = base.copy()
    img.paste(under, BOX[:2])  # revealed Tammy right page
    if f <= 0.001 or f >= 0.999:
        if f <= 0.001: img.paste(page, BOX[:2])
        return img
    pw, ph = BOX[2] - BOX[0], BOX[3] - BOX[1]
    h = math.sin(f * math.pi)
    radius = h * 2.6 * (1.35 + (0.78 - 1.35) * h)
    ang = math.pi * f - radius * 0.5
    src = np.asarray(page).astype(np.float32)
    out = np.asarray(img).astype(np.float32)
    for xi in range(pw):
        u = xi / pw
        theta = ang + radius * u
        x = 0.8 * (math.sin(theta) - math.sin(ang)) / radius if radius > 0.001 else u * 0.8
        sx = int(BOX[0] + x / 0.8 * pw)
        if sx < 0 or sx >= 1600: continue
        shade = (1 - 0.5 * abs(math.sin(theta))) + 0.14 * math.exp(-abs(theta - math.pi / 2) * 2.4)
        col = src[:, xi] * shade
        if theta > math.pi / 2:  # back of sheet: mirrored, dimmer
            col = src[:, pw - 1 - xi] * shade * 0.92
        out[BOX[1]:BOX[3], sx] = np.clip(col, 0, 255)
    return Image.fromarray(out.astype(np.uint8))

def overlay(img, rows, fired, time, t, v, f):
    d = ImageDraw.Draw(img)
    d.rectangle([0, 852, 1600, 900], fill=(30, 18, 24))
    bend = math.sin(math.pi * f)
    d.text((16, 860), f"PROOF ONLY  wave2 page physics  t={t:.2f} v={v:.2f} bend={bend:.2f}  crackle f=.18/.5/.82 gain from bend rate", fill=(255, 220, 235))
    for i, c in enumerate(fired):
        if time >= c["time_s"]:
            d.ellipse([1180 + i * 46, 862, 1212 + i * 46, 894], fill=(255, 150, 190))
            d.text((1188 + i * 46, 870), str(i + 1), fill=(60, 10, 30))
    return img

def main():
    rows, fired = simulate()
    settle = rows[-1][0]
    print(json.dumps({"settle_s": round(settle, 3), "crackle": fired,
                      "peak_v": round(max(r[2] for r in rows), 3)}))
    base = Image.open("/home/hatch/workspace/dream-girl-wave1b-20261220/proof/wave1b_hub_contents_v2.jpg").convert("RGB")
    tammy = Image.open("/tmp/dg-flip/tammy_fixed_40.jpg")  # only change: Mars line "I drew us together again.".convert("RGB")
    page, under = base.crop(BOX), tammy.crop(BOX)
    stills = {}
    proc = subprocess.Popen(["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                             "-s", "1600x900", "-r", str(FPS), "-i", "-",
                             "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20",
                             "/tmp/dg-flip/proof/wave2_page_physics_v4_together_clean_20261220.mp4"],
                            stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for i in range(int(FPS * DUR)):
        time = i / FPS - HOLD
        t, v, f = state_at(rows, time)
        img = render(base, under, page, f)  # no burn-in overlay (Mars 2026-12-20)
        proc.stdin.write(np.asarray(img).tobytes())
        for target in (0.3, 0.55, 0.8):
            if target not in stills and f >= target:
                stills[target] = f"/tmp/dg-flip/proof/wave2_flip_f{int(target*100)}_v4_clean_20261220.jpg"
                img.save(stills[target], quality=90)
    proc.stdin.close(); proc.wait()
    assert proc.returncode == 0
    print("stills", stills)

if __name__ == "__main__":
    main()
