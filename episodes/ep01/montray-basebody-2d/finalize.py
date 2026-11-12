#!/usr/bin/env python3
"""Montray 2D — finalize: everyday clothing copies, reassembly proof, overlay,
lane PIECE-MANIFEST.json.

1. Copy the 14 v01 everyday-clothing pieces (white patched jumpsuit set) into
   clothing/everyday/ with hashes (v01 PR #22 remains the source of record).
2. Reassembly proof: paste the 11 bare-action pieces at their source crop
   offsets onto an 895x1017 canvas, composite over the source pink — proves
   the pieces tile back into the figure with no joint gaps (esp. the wrist
   splits ARM_F/HAND and the pants/shoe splits). Head is NOT in this set:
   it comes from v01 FRONT_HEADCOMP (catalogued, not cut here).
3. Overlay: computed edge outline of the v01 FRONT_FIGURE (290x750, the
   neutral-pose everyday figure) + center cross + frame border — the
   placement basis for the FRONT view (Harmony Step 5: overlay FIRST).
4. PIECE-MANIFEST.json for the lane.
"""
import hashlib
import json
import os
import shutil
from PIL import Image, ImageFilter, ImageDraw
import numpy as np

WORK = "/home/hatch/workspace/_cast-basebodies-20261112/montray-2d"
V01 = "/home/hatch/workspace/dream-girl/episodes/ep01/montray-puppet/pieces"
SRC_PINK = (254, 172, 186)

