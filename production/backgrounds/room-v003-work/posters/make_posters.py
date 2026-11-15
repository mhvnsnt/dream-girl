#!/usr/bin/env python3
"""36 unique posters for Tammy's room (Dream Girl, Blender 5.2).
Procedural PIL only, deterministic (fixed seeds), 600x850 PNG.
Original art only -- evokes inspirations, never copies/traces copyrighted art.
u00-u07: the 8 kept designs from production/backgrounds/textures/poster_0..11.png
  (own-eyes check 2026-11-14: the 12 files are 6 templates, seeds 0-5 repeated at 6-11;
   kept 8 = those 6 templates + 2 motif-extractions from the manga template:
   black-rectangle and black-circle, each with its own layout).
u08-u35: 28 new unique designs.
"""
import math, os, random
from PIL import Image, ImageDraw, ImageFont

W, H = 600, 850
OUT = os.path.dirname(os.path.abspath(__file__))
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
CJK = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"

def font(sz, cjk=False):
    try:
        return ImageFont.truetype(CJK if cjk else SANS, sz, index=0) if cjk else ImageFont.truetype(SANS, sz)
    except Exception:
        return ImageFont.load_default()

def vgrad(d, top, bot, y0=0, y1=H):
    for y in range(y0, y1):
        k = (y - y0) / max(1, y1 - y0)
        d.line([(0, y), (W, y)], fill=tuple(int(top[i] * (1 - k) + bot[i] * k) for i in range(3)))

def rays(d, cx, cy, n, c1, c2, r=1100):
    for i in range(n):
        a0 = i / n * 2 * math.pi
        a1 = a0 + math.pi / n
        d.polygon([(cx, cy), (cx + math.cos(a0) * r, cy + math.sin(a0) * r),
                   (cx + math.cos(a1) * r, cy + math.sin(a1) * r)], fill=c1 if i % 2 == 0 else c2)

def star(d, x, y, r, col):
    d.polygon([(x, y - r), (x + r * 0.28, y - r * 0.28), (x + r, y), (x + r * 0.28, y + r * 0.28),
               (x, y + r), (x - r * 0.28, y + r * 0.28), (x - r, y), (x - r * 0.28, y - r * 0.28)], fill=col)

def sparkle(d, x, y, s, col):
    d.polygon([(x, y - s), (x + s * 0.25, y - s * 0.25), (x + s, y), (x + s * 0.25, y + s * 0.25),
               (x, y + s), (x - s * 0.25, y + s * 0.25), (x - s, y), (x - s * 0.25, y - s * 0.25)], fill=col)

def heart(d, x, y, s, col):
    d.ellipse([x - s, y - s * 0.7, x, y + s * 0.3], fill=col)
    d.ellipse([x, y - s * 0.7, x + s, y + s * 0.3], fill=col)
    d.polygon([(x - s, y), (x + s, y), (x, y + s * 1.1)], fill=col)

def moon(d, cx, cy, r, col, bg):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
    d.ellipse([cx - r * 0.55, cy - r * 1.15, cx + r * 1.05, cy + r * 0.85], fill=bg)

def band(d, word, bg=(32, 26, 54), fg=(255, 255, 255), sz=56):
    d.rectangle([0, H * 0.84, W, H], fill=bg)
    d.text((W / 2, H * 0.92), word, fill=fg, font=font(sz), anchor="mm")

def frame(d, col=(255, 255, 255), w=6):
    d.rectangle([3, 3, W - 4, H - 4], outline=col, width=w)

def txt(d, x, y, s, t, col, anchor="mm", cjk=False):
    d.text((x, y), t, fill=col, font=font(s, cjk), anchor=anchor)

def new(bg):
    im = Image.new("RGB", (W, H), bg)
    return im, ImageDraw.Draw(im)

# ---------------- KEPT 8 (from existing poster_0..11.png) ----------------
def k_tower():
    im, d = new((255, 150, 190))
    rays(d, 300, 380, 18, (255, 150, 190), (255, 236, 140))
    d.polygon([(180, 800), (252, 330), (300, 260), (348, 330), (420, 800)], fill=(50, 36, 80))
    band(d, "FIGHT!", (50, 36, 80), (255, 236, 140)); frame(d); return im

def k_gradient():
    im, d = new((120, 200, 250)); vgrad(d, (120, 200, 250), (255, 120, 160))
    for i in range(5):
        x = 84 + i * 108; y = 360 + (50 if i % 2 else 0)
        d.ellipse([x - 48, y - 48, x + 48, y + 48], fill=(36, 40, 70))
        d.rectangle([x - 40, y + 40, x + 40, y + 190], fill=(36, 40, 70))
    band(d, "STARLIGHT", (36, 40, 70), (255, 120, 160), 52); frame(d); return im

