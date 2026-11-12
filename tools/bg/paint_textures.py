#!/usr/bin/env python3
"""Procedurally PAINT the 2D texture elements the BG sets use (no AI, no downloads).

  cloud_<tod>_<n>.png  - anime cumulus cards: sphere-cluster shading quantised to 3 tones
                         with soft edges (lit top / chosen shadow underside / rim), alpha.
  poster_<n>.png       - generic wall-poster art (STAND-IN for licensed anime / K-pop posters
                         named in CAST.md - we never paint someone else's IP).
  poster_beauway.png   - #BEAUWAY street poster (rainbow wig + cowboy hat as GRAPHIC shapes;
                         no face - character likeness is the character lane's job). STAND-IN.
  diary_paper_<v>.png  - pink diary paper (ruled, hearts, sparkles) for the opening / CUT 106.
  sign_quickie.png     - hand-painted QUICKIE MART sign board.
  graffiti_<n>.png     - skate-park tags (abstract letterforms).

Deterministic (fixed seeds). Usage: python3 tools/bg/paint_textures.py
"""
import os, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "production/backgrounds/textures")
os.makedirs(OUT, exist_ok=True)

CLOUD_PAL = {  # lit, mid, shadow, rim
    "day":   ((255,255,255), (232,236,250), (176,186,228), (255,250,240)),
    "gold":  ((255,236,206), (250,196,170), (196,140,170), (255,226,170)),
    "dusk":  ((255,196,190), (226,150,176), (126,96,156),  (255,210,170)),
    "night": ((92,96,140),   (62,64,108),   (34,34,70),    (140,140,190)),
}

def font(sz, kind="hand"):
    for f in {"hand": ["/usr/share/fonts/truetype/sand-box/google/Comic Relief/ComicRelief-Bold.ttf"],
              "sans": ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]}[kind]:
        if os.path.exists(f): return ImageFont.truetype(f, sz)
    return ImageFont.load_default()

def cloud(kind, seed, W=1024, H=512):
    """Painter's-order puffs: each billow is a sphere-shaded disc with 3 picked tones
    (lit / mid / chosen shadow) + rim; back puffs first, front puffs over them - the way
    a BG painter builds a cumulus. Flat shadowed underside."""
    rnd = random.Random(seed)
    lit, mid, sh, rim = [np.array(c, float) for c in CLOUD_PAL[kind]]
    yy, xx = np.mgrid[0:H, 0:W].astype(float)
    base_y = H*0.80
    puffs = []
    for _ in range(rnd.randint(7, 10)):  # back crown
        u = rnd.uniform(0.25, 0.75); r = rnd.uniform(60, 105)
        puffs.append((W*u, base_y - math.sin(u*math.pi)*rnd.uniform(150, 230), r))
    n = rnd.randint(8, 11)
    for i in range(n):  # front row
        t = i/(n-1); r = (math.sin(t*math.pi)*0.6+0.4)*rnd.uniform(70, 115)
        puffs.append((W*0.1 + t*W*0.8 + rnd.uniform(-20, 20), base_y - r*rnd.uniform(0.45, 0.8), r))
    puffs.sort(key=lambda p: p[1] - p[2]*0.3)  # higher = further back, drawn first
    col = np.zeros((H, W, 3)); alpha = np.zeros((H, W))
    L = np.array([-0.45, -0.8, 0.4]); L /= np.linalg.norm(L)
    def step(x, e, w=0.04): return np.clip((x - e)/w + 0.5, 0, 1)
    for cx, cy, r in puffs:
        d2 = (xx-cx)**2 + (yy-cy)**2
        m = d2 < r*r
        nx = (xx-cx)/r; ny = (yy-cy)/r; nz = np.sqrt(np.clip(1-nx**2-ny**2, 0, 1))
        shd = nx*L[0] + ny*L[1] + nz*L[2] - np.clip((yy-(base_y-90))/120, 0, 1)*0.6
        a = step(shd, 0.12); b = step(shd, 0.55)
        c = sh*(1-a[...,None]) + mid*(a*(1-b))[...,None] + lit*b[...,None]
        rimm = (nz < 0.3) & ((nx*L[0]+ny*L[1]) > 0.3)
        c[rimm] = c[rimm]*0.3 + rim*0.7
        # soft contact shadow of this puff onto what is behind it
        col[m] = c[m]; alpha[m] = 1
    alpha[yy > base_y] = 0
    img = np.dstack([np.clip(col,0,255), alpha*255.0]).astype(np.uint8)
    im = Image.fromarray(img, "RGBA")
    im.putalpha(im.split()[3].filter(ImageFilter.GaussianBlur(1.4)))
    return im

