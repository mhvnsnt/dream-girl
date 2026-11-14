import sys
from PIL import Image, ImageDraw, ImageFont
import numpy as np

def build(turn_img, p01_img, p02_img, p03_img, title, pan02_title, out_png, p03_label=None):
    OUT_W, OUT_H = 2048, 1152
    BG = (243, 233, 230)
    canvas = Image.new('RGB', (OUT_W, OUT_H), BG)
    d = ImageDraw.Draw(canvas)
    FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; FR = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
    F_TITLE = ImageFont.truetype(FB, 42); F_LAB = ImageFont.truetype(FB, 26); F_PAN = ImageFont.truetype(FB, 24); F_SM = ImageFont.truetype(FR, 19)
    tw = turn_img.resize((OUT_W, int(turn_img.height * OUT_W / turn_img.width)), Image.LANCZOS)
    canvas.paste(tw.crop((0, 0, OUT_W, 664)), (0, 0))
    a = np.asarray(canvas)
    def bg_at(sx, sy):
        return tuple(int(v) for v in np.median(a[sy-3:sy+3, sx-6:sx+6].reshape(-1,3), axis=0))
    d.rectangle([0, 0, OUT_W, 76], fill=bg_at(60, 190))
    for (x0, x1, sx) in [(40,430,120),(640,1060,700),(1080,1420,1140),(1560,2040,1620)]:
        d.rectangle([x0, 84, x1, 168], fill=bg_at(sx, 190))
    d.line([30, 80, OUT_W-30, 80], fill=(30,25,25), width=3)
    fs = 42
    F_T = ImageFont.truetype(FB, fs)
    while d.textlength(title, font=F_T) > OUT_W - 80 and fs > 20:
        fs -= 2; F_T = ImageFont.truetype(FB, fs)
    w = d.textlength(title, font=F_T)
    d.text(((OUT_W - w)/2, 16), title, font=F_T, fill=(30,25,25))
    for (cx, lab) in [(255,'FRONT VIEW'), (770,'3/4 VIEW'), (1285,'SIDE VIEW'), (1800,'BACK VIEW')]:
        wl = d.textlength(lab, font=F_LAB)
        d.text((cx-wl/2, 104), lab, font=F_LAB, fill=(30,25,25))
        d.line([cx-wl/2, 136, cx+wl/2, 136], fill=(30,25,25), width=2)
    PAN_Y, PAN_H = 700, 424
    def frame(x, wd, tt):
        d.rectangle([x, PAN_Y, x+wd, PAN_Y+PAN_H], outline=(60,55,55), width=2)
        d.text((x+13, PAN_Y+9), tt, font=F_PAN, fill=(30,25,25))
    def paste_fit(img, box):
        x0,y0,x1,y1 = box; iw,ih = img.size
        s = min((x1-x0)/iw, (y1-y0)/ih)
        r = img.resize((int(iw*s), int(ih*s)), Image.LANCZOS)
        canvas.paste(r, (x0+(x1-x0-r.width)//2, y0+(y1-y0-r.height)//2))
    frame(16, 690, '01 HEAD, FACE & BARE EARS'); frame(716, 610, pan02_title); frame(1342, 674, '03 SEPARATED RIG PIECES')
    paste_fit(p01_img, (22, PAN_Y+44, 700, PAN_Y+PAN_H-6))
    paste_fit(p02_img, (722, PAN_Y+44, 1316, PAN_Y+PAN_H-6))
    paste_fit(p03_img, (1348, PAN_Y+44, 2026, PAN_Y+PAN_H-6))
    if p03_label:
        d.text((1360, 1096), p03_label, font=F_SM, fill=(70,62,62))
    canvas.save(out_png); print('assembled:', out_png)
