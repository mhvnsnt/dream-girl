"""eval_nose_key.py — inspect-only: what does DG_view_profile_nose actually do?
Prints the delta stats of the shape key vs Basis (max/mean/count/region).
No render, no save.
Usage: blender -b --factory-startup tammy_v5_fix.blend --python eval_nose_key.py
"""
import bpy
from mathutils import Vector

for obname in ("TAMMY_body", "TAMMY_body_bare_regions__ADULT", "TAMMY_hair"):
    ob = bpy.data.objects.get(obname)
    if not ob or not ob.data.shape_keys:
        print(f"[NOSEKEY] {obname}: no shape keys")
        continue
    kb = ob.data.shape_keys.key_blocks
    print(f"[NOSEKEY] {obname}: keys={[k.name for k in kb]}")
    basis = kb.get("Basis")
    for kname in ("DG_view_profile_nose", "DG_view_profile_bangs"):
        k = kb.get(kname)
        if not k or not basis:
            continue
        deltas = []
        for i, v in enumerate(ob.data.vertices):
            d = Vector(k.data[i].co) - Vector(basis.data[i].co)
            if d.length > 0.0005:
                deltas.append((d.length, tuple(round(c, 4) for c in v.co), tuple(round(c, 4) for c in d)))
        deltas.sort(reverse=True)
        print(f"[NOSEKEY] {obname}::{kname}: affected={len(deltas)} / {len(ob.data.vertices)}")
        if deltas:
            import statistics
            mags = [d[0] for d in deltas]
            print(f"  max|d|={max(mags):.4f} mean|d|={statistics.mean(mags):.4f}")
            xs = [d[1][0] for d in deltas]; ys = [d[1][1] for d in deltas]; zs = [d[1][2] for d in deltas]
            print(f"  affected region: x[{min(xs):.3f},{max(xs):.3f}] y[{min(ys):.3f},{max(ys):.3f}] z[{min(zs):.3f},{max(zs):.3f}]")
            print("  top 8 deltas (mag, vert_co, delta):")
            for d in deltas[:8]:
                print(f"    {d[0]:.4f} at {d[1]} -> {d[2]}")
print("[NOSEKEY] DONE")
