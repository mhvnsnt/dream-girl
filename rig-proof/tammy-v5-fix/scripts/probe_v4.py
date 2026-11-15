"""probe_v4.py — inspect-only geometry probe of the v3 blend, to design the v4
reshape from MEASURED numbers (not guesses).
Dumps, for TAMMY_body and TAMMY_dress (world coords = local here, matrix
identity per v3 log):
  A. shoulder top-edge profile: for |x| bins 0.00-0.36 step 0.02, max z + count
     (verts with z > 1.15) — where the silhouette's shoulder line actually sits.
  B. width profile: for z bands 1.15-1.42 step 0.02, max |x| + count.
  C. neck profile (body only): z bands 1.28-1.46 step 0.02, max |x| (neck half-width).
  D. arm/sleeve radius along the arm chain: at chain t = 0..1 step 0.1, verts
     near the perpendicular plane through the chain point — radial max/mean.
  E. bone head/tail world coords for the shoulder/arm/neck chains.
  F. dress vertex-group list + dress vert count in the shoulder region.
Usage: blender -b --factory-startup tammy_v5_fix_v3.blend --python probe_v4.py
Prints to stdout only; saves NOTHING.
"""
import bpy, math
from mathutils import Vector

def sstep(a, b, x):
    if x <= a:
        return 0.0
    if x >= b:
        return 1.0
    t = (x - a) / (b - a)
    return t * t * (3 - 2 * t)

arm = bpy.data.objects["TAMMY_rig"]
arm_mw = arm.matrix_world
bones = {}
for b in arm.data.bones:
    bones[b.name] = (arm_mw @ Vector(b.head_local), arm_mw @ Vector(b.tail_local))

print("[PROBE] blend:", bpy.data.filepath)
for n in ("clavicle.L", "shoulder01.L", "upperarm01.L", "upperarm02.L",
          "lowerarm01.L", "lowerarm02.L", "wrist.L",
          "neck01", "neck02", "neck03"):
    h, t = bones[n]
    print(f"[PROBE] bone {n}: head=({h.x:.3f},{h.y:.3f},{h.z:.3f}) "
          f"tail=({t.x:.3f},{t.y:.3f},{t.z:.3f}) len={(t-h).length:.3f}")

# arm chain points (left side; right is mirrored)
chain_names = ["upperarm01.L", "upperarm02.L", "lowerarm01.L", "lowerarm02.L", "wrist.L"]
pts = []
total = sum((bones[n][1] - bones[n][0]).length for n in chain_names)
cum = 0.0
for n in chain_names:
    h, t = bones[n]
    L = (t - h).length
    pts.append((n, h, t, cum / total, (cum + L) / total))
    cum += L
print(f"[PROBE] arm chain total length {total:.3f}")

for obname in ("TAMMY_body", "TAMMY_dress"):
    ob = bpy.data.objects.get(obname)
    if not ob:
        print(f"[PROBE] {obname}: MISSING")
        continue
    mw = ob.matrix_world
    verts = [mw @ v.co for v in ob.data.vertices]
    print(f"[PROBE] === {obname}: {len(verts)} verts, "
          f"matrix translation={tuple(round(c,4) for c in mw.translation)} "
          f"scale={tuple(round(c,4) for c in mw.to_scale())}")
    print(f"[PROBE] {obname} groups: {len(ob.vertex_groups)} total")
    # A. shoulder top-edge profile
    print(f"[PROBE] {obname} A. top-edge profile (|x| bin -> max z, count, z>1.15 only):")
    for i in range(0, 19):
        x0, x1 = i * 0.02, (i + 1) * 0.02
        zs = [v.z for v in verts if x0 <= abs(v.x) < x1 and v.z > 1.15]
        if zs:
            print(f"[PROBE]   |x| {x0:.2f}-{x1:.2f}: maxz={max(zs):.3f} n={len(zs)}")
    # B. width profile
    print(f"[PROBE] {obname} B. width profile (z band -> max |x|, count):")
    for i in range(0, 14):
        z0 = 1.15 + i * 0.02
        xs = [abs(v.x) for v in verts if z0 <= v.z < z0 + 0.02]
        if xs:
            print(f"[PROBE]   z {z0:.2f}-{(z0+0.02):.2f}: max|x|={max(xs):.3f} n={len(xs)}")
    # D. radius along arm chain (left arm only; plane tolerance 0.02)
    print(f"[PROBE] {obname} D. arm radius along chain (t -> radial max/mean, n):")
    for n, h, t, t0, t1 in pts:
        axis = (t - h)
        L = axis.length
        an = axis / L
        mid = h + axis * 0.5
        rs = []
        for v in verts:
            d = (v - mid).dot(an)
            if abs(d) > 0.02:
                continue
            radial = ((v - mid) - an * d).length
            rs.append(radial)
        if rs:
            print(f"[PROBE]   {n} t={t0:.2f}-{t1:.2f}: rmax={max(rs):.3f} "
                  f"rmean={sum(rs)/len(rs):.3f} n={len(rs)}")
        else:
            print(f"[PROBE]   {n} t={t0:.2f}-{t1:.2f}: NO verts near plane")
    if obname == "TAMMY_body":
        # C. neck profile
        print("[PROBE] TAMMY_body C. neck profile (z band -> max |x|, |x|<0.20):")
        for i in range(0, 10):
            z0 = 1.28 + i * 0.02
            xs = [abs(v.x) for v in verts if z0 <= v.z < z0 + 0.02 and abs(v.x) < 0.20]
            ys = [v.y for v in verts if z0 <= v.z < z0 + 0.02 and abs(v.x) < 0.20]
            if xs:
                print(f"[PROBE]   z {z0:.2f}-{(z0+0.02):.2f}: max|x|={max(xs):.3f} "
                      f"y range {min(ys):.3f}..{max(ys):.3f} n={len(xs)}")
        # E. dress-adjacent: body shoulder verts count in the cap zone
        cap = [v for v in verts if 1.22 <= v.z <= 1.38 and 0.08 <= abs(v.x) <= 0.34]
        print(f"[PROBE] TAMMY_body cap-zone verts (z 1.22-1.38, |x| 0.08-0.34): n={len(cap)}")
    if obname == "TAMMY_dress":
        cap = [v for v in verts if 1.22 <= v.z <= 1.38 and 0.08 <= abs(v.x) <= 0.34]
        print(f"[PROBE] TAMMY_dress cap-zone verts (z 1.22-1.38, |x| 0.08-0.34): n={len(cap)}")
        # sleeve region verts per z band (outer arm)
        print("[PROBE] TAMMY_dress sleeve outer verts (|x|>0.25, z 0.95-1.35):")
        for i in range(0, 8):
            z0 = 0.95 + i * 0.05
            vs = [v for v in verts if z0 <= v.z < z0 + 0.05 and abs(v.x) > 0.25]
            if vs:
                print(f"[PROBE]   z {z0:.2f}-{(z0+0.05):.2f}: n={len(vs)} "
                      f"max|x|={max(abs(v.x) for v in vs):.3f} maxz={max(v.z for v in vs):.3f}")

print("[PROBE] DONE")