def k_manga():
    im, d = new((250, 250, 250)); rnd = random.Random(2)
    for (x0, y0, x1, y1) in [(20, 20, 580, 300), (20, 320, 290, 700), (310, 320, 580, 500), (310, 520, 580, 700)]:
        d.rectangle([x0, y0, x1, y1], outline=(20, 20, 20), width=6)
        for yy in range(y0 + 8, y1 - 4, 9):
            for xx in range(x0 + 8 + (yy // 9 % 2) * 4, x1 - 4, 9):
                if rnd.random() < 0.55: d.ellipse([xx, yy, xx + 3, yy + 3], fill=(60, 60, 60))
    d.ellipse([150, 70, 290, 250], fill=(20, 20, 20))
    band(d, "NO.1", (20, 20, 20)); frame(d, (20, 20, 20)); return im

def k_crescent():
    im, d = new((24, 20, 40)); rnd = random.Random(3)
    for _ in range(30):
        x, y, s = rnd.uniform(0, W), rnd.uniform(0, 680), rnd.uniform(4, 14)
        d.polygon([(x, y - s), (x + s / 3, y), (x, y + s), (x - s / 3, y)], fill=(255, 120, 160))
    moon(d, 300, 330, 150, (255, 240, 220), (24, 20, 40))
    band(d, "DREAM", (24, 20, 40)); frame(d); return im

def k_circle():
    im, d = new((140, 210, 250))
    for y in range(0, 720, 64):
        for x in range(0, W, 64):
            heart(d, x + (32 if (y // 64) % 2 else 0), y + 32, 13, (255, 140, 190))
    d.ellipse([180, 260, 420, 500], fill=(255, 255, 255), outline=(36, 40, 70), width=12)
    heart(d, 300, 380, 55, (255, 120, 170))
    band(d, "SHINE", (36, 40, 70), (255, 170, 220)); frame(d); return im

def k_stripes():
    im, d = new((70, 40, 100))
    for i in range(-4, 10):
        d.polygon([(i * 110, H), (i * 110 + 60, H), (i * 110 + 460, 0), (i * 110 + 400, 0)], fill=(255, 206, 120))
    d.rectangle([0, 300, W, 430], fill=(120, 210, 250))
    band(d, "CURSE", (70, 40, 100), (120, 210, 250)); frame(d); return im

def k_blackrect():
    # motif-extraction from the manga template: the big black rectangle panel
    im, d = new((250, 250, 250))
    d.rectangle([40, 40, 560, 700], fill=(20, 20, 20), outline=(255, 120, 170), width=10)
    d.rectangle([90, 180, 510, 560], fill=(20, 20, 20), outline=(255, 255, 255), width=6)
    for x, y in [(130, 220), (470, 220), (130, 520), (470, 520)]:
        sparkle(d, x, y, 20, (255, 236, 140))
    star(d, 300, 370, 110, (255, 236, 140))
    star(d, 300, 370, 55, (255, 120, 170))
    band(d, "LOVE LIVE", (20, 20, 20), (255, 236, 140), 52); frame(d, (20, 20, 20)); return im

def k_blackcircle():
    # motif-extraction from the manga template: the big black circle/oval
    im, d = new((255, 240, 245)); rnd = random.Random(9)
    for yy in range(10, 710, 12):
        for xx in range(10 + (yy // 12 % 2) * 6, 590, 12):
            if rnd.random() < 0.4: d.ellipse([xx, yy, xx + 3, yy + 3], fill=(255, 120, 170))
    d.ellipse([130, 130, 470, 610], fill=(20, 20, 20))
    d.ellipse([130, 130, 470, 610], outline=(255, 120, 170), width=8)
    moon(d, 300, 370, 95, (255, 240, 220), (20, 20, 20))
    band(d, "NIGHT RUN", (20, 20, 20), (120, 210, 250), 52); frame(d, (20, 20, 20)); return im

KEPT = [k_tower, k_gradient, k_manga, k_crescent, k_circle, k_stripes, k_blackrect, k_blackcircle]

# ---------------- NEW 28 ----------------
def n_crescent_ribbons():  # Sailor Moon-style crescent + ribbons
    im, d = new((30, 20, 70))
    for x, y, s, c in [(80, 120, 16, (255, 236, 140)), (520, 100, 12, (255, 255, 255)), (90, 600, 12, (255, 255, 255)), (510, 620, 16, (255, 236, 140)), (300, 80, 10, (255, 150, 190))]:
        star(d, x, y, s, c)
    # flowing ribbons (smooth sine waves, many points)
    for k, c in enumerate([(255, 120, 180), (120, 200, 255), (255, 220, 90)]):
        y0 = 250 + k * 130
        pts = [(40 + t * 22, y0 + int(42 * math.sin(t * 0.35 + k * 1.3))) for t in range(25)]
        d.line(pts, fill=c, width=24, joint="curve")
    moon(d, 300, 330, 130, (255, 236, 140), (30, 20, 70))
    d.ellipse([255, 285, 345, 375], fill=(255, 150, 190))
    heart(d, 300, 335, 26, (255, 255, 255))
    band(d, "CRESCENT", (30, 20, 70), (255, 236, 140)); frame(d); return im

def n_energy():  # DBZ-style energy burst
    im, d = new((255, 240, 120))
    rays(d, 300, 380, 24, (255, 240, 120), (255, 90, 40))
    d.ellipse([120, 200, 480, 560], fill=(255, 255, 255), outline=(255, 90, 40), width=10)
    d.ellipse([180, 260, 420, 500], fill=(255, 140, 40))
    d.ellipse([230, 310, 370, 450], fill=(255, 240, 120))
    star(d, 300, 380, 60, (255, 255, 255))
    for x, y in [(110, 150), (490, 170), (90, 560), (510, 580)]:
        sparkle(d, x, y, 26, (255, 255, 255))
    band(d, "ENERGY", (200, 40, 20), (255, 240, 120)); frame(d); return im

def n_swirl():  # Naruto-style swirl / leaf
    im, d = new((40, 120, 60))
    for i in range(90):
        t = i / 90 * 6.5 * math.pi
        r = 12 + i * 3.1
        x, y = 300 + r * math.cos(t), 370 + r * math.sin(t) * 0.9
        d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=(120, 230, 90) if i % 2 else (255, 220, 60))
    d.ellipse([240, 310, 360, 430], fill=(40, 120, 60))
    # leaf
    d.polygon([(300, 330), (360, 380), (300, 430), (245, 380)], fill=(60, 200, 80))
    d.line([(300, 335), (300, 425)], fill=(20, 80, 40), width=6)
    band(d, "SWIRL", (40, 120, 60), (255, 220, 60)); frame(d); return im

def n_flame():  # Yu Yu Hakusho-style spirit flame
    im, d = new((16, 16, 48))
    d.ellipse([90, 180, 510, 640], fill=(30, 60, 160))  # glow
    # one big wavy-edged flame: left/right edges bow out and in like a tongue of fire
    pts_l, pts_r = [], []
    for i in range(21):
        t = i / 20  # 0 bottom -> 1 tip
        y = 620 - t * 400
        wdt = 150 * (1 - t) * (0.75 + 0.35 * math.sin(t * 9))
        pts_l.append((300 - wdt, y)); pts_r.append((300 + wdt, y))
    d.polygon(pts_l + list(reversed(pts_r)), fill=(90, 160, 255))
    pts_l, pts_r = [], []
    for i in range(21):
        t = i / 20
        y = 620 - t * 290
        wdt = 85 * (1 - t) * (0.8 + 0.3 * math.sin(t * 9 + 1))
        pts_l.append((300 - wdt, y)); pts_r.append((300 + wdt, y))
    d.polygon(pts_l + list(reversed(pts_r)), fill=(220, 240, 255))
    d.ellipse([255, 480, 345, 570], fill=(255, 255, 255))
    star(d, 300, 525, 26, (40, 90, 255))
    band(d, "SPIRIT", (16, 16, 48), (150, 200, 255)); frame(d); return im

def n_spiral():  # Junji Ito-style spiral
    im, d = new((245, 245, 240)); rnd = random.Random(12)
    for i in range(220):
        t = i / 220 * 9 * math.pi
        r = 8 + i * 1.55
        x, y = 300 + r * math.cos(t), 360 + r * math.sin(t)
        d.ellipse([x - 11, y - 11, x + 11, y + 11], fill=(15, 15, 15))
    d.ellipse([270, 330, 330, 390], fill=(245, 245, 240))
    d.ellipse([285, 345, 315, 375], fill=(15, 15, 15))
    for _ in range(14):
        sparkle(d, rnd.uniform(40, 560), rnd.uniform(40, 680), rnd.uniform(8, 18), (200, 40, 60))
    band(d, "SPIRAL", (15, 15, 15), (245, 245, 240)); frame(d, (15, 15, 15)); return im

def n_bunny():  # Sanrio / Hello Kitty-style bunny face
    im, d = new((255, 214, 228))
    for x, y in [(80, 100), (520, 110), (70, 620), (530, 610)]:
        heart(d, x, y, 20, (255, 255, 255))
    d.ellipse([190, 120, 260, 330], fill=(255, 255, 255), outline=(255, 120, 170), width=8)  # ears
    d.ellipse([340, 120, 410, 330], fill=(255, 255, 255), outline=(255, 120, 170), width=8)
    d.ellipse([150, 280, 450, 580], fill=(255, 255, 255), outline=(255, 120, 170), width=8)
    d.ellipse([215, 400, 245, 430], fill=(30, 30, 30)); d.ellipse([355, 400, 385, 430], fill=(30, 30, 30))
    d.polygon([(285, 450), (315, 450), (300, 468)], fill=(255, 120, 170))
    d.arc([250, 460, 350, 520], 0, 180, fill=(30, 30, 30), width=6)
    d.polygon([(430, 300), (470, 330), (425, 350)], fill=(255, 200, 40))  # bow
    d.polygon([(430, 300), (395, 335), (430, 360)], fill=(255, 200, 40))
    d.ellipse([420, 315, 445, 345], fill=(255, 120, 170))
    band(d, "BUNNY", (255, 120, 170), (255, 255, 255)); frame(d); return im

def n_logo():  # Dream Girl logo: bunny with heart on cheek, clean thick circle
    im, d = new((255, 245, 250))
    d.ellipse([80, 90, 520, 530], outline=(255, 120, 180), width=22)
    d.ellipse([230, 180, 290, 320], fill=(255, 255, 255), outline=(40, 30, 60), width=6)
    d.ellipse([310, 180, 370, 320], fill=(255, 255, 255), outline=(40, 30, 60), width=6)
    d.ellipse([190, 300, 410, 540], fill=(255, 255, 255), outline=(40, 30, 60), width=6)
    d.ellipse([250, 400, 280, 425], fill=(40, 30, 60)); d.ellipse([320, 400, 350, 425], fill=(40, 30, 60))
    heart(d, 375, 470, 26, (255, 60, 120))  # heart on cheek
    d.polygon([(292, 455), (308, 455), (300, 470)], fill=(255, 60, 120))
    txt(d, 300, 640, 64, "dream girl", (40, 30, 60))
    band(d, "DREAM GIRL", (40, 30, 60), (255, 150, 190), 52); frame(d, (255, 120, 180)); return im

def n_quezada():  # Quezada point silhouette: dreadlocks, pointing hand
    im, d = new((255, 180, 60))
    rays(d, 300, 300, 12, (255, 180, 60), (255, 220, 120))
    # head + thick dreadlocks
    d.ellipse([225, 140, 375, 290], fill=(30, 20, 40))
    for i in range(6):
        x = 220 + i * 26
        d.rectangle([x, 220, x + 24, 440 + (50 if i % 2 else 0)], fill=(30, 20, 40))
        d.ellipse([x - 2, 425 + (50 if i % 2 else 0), x + 26, 455 + (50 if i % 2 else 0)],
                  fill=(255, 120, 200) if i % 3 == 0 else (120, 200, 255))
    # body + thick pointing arm to the right
    d.polygon([(220, 440), (380, 440), (410, 700), (190, 700)], fill=(30, 20, 40))
    d.polygon([(350, 470), (520, 390), (530, 440), (370, 530)], fill=(30, 20, 40))
    d.polygon([(520, 390), (585, 410), (525, 445)], fill=(30, 20, 40))
    d.ellipse([300, 480, 330, 510], fill=(255, 236, 140))  # chest mark
    band(d, "POINT!", (30, 20, 40), (255, 220, 120)); frame(d); return im

def n_buckle():  # Janae buckle: glossy cartoon-face belt buckle
    im, d = new((255, 150, 200))
    d.rectangle([0, 330, W, 520], fill=(60, 40, 90))  # belt
    for x in range(0, W, 60):
        d.ellipse([x + 20, 400, x + 40, 420], fill=(255, 220, 90))
    d.rounded_rectangle([110, 180, 490, 620], radius=60, fill=(255, 255, 255), outline=(255, 220, 90), width=14)
    d.ellipse([200, 240, 400, 440], fill=(255, 214, 228), outline=(60, 40, 90), width=6)  # cartoon face
    d.ellipse([235, 310, 270, 345], fill=(30, 30, 30)); d.ellipse([330, 310, 365, 345], fill=(30, 30, 30))
    d.ellipse([245, 315, 258, 328], fill=(255, 255, 255)); d.ellipse([340, 315, 353, 328], fill=(255, 255, 255))
    d.arc([250, 360, 350, 430], 0, 180, fill=(30, 30, 30), width=8)
    for x, y in [(170, 480), (430, 480), (300, 540)]:
        heart(d, x, y, 18, (255, 60, 120))
    sparkle(d, 150, 240, 24, (255, 220, 90)); sparkle(d, 450, 240, 24, (255, 220, 90))
    band(d, "BUCKLE", (60, 40, 90), (255, 220, 90)); frame(d); return im

def n_valerie():  # Valerie cat: goth catgirl, NO face visible -- hair covers eyes, fangs hint
    im, d = new((24, 16, 40))
    d.polygon([(190, 260), (230, 90), (300, 220)], fill=(40, 30, 60))  # cat ears
    d.polygon([(410, 260), (370, 90), (300, 220)], fill=(40, 30, 60))
    d.polygon([(210, 230), (235, 130), (275, 205)], fill=(255, 120, 180))
    d.polygon([(390, 230), (365, 130), (325, 205)], fill=(255, 120, 180))
    d.ellipse([150, 200, 450, 620], fill=(230, 220, 245))  # hair mass
    d.polygon([(150, 350), (450, 350), (450, 620), (150, 620)], fill=(230, 220, 245))
    # five wide hair strands covering the eyes, pointed ends
    for i, x in enumerate(range(165, 450, 58)):
        d.polygon([(x, 330), (x + 44, 330), (x + 36, 520), (x + 22, 545), (x + 8, 520)], fill=(40, 30, 60))
    # mouth + fangs hint only
    d.ellipse([255, 540, 345, 580], fill=(120, 40, 60))
    d.polygon([(275, 545), (290, 545), (282, 568)], fill=(255, 255, 255))
    d.polygon([(310, 545), (325, 545), (318, 568)], fill=(255, 255, 255))
    heart(d, 300, 660, 20, (255, 60, 120))
    band(d, "VALERIE", (24, 16, 40), (255, 120, 180)); frame(d); return im

def n_diary():  # Tammy diary (pink diary + pen)
    im, d = new((255, 226, 236))
    d.rounded_rectangle([110, 120, 490, 660], radius=30, fill=(255, 120, 180), outline=(180, 40, 100), width=8)
    d.rounded_rectangle([140, 150, 460, 630], radius=20, fill=(255, 245, 250))
    for y in range(230, 600, 52):
        d.line([(170, y), (430, y)], fill=(236, 150, 186), width=3)
    txt(d, 300, 195, 34, "dear diary,", (60, 40, 90))
    heart(d, 300, 420, 40, (255, 60, 120))
    sparkle(d, 180, 220, 18, (255, 200, 40)); sparkle(d, 420, 560, 18, (255, 200, 40))
    # pen across the diary
    d.polygon([(120, 640), (480, 560), (500, 590), (140, 670)], fill=(60, 40, 90))
    d.polygon([(480, 560), (540, 545), (500, 590)], fill=(255, 220, 90))
    band(d, "DIARY", (180, 40, 100), (255, 255, 255)); frame(d); return im

def n_skate():  # Montray skateboard
    im, d = new((120, 200, 250))
    d.rectangle([0, 560, W, 700], fill=(90, 90, 110))  # ground
    d.line([(0, 560), (W, 560)], fill=(255, 255, 255), width=6)
    # deck, tilted
    d.polygon([(110, 480), (490, 380), (500, 420), (120, 520)], fill=(255, 120, 60), outline=(30, 30, 30))
    d.polygon([(110, 480), (490, 380), (500, 420), (120, 520)], outline=(30, 30, 30))
    for x, y in [(200, 500), (400, 445)]:
        d.ellipse([x - 28, y - 10, x + 28, y + 34], fill=(30, 30, 30))
    star(d, 300, 220, 90, (255, 236, 140))
    star(d, 300, 220, 45, (255, 120, 60))
    for x, y in [(90, 140), (510, 150), (120, 300)]:
        sparkle(d, x, y, 20, (255, 255, 255))
    band(d, "SKATE", (30, 30, 60), (255, 236, 140)); frame(d); return im

def n_boochie():  # Boochie, comedic villain: grin + cape, joke crown
    im, d = new((120, 40, 160))
    d.polygon([(300, 120), (520, 700), (80, 700)], fill=(200, 30, 60))  # cape
    d.ellipse([210, 140, 390, 320], fill=(255, 220, 180))  # face
    d.ellipse([245, 210, 275, 240], fill=(30, 30, 30)); d.ellipse([325, 210, 355, 240], fill=(30, 30, 30))
    d.polygon([(240, 260), (360, 260), (300, 320)], fill=(255, 255, 255))  # big grin
    d.polygon([(260, 262), (272, 262), (266, 285)], fill=(30, 30, 30))
    d.polygon([(300, 262), (312, 262), (306, 288)], fill=(30, 30, 30))
    d.polygon([(330, 262), (342, 262), (336, 285)], fill=(30, 30, 30))
    # crooked party crown
    d.polygon([(230, 150), (250, 80), (280, 140), (310, 70), (340, 140), (370, 85), (375, 155)], fill=(255, 220, 90))
    star(d, 120, 140, 26, (255, 236, 140)); star(d, 480, 130, 26, (255, 236, 140))
    band(d, "BOOCHIE", (120, 40, 160), (255, 220, 90)); frame(d); return im

def n_vinyl():  # Terico vinyl record
    im, d = new((255, 200, 90))
    d.ellipse([80, 110, 520, 550], fill=(20, 20, 20))
    for r in (200, 170, 140, 110):
        d.ellipse([300 - r, 330 - r, 300 + r, 330 + r], outline=(80, 80, 80), width=3)
    d.ellipse([240, 270, 360, 390], fill=(255, 60, 120))
    d.ellipse([290, 320, 310, 340], fill=(255, 255, 255))
    sparkle(d, 130, 170, 22, (255, 255, 255)); sparkle(d, 470, 500, 22, (255, 255, 255))
    txt(d, 300, 620, 40, "SIDE A", (30, 30, 30))
    band(d, "VINYL", (20, 20, 20), (255, 200, 90)); frame(d); return im

def n_ozzie():  # Ozzie: zombie / wig -- green face, rainbow wig, stitches
    im, d = new((40, 40, 60))
    for i, c in enumerate([(255, 70, 90), (255, 160, 60), (255, 230, 80), (80, 220, 120), (70, 150, 255), (170, 90, 255)]):
        d.ellipse([120 - i * 4, 110 + i * 26, 480 + i * 4, 420 + i * 26], outline=c, width=20)
    d.ellipse([215, 260, 385, 430], fill=(140, 200, 120))  # zombie-green face
    d.ellipse([250, 320, 280, 345], fill=(255, 255, 255)); d.ellipse([320, 320, 350, 345], fill=(255, 255, 255))
    d.ellipse([258, 328, 272, 342], fill=(30, 30, 30)); d.ellipse([328, 328, 342, 342], fill=(30, 30, 30))
    d.line([(250, 390), (350, 390)], fill=(30, 30, 30), width=6)  # stitched mouth
    for x in range(265, 350, 18):
        d.line([(x, 380), (x, 400)], fill=(30, 30, 30), width=4)
    band(d, "OZZIE", (40, 40, 60), (140, 220, 120)); frame(d); return im

def n_diarypage():  # diary page with handwriting
    im, d = new((255, 240, 248))
    d.rectangle([60, 40, 540, 700], fill=(255, 255, 255), outline=(255, 120, 180), width=6)
    for y in range(140, 680, 56):
        d.line([(90, y), (510, y)], fill=(236, 150, 186), width=3)
    d.line([(120, 40), (120, 700)], fill=(240, 110, 150), width=4)
    lines = [("today was", 30), ("the BEST day", 44), ("ever. pink sky,", 30), ("new song,", 30), ("new wig. <3", 34)]
    y = 130
    for t, s in lines:
        txt(d, 140, y, s, t, (90, 40, 90), anchor="la")
        y += 56
    heart(d, 480, 600, 30, (255, 60, 120))
    sparkle(d, 480, 130, 20, (255, 200, 40))
    band(d, "DEAR DIARY", (255, 120, 180), (255, 255, 255), 52); frame(d); return im

def n_galaxy():  # galaxy projector stars
    im, d = new((16, 12, 50)); rnd = random.Random(17)
    for _ in range(160):
        x, y = rnd.uniform(10, 590), rnd.uniform(10, 690)
        c = rnd.choice([(255, 255, 255), (180, 200, 255), (255, 200, 230), (255, 236, 140)])
        s = rnd.uniform(2, 9)
        d.ellipse([x - s, y - s, x + s, y + s], fill=c)
    for cx, cy, r, c in [(180, 260, 90, (120, 80, 220)), (420, 420, 110, (200, 60, 160)), (300, 180, 70, (60, 120, 220))]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=c, width=26)
    star(d, 300, 350, 70, (255, 255, 255)); star(d, 300, 350, 34, (255, 220, 90))
    band(d, "GALAXY", (16, 12, 50), (200, 160, 255)); frame(d); return im

def n_strawberry():  # strawberry garland
    im, d = new((255, 236, 240))
    # garland string
    d.arc([40, 60, 560, 260], 0, 180, fill=(60, 120, 60), width=8)
    for i in range(6):
        x = 90 + i * 84; y = 150 + int(60 * math.sin(i / 5 * math.pi))
        d.polygon([(x, y), (x + 44, y), (x + 22, y + 62)], fill=(255, 60, 90))  # berry
        d.polygon([(x + 8, y - 6), (x + 36, y - 6), (x + 22, y + 14)], fill=(60, 160, 80))
        d.ellipse([x + 12, y + 20, x + 17, y + 25], fill=(255, 255, 255))
        d.ellipse([x + 26, y + 34, x + 31, y + 39], fill=(255, 255, 255))
    heart(d, 300, 420, 110, (255, 60, 90))
    heart(d, 300, 420, 60, (255, 150, 190))
    txt(d, 300, 580, 44, "sweet!", (200, 40, 80))
    band(d, "BERRY", (200, 40, 80), (255, 255, 255)); frame(d); return im

def n_wigs():  # wig stand: blue / black / pink / red wigs
    im, d = new((255, 240, 250))
    d.rectangle([0, 620, W, 700], fill=(200, 160, 200))  # shelf
    cols = [(70, 150, 255), (30, 30, 40), (255, 120, 200), (255, 60, 60)]
    for i, c in enumerate(cols):
        x = 60 + i * 135
        d.rectangle([x + 45, 560, x + 75, 620], fill=(120, 90, 60))  # stand
        d.ellipse([x, 290, x + 120, 470], fill=c)
        d.polygon([(x, 380), (x + 120, 380), (x + 120, 540), (x + 100, 570), (x + 80, 540),
                   (x + 60, 570), (x + 40, 540), (x + 20, 570), (x, 540)], fill=c)
    band(d, "WIGS", (60, 40, 90), (255, 150, 200)); frame(d); return im

def n_tablet():  # tablet drawing
    im, d = new((40, 60, 120))
    d.rounded_rectangle([80, 130, 520, 620], radius=36, fill=(20, 20, 30), outline=(255, 255, 255), width=8)
    d.rounded_rectangle([110, 160, 490, 590], radius=20, fill=(255, 245, 250))
    # drawing on screen: bunny sketch
    d.ellipse([230, 210, 280, 330], fill=(255, 255, 255), outline=(255, 120, 180), width=5)
    d.ellipse([320, 210, 370, 330], fill=(255, 255, 255), outline=(255, 120, 180), width=5)
    d.ellipse([220, 300, 380, 460], fill=(255, 255, 255), outline=(255, 120, 180), width=5)
    d.ellipse([265, 360, 290, 385], fill=(40, 30, 60)); d.ellipse([310, 360, 335, 385], fill=(40, 30, 60))
    heart(d, 355, 420, 14, (255, 60, 120))
    # stylus
    d.polygon([(470, 480), (560, 600), (545, 615), (455, 495)], fill=(255, 220, 90))
    sparkle(d, 120, 120, 18, (255, 255, 255)); sparkle(d, 500, 90, 18, (255, 255, 255))
    band(d, "DRAW", (40, 60, 120), (255, 255, 255)); frame(d); return im

def n_flipphone():  # flip phone
    im, d = new((255, 150, 200))
    d.rounded_rectangle([190, 90, 410, 380], radius=30, fill=(255, 255, 255), outline=(60, 40, 90), width=8)
    d.rounded_rectangle([200, 100, 400, 370], radius=24, fill=(140, 220, 255))
    heart(d, 300, 235, 70, (255, 60, 120)); heart(d, 300, 235, 34, (255, 255, 255))
    d.rounded_rectangle([190, 400, 410, 660], radius=30, fill=(255, 255, 255), outline=(60, 40, 90), width=8)
    for r in range(3):
        for c in range(3):
            d.ellipse([225 + c * 55, 440 + r * 62, 265 + c * 55, 480 + r * 62], fill=(255, 150, 200))
    d.ellipse([270, 625, 330, 650], fill=(60, 40, 90))
    band(d, "CALL ME", (60, 40, 90), (255, 255, 255)); frame(d); return im

def n_choker():  # choker: spiked bat-wing heart
    im, d = new((30, 20, 40))
    d.polygon([(120, 300), (220, 180), (300, 300)], fill=(60, 30, 80))  # bat wings
    d.polygon([(480, 300), (380, 180), (300, 300)], fill=(60, 30, 80))
    d.polygon([(120, 300), (220, 180), (300, 300)], outline=(255, 120, 180), width=4)
    d.polygon([(480, 300), (380, 180), (300, 300)], outline=(255, 120, 180), width=4)
    # band
    d.rectangle([60, 320, 540, 380], fill=(20, 20, 20), outline=(255, 120, 180), width=5)
    for x in range(100, 540, 55):
        d.polygon([(x, 320), (x + 14, 285), (x + 28, 320)], fill=(200, 200, 220))
    heart(d, 300, 470, 80, (255, 60, 120))
    heart(d, 300, 470, 40, (255, 255, 255))
    band(d, "CHOKER", (30, 20, 40), (255, 120, 180)); frame(d); return im

def n_boots():  # platform boots
    im, d = new((255, 220, 240))
    for bx in (130, 330):
        # boot body, lighter purple so it reads against the sole
        d.polygon([(bx + 15, 560), (bx + 125, 560), (bx + 125, 240), (bx + 15, 240)], fill=(140, 80, 190))
        d.polygon([(bx + 15, 560), (bx + 125, 560), (bx + 160, 640), (bx + 15, 640)], fill=(140, 80, 190))
        for y in range(280, 540, 52):
            d.line([(bx + 15, y), (bx + 125, y)], fill=(255, 220, 90), width=6)
        d.ellipse([bx + 55, 300, bx + 85, 330], fill=(255, 220, 90))
        # platform sole drawn LAST so it stays visible under the toe
        d.rectangle([bx, 600, bx + 165, 645], fill=(255, 255, 255), outline=(30, 30, 40), width=5)
        d.rectangle([bx, 600, bx + 165, 618], fill=(255, 120, 180))
    star(d, 300, 140, 40, (255, 200, 40))
    band(d, "BOOTS", (60, 40, 90), (255, 220, 240)); frame(d); return im

def n_recordshop():  # record shop
    im, d = new((255, 214, 140))
    d.rectangle([0, 0, W, 130], fill=(200, 40, 60))
    txt(d, 300, 65, 56, "RECORDS", (255, 255, 255))
    # crates of vinyl
    for ci, cx in enumerate((70, 230, 390)):
        d.rectangle([cx, 480, cx + 140, 660], fill=(120, 70, 40), outline=(60, 30, 10), width=5)
        for k, c in enumerate([(255, 120, 180), (120, 200, 255), (255, 220, 90), (140, 230, 140)]):
            d.polygon([(cx + 12 + k * 32, 480), (cx + 38 + k * 32, 480), (cx + 30 + k * 32, 380), (cx + 4 + k * 32, 380)], fill=c)
    d.ellipse([230, 180, 370, 320], fill=(20, 20, 20))
    d.ellipse([280, 230, 320, 270], fill=(255, 60, 120))
    band(d, "RECORDS", (200, 40, 60), (255, 255, 255)); frame(d); return im

def n_bowl():  # skate park bowl
    im, d = new((140, 220, 255))
    d.ellipse([40, 380, 560, 700], fill=(200, 200, 210), outline=(255, 255, 255), width=8)
    d.ellipse([110, 430, 490, 650], fill=(120, 120, 140))
    d.ellipse([200, 480, 400, 600], fill=(70, 70, 90))
    # skater leaning into the bowl, BIG: head, torso, bent legs, angled board
    d.ellipse([245, 210, 325, 290], fill=(30, 30, 40))
    d.polygon([(260, 285), (310, 285), (345, 430), (300, 440)], fill=(30, 30, 40))
    d.polygon([(300, 430), (350, 380), (370, 400), (325, 460)], fill=(30, 30, 40))
    d.polygon([(290, 440), (330, 470), (310, 500), (275, 480)], fill=(30, 30, 40))
    d.polygon([(210, 500), (390, 450), (400, 478), (220, 528)], fill=(255, 120, 60))
    d.ellipse([205, 505, 235, 535], fill=(30, 30, 40)); d.ellipse([375, 455, 405, 485], fill=(30, 30, 40))
    for x, y in [(90, 120), (510, 110), (300, 90)]:
        sparkle(d, x, y, 22, (255, 255, 255))
    band(d, "BOWL", (30, 40, 80), (255, 255, 255)); frame(d); return im

def n_quickie():  # Quickie Mart sign
    im, d = new((250, 240, 214))
    d.rectangle([30, 200, 570, 480], fill=(255, 255, 255), outline=(200, 40, 70), width=14)
    txt(d, 300, 300, 62, "QUICKIE", (230, 40, 80))
    txt(d, 300, 390, 62, "MART", (230, 40, 80))
    for x in (110, 490):
        star(d, x, 340, 34, (255, 200, 40))
    txt(d, 300, 560, 36, "OPEN 24 HRS", (90, 20, 40))
    d.rectangle([60, 600, 540, 640], fill=(200, 40, 70))
    band(d, "QUICKIE MART", (200, 40, 70), (255, 255, 255), 48); frame(d, (200, 40, 70)); return im

def n_dusk():  # town street at dusk
    im, d = new((255, 170, 120)); vgrad(d, (90, 60, 140), (255, 170, 120), 0, 560)
    d.ellipse([430, 90, 540, 200], fill=(255, 220, 140))  # low sun
    # skyline
    for x, wdt, hgt in [(30, 90, 260), (140, 70, 330), (230, 110, 220), (360, 80, 300), (460, 100, 240)]:
        d.rectangle([x, 560 - hgt, x + wdt, 560], fill=(50, 30, 80))
        for wy in range(560 - hgt + 30, 540, 44):
            for wx in range(x + 14, x + wdt - 10, 28):
                d.rectangle([wx, wy, wx + 12, wy + 16], fill=(255, 220, 90))
    d.rectangle([0, 560, W, 700], fill=(40, 30, 60))  # street
    d.line([(300, 560), (300, 700)], fill=(255, 220, 90), width=8)
    for x in range(60, 580, 110):
        d.line([(x, 630), (x + 40, 630)], fill=(255, 255, 255), width=6)
    band(d, "DUSK", (50, 30, 80), (255, 220, 140)); frame(d); return im

def n_titlecard():  # dream girl title card: English + Japanese-style lettering, original font work
    im, d = new((255, 214, 228))
    rays(d, 300, 380, 16, (255, 214, 228), (255, 255, 255))
    d.ellipse([110, 170, 490, 550], fill=(255, 255, 255), outline=(255, 120, 180), width=10)
    txt(d, 300, 300, 84, "dream", (40, 30, 60))
    txt(d, 300, 400, 84, "girl", (255, 60, 120))
    txt(d, 300, 500, 44, "ドリームガール", (40, 30, 60), cjk=True)
    heart(d, 300, 620, 26, (255, 60, 120))
    band(d, "DREAM GIRL", (40, 30, 60), (255, 150, 190), 52); frame(d, (255, 120, 180)); return im

NEW = [n_crescent_ribbons, n_energy, n_swirl, n_flame, n_spiral, n_bunny, n_logo,
       n_quezada, n_buckle, n_valerie, n_diary, n_skate, n_boochie, n_vinyl,
       n_ozzie, n_diarypage, n_galaxy, n_strawberry, n_wigs, n_tablet,
       n_flipphone, n_choker, n_boots, n_recordshop, n_bowl, n_quickie,
       n_dusk, n_titlecard]
assert len(KEPT) + len(NEW) == 36, (len(KEPT), len(NEW))

if __name__ == "__main__":
    for i, fn in enumerate(KEPT + NEW):
        fn().save(os.path.join(OUT, f"poster_u{i:02d}.png"))
        print(f"poster_u{i:02d}.png", fn.__name__)
    print("36 posters ->", OUT)
