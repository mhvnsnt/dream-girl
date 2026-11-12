#!/usr/bin/env python3
"""Assemble the Ozzie bare-body front view + T-pose variant from the cut pieces.
All pieces share the 831x1989 canvas, so assembly = alpha-composite in draw
order. T-pose = rigid rotation of each arm group (upperarm+forearm+hand)
around the shoulder pivot (measured from the upperarm alpha bbox top-center).
Production grids: center cross, frame border, safe area 90%.
usage: build_assembly.py
"""
import os
from PIL import Image, ImageDraw
import numpy as np

W = 831
H = 1989
BB = "pieces/bare-body"
CL = "pieces/clothing"

def load(p):
    return Image.open(p).convert("RGBA")

def composite(layers, canvas_w=831, dx=0):
    canvas = Image.new("RGBA", (canvas_w, H), (0, 0, 0, 0))
    for p in layers:
        if not os.path.exists(p):
            print("MISSING (skipped):", p)
            continue
        im = load(p)
        if canvas_w != W:
            tmp = Image.new("RGBA", (canvas_w, H), (0, 0, 0, 0))
            tmp.paste(im, (dx, 0))
            im = tmp
        canvas = Image.alpha_composite(canvas, im)
    return canvas

def add_grids(im):
    im = im.convert("RGB")
    d = ImageDraw.Draw(im)
    w, h = im.size
    # frame border
    d.rectangle([4, 4, w-5, h-5], outline=(200, 0, 0), width=3)
    # safe area 90%
    sx, sy = int(w*0.05), int(h*0.05)
    d.rectangle([sx, sy, w-sx, h-sy], outline=(0, 120, 200), width=2)
    # center cross
    d.line([w//2, 0, w//2, h], fill=(200, 0, 0), width=2)
    d.line([0, h//2, w, h//2], fill=(200, 0, 0), width=2)
    return im

def shift(im, dx, dy):
    """Translate a full-canvas piece by (dx, dy)."""
    out = Image.new("RGBA", im.size, (0, 0, 0, 0))
    out.paste(im, (dx, dy))
    return out

def load_shifted(p, dx=0, dy=0):
    im = load(p)
    return shift(im, dx, dy) if (dx or dy) else im

# --- FRONT bare assembly, draw order back -> front ---
# Placement (measured from the assembly gate, recorded in the manifest):
#  head group +20y (neck gap inherited from the approved puppet set);
#  arm groups inward 20px + up 5px (deltoid caps tuck to the torso);
#  forearm+hand +8y relative to upperarm (elbow seam).
# torso first, then headbase (neck over torso neck), arms, face, durag (hair layer)
HEAD_DY = 20
ARM_DX = 20
ARM_DY = -5
ELBOW_DY = 18
front_bare = [
    (f"{BB}/DG_OZZIE_BARE_TORSO_FRONT.png", 0, 0),
    (f"{BB}/DG_OZZIE_BARE_HEADBASE_FRONT.png", 0, HEAD_DY),
    (f"{BB}/DG_OZZIE_BARE_UPPERARM_L_FRONT.png", -ARM_DX, ARM_DY),
    (f"{BB}/DG_OZZIE_BARE_UPPERARM_R_FRONT.png", ARM_DX, ARM_DY),
    (f"{BB}/DG_OZZIE_BARE_FOREARM_L_FRONT.png", -ARM_DX, ARM_DY + ELBOW_DY),
    (f"{BB}/DG_OZZIE_BARE_FOREARM_R_FRONT.png", ARM_DX, ARM_DY + ELBOW_DY),
    (f"{BB}/DG_OZZIE_BARE_HAND_L_FRONT.png", -ARM_DX, ARM_DY + ELBOW_DY),
    (f"{BB}/DG_OZZIE_BARE_HAND_R_FRONT.png", ARM_DX, ARM_DY + ELBOW_DY),
    (f"{BB}/DG_OZZIE_BARE_EYE_OPEN_FRONT.png", 0, HEAD_DY),
    (f"{BB}/DG_OZZIE_BARE_BROW_NEUTRAL_FRONT.png", 0, HEAD_DY),
    (f"{BB}/DG_OZZIE_BARE_MOUTH_REST_FRONT.png", 0, HEAD_DY),
    (f"{CL}/DG_OZZIE_CLOTH_DURAG_FRONT.png", 0, HEAD_DY),
]
asm = Image.new("RGBA", (W, H), (0, 0, 0, 0))
for p, dx, dy in front_bare:
    if not os.path.exists(p):
        print("MISSING (skipped):", p)
        continue
    asm = Image.alpha_composite(asm, load_shifted(p, dx, dy))
bg = Image.new("RGBA", asm.size, (255, 255, 255, 255))
Image.alpha_composite(bg, asm).convert("RGB").save("assembly/bare-front-v1.png")
add_grids(Image.alpha_composite(bg, asm)).save("sheets/ozzie-bare-front-assembly-v1.png")
print("front bare assembly saved; size", asm.size)

# --- shoulder pivots from upperarm alpha bbox top-center ---
def shoulder_pivot(path):
    a = np.array(load(path))
    ys, xs = np.where(a[:, :, 3] > 10)
    return (int((xs.min() + xs.max()) / 2), int(ys.min() + 8))
piv_L0 = shoulder_pivot(f"{BB}/DG_OZZIE_BARE_UPPERARM_L_FRONT.png")
piv_R0 = shoulder_pivot(f"{BB}/DG_OZZIE_BARE_UPPERARM_R_FRONT.png")
# translated pivots: arm groups shifted inward 20px / up 5px; joint sits ~25px
# below the cap top, inside the deltoid.
piv_L = (piv_L0[0] - ARM_DX, piv_L0[1] + ARM_DY + 25)
piv_R = (piv_R0[0] + ARM_DX, piv_R0[1] + ARM_DY + 25)
print("shoulder pivots L:", piv_L, "R:", piv_R)

def arm_group(side, view="FRONT"):
    """One transparent layer with that side's upperarm+forearm+hand, placed."""
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dx = -ARM_DX if side == "L" else ARM_DX
    for part, dy in (("UPPERARM", ARM_DY), ("FOREARM", ARM_DY + ELBOW_DY), ("HAND", ARM_DY + ELBOW_DY)):
        p = f"{BB}/DG_OZZIE_BARE_{part}_{side}_{view}.png"
        if os.path.exists(p):
            layer = Image.alpha_composite(layer, load_shifted(p, dx, dy))
    return layer

# T-pose canvas: wide so horizontal arms fit (shoulder to fingertip ~640px)
TW = 2000
DX = (TW - W) // 2
tpose = Image.new("RGBA", (TW, H), (0, 0, 0, 0))
# non-arm parts, centered (head group shifted down 20)
for p, dy in [(f"{BB}/DG_OZZIE_BARE_TORSO_FRONT.png", 0),
              (f"{BB}/DG_OZZIE_BARE_HEADBASE_FRONT.png", HEAD_DY),
              (f"{BB}/DG_OZZIE_BARE_EYE_OPEN_FRONT.png", HEAD_DY),
              (f"{BB}/DG_OZZIE_BARE_BROW_NEUTRAL_FRONT.png", HEAD_DY),
              (f"{BB}/DG_OZZIE_BARE_MOUTH_REST_FRONT.png", HEAD_DY),
              (f"{CL}/DG_OZZIE_CLOTH_DURAG_FRONT.png", HEAD_DY)]:
    im = load_shifted(p, 0, dy)
    tmp = Image.new("RGBA", (TW, H), (0, 0, 0, 0))
    tmp.paste(im, (DX, 0))
    tpose = Image.alpha_composite(tpose, tmp)
# arms rotated: image-right arm (L, character left) +90 CCW -> points right;
# image-left arm (R) -90 -> points left. PIL rotate(angle, center=...) is CCW.
for side, piv, ang in (("L", piv_L, 90), ("R", piv_R, -90)):
    grp = arm_group(side)
    # rotate the group around the pivot (in the wide canvas coords)
    big = Image.new("RGBA", (TW, H), (0, 0, 0, 0))
    big.paste(grp, (DX, 0))
    rot = big.rotate(ang, center=(piv[0] + DX, piv[1]), resample=Image.BICUBIC)
    tpose = Image.alpha_composite(tpose, rot)
bg = Image.new("RGBA", tpose.size, (255, 255, 255, 255))
Image.alpha_composite(bg, tpose).convert("RGB").save("assembly/bare-tpose-v1.png")
add_grids(Image.alpha_composite(bg, tpose)).save("sheets/ozzie-bare-tpose-assembly-v1.png")
print("T-pose assembly saved; size", tpose.size)

# --- BACK bare assembly (same placement shifts as front) ---
back_bare = [
    (f"{BB}/DG_OZZIE_BARE_TORSO_BACK.png", 0, 0),
    (f"{BB}/DG_OZZIE_BARE_HEADBASE_BACK.png", 0, HEAD_DY),
    (f"{BB}/DG_OZZIE_BARE_UPPERARM_L_BACK.png", -ARM_DX, ARM_DY),
    (f"{BB}/DG_OZZIE_BARE_UPPERARM_R_BACK.png", ARM_DX, ARM_DY),
    (f"{BB}/DG_OZZIE_BARE_FOREARM_L_BACK.png", -ARM_DX, ARM_DY + ELBOW_DY),
    (f"{BB}/DG_OZZIE_BARE_FOREARM_R_BACK.png", ARM_DX, ARM_DY + ELBOW_DY),
    (f"{BB}/DG_OZZIE_BARE_HAND_L_BACK.png", -ARM_DX, ARM_DY + ELBOW_DY),
    (f"{BB}/DG_OZZIE_BARE_HAND_R_BACK.png", ARM_DX, ARM_DY + ELBOW_DY),
    (f"{CL}/DG_OZZIE_CLOTH_DURAG_BACKKNOT_FRONT.png", 0, HEAD_DY),
]
asm_b = Image.new("RGBA", (W, H), (0, 0, 0, 0))
for p, dx, dy in back_bare:
    if not os.path.exists(p):
        print("MISSING (skipped):", p)
        continue
    asm_b = Image.alpha_composite(asm_b, load_shifted(p, dx, dy))
bg = Image.new("RGBA", asm_b.size, (255, 255, 255, 255))
Image.alpha_composite(bg, asm_b).convert("RGB").save("assembly/bare-back-v1.png")
add_grids(Image.alpha_composite(bg, asm_b)).save("sheets/ozzie-bare-back-assembly-v1.png")
print("back bare assembly saved")
