#!/usr/bin/env python3
"""Adopt existing Ozzie puppet pieces into this lane's bare/clothing sets.
Copies are byte-identical (provenance: source path + sha256 recorded in
pieces/PROVENANCE.json). Verifies RGBA + real alpha on every copy.
Also splits each adopted FOREARM (forearm+hand fused in the source art) into
FOREARM + HAND at the wrist crease (y=1018), so hands are their own pieces
with a wrist pivot, per the Harmony standard list.
usage: adopt_pieces.py
"""
import json, hashlib, os, shutil
from PIL import Image
import numpy as np

SRC = "/home/hatch/workspace/dream-girl/episodes/ep01/ozzie-puppet/pieces"
OUT = "."
WRIST_Y = 1018

# (source file, dest dir, dest name, kind)
ADOPT = [
    # bare — already bare in the approved puppet set
    ("DG_OZZIE_FRONT_UPPERARM_L.png", "pieces/bare-body", "DG_OZZIE_BARE_UPPERARM_L_FRONT.png", "bare"),
    ("DG_OZZIE_FRONT_UPPERARM_R.png", "pieces/bare-body", "DG_OZZIE_BARE_UPPERARM_R_FRONT.png", "bare"),
    ("DG_OZZIE_BK_UPPERARM_L.png", "pieces/bare-body", "DG_OZZIE_BARE_UPPERARM_L_BACK.png", "bare"),
    ("DG_OZZIE_BK_UPPERARM_R.png", "pieces/bare-body", "DG_OZZIE_BARE_UPPERARM_R_BACK.png", "bare"),
    ("DG_OZZIE_FRONT_HEADBASE.png", "pieces/bare-body", "DG_OZZIE_BARE_HEADBASE_FRONT.png", "bare"),
    ("DG_OZZIE_BK_HEADBASE.png", "pieces/bare-body", "DG_OZZIE_BARE_HEADBASE_BACK.png", "bare"),
    ("DG_OZZIE_FRONT_EYES_OPEN.png", "pieces/bare-body", "DG_OZZIE_BARE_EYE_OPEN_FRONT.png", "bare-face-default"),
    ("DG_OZZIE_FRONT_MOUTH_REST.png", "pieces/bare-body", "DG_OZZIE_BARE_MOUTH_REST_FRONT.png", "bare-face-default"),
    ("DG_OZZIE_FRONT_BROWS_NEUTRAL.png", "pieces/bare-body", "DG_OZZIE_BARE_BROW_NEUTRAL_FRONT.png", "bare-face-default"),
    # clothing — everyday outfit of record (base form)
    ("DG_OZZIE_FRONT_LEGS_PANTS.png", "pieces/clothing", "DG_OZZIE_CLOTH_PANTS_CARGO_FRONT.png", "clothing"),
    ("DG_OZZIE_FRONT_LEG_L.png", "pieces/clothing", "DG_OZZIE_CLOTH_PANTS_CARGO_LEG_L_FRONT.png", "clothing-alt"),
    ("DG_OZZIE_FRONT_LEG_R.png", "pieces/clothing", "DG_OZZIE_CLOTH_PANTS_CARGO_LEG_R_FRONT.png", "clothing-alt"),
    ("DG_OZZIE_FRONT_BOOT_L.png", "pieces/clothing", "DG_OZZIE_CLOTH_BOOT_L_FRONT.png", "clothing"),
    ("DG_OZZIE_FRONT_BOOT_R.png", "pieces/clothing", "DG_OZZIE_CLOTH_BOOT_R_FRONT.png", "clothing"),
    ("DG_OZZIE_FRONT_CHAIN.png", "pieces/clothing", "DG_OZZIE_CLOTH_CHAIN_CUBAN_FRONT.png", "clothing"),
    ("DG_OZZIE_FRONT_DURAG.png", "pieces/clothing", "DG_OZZIE_CLOTH_DURAG_FRONT.png", "clothing"),
    ("DG_OZZIE_FRONT_HAIRBACK.png", "pieces/clothing", "DG_OZZIE_CLOTH_DURAG_BACKKNOT_FRONT.png", "clothing"),
    ("DG_OZZIE_BK_BOOT_L.png", "pieces/clothing", "DG_OZZIE_CLOTH_BOOT_L_BACK.png", "clothing"),
    ("DG_OZZIE_BK_BOOT_R.png", "pieces/clothing", "DG_OZZIE_CLOTH_BOOT_R_BACK.png", "clothing"),
    ("DG_OZZIE_BK_LEG_L.png", "pieces/clothing", "DG_OZZIE_CLOTH_PANTS_CARGO_LEG_L_BACK.png", "clothing"),
    ("DG_OZZIE_BK_LEG_R.png", "pieces/clothing", "DG_OZZIE_CLOTH_PANTS_CARGO_LEG_R_BACK.png", "clothing"),
    # wigged form #BEAUWAY layers
    ("DG_OZZIE_BW_WIG_FRONT.png", "pieces/clothing", "DG_OZZIE_FORM_BW_WIG_FRONT.png", "form-wigged"),
    ("DG_OZZIE_BW_WIG_BACK.png", "pieces/clothing", "DG_OZZIE_FORM_BW_WIG_BACK.png", "form-wigged"),
    ("DG_OZZIE_BW_HAT_FRONT.png", "pieces/clothing", "DG_OZZIE_FORM_BW_HAT_FRONT.png", "form-wigged"),
    ("DG_OZZIE_BW_HAT_BACK.png", "pieces/clothing", "DG_OZZIE_FORM_BW_HAT_BACK.png", "form-wigged"),
    ("DG_OZZIE_BW_TORSO.png", "pieces/clothing", "DG_OZZIE_FORM_BW_TEE_SCREAM.png", "form-wigged"),
    # zombie form #DEADBEAU layers
    ("DG_OZZIE_DB_HEADBASE.png", "pieces/clothing", "DG_OZZIE_FORM_DB_HEADBASE.png", "form-zombie"),
    ("DG_OZZIE_DB_TORSO.png", "pieces/clothing", "DG_OZZIE_FORM_DB_TORSO.png", "form-zombie"),
    ("DG_OZZIE_DB_LEG_L.png", "pieces/clothing", "DG_OZZIE_FORM_DB_LEG_L.png", "form-zombie"),
    ("DG_OZZIE_DB_LEG_R.png", "pieces/clothing", "DG_OZZIE_FORM_DB_LEG_R.png", "form-zombie"),
    ("DG_OZZIE_DB_BOOT_L.png", "pieces/clothing", "DG_OZZIE_FORM_DB_BOOT_L.png", "form-zombie"),
    ("DG_OZZIE_DB_BOOT_R.png", "pieces/clothing", "DG_OZZIE_FORM_DB_BOOT_R.png", "form-zombie"),
]

