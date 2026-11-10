#!/usr/bin/env python3
"""Dream Girl full logo lockup v1 — mark + DREAM GÏRL + ドリームガール.
Structural proof: exact content + placement per owner's spec (Bible, THE LOGO).
Type here is a clean bold stand-in; the production wordmark is hand-lettered
in the diary style of the design sheets."""
from PIL import Image, ImageDraw, ImageFont
import glob

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
jp_candidates = glob.glob("/usr/share/fonts/**/NotoSansCJK*Bold*", recursive=True) + \
                glob.glob("/usr/share/fonts/**/NotoSansJP*Bold*", recursive=True) + \
                glob.glob("/usr/share/fonts/**/*CJK*Bold*", recursive=True)
JP = jp_candidates[0] if jp_candidates else BOLD
print("JP font:", JP)

def tracked(draw, cx, y, text, font, tracking, fill):
    widths = []
    for ch in text:
        bb = draw.textbbox((0, 0), ch, font=font)
        widths.append(bb[2] - bb[0])
    total = sum(widths) + tracking * (len(text) - 1)
    x = cx - total / 2
    for ch, w in zip(text, widths):
        draw.text((x, y), ch, font=font, fill=fill)
        x += w + tracking
    return total

def lockup(bg, fg, mark_path, out):
    W, H = 1400, 1500
    img = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(img)
    mark = Image.open(mark_path).convert("RGBA")
    if fg == (255, 255, 255):  # dark version: invert mark to white
        px = mark.load()
        for yy in range(mark.height):
            for xx in range(mark.width):
                r, g, b, a = px[xx, yy]
                if a > 10 and (int(r) + int(g) + int(b)) / 3 < 128:
                    px[xx, yy] = (255, 255, 255, a)
                elif a > 10:
                    px[xx, yy] = (0, 0, 0, 0)
    m = mark.resize((520, 520), Image.LANCZOS)
    img.paste(m, ((W - 520) // 2, 60), m)
    f_en = ImageFont.truetype(BOLD, 150)
    tracked(d, W // 2, 640, "DREAM GÏRL", f_en, 14, fg)
    f_jp = ImageFont.truetype(JP, 190)
    tracked(d, W // 2, 880, "ドリームガール", f_jp, 10, fg)
    img.save(out)
    print("saved", out)

lockup((255, 240, 246), (15, 15, 18), "/home/hatch/workspace/dream-girl/designs/logo/mark-a-ring.png",
       "/home/hatch/workspace/dream-girl/designs/logo/logo-lockup-v1-pink.png")
lockup((12, 12, 14), (255, 255, 255), "/home/hatch/workspace/dream-girl/designs/logo/mark-a-ring.png",
       "/home/hatch/workspace/dream-girl/designs/logo/logo-lockup-v1-black.png")
