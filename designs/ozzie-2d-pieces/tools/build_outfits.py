#!/usr/bin/env python3
"""Build Ozzie outfit sheets (successor lane, 2026-11-12).
All pieces share the 831x1989 canvas; assembly = alpha-composite in draw
order. Placement shifts inherited from the bare assembly gate (head +20y,
arms inward 20px / up 5px, elbow +2y).
Sheets:
  ozzie-outfit-base-front-v1.png — bare torso + vest + belt + cargos + boots
    + Cuban chain + durag + bracelets (everyday outfit of record, FRONT)
  ozzie-outfit-base-back-v1.png  — same, BACK (vest back + belt back + boots)
  ozzie-outfit-beauway-front-v1.png — #BEAUWAY: Scream tee + rainbow wig +
    cowboy hat + cargos + boots (BW torso carries the sleeves; BW forearms
    are fused forearm+hand, drawn after the torso)
  ozzie-outfit-deadbeau-front-v1.png — #DEADBEAU: zombie headbase (face baked
    in) + ripped torso + legs + boots + DB arms (fused forearms)
Draw order note (base front): torso, pants, belt, vest, chain, arms,
bracelets, boots, head group, durag. Belt y1015-1114 bridges the torso/pants
waist gap (torso ends y1015, pants start y1050).
usage: build_outfits.py
"""
import os
from PIL import Image, ImageDraw

W, H = 831, 1989
BB, CL = "pieces/bare-body", "pieces/clothing"
HEAD_DY, ARM_DX, ARM_DY, ELBOW_DY = 20, 20, -5, 2

def load(p):
    return Image.open(p).convert("RGBA")

def shift(im, dx, dy):
    out = Image.new("RGBA", im.size, (0, 0, 0, 0))
    out.paste(im, (dx, dy))
    return out

def composite(layers):
    asm = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for p, dx, dy in layers:
        if not os.path.exists(p):
            print("MISSING (skipped):", p)
            continue
        asm = Image.alpha_composite(asm, shift(load(p), dx, dy))
    return asm

