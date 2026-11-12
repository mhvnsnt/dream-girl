#!/usr/bin/env python3
"""Assemble Janae front puppet from v1 pieces and compare vs model sheet."""
import os
from PIL import Image
W = os.path.expanduser('~/workspace/_cast-basebodies-20261112/janae-2d')
DG = os.path.expanduser('~/workspace/dream-girl/designs')
P = os.path.join(W,'pieces'); CL = os.path.join(W,'clothing'); A = os.path.join(W,'assembly')
os.makedirs(A, exist_ok=True)
PINK = (240,199,203)
OX, OY = 100, 195   # canvas origin in sheet coords
CW, CH = 400, 720

def L(name, sub='pieces'):
    return Image.open(os.path.join(W, sub, name)).convert('RGBA')

def paste(canvas, img, sheet_x, sheet_y, scale=None):
    if scale:
        img = img.resize((round(img.width*scale), round(img.height*scale)), Image.LANCZOS)
    canvas.alpha_composite(img, (sheet_x-OX, sheet_y-OY))
    return img.size

def build_bare():
    cv = Image.new('RGBA', (CW,CH), PINK+(255,))
    # 1 hair back (panel02 #4, scale 1.07 by face width, centred on face cx 290, top y205)
    wig_b = L('hair/janae-wig-black-straight-back-v1.png')
    paste(cv, wig_b, 290-round(wig_b.width*1.07/2), 205, 1.07)
    # 2 arms behind torso
    paste(cv, L('janae-piece-upper-arm-L-front-v1.png'), 108, 345)
    paste(cv, L('janae-piece-upper-arm-R-front-v1.png'), 395, 345)
    paste(cv, L('janae-piece-forearm-L-front-v1.png'), 108, 470)
    paste(cv, L('janae-piece-forearm-R-front-v1.png'), 395, 470)
    # 3 torso, pelvis
    paste(cv, L('janae-piece-torso-front-v1.png'), 160, 335)
    paste(cv, L('janae-piece-pelvis-front-v1.png'), 165, 505)
    # 4 legs
    paste(cv, L('janae-piece-thigh-L-front-v1.png'), 160, 590)
    paste(cv, L('janae-piece-thigh-R-front-v1.png'), 292, 590)
    paste(cv, L('janae-piece-shin-L-front-v1.png'), 175, 700)
    paste(cv, L('janae-piece-shin-R-front-v1.png'), 300, 700)
    paste(cv, L('janae-piece-foot-L-front-v1.png'), 185, 845)
    paste(cv, L('janae-piece-foot-R-front-v1.png'), 310, 845)
    # 5 hands
    paste(cv, L('janae-piece-hand-L-front-v1.png'), 105, 540)
    paste(cv, L('janae-piece-hand-R-front-v1.png'), 392, 540)
    # 6 head base
    paste(cv, L('janae-piece-head-base-front-v1.png'), 190, 205)
    # 7 ears (panel01, scale 1.6, at head sides y~270 sheet)
    paste(cv, L('janae-piece-ear-L-front-v1.png'), 196, 268, 1.6)
    paste(cv, L('janae-piece-ear-R-front-v1.png'), 356, 268, 1.6)
    # 8 features — fractional placement from Panel 01 front head onto figure face box (230,215,350,330)
    fx0, fy0, fw, fh = 230, 215, 120, 115
    def feat(name, fx, fy):
        img = L(name)
        cx, cy = fx0+fx*fw, fy0+fy*fh
        paste(cv, img, round(cx-img.width/2), round(cy-img.height/2))
    feat('janae-piece-brow-L-front-v1.png', 0.24, 0.22)
    feat('janae-piece-brow-R-front-v1.png', 0.71, 0.22)
    feat('janae-piece-eye-L-front-v1.png', 0.23, 0.335)
    feat('janae-piece-eye-R-front-v1.png', 0.63, 0.335)
    feat('janae-piece-nose-front-v1.png', 0.52, 0.55)
    feat('janae-piece-mouth-front-v1.png', 0.52, 0.735)
    # 9 hair front strands over (scale 1.07, centred cx 290, top y205)
    wig_f = L('hair/janae-wig-black-straight-front-v1.png')
    paste(cv, wig_f, 290-round(wig_f.width*1.07/2), 205, 1.07)
    return cv

bare = build_bare()
bare.convert('RGB').save(os.path.join(A,'janae-assembly-bare-front-v1.png'))
print("bare assembly saved", bare.size)

# clothed: bare base, then clothing over torso/legs/feet (hair swapped to wavy)
cl = build_bare()
# wavy wig over straight: paste wavy front strands (panel02 bz, scale to face width 120/261? panel head ~261 wide incl hair; face ~120 -> scale 0.46?? 
# Panel02 bz front hair piece is 261 wide (a full head incl. shoulders of hair). Scale so its FACE width matches 120: face hole ~90px in piece -> scale 1.33 -> width 347 too wide.
# Use head-width match instead: piece width 261 vs figure hair width 195 -> scale 0.75, centred cx290, top y~175 (hair starts above head)
wavy = L('hair/janae-wig-black-wavy-front-v1.png')
paste(cl, wavy, 290-round(wavy.width*0.75/2), 175, 0.75)
# zip top over torso (scale to torso width 265/240=1.10)
paste(cl, L('janae-clothing-ziptop-front-v1.png', 'clothing'), 160, 335, 1.10)
# pants over pelvis+thighs+shins (scale to width 255/180=1.42)
paste(cl, L('janae-clothing-pants-front-v1.png', 'clothing'), 165, 505, 1.42)
# boots over feet (scale 220/305=0.72)
paste(cl, L('janae-clothing-boots-pair-v1.png', 'clothing'), 185, 745, 0.72)
cl.convert('RGB').save(os.path.join(A,'janae-assembly-clothed-blackzip-front-v1.png'))
print("clothed assembly saved", cl.size)

# compare strip: original front figure | bare | clothed
full = Image.open(os.path.join(DG,'janae-basebody-full-sheet-v1.jpg')).convert('RGB')
orig = full.crop((100,195,500,915))
bz = Image.open(os.path.join(DG,'janae-sheet-blackzip-v1.jpg')).convert('RGB')
orig_cl = bz.crop((85,110,445,845)).resize((400,735))
strip = Image.new('RGB', (400*3+20, 735), (255,255,255))
strip.paste(orig.resize((400,720)), (0,0))
strip.paste(bare.convert('RGB'), (410,0))
strip.paste(orig_cl, (820,0))
strip.save(os.path.join(A,'janae-assembly-compare-front-v1.png'))
print("compare saved", strip.size)