def sha16(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()[:16]

# --- 1. everyday clothing copies ---
EVERYDAY = [
    "DG_MONTRAY_FRONT_BODYCOMP.png", "DG_MONTRAY_FRONT_ARM_U_L.png",
    "DG_MONTRAY_FRONT_ARM_U_R.png", "DG_MONTRAY_FRONT_ARM_F_L.png",
    "DG_MONTRAY_FRONT_ARM_F_R.png", "DG_MONTRAY_FRONT_LEG_THIGH_L.png",
    "DG_MONTRAY_FRONT_LEG_THIGH_R.png", "DG_MONTRAY_FRONT_LEG_SHIN_L.png",
    "DG_MONTRAY_FRONT_LEG_SHIN_R.png", "DG_MONTRAY_FRONT_CHAINS.png",
    "DG_MONTRAY_DETAIL_CAP.png", "DG_MONTRAY_DETAIL_SHOE.png",
    "DG_MONTRAY_PROP_SKATEBOARD.png", "DG_MONTRAY_PROP_SKATEBOARD_PINK.png",
]
os.makedirs(f"{WORK}/clothing/everyday", exist_ok=True)
everyday = {}
for f in EVERYDAY:
    src = os.path.join(V01, f)
    dst = os.path.join(WORK, "clothing/everyday", f)
    shutil.copy2(src, dst)
    im = Image.open(dst)
    everyday[f] = {"file": dst, "bytes": os.path.getsize(dst),
                   "sha256_16": sha16(dst), "size_px": list(im.size),
                   "mode": im.mode, "source": "v01 puppet PR #22"}
    print(f"everyday {f}: {im.size} {im.mode} sha={everyday[f]['sha256_16']}")

# --- 2. reassembly proof ---
cut = json.load(open(f"{WORK}/pieces/CUT-REPORT-v2.json"))
canvas = Image.new("RGBA", (895, 1017), (0, 0, 0, 0))
for name, info in cut.items():
    p = Image.open(info["file"])
    x0, y0, _, _ = info["crop_px"]
    canvas.paste(p, (x0, y0), p)
bg = Image.new("RGBA", (895, 1017), SRC_PINK + (255,))
proof = Image.alpha_composite(bg, canvas)
proof.convert("RGB").save(f"{WORK}/proof/bare-action-reassembly-v1.png")
print("wrote proof/bare-action-reassembly-v1.png")
# also save the transparent reassembly (the actual puppet body, no bg)
canvas.save(f"{WORK}/proof/bare-action-reassembly-transparent-v1.png")

# joint-gap check: for each wrist/ankle split, count transparent pixels along
# the seam line between the two pieces (0 = continuous ink across the joint).
def seam_gap(piece_a, piece_b):
    a = cut[piece_a]; b = cut[piece_b]
    ia = np.asarray(Image.open(a["file"]))[:, :, 3]
    ib = np.asarray(Image.open(b["file"]))[:, :, 3]
    ax0, ay0, _, _ = a["crop_px"]; bx0, by0, _, _ = b["crop_px"]
    # overlap rows in canvas coords
    y_lo = max(ay0, by0); y_hi = min(ay0 + ia.shape[0], by0 + ib.shape[0])
    x_lo = max(ax0, bx0); x_hi = min(ax0 + ia.shape[1], bx0 + ib.shape[1])
    if y_hi <= y_lo or x_hi <= x_lo:
        return {"overlap_px": [x_lo, y_lo, x_hi, y_hi], "note": "no overlap region"}
    ov_a = ia[y_lo - ay0:y_hi - ay0, x_lo - ax0:x_hi - ax0]
    ov_b = ib[y_lo - by0:y_hi - by0, x_lo - bx0:x_hi - bx0]
    union = ((ov_a > 0) | (ov_b > 0)).sum()
    both = ((ov_a > 0) & (ov_b > 0)).sum()
    return {"overlap_region_px": [x_lo, y_lo, x_hi, y_hi],
            "union_opaque_px": int(union), "both_opaque_px": int(both)}
seams = {
    "wrist_R_ARM_F/HAND": seam_gap("DG_MONTRAY_BARE_ARM_F_R_ACTION", "DG_MONTRAY_BARE_HAND_R_ACTION"),
    "wrist_L_ARM_F/HAND": seam_gap("DG_MONTRAY_BARE_ARM_F_L_ACTION", "DG_MONTRAY_BARE_HAND_L_ACTION"),
    "ankle_R_PANTS/SHOE": seam_gap("DG_MONTRAY_PANTS_CARGO_ACTION_R", "DG_MONTRAY_SHOE_ACTION_R"),
    "ankle_L_PANTS/SHOE": seam_gap("DG_MONTRAY_PANTS_CARGO_ACTION_L", "DG_MONTRAY_SHOE_ACTION_L"),
}
print(json.dumps(seams, indent=1))

# --- 3. overlay: edge outline of v01 FRONT_FIGURE + guides ---
fig = Image.open(f"{V01}/DG_MONTRAY_FRONT_FIGURE.png").convert("RGBA")
W, H = fig.size
g = fig.convert("L")
edges = g.filter(ImageFilter.FIND_EDGES)
ea = np.asarray(edges).astype(np.float32)
edge_mask = ea > 40
ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
od = ImageDraw.Draw(ov)
ys, xs = np.where(edge_mask)
for x, y in zip(xs[::1], ys[::1]):
    od.point((int(x), int(y)), fill=(255, 0, 0, 255))
# center cross + frame border + safe area (90%)
od.line([(W // 2, 0), (W // 2, H)], fill=(0, 120, 255, 255), width=1)
od.line([(0, H // 2), (W, H // 2)], fill=(0, 120, 255, 255), width=1)
od.rectangle([0, 0, W - 1, H - 1], outline=(0, 120, 255, 255), width=2)
m = int(W * 0.05)
od.rectangle([m, m, W - 1 - m, H - 1 - m], outline=(0, 180, 0, 255), width=1)
ov.save(f"{WORK}/overlay/montray-front-overlay-v1.png")
print(f"wrote overlay/montray-front-overlay-v1.png {W}x{H} edge_px={int(edge_mask.sum())}")

# --- 4. lane manifest ---
v01man = json.load(open(f"{V01}/PIECE-MANIFEST.json"))["pieces"]
reused_head = ["DG_MONTRAY_FRONT_HEADCOMP", "DG_MONTRAY_FRONT_HAIR_BACK",
               "DG_MONTRAY_FRONT_HAIR_SIDE_L", "DG_MONTRAY_FRONT_HAIR_SIDE_R",
               "DG_MONTRAY_FRONT_NECK_COVER"] + \
    [k for k in v01man if "_EYES_" in k or "_MOUTH_" in k]
manifest = {
    "lane": "montray-2d", "character": "Montray Brooks",
    "owner_order": "2026-11-12 15:13 CT — bare body + clothing as separate pieces + outfit sheets",
    "branch": "basebody/montray-2d", "status": "staged, NO merge (owner judges first)",
    "blocked": {
        "true_bare_turnaround_Tpose": {
            "status": "BLOCKED",
            "reason": "media.generate_image refused the bare-body T-pose turnaround "
                      "2026-11-12 ~21:40 CT: typed server error, kind integrity_check_failed. "
                      "Do NOT repeat/reword/bypass (developer direction + coordinator precedent: "
                      "Tammy/Janae hit the same refusal 2026-11-11). No approved bare art exists "
                      "for back/side views, legs, feet, or lower body. Awaits a route that opens.",
            "delivered_instead": "bare torso/arms/hands cut from APPROVED shirtless action art "
                                 "(action-pose 3/4, NOT a T-pose base) + full clothing sets + outfit sheets.",
        }
    },
    "views": {
        "ACTION-3/4": {"source": "cutout-montray.png (approved shirtless action art)",
                       "note": "bare torso/arms/hands + cargo pants + shoes, action pose"},
        "FR": {"source": "v01 puppet FRONT figure (jumpsuit T-pose)",
               "note": "everyday outfit + head features; overlay = computed edge trace"},
    },
    "pieces_bare_action": cut,
    "pieces_clothing_everyday": everyday,
    "pieces_head_reused_from_v01": {
        k: {"file": v01man[k]["file"], "kind": v01man[k].get("kind"),
            "note": v01man[k].get("note", ""), "bytes": v01man[k].get("bytes"),
            "sha256_16": v01man[k].get("sha256_16")}
        for k in reused_head if k in v01man},
    "sheets": {
        "everyday_teacher": {"file": "designs/media-generation-montray-character-sheet-v1-*.webp (repo)",
                             "note": "EXISTS — sheet v1 teacher T-pose, white patched jumpsuit + Champions cap"},
        "shirtless_action": {"file": "designs/cutout-montray.png (repo)",
                             "note": "EXISTS — shirtless + black cargo pants, bowl trick"},
        "relaxed_home": {"file": f"{WORK}/sheets/media-generation-montray-outfit-relaxed-v1-0-0e749159-b520-4a7d-8b54-5c7e351d7afc.webp",
                         "note": "NEW v1 — yellow headwrap, white tee, grey shorts, socks. GATE: PASS (see checkpoint)."},
        "swimwear_beach": {"file": f"{WORK}/sheets/media-generation-montray-outfit-swimwear-v1-0-bad44673-25ac-40bf-a54d-ff99ca049d32.webp",
                           "note": "NEW v1 — swim trunks, bare torso, skateboard, beach. GATE: PASS with notes (3 chains not 2; watch on L wrist — owner judges)."},
    },
    "seam_checks": seams,
    "overlay": f"{WORK}/overlay/montray-front-overlay-v1.png",
    "known_notes": [
        "TORSO v2.1: gold chains drawn in the source art stay on the torso piece (same precedent as v01 BODYCOMP); separate FRONT_CHAINS piece also catalogued for the layered look.",
        "SHOE pieces carry board/bowl context from the action art (shoes sit on the board, not on pink) — noted, not hidden.",
        "ARM_U_R/ARM_U_L carry a thin dread strand crossing the arm in the source art — hair crossing, noted.",
        "HEADCOMP (v01) has the Quickie Mart cap baked in (inherited v01 design, flagged); cap-less head assembles from HAIR pieces + NECK_COVER + FACE.",
        "V1 cut pieces SUPERSEDED by v2.1 (CUT-REPORT-v1.json kept); v1 files not deleted per method.",
        "No Blender work in this lane yet (memory ~2.2Gi avail): scaffold (setup script) + audit + pegs/hierarchy/pivots/draw order + full assembly check OWED when a memory window opens.",
    ],
}
with open(f"{WORK}/PIECE-MANIFEST.json", "w") as f:
    json.dump(manifest, f, indent=1)
print("wrote PIECE-MANIFEST.json")
print("counts: bare-action", len(cut), "| everyday", len(everyday),
      "| head-reused", len(manifest["pieces_head_reused_from_v01"]))
