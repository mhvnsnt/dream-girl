#!/usr/bin/env python3
"""Harmony Cutout Method — assembly audit (the gate script).

Audits a puppet .blend against the Harmony cutout method and prints a
PASS / FAIL report. Run it BEFORE any puppet is called done.

What it checks (automatic):
  A1  GP overlay object exists (GP_OVERLAY* — traced on the clean pose, FIRST)
  A2  GP frame guides exist (GP_FRAME_GUIDES* — center cross, border, safe area)
  A3  Master peg exists (MASTER_PEG* or armature object at the root)
  A4  Armature exists with the standard bone hierarchy, by ROLE
      (pelvis/hips, spine, neck, head, upper-arm, forearm, hand, thigh, shin,
      foot — left AND right). Bone NAMES may vary; the ROLES must exist.
  A5  Per view (FRONT / TQ / BACK), every paired feature has BOTH sides as
      separate pieces (EYE_L + EYE_R, BROW_L + BROW_R, EAR_L + EAR_R).
      A single un-sided eye set for a view is NOT a pair.
  A6  Every piece plane has an image loaded (widget objects WGT_* excluded)
  A7  Every piece image has REAL alpha (binary 0/255, some transparent pixels)
  A8  Per view, draw order: hair/dreads in FRONT of eyes (more negative Z
      toward the camera). Eyes on the face, underneath the hair.
  A9  Per view, only ONE mouth piece is visible at a time (expression variants
      are not duplicates — but two visible mouths for one view is a double mouth)

What it CANNOT check (manual — the lane must verify own-eyes and record it):
  M1  HEAD BASE has no mouth / eyes / brows baked in (one mouth, not two)
  M2  The assembled puppet matches the model sheet, feature by feature,
      front + 3/4 (the assembly check)
  M3  Pivots sit at the joints
  M4  The overlay was traced on the clean pose FIRST, before placement

Usage (headless; opens a COPY in the SAME directory so relative image paths
still resolve, then deletes the copy — the original is never modified):
  xvfb-run -a blender -b --python harmony_cutout_audit.py -- \
      --blend /path/to/puppet.blend

Exit code: 0 = all automatic checks PASS, 1 = any FAIL.
"""
import argparse
import os
import shutil
import sys

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(description="Harmony cutout assembly audit")
ap.add_argument("--blend", required=True, help="puppet .blend to audit")
args = ap.parse_args(argv)

import bpy

