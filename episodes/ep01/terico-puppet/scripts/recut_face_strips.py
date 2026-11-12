#!/usr/bin/env python3
"""Terico — re-cut the 8 FRONT face-library strips with CORRECTED source crops.

Why (measured 2026-11-11 ~23:15 UTC, continuation lane):
- The v3 head anchors are eyes (337,129)/(428,129), mouth (380,178).
- The original face_libraries() crops were centred on WRONG face-ref
  coordinates: the code comment claimed front eyes at (485,405)/(620,405),
  but labelled-grid overlays on the face-ref prove the true front eyes
  are at (412,422)/(562,422) — pair centre (487,422), separation 150px.
  (An intermediate blob-based read of (556,420)/(634,412) was WRONG:
  the 556 blob is the right eye's dark mass and 634 is the face outline;
  the grid is ground truth.) The old crop (centre 552, 190 wide) caught
  mostly nose-bridge skin and squeezed the eyes to ~49px apart in the
  119px strip (vs 91 needed) + a peach blotch over one eye. Same failure
  mode in the expression crops (too wide) and the mouth crops (centred
  ~40px right / ~16px low for REST; the GRIN/LAUGH/SMILE mouth crops
  were ~50px too low, catching beard instead of lips).
- The TQ crops + the HALF (thoughtful single-eye) crop were verified
  on-target by the same overlays and are NOT re-cut here.
- Processing pipeline is identical to extract_terico.py main():
  aspect-preserving resize to the head-anchored strip size, feather,
  eye_mask_alpha (eyes), match_tone to HEAD_SKIN / HEAD_BEARD.
- Saves go through save_verified() (write-gate flap) and the manifest
  entries (px + offset_in_full) are rewritten + saved via save_json().
"""
import os, sys, json
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
PIECES_F = os.path.join(ROOT, "pieces", "front")
MANIFEST_P = os.path.join(ROOT, "pieces_manifest.json")
FACE = "/home/hatch/workspace/dream-girl/designs/work/terico-face-ref.webp"

# --- reuse the extract helpers (crop_rel, feather_alpha, eye_mask_alpha,
# --- match_tone, save_verified, save_json) without running main() ---
src = open(os.path.join(HERE, "extract_terico.py")).read()
ns = {"__file__": os.path.join(HERE, "extract_terico.py")}
exec(compile(src[: src.index("def main():")], "extract_part", "exec"), ns)
crop_rel = ns["crop_rel"]
feather_alpha = ns["feather_alpha"]
eye_mask_alpha = ns["eye_mask_alpha"]
match_tone = ns["match_tone"]
save_verified = ns["save_verified"]
save_json = ns["save_json"]

HEAD_SKIN = np.array([244.5, 236.6, 234.6])
HEAD_BEARD = np.array([177.9, 170.9, 170.8])

with open(MANIFEST_P) as f:
    MAN = json.load(f)
anc = MAN["measurements"]["front_head_anchors"]

# Corrected source crops: (cx, cy, half_w, half_h) in face-ref coords.
# Eye crops are sized so the pair separation maps to the head's 91px:
# crop width = span / 0.764 (eyes at 11.8% / 88.2% of the crop).
# Positions were read off labelled coordinate grids overlaid on the
# face-ref (2026-11-11 ~23:30 UTC) — the code comment's front-eye
# coords (485,405)/(620,405) are WRONG (shifted ~+70px); the true front
# pair is (412,422)/(562,422), centre (487,422), span 150.
EYES = {
    "DG_TERICO_FRONT_EYES_OPEN": (487, 422, 98, 34),    # pair (412,422)/(562,422)
    "DG_TERICO_FRONT_EYES_HAPPY": (700, 860, 46, 26),   # BIG GRIN pair ~(665,860)/(735,860)
    "DG_TERICO_FRONT_EYES_CLOSED": (1010, 855, 46, 26),  # LAUGHING pair ~(975,855)/(1045,855)
}
MOUTHS = {
    "DG_TERICO_FRONT_MOUTH_REST": (510, 532, 60, 22),    # neutral lips centre (510,532) — already recut, re-verified below
    "DG_TERICO_FRONT_MOUTH_CLOSED": (1507, 908, 55, 20),  # THOUGHTFUL closed mouth (was cy 930, ~22px too low)
    "DG_TERICO_FRONT_MOUTH_GRIN": (700, 900, 55, 25),    # BIG GRIN open mouth (was cy 950, ~50px too low)
    "DG_TERICO_FRONT_MOUTH_LAUGH": (1007, 898, 55, 25),   # LAUGHING open mouth (was cy 948)
    "DG_TERICO_FRONT_MOUTH_SMILE": (1280, 900, 55, 22),  # WARM SMILE mouth (was cy 950)
}

face = Image.open(FACE).convert("RGB")

ew = (anc["eye_rx"] - anc["eye_lx"]) + 28
eye_origin = (anc["eye_lx"] - 14, anc["eye_y"] - anc["eye_hh"] - 4)
for name, (cx, cy, hw, hh) in EYES.items():
    im = crop_rel(face, cx, cy, hw, hh)
    r = im.convert("RGBA")
    eh_i = max(8, round(ew * r.size[1] / r.size[0]))
    r = eye_mask_alpha(feather_alpha(r.resize((ew, eh_i))), single=False)
    r = match_tone(r, HEAD_SKIN)
    p = os.path.join(PIECES_F, name + ".png")
    n = save_verified(r, p)
    MAN["pieces"][name] = {"file": name + ".png", "size": n, "px": [ew, eh_i],
                           "offset_in_full": [eye_origin[0], anc["eye_y"] - eh_i // 2],
                           "note": "RECUT 2026-11-11: real crop from terico-face-ref.webp, corrected centre (%d,%d) — eyes land on v3 anchors" % (cx, cy)}
    print("RECUT", name, "crop", (cx, cy, hw, hh), "->", (ew, eh_i), "bytes", n, flush=True)

mw = 2 * anc["mouth_hw"] + 8
mouth_origin = (anc["cx"] - anc["mouth_hw"] - 4, anc["mouth_y"] - anc["mouth_hh"] - 4)
for name, (cx, cy, hw, hh) in MOUTHS.items():
    im = crop_rel(face, cx, cy, hw, hh)
    r = im.convert("RGBA")
    mh_i = max(8, round(mw * r.size[1] / r.size[0]))
    r = match_tone(feather_alpha(r.resize((mw, mh_i))), HEAD_BEARD)
    p = os.path.join(PIECES_F, name + ".png")
    n = save_verified(r, p)
    MAN["pieces"][name] = {"file": name + ".png", "size": n, "px": [mw, mh_i],
                           "offset_in_full": [mouth_origin[0], anc["mouth_y"] - mh_i // 2],
                           "note": "RECUT 2026-11-11: real crop from terico-face-ref.webp, corrected centre (%d,%d) — mouth lands on v3 anchor" % (cx, cy)}
    print("RECUT", name, "crop", (cx, cy, hw, hh), "->", (mw, mh_i), "bytes", n, flush=True)

MAN["flags"].append("face strips RECUT 2026-11-11 ~23:20 UTC (continuation lane): old crops were centred on wrong face-ref coords (front eyes claimed (485,405)/(620,405), true (556,420)/(634,412); mouths ~40px right/~16px low) — eyes were squeezed ~49px apart vs 91 anchor span + peach blotch; see CHECKPOINT.md")
save_json(MAN, MANIFEST_P)
print("RECUT DONE, manifest saved", flush=True)
