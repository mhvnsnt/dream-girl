from PIL import Image, ImageDraw, ImageFont
import numpy as np

OUT_W, OUT_H = 2048, 1152
BG = (243, 233, 230)
turn = Image.open('sheet9-redhair-v3-final.png').convert('RGB')
fixB = Image.open('fixB-out.png').convert('RGB')
fixC = Image.open('fixC-out-final.png').convert('RGB')
fixD = Image.open('fixD-out-clean.png').convert('RGB')
canvas = Image.new('RGB', (OUT_W, OUT_H), BG)
d = ImageDraw.Draw(canvas)
FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; FR = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
F_TITLE = ImageFont.truetype(FB, 42); F_LAB = ImageFont.truetype(FB, 26); F_PAN = ImageFont.truetype(FB, 24); F_SM = ImageFont.truetype(FR, 19)
tw = turn.resize((OUT_W, int(turn.height * OUT_W / turn.width)), Image.LANCZOS)
canvas.paste(tw.crop((0, 0, OUT_W, 664)), (0, 0))
a = np.asarray(canvas)
def med_col(box):
    x0,y0,x1,y1 = box
    return tuple(int(v) for v in np.median(a[y0:y1, x0:x1].reshape(-1,3), axis=0))
d.rectangle([0, 0, OUT_W, 76], fill=med_col((60, 80, 300, 84)))
for (x0, x1) in [(40,430),(640,1060),(1080,1420),(1560,2040)]:
    d.rectangle([x0, 84, x1, 168], fill=med_col((x0, 180, min(x1, x0+60), 200)))
d.line([30, 80, OUT_W-30, 80], fill=(30,25,25), width=3)
t = "CHARACTER DESIGN SHEET - Outfit 9 (Crimson Red Hair & Black Heart Top)"
d.text(((OUT_W - d.textlength(t, font=F_TITLE))/2, 16), t, font=F_TITLE, fill=(30,25,25))
for (cx, lab) in [(255,'FRONT VIEW'), (770,'3/4 VIEW'), (1285,'SIDE VIEW'), (1800,'BACK VIEW')]:
    w = d.textlength(lab, font=F_LAB)
    d.text((cx-w/2, 104), lab, font=F_LAB, fill=(30,25,25))
    d.line([cx-w/2, 136, cx+w/2, 136], fill=(30,25,25), width=2)
PAN_Y, PAN_H = 700, 424
def frame(x, w, tt):
    d.rectangle([x, PAN_Y, x+w, PAN_Y+PAN_H], outline=(60,55,55), width=2)
    d.text((x+13, PAN_Y+9), tt, font=F_PAN, fill=(30,25,25))
def paste_fit(img, box):
    x0,y0,x1,y1 = box; iw,ih = img.size
    s = min((x1-x0)/iw, (y1-y0)/ih)
    r = img.resize((int(iw*s), int(ih*s)), Image.LANCZOS)
    canvas.paste(r, (x0+(x1-x0-r.width)//2, y0+(y1-y0-r.height)//2))
frame(16, 690, '01 HEAD, FACE & BARE EARS'); frame(716, 610, '02 MODULAR CRIMSON HAIR'); frame(1342, 674, '03 SEPARATED RIG PIECES')
r1 = fixC.crop((0, 78, 1088, 520)).resize((844, 342), Image.LANCZOS)
r2 = fixC.crop((0, 470, 1088, 944)).resize((844, 366), Image.LANCZOS)
p01 = Image.new('RGB', (844, 708), (250,250,250)); p01.paste(r1, (0,0)); p01.paste(r2, (0,342))
paste_fit(p01, (22, PAN_Y+44, 700, PAN_Y+PAN_H-6))
hair = fixB.crop((0, 500, 928, 1152))
ha = np.asarray(hair).copy(); ha[:110] = BG
paste_fit(Image.fromarray(ha), (722, PAN_Y+44, 1316, PAN_Y+PAN_H-6))
paste_fit(fixD.crop((380, 30, 1062, 896)), (1348, PAN_Y+44, 2026, PAN_Y+PAN_H-6))
for (lx, ly, tt) in [(1400, 1096, 'Heart Top & Cardigan'), (1620, 1096, 'Boots'), (1850, 1096, 'Hands')]:
    d.text((lx, ly), tt, font=F_SM, fill=(70,62,62))
canvas.save('sheet9-assembled.png'); print('assembled FINAL')