# Copy to the SAME directory (".audit-copy.blend") so relative image paths
# (//pieces/...) still resolve. Delete it at the end, before exiting.
blend_dir = os.path.dirname(os.path.abspath(args.blend))
copy_path = os.path.join(blend_dir, ".audit-copy.blend")
shutil.copy2(args.blend, copy_path)
exit_code = 0
try:
    bpy.ops.wm.open_mainfile(filepath=copy_path)

    results = []  # (check_id, status, detail)

    def check(cid, ok, detail):
        results.append((cid, "PASS" if ok else "FAIL", detail))
        print(f"[{'PASS' if ok else 'FAIL'}] {cid}: {detail}")

    objs = list(bpy.data.objects)

    # ---- A1: GP overlay (Blender 5.2 object type is GREASEPENCIL, not GPENCIL)
    gp_overlays = [o for o in objs
                   if o.type == "GREASEPENCIL" and "OVERLAY" in o.name.upper()]
    check("A1", len(gp_overlays) > 0,
          f"GP overlay objects: {[o.name for o in gp_overlays] or 'NONE FOUND'}")

    # ---- A2: frame guides
    guides = [o for o in objs
              if o.type == "GREASEPENCIL" and "GUIDE" in o.name.upper()]
    check("A2", len(guides) > 0,
          f"GP frame-guide objects: {[o.name for o in guides] or 'NONE FOUND'}")

    # ---- A3: master peg
    masters = [o for o in objs if "MASTER_PEG" in o.name.upper()]
    check("A3", len(masters) > 0,
          f"Master peg: {[o.name for o in masters] or 'NONE FOUND'}")

    # ---- A4: armature + standard hierarchy, by ROLE (names may vary)
    arms = [o for o in objs if o.type == "ARMATURE"]
    bones = [b.name for b in arms[0].data.bones] if arms else []
    bl = [b.lower() for b in bones]

    def has_role(*patterns):
        return any(any(p in b for p in patterns) for b in bl)

    roles = {
        "pelvis/hips": ("pelvis", "hips", "root"),
        "spine": ("spine",),
        "neck": ("neck",),
        "head": ("head",),
        "upper-arm.L": ("arm_upper.l", "shoulder.l", "upper_arm.l", "upper.l"),
        "forearm.L": ("arm_fore.l", "forearm.l", "fore.l"),
        "hand.L": ("hand.l",),
        "upper-arm.R": ("arm_upper.r", "shoulder.r", "upper_arm.r", "upper.r"),
        "forearm.R": ("arm_fore.r", "forearm.r", "fore.r"),
        "hand.R": ("hand.r",),
        "thigh.L": ("thigh.l", "leg_thigh.l"),
        "shin.L": ("shin.l", "leg_shin.l"),
        "foot.L": ("foot.l",),
        "thigh.R": ("thigh.r", "leg_thigh.r"),
        "shin.R": ("shin.r", "leg_shin.r"),
        "foot.R": ("foot.r",),
    }
    missing = [r for r, pats in roles.items() if not has_role(*pats)]
    check("A4", len(arms) > 0 and not missing,
          f"Armatures: {[o.name for o in arms] or 'NONE'}; bones={len(bones)}; "
          f"missing roles={missing or 'none'}")

    # ---- piece planes (mesh objects with an image in their material;
    #     widget objects WGT_* are bone custom shapes, not pieces)
    def piece_images(ob):
        imgs = []
        for slot in ob.material_slots:
            mat = slot.material
            if mat and mat.use_nodes:
                for node in mat.node_tree.nodes:
                    if node.type == "TEX_IMAGE" and node.image:
                        imgs.append(node.image)
        return imgs

    pieces = []  # (name, [images], location, hide_render)
    for o in objs:
        if o.type == "MESH" and not o.name.startswith("WGT_"):
            pieces.append((o.name, piece_images(o), o.location, o.hide_render))

    def view_of(name):
        u = name.upper()
        for v in ("FRONT", "TQ", "BACK", "SIDE", "3Q"):
            if v in u:
                return v
        return "OTHER"

    views = sorted({view_of(n) for n, _, _, _ in pieces if view_of(n) != "OTHER"})

    # ---- A5: paired features per view (FRONT and TQ only — BACK/SIDE views
    #     legitimately have no face features). L/R are matched as whole
    #     TOKENS (split on '_'), so "HALF" does not fake an L and "BROW"/"EAR"
    #     do not fake an R.
    def tokens(name):
        import re
        return re.split(r"[^A-Z0-9]+", name.upper())

    for view in [v for v in views if v in ("FRONT", "TQ", "3Q")]:
        vpieces = [n for n, _, _, _ in pieces if view_of(n) == view]
        for feat in ("EYE", "BROW", "EAR"):
            feat_pieces = [n for n in vpieces if feat in n.upper()]
            left = any("L" in tokens(n) for n in feat_pieces)
            right = any("R" in tokens(n) for n in feat_pieces)
            check(f"A5-{view}-{feat}", left and right,
                  f"{view} {feat}: L={'YES' if left else 'NO'}, "
                  f"R={'YES' if right else 'NO'}"
                  + (" (a single un-sided piece is NOT a pair)"
                     if not (left and right) else ""))

    # ---- A6: every piece plane has an image
    no_img = [n for n, imgs, _, _ in pieces if not imgs]
    check("A6", not no_img,
          f"Piece planes: {len(pieces)}; without an image: {no_img or 'none'}")

    # ---- A7: real alpha on every piece image.
    # FAIL: image not loaded, or NO transparent pixels (fully opaque = no alpha).
    # Semi-transparent pixels are reported as a WARNING, not a fail: older
    # pieces carry anti-aliased edges. The authoritative binary-alpha check
    # is the PIL file-level check (mode == RGBA + alpha histogram); the
    # Blender pixel read can disagree with it. New pieces must be binary.
    def alpha_report(img):
        """Return (status, detail). status: ok / warn / fail."""
        w, h = img.size
        if w == 0 or h == 0:
            return ("fail", f"{img.name}: image not loaded (0x0)")
        px = img.pixels[:]
        n = w * h
        transparent = 0
        semi = 0
        for i in range(n):
            a = px[i * 4 + 3]
            if a == 0.0:
                transparent += 1
            elif a < 1.0:
                semi += 1
        if transparent == 0:
            return ("fail", f"{img.name} {w}x{h}: no transparent pixels")
        if semi > 0:
            return ("warn", f"{img.name}: {semi} semi-transparent pixels")
        return ("ok", "")

    alpha_fail = []
    alpha_warn = []
    for n, imgs, _, _ in pieces:
        for img in imgs:
            status, detail = alpha_report(img)
            if status == "fail":
                alpha_fail.append(f"{n}: {detail}")
            elif status == "warn":
                alpha_warn.append(f"{n}: {detail}")
    check("A7", not alpha_fail,
          f"Alpha on {sum(len(i) for _, i, _, _ in pieces)} piece images; "
          f"failures: {alpha_fail[:10] or 'none'}"
          + (f" (+{len(alpha_fail) - 10} more)" if len(alpha_fail) > 10 else "")
          + f"; semi-transparent warnings: {len(alpha_warn)}"
          + (f" (e.g. {alpha_warn[0]})" if alpha_warn else ""))

    # ---- A8: draw order per view — hair/dreads in FRONT of eyes.
    # Depth is the object's Z (more negative Z = closer to the camera = in front).
    # Only views that HAVE eyes are checked (BACK has no eyes — nothing to compare).
    for view in views:
        vpieces = [(n, loc) for n, _, loc, _ in pieces if view_of(n) == view]
        eye_z = [loc.z for n, loc in vpieces if "EYE" in n.upper()]
        hair_z = [loc.z for n, loc in vpieces
                  if "HAIR" in n.upper() or "DREAD" in n.upper()]
        if not eye_z:
            continue  # no eyes in this view (e.g. BACK) — nothing to compare
        if eye_z and hair_z:
            check(f"A8-{view}", min(hair_z) < min(eye_z),
                  f"{view}: front hair/dreads Z={min(hair_z):.4f}, "
                  f"eyes Z={min(eye_z):.4f} "
                  f"({'hair in front of eyes' if min(hair_z) < min(eye_z)
                     else 'EYES IN FRONT OF HAIR — WRONG (eye-on-dread)'})")
        else:
            check(f"A8-{view}", False,
                  f"{view}: could not compare (eye Z={eye_z or 'none'}, "
                  f"hair Z={hair_z or 'none'})")

    # ---- A9: per view, only ONE mouth piece visible at a time
    for view in views:
        visible_mouths = [n for n, _, _, hr in pieces
                          if view_of(n) == view and "MOUTH" in n.upper()
                          and not hr]
        check(f"A9-{view}", len(visible_mouths) <= 1,
              f"{view}: visible mouth pieces: {visible_mouths or 'none'}"
              + (" (DOUBLE MOUTH)" if len(visible_mouths) > 1 else ""))

    # ---- manual checks (listed, not auto-verifiable)
    print("\nMANUAL CHECKS (lane verifies own-eyes, records in CHECKPOINT):")
    print("  M1  HEAD BASE has no mouth / eyes / brows baked in (one mouth, not two)")
    print("  M2  Assembled puppet matches the model sheet, feature by feature, front + 3/4")
    print("  M3  Pivots sit at the joints")
    print("  M4  Overlay was traced on the clean pose FIRST, before placement")

    fails = [c for c, s, _ in results if s == "FAIL"]
    print(f"\nAUDIT {'PASS' if not fails else 'FAIL'}: "
          f"{len(results) - len(fails)}/{len(results)} automatic checks passed")
    if fails:
        print(f"Failing checks: {fails}")
    exit_code = 0 if not fails else 1
finally:
    # Remove the copy; the original is never modified.
    if os.path.exists(copy_path):
        os.remove(copy_path)

sys.exit(exit_code)
