#!/usr/bin/env python3
"""Wave2 flipping video v5: same spring/curl as v4, fix Mars 2026-12-20
15:10 CST defect — flipped page no longer disappears. For f>0.8 the
curl columns are remapped onto an interval that expands to the left
page and settles there; at f=1 the turned page rests on the left
(contents back, mirrored/dimmed, edge + soft shadow) and STAYS.
No burn-in labels. Tammy page reads "I drew us together again."
"""
import json, math, subprocess
import numpy as np
from PIL import Image, ImageFilter

K, C, BOOST, CRACKLE = 38.0, 11.0, 1.2, [0.18, 0.5, 0.82]
FPS, DUR, HOLD = 24, 3.0, 0.45
BOX = (760, 205, 1305, 855)          # right page
REST = (248, 228, 760, 852)          # left page where turned page rests

def simulate():
    dt = 1/240.0; t, v, time, rows, fired = 0.0, BOOST, 0.0, [], []
    while time < 2.0:
        v += (K*(1-t) - C*v)*dt; t += v*dt; time += dt
        f = min(1.0, max(0.0, t*t*(3-2*t)))
        while len(fired) < len(CRACKLE) and f >= CRACKLE[len(fired)]:
            fired.append({"f": CRACKLE[len(fired)], "time_s": round(time,3),
                          "gain": round(min(0.6, 0.16+0.11*abs(v)),3)})
        rows.append((time,t,v,f))
        if abs(1-t) < 0.001 and abs(v) < 0.02: break
    return rows, fired

def state_at(rows, time):
    if time <= 0: return 0.0, BOOST, 0.0
    for r in rows:
        if r[0] >= time: return r[1], r[2], r[3]
    return 1.0, 0.0, 1.0

def smooth(s): return s*s*(3-2*s)

def columns(page, f):
    """Return list of (raw_x, column_rgb) using v4 curl mapping."""
    pw = BOX[2]-BOX[0]
    h = math.sin(f*math.pi)
    radius = h*2.6*(1.35+(0.78-1.35)*h)
    ang = math.pi*f - radius*0.5
    src = np.asarray(page).astype(np.float32)
    cols = []
    for xi in range(pw):
        u = xi/pw; theta = ang + radius*u
        x = 0.8*(math.sin(theta)-math.sin(ang))/radius if radius > 0.001 else u*0.8
        sx = BOX[0] + x/0.8*pw
        shade = (1-0.5*abs(math.sin(theta))) + 0.14*math.exp(-abs(theta-math.pi/2)*2.4)
        if theta > math.pi/2:
            col = src[:, pw-1-xi]*shade*0.92   # back of sheet
        else:
            col = src[:, xi]*shade
        cols.append((sx, np.clip(col,0,255)))
    return cols

def render(base, under, page, f):
    img = base.copy(); img.paste(under, BOX[:2])
    if f <= 0.001:
        img.paste(page, BOX[:2]); return img
    out = np.asarray(img).astype(np.float32)
    if f >= 0.999:
        # turned page RESTS on left page and stays: contents back
        # continuity: landing columns read as contents page; rest matches
        # that exactly (no mirror pop), tabs cropped out of the sheet
        back = page.crop((0,0,512,page.height)).resize(
            (REST[2]-REST[0], REST[3]-REST[1]), Image.LANCZOS)
        back = Image.fromarray(np.clip(np.asarray(back).astype(np.float32)*0.97,0,255).astype(np.uint8))
        # soft shadow under resting page (offset down-left)
        sh = Image.new('L', img.size, 0)
        from PIL import ImageDraw
        ImageDraw.Draw(sh).rectangle([REST[0]-6, REST[1]+8, REST[2]-2, REST[3]+8], fill=55)
        sh = sh.filter(ImageFilter.GaussianBlur(6))
        out = out*(1-np.asarray(sh).astype(np.float32)[...,None]/255.0)
        img = Image.fromarray(out.astype(np.uint8)); img.paste(back, REST[:2])
        d = ImageDraw.Draw(img)
        d.line([(REST[0],REST[1]),(REST[0],REST[3])], fill=(214,178,190), width=3)  # page edge
        d.line([(REST[0],REST[3]),(REST[2],REST[3])], fill=(214,178,190), width=2)
        return img
    cols = columns(page, f)
    xs = [c[0] for c in cols]; raw_lo, raw_hi = min(xs), max(xs)
    # landing remap: blend interval to REST as f goes 0.8 -> 1.0
    s = smooth(min(1.0, max(0.0, (f-0.8)/0.2))) if f > 0.8 else 0.0
    lo = (1-s)*raw_lo + s*REST[0]
    hi = (1-s)*raw_hi + s*REST[2]
    top = (1-s)*BOX[1] + s*REST[1]; bot = (1-s)*BOX[3] + s*REST[3]
    # shadow cast on left page grows as page lands
    if s > 0:
        sh = Image.new('L', img.size, 0)
        from PIL import ImageDraw
        ImageDraw.Draw(sh).rectangle([lo-6, top+8, hi-2, bot+8], fill=int(55*s))
        sh = sh.filter(ImageFilter.GaussianBlur(6))
        out = out*(1-np.asarray(sh).astype(np.float32)[...,None]/255.0)
    ph = BOX[3]-BOX[1]
    for sx, col in cols:
        tx = lo + (sx-raw_lo)/max(1.0,(raw_hi-raw_lo))*(hi-lo)
        ix = int(round(tx))
        if ix < 0 or ix >= 1600: continue
        # vertical settle: resample column between top..bot
        ys = np.linspace(0, ph-1, int(round(bot-top))).astype(int)
        out[int(round(top)):int(round(top))+len(ys), ix] = col[ys]
    return Image.fromarray(np.clip(out,0,255).astype(np.uint8))

def main():
    rows, fired = simulate()
    print(json.dumps({"settle_s": round(rows[-1][0],3), "crackle": fired}))
    base = Image.open("/home/hatch/workspace/dream-girl-wave1b-20261220/proof/wave1b_hub_contents_v2.jpg").convert("RGB")
    f80 = Image.open("/tmp/dg-v5/wave2_flip_f80_v4_clean_20261220.jpg").convert("RGB")
    page, under = base.crop(BOX), f80.crop(BOX)  # under = Tammy page, Mars line fixed
    stills = {}
    proc = subprocess.Popen(["ffmpeg","-y","-f","rawvideo","-pix_fmt","rgb24",
        "-s","1600x900","-r",str(FPS),"-i","-","-c:v","libx264",
        "-pix_fmt","yuv420p","-crf","20",
        "/tmp/dg-v5/wave2_page_physics_v5_together_page_stays_clean_20261220.mp4"],
        stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for i in range(int(FPS*DUR)):
        time = i/FPS - HOLD
        t, v, f = state_at(rows, time)
        img = render(base, under, page, f)
        proc.stdin.write(np.asarray(img).tobytes())
        for target in (0.3,0.55,0.8,0.92,1.0):
            if target not in stills and f >= target:
                stills[target] = f"/tmp/dg-v5/wave2_flip_f{int(target*100)}_v5_clean_20261220.jpg"
                img.save(stills[target], quality=92)
    proc.stdin.close(); proc.wait(); assert proc.returncode == 0
    print("stills", stills)

if __name__ == "__main__":
    main()