def poster(seed, W=600, H=850):
    """Six generic poster templates (anime key-visual / K-pop / manga-page / shoujo) - STAND-IN art."""
    rnd = random.Random(seed)
    pals = [((255,150,190),(50,36,80),(255,236,140)), ((120,200,250),(36,40,70),(255,120,160)),
            ((196,160,250),(255,248,250),(60,50,90)), ((250,110,110),(30,26,36),(250,240,230)),
            ((150,230,200),(40,50,90),(255,170,220)), ((255,206,120),(70,40,100),(120,210,250))]
    a, b, c = pals[seed % len(pals)]
    im = Image.new("RGB", (W, H), a); d = ImageDraw.Draw(im)
    t = seed % 6
    if t == 0:  # action key visual: burst + figure silhouette
        for i in range(16):
            ang = i/16*2*math.pi
            d.polygon([(W/2, H*0.45), (W/2+math.cos(ang)*900, H*0.45+math.sin(ang)*900),
                       (W/2+math.cos(ang+0.1)*900, H*0.45+math.sin(ang+0.1)*900)], fill=c)
        d.polygon([(W*0.3, H*0.95), (W*0.42, H*0.38), (W*0.5, H*0.3), (W*0.6, H*0.4), (W*0.72, H*0.95)], fill=b)
    elif t == 1:  # idol group: five circles on gradient
        for y in range(H):
            k = y/H; d.line([(0, y), (W, y)], fill=tuple(int(a[i]*(1-k)+c[i]*k) for i in range(3)))
        for i in range(5):
            x = W*(0.14+i*0.18); y = H*(0.42 + (0.06 if i % 2 else 0))
            d.ellipse([x-48, y-48, x+48, y+48], fill=b); d.rectangle([x-40, y+40, x+40, y+190], fill=b)
    elif t == 2:  # manga page: panels + screentone
        d.rectangle([0, 0, W, H], fill=(250, 250, 250))
        for (x0, y0, x1, y1) in [(20, 20, 580, 300), (20, 320, 290, 830), (310, 320, 580, 560), (310, 580, 580, 830)]:
            d.rectangle([x0, y0, x1, y1], outline=(20, 20, 20), width=6)
            for yy in range(y0+8, y1-4, 9):
                for xx in range(x0+8 + (yy//9 % 2)*4, x1-4, 9):
                    if rnd.random() < 0.55: d.ellipse([xx, yy, xx+3, yy+3], fill=(60, 60, 60))
        d.ellipse([W*0.2, H*0.08, W*0.45, H*0.3], fill=(20, 20, 20))
    elif t == 3:  # big crescent + stars (magical girl)
        d.rectangle([0, 0, W, H], fill=b)
        d.ellipse([W*0.18, H*0.15, W*0.82, H*0.6], fill=c); d.ellipse([W*0.3, H*0.1, W*0.95, H*0.55], fill=b)
        for _ in range(30):
            x, y, s = rnd.uniform(0, W), rnd.uniform(0, H*0.8), rnd.uniform(4, 14)
            d.polygon([(x, y-s), (x+s/3, y), (x, y+s), (x-s/3, y)], fill=a)
    elif t == 4:  # hearts pattern + bunny circle mark
        for y in range(0, H, 70):
            for x in range(0, W, 70):
                xx = x + (35 if (y//70) % 2 else 0)
                d.ellipse([xx, y, xx+18, y+18], fill=c); d.ellipse([xx+14, y, xx+32, y+18], fill=c)
                d.polygon([(xx, y+10), (xx+32, y+10), (xx+16, y+30)], fill=c)
        d.ellipse([W*0.25, H*0.3, W*0.75, H*0.65], fill=(255, 255, 255), outline=b, width=14)
    else:  # dark band poster: diagonal title stripes
        d.rectangle([0, 0, W, H], fill=b)
        for i in range(-4, 10):
            d.polygon([(i*110, H), (i*110+60, H), (i*110+460, 0), (i*110+400, 0)], fill=a)
        d.rectangle([0, H*0.35, W, H*0.55], fill=c)
    words = ["FIGHT!", "STARLIGHT", "NO.1", "DREAM", "SHINE", "CURSE", "LOVE LIVE", "NIGHT RUN"]
    d.rectangle([0, H*0.84, W, H], fill=b if t != 2 else (20, 20, 20))
    d.text((W/2, H*0.92), words[seed % len(words)], fill=c if t != 2 else (250, 250, 250), font=font(58, "sans"), anchor="mm")
    d.rectangle([3, 3, W-4, H-4], outline=(255, 255, 255), width=6)
    return im

def poster_beauway(W=700, H=1000):
    im = Image.new("RGB", (W, H), (24, 18, 40)); d = ImageDraw.Draw(im)
    bands = [(255,70,90),(255,160,60),(255,230,80),(80,220,120),(70,150,255),(170,90,255)]
    for i, c in enumerate(bands):  # rainbow wig as a graphic mass
        d.ellipse([W*0.12 - i*6, H*0.18 + i*22, W*0.88 + i*6, H*0.72 + i*22], outline=c, width=26)
    d.polygon([(W*0.18, H*0.30), (W*0.82, H*0.30), (W*0.70, H*0.16), (W*0.30, H*0.16)], fill=(150,90,50))  # cowboy hat
    d.ellipse([W*0.04, H*0.27, W*0.96, H*0.36], fill=(120,70,40))
    d.ellipse([W*0.34, H*0.36, W*0.66, H*0.62], fill=(24,18,40))  # face left blank - character lane draws it
    d.text((W/2, H*0.86), "#BEAUWAY", fill=(255,255,255), font=font(96, "hand"), anchor="mm")
    d.rectangle([5, 5, W-6, H-6], outline=(255,120,200), width=10)
    return im

def diary_paper(v, W=2560, H=1440):
    rnd = random.Random(40 + v)
    base = [(255,214,228), (255,226,236), (250,200,222)][v % 3]
    arr = np.zeros((H, W, 3), float) + np.array(base, float)
    yy, xx = np.mgrid[0:H, 0:W]
    arr += (np.sin(xx/37.0)*np.cos(yy/53.0))[..., None]*2.5  # paper tooth
    rng = np.random.default_rng(v); arr += rng.normal(0, 1.2, (H, W, 1))
    vign = ((xx/W-0.5)**2 + (yy/H-0.5)**2)[..., None]
    arr *= (1 - vign*0.35)
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im, "RGBA")
    for y in range(int(H*0.12), H, 58):
        d.line([(W*0.06, y), (W*0.97, y)], fill=(236,150,186,150), width=3)
    d.line([(W*0.11, 0), (W*0.11, H)], fill=(240,110,150,170), width=5)
    for _ in range(46):
        x, y, s = rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(18, 60)
        kind = rnd.random()
        c = rnd.choice([(255,120,170,200), (255,255,255,220), (200,140,255,180), (255,190,90,190)])
        if kind < 0.5:
            d.polygon([(x, y-s), (x+s*0.25, y-s*0.25), (x+s, y), (x+s*0.25, y+s*0.25), (x, y+s), (x-s*0.25, y+s*0.25), (x-s, y), (x-s*0.25, y-s*0.25)], fill=c)
        else:
            d.ellipse([x-s*0.5, y-s*0.4, x, y+s*0.1], fill=c); d.ellipse([x, y-s*0.4, x+s*0.5, y+s*0.1], fill=c)
            d.polygon([(x-s*0.5, y-s*0.1), (x+s*0.5, y-s*0.1), (x, y+s*0.6)], fill=c)
    return im

def sign_quickie(W=2048, H=420):
    im = Image.new("RGBA", (W, H), (250, 240, 214, 255)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W-1, H-1], outline=(200, 40, 70), width=22)
    d.text((W/2+8, H/2+8), "QUICKIE MART", fill=(90, 20, 40), font=font(210, "hand"), anchor="mm")
    d.text((W/2, H/2), "QUICKIE MART", fill=(230, 40, 80), font=font(210, "hand"), anchor="mm")
    for x in (90, W-90):
        d.polygon([(x, 120), (x+30, 200), (x+110, 210), (x+45, 260), (x+65, 340), (x, 295), (x-65, 340), (x-45, 260), (x-110, 210), (x-30, 200)], fill=(255, 200, 40))
    return im

def graffiti(seed, W=1400, H=500):
    rnd = random.Random(seed)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    word = ["SK8", "UNIV.", "DROP IN", "LOVE"][seed % 4]
    c1 = rnd.choice([(255, 90, 180), (90, 210, 255), (255, 220, 60), (140, 255, 140)])
    for dx, dy, c in ((10, 10, (30, 20, 50, 255)), (0, 0, (*c1, 255))):
        d.text((W/2+dx, H/2+dy), word, fill=c, font=font(260, "hand"), anchor="mm", stroke_width=14, stroke_fill=(255, 255, 255, 255) if dx == 0 else c)
    return im

def main():
    for kind in CLOUD_PAL:
        for i in range(4):
            cloud(kind, hash(kind) % 1000 + i if False else (sum(map(ord, kind))*10 + i)).save(os.path.join(OUT, f"cloud_{kind}_{i}.png"))
    for i in range(12):
        poster(i).save(os.path.join(OUT, f"poster_{i}.png"))
    poster_beauway().save(os.path.join(OUT, "poster_beauway.png"))
    for v in range(2):
        diary_paper(v).save(os.path.join(OUT, f"diary_paper_{v}.jpg"), quality=92)
    sign_quickie().save(os.path.join(OUT, "sign_quickie.png"))
    for i in range(4):
        graffiti(i).save(os.path.join(OUT, f"graffiti_{i}.png"))
    print("textures ->", OUT)

if __name__ == "__main__":
    main()
