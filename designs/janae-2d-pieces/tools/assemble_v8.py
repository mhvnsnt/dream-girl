#!/usr/bin/env python3
"""Assembly v5 (clothed): figure-cut pants/boots mapped onto the bare figure;
draw order fixed so arms sit IN FRONT of the pants at the hips (as drawn)."""
import os
from PIL import Image
W = os.path.expanduser('~/workspace/_cast-basebodies-20261112/janae-2d')
DG = os.path.expanduser('~/workspace/dream-girl/designs')
A = os.path.join(W,'assembly')
PINK = (240,199,203)
OX, OY = 100, 195
CW, CH = 400, 720

def L(name, sub='pieces'):
    return Image.open(os.path.join(W, sub, name)).convert('RGBA')

def paste(canvas, img, sheet_x, sheet_y, scale=None, size=None):
    if size: img = img.resize(size, Image.LANCZOS)
    elif scale: img = img.resize((round(img.width*scale), round(img.height*scale)), Image.LANCZOS)
    canvas.alpha_composite(img, (sheet_x-OX, sheet_y-OY))

def feat(cv, name, fx, fy):
    img = L(name)
    fx0, fy0, fw, fh = 230, 215, 120, 115
    cx, cy = fx0+fx*fw, fy0+fy*fh
    paste(cv, img, round(cx-img.width/2), round(cy-img.height/2))

cl = Image.new('RGBA', (CW,CH), PINK+(255,))
wig_b = L('hair/janae-wig-black-straight-back-v1.png')
paste(cl, wig_b, 290-round(wig_b.width*1.07/2), 205, 1.07)
# bare body first (under-layer)
paste(cl, L('janae-piece-torso-front-v1.png'), 160, 335)
paste(cl, L('janae-piece-pelvis-front-v1.png'), 165, 505)
paste(cl, L('janae-piece-thigh-L-front-v1.png'), 160, 590)
paste(cl, L('janae-piece-thigh-R-front-v1.png'), 292, 590)
paste(cl, L('janae-piece-shin-L-front-v1.png'), 175, 700)
paste(cl, L('janae-piece-shin-R-front-v1.png'), 300, 700)
paste(cl, L('janae-piece-foot-L-front-v1.png'), 185, 845)
paste(cl, L('janae-piece-foot-R-front-v1.png'), 310, 845)
# figure-cut pants + boots (mapped: bare_x=291+(bz_x-265)*1.12, bare_y=205+(bz_y-126))
# pants bz (125,445,405,760) -> bare (134,524,448,839): size 314x315
paste(cl, L('janae-clothing-pants-figure-tapered-v1.png','clothing'), 116, 524)
# boots bz (195,740,385,829) -> bare (211,819,399,908): size 188x89
paste(cl, L('janae-clothing-boot-L-front-v1.png','clothing'), 177, 819)
paste(cl, L('janae-clothing-boot-R-front-v1.png','clothing'), 302, 819)
# zip top over torso
paste(cl, L('janae-clothing-ziptop-front-v1.png','clothing'), 160, 335, 1.064)
# arms IN FRONT of pants at the hips
paste(cl, L('janae-clothing-sleeve-upper-arm-L-front-v1.png','clothing'), 108, 345, size=(70,135))
paste(cl, L('janae-clothing-sleeve-upper-arm-R-front-v1.png','clothing'), 395, 345, size=(77,135))
paste(cl, L('janae-piece-forearm-L-front-v1.png'), 108, 470)
paste(cl, L('janae-clothing-tattoo-forearm-R-front-v1.png','clothing'), 395, 470, size=(77,90))
paste(cl, L('janae-piece-hand-L-front-v1.png'), 105, 540)
paste(cl, L('janae-piece-hand-R-front-v1.png'), 392, 540)
# clothed head + features
paste(cl, L('janae-piece-head-base-front-clothed-v1.png'), 165, 202)
feat(cl, 'janae-piece-brow-L-front-v1.png', 0.24, 0.22)
feat(cl, 'janae-piece-brow-R-front-v1.png', 0.71, 0.22)
feat(cl, 'janae-piece-eye-L-front-v1.png', 0.23, 0.335)
feat(cl, 'janae-piece-eye-R-front-v1.png', 0.63, 0.335)
feat(cl, 'janae-piece-nose-front-v1.png', 0.52, 0.55)
feat(cl, 'janae-piece-mouth-front-v1.png', 0.52, 0.735)
cl.convert('RGB').save(os.path.join(A,'janae-assembly-clothed-blackzip-front-v8.png'))

# bare v5 (new head_base) for the final compare
bare = Image.new('RGBA', (CW,CH), PINK+(255,))
paste(bare, wig_b, 290-round(wig_b.width*1.07/2), 205, 1.07)
paste(bare, L('janae-piece-upper-arm-L-front-v1.png'), 108, 345)
paste(bare, L('janae-piece-upper-arm-R-front-v1.png'), 395, 345)
paste(bare, L('janae-piece-forearm-L-front-v1.png'), 108, 470)
paste(bare, L('janae-piece-forearm-R-front-v1.png'), 395, 470)
paste(bare, L('janae-piece-torso-front-v1.png'), 160, 335)
paste(bare, L('janae-piece-pelvis-front-v1.png'), 165, 505)
paste(bare, L('janae-piece-thigh-L-front-v1.png'), 160, 590)
paste(bare, L('janae-piece-thigh-R-front-v1.png'), 292, 590)
paste(bare, L('janae-piece-shin-L-front-v1.png'), 175, 700)
paste(bare, L('janae-piece-shin-R-front-v1.png'), 300, 700)
paste(bare, L('janae-piece-foot-L-front-v1.png'), 185, 845)
paste(bare, L('janae-piece-foot-R-front-v1.png'), 310, 845)
paste(bare, L('janae-piece-hand-L-front-v1.png'), 105, 540)
paste(bare, L('janae-piece-hand-R-front-v1.png'), 392, 540)
paste(bare, L('janae-piece-head-base-front-v1.png'), 190, 205)
feat(bare, 'janae-piece-brow-L-front-v1.png', 0.24, 0.22)
feat(bare, 'janae-piece-brow-R-front-v1.png', 0.71, 0.22)
feat(bare, 'janae-piece-eye-L-front-v1.png', 0.23, 0.335)
feat(bare, 'janae-piece-eye-R-front-v1.png', 0.63, 0.335)
feat(bare, 'janae-piece-nose-front-v1.png', 0.52, 0.55)
feat(bare, 'janae-piece-mouth-front-v1.png', 0.52, 0.735)
bare.convert('RGB').save(os.path.join(A,'janae-assembly-bare-front-v8.png'))

full = Image.open(os.path.join(DG,'janae-basebody-full-sheet-v1.jpg')).convert('RGB')
orig = full.crop((100,195,500,915)).resize((400,720))
bz = Image.open(os.path.join(DG,'janae-sheet-blackzip-v1.jpg')).convert('RGB')
orig_cl = bz.crop((85,110,445,845)).resize((400,735))
strip = Image.new('RGB', (400*3+20, 735), (255,255,255))
strip.paste(orig, (0,0))
strip.paste(bare.convert('RGB'), (410,0))
strip.paste(cl.convert('RGB'), (820,0))
strip.save(os.path.join(A,'janae-assembly-compare-front-v8.png'))
print("v5 saved")
