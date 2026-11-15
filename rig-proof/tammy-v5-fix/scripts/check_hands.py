"""check_hands.py — inspect-only: did the v2 z-band shaping move the hands?
Prints the full-band x-width at z 0.70-1.00 (hands live at |x|~0.55-0.60 there)
and the hand-region vertex count. Compare with pristine inspect numbers:
  z=0.80 w=1.199, z=0.85 w=1.152, z=0.90 w=1.097, z=0.95 w=1.060
Also prints BODY waist-band torso-only verts (the missing v2 measurement).
Usage: blender -b --factory-startup <blend> --python check_hands.py
"""
import bpy

body = bpy.data.objects["TAMMY_body"]
print("[CHECK] blend:", bpy.data.filepath)
for z0 in (0.70, 0.75, 0.80, 0.85, 0.90, 0.95, 1.00):
    xs = [v.co.x for v in body.data.vertices if z0 <= v.co.z < z0 + 0.05]
    if xs:
        print(f"[CHECK] z={z0:.2f} full-band x w={max(xs)-min(xs):.3f} n={len(xs)}")
# waist torso-only (the missing measurement)
xs = [v.co.x for v in body.data.vertices if 0.88 <= v.co.z < 0.98 and abs(v.co.x) <= 0.30]
print(f"[CHECK] BODY waist torso-only z0.88-0.98: n={len(xs)}" + (f" w={max(xs)-min(xs):.3f}" if xs else " EMPTY"))
# hand-region verts: |x|>0.45, z 0.75-1.0 — their dominant groups
from collections import Counter
c = Counter()
for v in body.data.vertices:
    if abs(v.co.x) > 0.45 and 0.75 <= v.co.z < 1.0 and v.groups:
        best = max(v.groups, key=lambda g: g.weight)
        c[body.vertex_groups[best.group].name] += 1
print("[CHECK] hand-region dominant groups:", dict(list(c.items())[:12]))
# max hand-group weight distribution for those verts
import statistics
ws = []
for v in body.data.vertices:
    if abs(v.co.x) > 0.45 and 0.75 <= v.co.z < 1.0 and v.groups:
        hw = sum(g.weight for g in v.groups if any(w in body.vertex_groups[g.group].name.lower() for w in ("finger", "metacarpal", "wrist", "thumb", "nail")))
        ws.append(hw)
if ws:
    print(f"[CHECK] hand-region verts={len(ws)} hand-weight sum: min={min(ws):.2f} mean={statistics.mean(ws):.2f} max={max(ws):.2f} frac>0.5={sum(1 for w in ws if w>0.5)/len(ws):.2f}")
print("[CHECK] DONE")