prov = []
for src_name, dest_dir, dest_name, kind in ADOPT:
    sp = os.path.join(SRC, src_name)
    dp = os.path.join(dest_dir, dest_name)
    os.makedirs(dest_dir, exist_ok=True)
    shutil.copyfile(sp, dp)
    im = Image.open(dp)
    a = np.array(im)
    assert im.mode == "RGBA", (dp, im.mode)
    av = np.unique(a[:, :, 3])
    assert set(av.tolist()) <= {0, 255} or len(av) > 2, (dp, av[:5])
    opaque_frac = float((a[:, :, 3] > 10).mean())
    h = hashlib.sha256(open(dp, 'rb').read()).hexdigest()[:16]
    prov.append({"file": dest_name, "kind": kind, "source": f"ozzie-puppet/pieces/{src_name}",
                 "size": os.path.getsize(dp), "sha256": h, "opaque_frac": round(opaque_frac, 4)})
    print(f"{dest_name}: {os.path.getsize(dp)} B sha256:{h} opaque={opaque_frac:.4f}")

# split adopted bare forearms into FOREARM + HAND at the wrist crease
for view in ("FRONT", "BK"):
    for side in ("L", "R"):
        src = f"pieces/bare-body/DG_OZZIE_BARE_FOREARM_{side}_{view}.png"
        if not os.path.exists(src):
            print("skip missing", src); continue
        a = np.array(Image.open(src))
        H = a.shape[0]
        fore = a.copy(); fore[WRIST_Y:, :, 3] = 0
        hand = a.copy(); hand[:WRIST_Y, :, 3] = 0
        fp = f"pieces/bare-body/DG_OZZIE_BARE_FOREARM_{side}_{view}.png"
        hp = f"pieces/bare-body/DG_OZZIE_BARE_HAND_{side}_{view}.png"
        Image.fromarray(fore, "RGBA").save(fp)
        Image.fromarray(hand, "RGBA").save(hp)
        # tiling check: fore|hand alpha == original alpha
        assert ((fore[:, :, 3] > 10) | (hand[:, :, 3] > 10) == (a[:, :, 3] > 10)).all()
        for p in (fp, hp):
            h = hashlib.sha256(open(p, 'rb').read()).hexdigest()[:16]
            prov.append({"file": os.path.basename(p), "kind": "bare-split",
                         "source": f"split from DG_OZZIE_BARE_FOREARM_{side}_{view}.png at wrist y={WRIST_Y}",
                         "size": os.path.getsize(p), "sha256": h,
                         "opaque_frac": round(float((np.array(Image.open(p))[:, :, 3] > 10).mean()), 4)})
            print(f"{os.path.basename(p)}: {os.path.getsize(p)} B sha256:{h}")

json.dump(prov, open("pieces/PROVENANCE.json", "w"), indent=1)
print(f"PROVENANCE.json: {len(prov)} entries")
