#!/usr/bin/env python3
"""Assemble Valerie bare-body sheet v2, Janae-layout, from PROVEN pieces only.
v2 changes vs v1:
- Panel 01 FILLED: head plate from approved portrait-2-closeup (smile, white teeth,
  hair covering eyes, no eyes drawn). Was OWED in v1.
- Panel 03 PROPERLY CUT (owner standard 2026-11-13 ~08:15 CT): each piece is a
  background-removed segmentation following the figure's real outline, clean alpha
  (not a rectangular crop). Same for Panel 02 hair-layer crops.
- BACK VIEW: still the clean r2 back (straight hair). Afro redo OWED via Qwen
  (~18:00 CT) / Leonardo — noted plainly on the sheet. NOT presented as fixed.
- FRONT + 3/4 unchanged (owner: perfect). SIDE still OWED (no clean side profile
  in proven material; side-v1 is a cyclops character, never used).
"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

WD = os.path.dirname(os.path.abspath(__file__))
R2 = os.path.join(WD, "r2")
OUT = os.path.join(WD, "r2", "valerie-basebody-full-sheet-v2.jpg")

PINK = (240, 199, 203)
INK = (30, 20, 25)
GREY = (90, 70, 75)
W, H = 2048, 1560

def font(size, bold=False):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p, size)

def figmask(im, which):
    """Figure mask (True = figure) by background-colour removal, closed to fill holes."""
    a = np.asarray(im.convert("RGB")).astype(int)
    if which == "front":
        mx = a.max(axis=2); mn = a.min(axis=2)
        bg = (a[:,:,0] > 180) & (a[:,:,0] < 215) & (a[:,:,1] > 180) & (a[:,:,1] < 215) & (a[:,:,2] > 180) & (a[:,:,2] < 215) & ((mx - mn) < 14)
    else:
        bg = (a[:,:,0] > 225) & (a[:,:,1] > 218) & (a[:,:,2] > 212) & ((a[:,:,0]-a[:,:,2]) < 22)
    m = ~bg
    mi = Image.fromarray((m * 255).astype(np.uint8))
    mi = mi.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(5))
    return np.asarray(mi) > 127

def cut_piece(im, mask, box):
    """Crop a region and set non-figure pixels to transparent alpha.
    Returns RGBA with clean outline (figure only)."""
    x0, y0, x1, y1 = box
    crop = im.crop((x0, y0, x1, y1)).convert("RGBA")
    m = mask[y0:y1, x0:x1]
    arr = np.asarray(crop).copy()
    arr[..., 3] = np.where(m, 255, 0).astype(np.uint8)
    return Image.fromarray(arr, "RGBA")

def fit(im, box_w, box_h):
    im = im.convert("RGBA")
    s = min(box_w / im.width, box_h / im.height)
    nw, nh = max(1, int(im.width * s)), max(1, int(im.height * s))
    return im.resize((nw, nh), Image.LANCZOS)

def paste_center(canvas, im, cx, top, box_w, box_h):
    f = fit(im, box_w, box_h)
    x = cx - f.width // 2
    y = top + (box_h - f.height) // 2
    canvas.paste(f, (x, y), f)
    return (x, y, f.width, f.height)

def dashed_hline(d, x0, x1, y, fill=INK, dash=14, gap=10, width=2):
    x = x0
    while x < x1:
        d.line([(x, y), (min(x + dash, x1), y)], fill=fill, width=width)
        x += dash + gap

def dashed_rect(d, box, fill=INK, dash=12, gap=9, width=2):
    x0, y0, x1, y1 = box
    dashed_hline(d, x0, x1, y0, fill, dash, gap, width)
    dashed_hline(d, x0, x1, y1, fill, dash, gap, width)
    y = y0
    while y < y1:
        d.line([(x0, y), (x0, min(y + dash, y1))], fill=fill, width=width)
        d.line([(x1, y), (x1, min(y + dash, y1))], fill=fill, width=width)
        y += dash + gap

def owed_panel(d, box, label, note):
    x0, y0, x1, y1 = box
    d.rectangle([x0, y0, x1, y1], fill=(232, 182, 186), outline=INK, width=2)
    f1, f2 = font(34, True), font(24)
    d.text(((x0 + x1) // 2, (y0 + y1) // 2 - 30), label, font=f1, fill=INK, anchor="mm")
    d.text(((x0 + x1) // 2, (y0 + y1) // 2 + 20), note, font=f2, fill=GREY, anchor="mm")

def panel_title(d, box, text):
    x0, y0, x1, y1 = box
    size = 26
    while font(size, True).getlength(text) > (x1 - x0 - 32) and size > 14:
        size -= 1
    d.text((x0 + 16, y0 + 12), text, font=font(size, True), fill=INK)

def main():
    front = Image.open(os.path.join(R2, "valerie-base-front.png"))
    back = Image.open(os.path.join(R2, "valerie-base-back.png"))
    tq = Image.open(os.path.join(R2, "valerie-base-threequarter.png"))
    head = Image.open(os.path.join(R2, "headpanel.png")) if os.path.exists(os.path.join(R2, "headpanel.png")) else None
    side = Image.open(os.path.join(R2, "side.png")) if os.path.exists(os.path.join(R2, "side.png")) else None
    fmask = figmask(front, "front")
    bmask = figmask(back, "back")

    sheet = Image.new("RGB", (W, H), PINK)
    d = ImageDraw.Draw(sheet)

    title = "CHARACTER DESIGN SHEET - BASE BODY / Unclothed Construction Base - VALERIE  (v2)"
    tsize = 44
    while font(tsize, True).getlength(title) > W - 96 and tsize > 20:
        tsize -= 2
    d.text((48, 28), title, font=font(tsize, True), fill=INK)
    d.text((48, 82), "Anatomically complete bare base body (owner anatomy standard). Hair: long voluminous wavy/curly black, covering the eyes — eyes NEVER drawn.",
           font=font(24), fill=INK)
    d.text((48, 114), "Skin: deep warm brown, held to the BACK-view anchor. Body thick, never slimmed. Teeth: yaeba fangs visible wherever the mouth shows (Panel 01).",
           font=font(24), fill=INK)
    d.line([(48, 152), (W - 48, 152)], fill=INK, width=3)

    row_top, row_h = 190, 760
    dashed_hline(d, 48, W - 48, row_top - 12)
    cols = [("FRONT VIEW", front), ("3/4 VIEW", tq), ("SIDE VIEW", side), ("BACK VIEW", back)]
    cw = (W - 96) // 4
    for i, (label, im) in enumerate(cols):
        cx = 48 + cw * i + cw // 2
        if im is not None:
            paste_center(sheet, im, cx, row_top, cw - 30, row_h - 40)
        else:
            owed_panel(d, (48 + cw * i + 15, row_top + 120, 48 + cw * (i + 1) - 15, row_top + row_h - 160),
                       "SIDE VIEW — OWED", "no clean side profile yet")
        d.text((cx, row_top + row_h + 8), label, font=font(30, True), fill=INK, anchor="ma")
        if label == "3/4 VIEW":
            d.text((cx, row_top + row_h + 44), "crops at the knees — feet owed", font=font(20), fill=GREY, anchor="ma")
        if label == "BACK VIEW":
            d.text((cx, row_top + row_h + 44), "hair straight (r2) — curly afro owed", font=font(20), fill=GREY, anchor="ma")
    dashed_hline(d, 48, W - 48, row_top + row_h + 78)

    py0, py1 = 1060, 1520
    pw = (W - 96 - 2 * 24) // 3
    p1 = (48, py0, 48 + pw, py1)
    dashed_rect(d, p1)
    panel_title(d, p1, "01 HEAD & FACE PLATES - TEETH + FANGS")
    if head is not None:
        paste_center(sheet, head, (p1[0] + p1[2]) // 2, p1[1] + 60, pw - 32, 300)
        d.text(((p1[0] + p1[2]) // 2, p1[1] + 380), "Front — smile, white teeth (approved portrait 2)",
               font=font(22), fill=INK, anchor="ma")
    else:
        owed_panel(d, (p1[0] + 16, p1[1] + 60, p1[2] - 16, p1[1] + 360),
                   "HEAD PANEL — OWED", "teeth + fangs plate not yet generated")
    d.text((p1[0] + 16, py1 - 44), "Eyes NEVER drawn — hair covers the eyes.", font=font(22), fill=INK)

    p2 = (48 + pw + 24, py0, 48 + 2 * pw + 24, py1)
    dashed_rect(d, p2)
    panel_title(d, p2, "02 MODULAR BLACK HAIR LAYERS")
    fw, fh = front.size
    bw, bh = back.size
    hair_front = cut_piece(front, fmask, (int(fw * 0.05), 0, int(fw * 0.95), int(fh * 0.30)))
    hair_back = cut_piece(back, bmask, (int(bw * 0.18), 0, int(bw * 0.82), int(bh * 0.55)))
    half = (p2[2] - p2[0]) // 2
    paste_center(sheet, hair_front, p2[0] + half // 2, p2[1] + 60, half - 24, 300)
    paste_center(sheet, hair_back, p2[0] + half + half // 2, p2[1] + 60, half - 24, 300)
    d.text(((p2[0] + p2[2]) // 2, p2[1] + 380), "Front framing curls  •  Back hair drape",
           font=font(22), fill=INK, anchor="ma")
    d.text((p2[0] + 16, py1 - 44), "Cut-out hair layers, clean alpha.", font=font(22), fill=INK)

    p3 = (48 + 2 * pw + 48, py0, 48 + 3 * pw + 48, py1)
    dashed_rect(d, p3)
    panel_title(d, p3, "03 DECONSTRUCTED RIG PIECES - BARE")
    torso = cut_piece(front, fmask, (int(fw * 0.15), int(fh * 0.28), int(fw * 0.85), int(fh * 0.58)))
    pelvis = cut_piece(back, bmask, (int(bw * 0.30), int(bh * 0.38), int(bw * 0.70), int(bh * 0.62)))
    legs = cut_piece(front, fmask, (int(fw * 0.18), int(fh * 0.55), int(fw * 0.82), int(fh * 0.98)))
    third = (p3[2] - p3[0]) // 3
    cells = [(torso, "Torso Front"), (pelvis, "Pelvis / Butt Back"), (legs, "Thighs & Shins")]
    for i, (crop, label) in enumerate(cells):
        cx = p3[0] + third * i + third // 2
        paste_center(sheet, crop, cx, p3[1] + 60, third - 16, 300)
        d.text((cx, p3[1] + 380), label, font=font(20), fill=INK, anchor="ma")
    d.text((p3[0] + 16, py1 - 44), "Cut along the real outlines — clean alpha.", font=font(22), fill=INK)

    sheet.save(OUT, quality=92)
    print("wrote", OUT, os.path.getsize(OUT), "bytes", sheet.size,
          "| head:", bool(head), "| side:", bool(side))

if __name__ == "__main__":
    main()