def grids(im, title):
    im = im.convert("RGB")
    d = ImageDraw.Draw(im)
    w, h = im.size
    d.rectangle([4, 4, w-5, h-5], outline=(200, 0, 0), width=3)
    sx, sy = int(w*0.05), int(h*0.05)
    d.rectangle([sx, sy, w-sx, h-sy], outline=(0, 120, 200), width=2)
    d.line([w//2, 0, w//2, h], fill=(200, 0, 0), width=2)
    d.line([0, h//2, w, h//2], fill=(200, 0, 0), width=2)
    d.text((14, 14), title, fill=(0, 0, 0))
    return im

def save(asm, name, title):
    bg = Image.new("RGBA", asm.size, (255, 255, 255, 255))
    flat = Image.alpha_composite(bg, asm)
    flat.convert("RGB").save(f"assembly/{name}.png")
    grids(flat, title).save(f"sheets/{name}.png")
    print(name, "saved")

def arm_layers(view, dx_sign=-1):
    """Bare arm group for one side; view FRONT/BACK, side L/R via dx sign."""
    return []

# --- BASE FRONT ---
base_front = [
    (f"{BB}/DG_OZZIE_BARE_TORSO_FRONT.png", 0, 0),
    (f"{CL}/DG_OZZIE_CLOTH_PANTS_CARGO_FRONT.png", 0, 0),
    (f"{CL}/DG_OZZIE_CLOTH_BELT_FRONT.png", 0, 0),
    (f"{CL}/DG_OZZIE_CLOTH_VEST_OPEN_FRONT.png", 0, 0),
    (f"{CL}/DG_OZZIE_CLOTH_CHAIN_CUBAN_FRONT.png", 0, 0),
    (f"{BB}/DG_OZZIE_BARE_UPPERARM_L_FRONT.png", -ARM_DX, ARM_DY),
    (f"{BB}/DG_OZZIE_BARE_UPPERARM_R_FRONT.png", ARM_DX, ARM_DY),
    (f"{BB}/DG_OZZIE_BARE_FOREARM_L_FRONT.png", -ARM_DX, ARM_DY + ELBOW_DY),
    (f"{BB}/DG_OZZIE_BARE_FOREARM_R_FRONT.png", ARM_DX, ARM_DY + ELBOW_DY),
    (f"{BB}/DG_OZZIE_BARE_HAND_L_FRONT.png", -ARM_DX, ARM_DY + ELBOW_DY),
    (f"{BB}/DG_OZZIE_BARE_HAND_R_FRONT.png", ARM_DX, ARM_DY + ELBOW_DY),
    (f"{CL}/DG_OZZIE_CLOTH_BRACELET_CHAIN_L_FRONT.png", -ARM_DX, ARM_DY + ELBOW_DY),
    (f"{CL}/DG_OZZIE_CLOTH_BRACELET_CHAIN_R_FRONT.png", ARM_DX, ARM_DY + ELBOW_DY),
    (f"{CL}/DG_OZZIE_CLOTH_BOOT_L_FRONT.png", 0, 0),
    (f"{CL}/DG_OZZIE_CLOTH_BOOT_R_FRONT.png", 0, 0),
    (f"{BB}/DG_OZZIE_BARE_HEADBASE_FRONT.png", 0, HEAD_DY),
    (f"{BB}/DG_OZZIE_BARE_EYE_OPEN_FRONT.png", 0, HEAD_DY),
    (f"{BB}/DG_OZZIE_BARE_BROW_NEUTRAL_FRONT.png", 0, HEAD_DY),
    (f"{BB}/DG_OZZIE_BARE_MOUTH_REST_FRONT.png", 0, HEAD_DY),
    (f"{CL}/DG_OZZIE_CLOTH_DURAG_FRONT.png", 0, HEAD_DY),
]
save(composite(base_front), "ozzie-outfit-base-front-v1",
     "OZZIE BASE — everyday outfit (front) — durag / open vest / chain / cargos / boots")

# --- BASE BACK ---
base_back = [
    (f"{BB}/DG_OZZIE_BARE_TORSO_BACK.png", 0, 0),
    (f"{CL}/DG_OZZIE_CLOTH_PANTS_CARGO_LEG_L_BACK.png", 0, 0),
    (f"{CL}/DG_OZZIE_CLOTH_PANTS_CARGO_LEG_R_BACK.png", 0, 0),
    (f"{CL}/DG_OZZIE_CLOTH_BELT_BACK.png", 0, 0),
    (f"{CL}/DG_OZZIE_CLOTH_VEST_OPEN_BACK.png", 0, 0),
    (f"{BB}/DG_OZZIE_BARE_UPPERARM_L_BACK.png", -ARM_DX, ARM_DY),
    (f"{BB}/DG_OZZIE_BARE_UPPERARM_R_BACK.png", ARM_DX, ARM_DY),
    (f"{BB}/DG_OZZIE_BARE_FOREARM_L_BACK.png", -ARM_DX, ARM_DY + ELBOW_DY),
    (f"{BB}/DG_OZZIE_BARE_FOREARM_R_BACK.png", ARM_DX, ARM_DY + ELBOW_DY),
    (f"{BB}/DG_OZZIE_BARE_HAND_L_BACK.png", -ARM_DX, ARM_DY + ELBOW_DY),
    (f"{BB}/DG_OZZIE_BARE_HAND_R_BACK.png", ARM_DX, ARM_DY + ELBOW_DY),
    (f"{CL}/DG_OZZIE_CLOTH_BRACELET_CHAIN_L_BACK.png", -ARM_DX, ARM_DY + ELBOW_DY),
    (f"{CL}/DG_OZZIE_CLOTH_BRACELET_CHAIN_R_BACK.png", ARM_DX, ARM_DY + ELBOW_DY),
    (f"{CL}/DG_OZZIE_CLOTH_BOOT_L_BACK.png", 0, 0),
    (f"{CL}/DG_OZZIE_CLOTH_BOOT_R_BACK.png", 0, 0),
    (f"{BB}/DG_OZZIE_BARE_HEADBASE_BACK.png", 0, HEAD_DY),
    (f"{CL}/DG_OZZIE_CLOTH_DURAG_BACKKNOT_FRONT.png", 0, HEAD_DY),
]
save(composite(base_back), "ozzie-outfit-base-back-v1",
     "OZZIE BASE — everyday outfit (back) — vest / belt / cargos / boots")

# --- #BEAUWAY FRONT (wigged) ---
beauway = [
    (f"{BB}/DG_OZZIE_BARE_HEADBASE_FRONT.png", 0, HEAD_DY),
    (f"{BB}/DG_OZZIE_BARE_EYE_OPEN_FRONT.png", 0, HEAD_DY),
    (f"{BB}/DG_OZZIE_BARE_BROW_NEUTRAL_FRONT.png", 0, HEAD_DY),
    (f"{BB}/DG_OZZIE_BARE_MOUTH_REST_FRONT.png", 0, HEAD_DY),
    (f"{CL}/DG_OZZIE_FORM_BW_TEE_SCREAM.png", 0, 0),
    (f"{CL}/DG_OZZIE_CLOTH_PANTS_CARGO_FRONT.png", 0, 0),
    (f"{CL}/DG_OZZIE_CLOTH_BELT_FRONT.png", 0, 0),
    (f"{CL}/DG_OZZIE_FORM_BW_FOREARM_L.png", -25, ARM_DY + ELBOW_DY - 10),
    (f"{CL}/DG_OZZIE_FORM_BW_FOREARM_R.png", 25, ARM_DY + ELBOW_DY - 10),
    (f"{CL}/DG_OZZIE_CLOTH_BOOT_L_FRONT.png", 0, 0),
    (f"{CL}/DG_OZZIE_CLOTH_BOOT_R_FRONT.png", 0, 0),
    (f"{CL}/DG_OZZIE_FORM_BW_WIG_FRONT.png", 0, HEAD_DY),
    (f"{CL}/DG_OZZIE_FORM_BW_HAT_FRONT.png", 0, HEAD_DY),
]
save(composite(beauway), "ozzie-outfit-beauway-front-v2",
     "OZZIE #BEAUWAY — rainbow wig / cowboy hat / Scream tee / cargos")

# --- #DEADBEAU FRONT (zombie) ---
deadbeau = [
    (f"{CL}/DG_OZZIE_FORM_DB_LEG_L.png", 0, -55),
    (f"{CL}/DG_OZZIE_FORM_DB_LEG_R.png", 0, -55),
    (f"{CL}/DG_OZZIE_FORM_DB_TORSO.png", 0, 0),
    (f"{CL}/DG_OZZIE_FORM_DB_UPPERARM_L.png", -ARM_DX, ARM_DY),
    (f"{CL}/DG_OZZIE_FORM_DB_UPPERARM_R.png", ARM_DX, ARM_DY),
    (f"{CL}/DG_OZZIE_FORM_DB_FOREARM_L.png", -ARM_DX, ARM_DY + ELBOW_DY),
    (f"{CL}/DG_OZZIE_FORM_DB_FOREARM_R.png", ARM_DX, ARM_DY + ELBOW_DY),
    (f"{CL}/DG_OZZIE_FORM_DB_BOOT_L.png", 0, -55),
    (f"{CL}/DG_OZZIE_FORM_DB_BOOT_R.png", 0, -55),
    (f"{CL}/DG_OZZIE_FORM_DB_HEADBASE.png", 0, HEAD_DY),
]
save(composite(deadbeau), "ozzie-outfit-deadbeau-front-v2",
     "OZZIE #DEADBEAU — zombie: matted rainbow hair / grey-green flesh / ripped black")
print("done")
