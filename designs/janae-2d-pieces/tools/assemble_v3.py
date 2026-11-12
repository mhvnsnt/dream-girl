#!/usr/bin/env python3
"""Assembly v2 — fixes from the v1 gate: no Panel-02 curtain wig over the
turnaround figure (head_base carries its own hair; wigs are alternates for the
bald Panel-01 heads), no separate ear pieces (UNUSED — 14px slivers, head_base
carries the ear silhouette under the hair)."""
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

def paste(canvas, img, sheet_x, sheet_y, scale=None):
    if scale:
        img = img.resize((round(img.width*scale), round(img.height*scale)), Image.LANCZOS)
    canvas.alpha_composite(img, (sheet_x-OX, sheet_y-OY))

def feat(cv, name, fx, fy):
    img = L(name)
    fx0, fy0, fw, fh = 230, 215, 120, 115
    cx, cy = fx0+fx*fw, fy0+fy*fh
    paste(cv, img, round(cx-img.width/2), round(cy-img.height/2))

def build_body(cv):
    # wig back drape BEHIND everything (fills back hair behind head/shoulders)
    wig_b = L('hair/janae-wig-black-straight-back-v1.png')
    paste(cv, wig_b, 290-round(wig_b.width*1.07/2), 205, 1.07)
    paste(cv, L('janae-piece-upper-arm-L-front-v1.png'), 108, 345)
    paste(cv, L('janae-piece-upper-arm-R-front-v1.png'), 395, 345)
    paste(cv, L('janae-piece-forearm-L-front-v1.png'), 108, 470)
    paste(cv, L('janae-piece-forearm-R-front-v1.png'), 395, 470)
    paste(cv, L('janae-piece-torso-front-v1.png'), 160, 335)
    paste(cv, L('janae-piece-pelvis-front-v1.png'), 165, 505)
    paste(cv, L('janae-piece-thigh-L-front-v1.png'), 160, 590)
    paste(cv, L('janae-piece-thigh-R-front-v1.png'), 292, 590)
    paste(cv, L('janae-piece-shin-L-front-v1.png'), 175, 700)
    paste(cv, L('janae-piece-shin-R-front-v1.png'), 300, 700)
    paste(cv, L('janae-piece-foot-L-front-v1.png'), 185, 845)
    paste(cv, L('janae-piece-foot-R-front-v1.png'), 310, 845)
    paste(cv, L('janae-piece-hand-L-front-v1.png'), 105, 540)
    paste(cv, L('janae-piece-hand-R-front-v1.png'), 392, 540)

def build_face(cv):
    feat(cv, 'janae-piece-brow-L-front-v1.png', 0.24, 0.22)
    feat(cv, 'janae-piece-brow-R-front-v1.png', 0.71, 0.22)
    feat(cv, 'janae-piece-eye-L-front-v1.png', 0.23, 0.335)
    feat(cv, 'janae-piece-eye-R-front-v1.png', 0.63, 0.335)
    feat(cv, 'janae-piece-nose-front-v1.png', 0.52, 0.55)
    feat(cv, 'janae-piece-mouth-front-v1.png', 0.52, 0.735)

bare = Image.new('RGBA', (CW,CH), PINK+(255,))
build_body(bare)
paste(bare, L('janae-piece-head-base-front-v1.png'), 190, 205)
build_face(bare)
bare.convert('RGB').save(os.path.join(A,'janae-assembly-bare-front-v3.png'))

cl = Image.new('RGBA', (CW,CH), PINK+(255,))
build_body(cl)
paste(cl, L('janae-piece-head-base-front-clothed-v1.png'), 165, 202)  # face-centre aligned: rel (125,70) -> sheet (290,272)
build_face(cl)
paste(cl, L('janae-clothing-ziptop-front-v1.png','clothing'), 160, 335, 1.10)
_pants = L('janae-clothing-pants-front-v1.png','clothing').resize((255, 315), Image.LANCZOS)
cl.alpha_composite(_pants, (165-OX, 505-OY))
paste(cl, L('janae-clothing-boots-pair-v1.png','clothing'), 170, 752, 0.85)
cl.convert('RGB').save(os.path.join(A,'janae-assembly-clothed-blackzip-front-v3.png'))

full = Image.open(os.path.join(DG,'janae-basebody-full-sheet-v1.jpg')).convert('RGB')
orig = full.crop((100,195,500,915)).resize((400,720))
bz = Image.open(os.path.join(DG,'janae-sheet-blackzip-v1.jpg')).convert('RGB')
orig_cl = bz.crop((85,110,445,845)).resize((400,735))
strip = Image.new('RGB', (400*3+20, 735), (255,255,255))
strip.paste(orig, (0,0))
strip.paste(bare.convert('RGB'), (410,0))
strip.paste(cl.convert('RGB'), (820,0))
strip.save(os.path.join(A,'janae-assembly-compare-front-v3.png'))
print("v2 assemblies saved")
