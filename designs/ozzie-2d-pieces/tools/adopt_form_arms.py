#!/usr/bin/env python3
"""Adopt the remaining form-specific arm pieces (successor lane).
BW torso includes upperarms/sleeves, so only BW forearms (fused forearm+hand)
are separate. DB arms are separate upperarm + fused forearm+hand.
DB headbase has its zombie face BAKED IN (14,439 dark px in the eye band vs
1,957 for the blank base headbase) — no separate DB face features adopted.
Appends to pieces/PROVENANCE.json. usage: adopt_form_arms.py
"""
import json, hashlib, os, shutil
from PIL import Image
import numpy as np

SRC = "/home/hatch/workspace/dream-girl/episodes/ep01/ozzie-puppet/pieces"
ADOPT = [
    ("DG_OZZIE_BW_FOREARM_L.png", "DG_OZZIE_FORM_BW_FOREARM_L.png", "form-wigged"),
    ("DG_OZZIE_BW_FOREARM_R.png", "DG_OZZIE_FORM_BW_FOREARM_R.png", "form-wigged"),
    ("DG_OZZIE_DB_UPPERARM_L.png", "DG_OZZIE_FORM_DB_UPPERARM_L.png", "form-zombie"),
    ("DG_OZZIE_DB_UPPERARM_R.png", "DG_OZZIE_FORM_DB_UPPERARM_R.png", "form-zombie"),
    ("DG_OZZIE_DB_FOREARM_L.png", "DG_OZZIE_FORM_DB_FOREARM_L.png", "form-zombie"),
    ("DG_OZZIE_DB_FOREARM_R.png", "DG_OZZIE_FORM_DB_FOREARM_R.png", "form-zombie"),
]
prov = json.load(open("pieces/PROVENANCE.json"))
for src_name, dest_name, kind in ADOPT:
    sp = os.path.join(SRC, src_name)
    dp = os.path.join("pieces/clothing", dest_name)
    shutil.copyfile(sp, dp)
    im = Image.open(dp)
    assert im.mode == "RGBA", dp
    a = np.array(im)
    opaque = float((a[:, :, 3] > 10).mean())
    h = hashlib.sha256(open(dp, 'rb').read()).hexdigest()[:16]
    prov.append({"file": dest_name, "kind": kind,
                 "source": f"ozzie-puppet/pieces/{src_name}",
                 "size": os.path.getsize(dp), "sha256": h,
                 "opaque_frac": round(opaque, 4)})
    print(f"{dest_name}: {os.path.getsize(dp)} B sha256:{h} opaque={opaque:.4f}")
json.dump(prov, open("pieces/PROVENANCE.json", "w"), indent=1)
print(f"PROVENANCE.json: {len(prov)} entries")
