#!/usr/bin/env python3
"""Build PIECE-MANIFEST.json for FreakyT 2D from the cut reports.
Draw order: higher = more in front (template rule). Pivots are panel-px in the
450x1104 front-panel frame, measured from the grid overlays (own-eyes)."""
import json

cut = json.load(open("pieces/cut-report.json"))
feat = json.load(open("pieces/features-report.json"))

def entry(name, group_file, draw_order, peg, pivot, note=None):
    if group_file.startswith("pieces/features/"):
        info = feat[name]
    else:
        grp = "everyday" if "/everyday/" in group_file else "relaxed"
        info = next(p for p in cut[grp] if p["file"].endswith(name + ".png"))
    tot = info["size"][0] * info["size"][1]
    e = {"name": name, "file": group_file, "draw_order": draw_order,
         "peg": peg, "pivot": pivot,
         "alpha_opaque": round(info["alpha255"] / tot, 3),
         "size_px": info["size"], "box_px": info["box_px"]}
    if note:
        e["note"] = note
    return e

P = {  # pivots, front-panel px (450x1104)
    "neck": [225, 243], "shoulder.L": [75, 276], "shoulder.R": [375, 276],
    "elbow.L": [60, 442], "elbow.R": [390, 442],
    "wrist.L": [55, 552], "wrist.R": [395, 552],
    "pelvis": [225, 519], "hip.L": [150, 519], "hip.R": [300, 519],
    "knee.L": [140, 751], "knee.R": [310, 751],
    "ankle.L": [140, 905], "ankle.R": [310, 905],
}

pieces = [
    entry("hair_front", "pieces/everyday/hair_front.png", 30, "head", "neck",
          "Bob + bangs + 2 low braids, IN FRONT of the eyes where hair hangs over them."),
    entry("head_face", "pieces/everyday/head_face.png", 20, "head", "neck",
          "WARNING: features BAKED IN (eyes/mouth from sheet v1). Use as the full head; "
          "do NOT mount the separate eye/mouth pieces on it (double features). "
          "A clean head base is owed with the bare-body set."),
    entry("eye_L", "pieces/features/eye_L.png", 23, "head", "neck",
          "SWAP piece for a future clean head base only — not mounted on head_face."),
    entry("eye_R", "pieces/features/eye_R.png", 23, "head", "neck",
          "SWAP piece for a future clean head base only — not mounted on head_face."),
    entry("nose", "pieces/features/nose.png", 22, "head", "neck",
          "SWAP piece (44x44 tight crop) for a future clean head base only."),
    entry("mouth_closed", "pieces/features/mouth_closed.png", 25, "head", "neck",
          "SWAP mouth, lip-sync CLOSED. One mouth at a time — never two."),
    entry("mouth_A", "pieces/features/mouth_A.png", 25, "head", "neck", "SWAP mouth, lip-sync A."),
    entry("mouth_E", "pieces/features/mouth_E.png", 25, "head", "neck", "SWAP mouth, lip-sync E."),
    entry("mouth_I", "pieces/features/mouth_I.png", 25, "head", "neck", "SWAP mouth, lip-sync I."),
    entry("mouth_O", "pieces/features/mouth_O.png", 25, "head", "neck", "SWAP mouth, lip-sync O."),
    entry("mouth_U", "pieces/features/mouth_U.png", 25, "head", "neck", "SWAP mouth, lip-sync U."),
    entry("mouth_grillz", "pieces/features/mouth_grillz.png", 25, "head", "neck",
          "SWAP mouth, GRILLZ smile — jeweled grillz teeth."),
    entry("mouth_F", "pieces/features/mouth_F.png", 25, "head", "neck", "SWAP mouth, lip-sync F."),
    entry("torso_polo", "pieces/everyday/torso_polo.png", 10, "spine", "pelvis",
          "Everyday outfit of record (PuffCon): turquoise fitted polo."),
    entry("arm_upper_L", "pieces/everyday/arm_upper_L.png", 12, "shoulder.L", "shoulder.L"),
    entry("forearm_L", "pieces/everyday/forearm_L.png", 12, "elbow.L", "elbow.L",
          "Bare skin (tattooed) — shared across outfits."),
    entry("hand_L", "pieces/everyday/hand_L.png", 13, "hand.L", "wrist.L",
          "Bare skin, long dark stiletto nails."),
    entry("arm_upper_R", "pieces/everyday/arm_upper_R.png", 12, "shoulder.R", "shoulder.R"),
    entry("forearm_R", "pieces/everyday/forearm_R.png", 12, "elbow.R", "elbow.R",
          "Bare skin (tattooed) — shared across outfits."),
    entry("hand_R", "pieces/everyday/hand_R.png", 13, "hand.R", "wrist.R",
          "Bare skin, long dark stiletto nails."),
    entry("belt_buckle", "pieces/everyday/belt_buckle.png", 16, "spine", "pelvis",
          "PROP/clothing: white studded FREAKYT belt + Janae resin cartoon buckle. "
          "Separate piece, swappable — not baked into torso or jeans."),
    entry("leg_L_jeans", "pieces/everyday/leg_L_jeans.png", 14, "thigh.L", "hip.L",
          "Everyday: dark baggy jeans, left leg."),
    entry("leg_R_jeans", "pieces/everyday/leg_R_jeans.png", 14, "thigh.R", "hip.R",
          "Everyday: dark baggy jeans, right leg."),
    entry("boot_L", "pieces/everyday/boot_L.png", 15, "foot.L", "ankle.L", "Tan boots."),
    entry("boot_R", "pieces/everyday/boot_R.png", 15, "foot.R", "ankle.R", "Tan boots."),
    entry("tee_oversized", "pieces/relaxed/tee_oversized.png", 10, "spine", "pelvis",
          "Relaxed/home: oversized pink star-graphic tee."),
    entry("shorts_sweat", "pieces/relaxed/shorts_sweat.png", 14, "thigh.L", "hip.L",
          "Relaxed/home: grey sweat shorts."),
    entry("leg_skin_L", "pieces/relaxed/leg_skin_L.png", 14, "thigh.L", "hip.L",
          "Bare lower leg cut from the relaxed sheet (skin drawn there) — "
          "first bare-skin leg pieces; bare thighs/torso still owed with the bare body."),
    entry("leg_skin_R", "pieces/relaxed/leg_skin_R.png", 14, "thigh.R", "hip.R",
          "Bare lower leg cut from the relaxed sheet."),
    entry("sock_L", "pieces/relaxed/sock_L.png", 15, "foot.L", "ankle.L", "Fluffy white crew sock."),
    entry("sock_R", "pieces/relaxed/sock_R.png", 15, "foot.R", "ankle.R", "Fluffy white crew sock."),
]

manifest = {
    "character": "FREAKYT (based on TiaCorine; see CAST.md identity-conflict note — "
                 "character name of record in CAST.md is TISAKOREAN per owner's word; "
                 "this lane builds as FREAKYT per its brief — owner call owed)",
    "method": "Harmony Cutout Method (docs/production/HARMONY-CUTOUT-METHOD.md)",
    "model_sheet": "sheets/freakyt-sheet-v1-turnaround.webp (1920x1280, front/3-4/side/back, "
                   "PuffCon outfit, own-eyes gate PASS)",
    "base_pose": "clean neutral pose (T-pose, arms out, facing forward) — front view of sheet v1; "
                 "pieces cut FROM it, placed ON it",
    "draw_order_rule": "higher draw_order = more in front. HAIR_FRONT (30) is in front of EYES (23). "
                       "Eyes sit on the face, underneath the hair that hangs over them.",
    "pieces": pieces,
    "unused_pieces": [
        {"file": "pieces/features/brow_L.png", "problem": "NOT CUT — in this style brows are thin strokes under the bangs; v1 fraction cut was pure hair. Eye pieces include the brow line. Dropped, not faked."},
        {"file": "pieces/features/brow_R.png", "problem": "NOT CUT — same as brow_L."},
        {"file": "pieces/features/nose-v1.png", "problem": "v1 fraction cut was a 94x70 strip mostly empty skin with eye corners; superseded by the 44x44 tight crop (nose.png)."},
        {"file": "pieces/features/mouth_*-v1.png", "problem": "v1 fraction cuts: O/U/grillz/F caught the nose, not the mouth. Superseded by detection-based v2 cuts."},
        {"file": "pieces/everyday/*-v1.png", "problem": "v1 fraction cuts (arm/hand boxes below the real hands, socks keyed out by threshold 22). Superseded by v2 measured cuts."},
    ],
    "assembly_check": {
        "compared_against": "model sheet / turnaround front view (sheets/freakyt-sheet-v1-turnaround.webp, front panel)",
        "front_render": "assembly/assembly-front-v1.png",
        "three_quarter_render": "",
        "stand_render": "",
        "result": "PASS (front only)",
        "defects_found": [
            "v1: forearm/hand boxes empty (fractions guessed wrong) + socks keyed out — FIXED in v2 by grid-measured fractions + per-sheet thresholds (everyday 22 / relaxed 16).",
            "v1 composite: 1-2px frame-line sliver at the right edge of R arm pieces — FIXED by trimming 3px of alpha from arm_upper_R/forearm_R/hand_R, re-composited.",
            "NOT CHECKED: 3/4 view assembly — pieces are front-view cuts only; 3/4 + side + back cuts are follow-up work.",
        ],
    },
    "pivots_px_front_panel_450x1104": P,
    "blender_scaffold": "OWED — no Blender binary on this VM (~/workspace/tools/blender/ deleted with the 2026-10-31 tools archive; pull-back needed). No .blend, no GP overlay object, no pegs built. Scaffold command ready: harmony_cutout_setup.py in ~/workspace/_harmony-cutout-method-20261112/scripts/ (run headless with xvfb-run once Blender is back). Overlay exists as 2D grid traces: overlay/grid-*.png.",
    "owed": [
        "Bare-body T-pose sheet (front/3-4/side/back) + bare-body pieces (torso, thighs, bare feet) — BLOCKED: Gemini 403 (credential, custom.google-gemini reconnect owed); built-in generator not re-attempted (same refused request as Janae 2026-11-11); AI Horde has no generation client on disk.",
        "Less-clothes outfit sheet — media pipeline integrity_check_failed; not retried anywhere.",
        "Swimwear outfit sheet — media pipeline integrity_check_failed; not retried anywhere.",
        "3/4 + side + back piece cuts (front only in v1).",
        "Blender scaffold (.blend + GP overlay + pegs + hierarchy) — no Blender binary.",
    ],
}

json.dump(manifest, open("PIECE-MANIFEST.json", "w"), indent=1)
print("wrote PIECE-MANIFEST.json:", len(pieces), "pieces,",
      len(manifest["unused_pieces"]), "unused,",
      len(manifest["owed"]), "owed items")
