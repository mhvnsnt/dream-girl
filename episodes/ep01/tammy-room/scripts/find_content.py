# find_content.py — where do the plate's wig / tablet pixels actually land in 3D?
# The UV Project modifier paints the plate onto the room geometry from the
# hero camera. The f072 (wigs) and f096 (desk/tablet) keys aimed at the
# GEOMETRY I built (WigStands box Z 1.2-1.8; desk top Z 0.75) — but the
# plate's wig/tablet pixels may land on a DIFFERENT 3D spot than the
# geometry I assumed (the projection maps pixels by the hero camera's rays,
# not by my box placement). This script reads the EVALUATED UVs (modifiers
# applied) and, for each content region in plate-pixel space, reports the
# median 3D point + spread + which objects carry it. No render (fast).
import bpy
from mathutils import Vector
from statistics import median

WORKDIR = "/home/hatch/workspace/_tammy-room-cameramap-20261112"
bpy.ops.wm.open_mainfile(filepath=WORKDIR + "/tammy_room_cameramap.blend")

IW, IH = 2352, 1008  # plate pixels


def uv_box(px0, px1, py0, py1):
    # plate px (y down from top) -> UV (v up from bottom)
    return (px0 / IW, px1 / IW, 1.0 - py1 / IH, 1.0 - py0 / IH)


REGIONS = {
    "WIGS": uv_box(550, 1000, 440, 620),     # blue/black/pink wigs, centre
    "TABLET": uv_box(650, 1100, 540, 720),   # desk + tablet, centre-left
    "BEANBAG": uv_box(1250, 1550, 600, 780),  # bean bag, centre-right
    "PLUSHSHELF": uv_box(60, 500, 300, 800),  # left plush shelves
}

deps = bpy.context.evaluated_depsgraph_get()
for rname, (u0, u1, v0, v1) in REGIONS.items():
    pts = []  # (x,y,z, object)
    for ob in bpy.data.objects:
        if ob.type != "MESH":
            continue
        if "UVProject" not in ob.data.uv_layers:
            continue
        ev = ob.evaluated_get(deps)
        me = ev.to_mesh()
        uv = me.uv_layers["UVProject"]
        for poly in me.polygons:
            us, vs = [], []
            for li in poly.loop_indices:
                u, v = uv.data[li].uv
                us.append(u)
                vs.append(v)
            cu, cv = sum(us) / len(us), sum(vs) / len(vs)
            if u0 <= cu <= u1 and v0 <= cv <= v1:
                c = poly.center
                w = ob.matrix_world @ c
                pts.append((w.x, w.y, w.z, ob.name))
        ev.to_mesh_clear()
    if pts:
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        zs = [p[2] for p in pts]
        objs = sorted(set(p[3] for p in pts))
        print(f"{rname}: n={len(pts)} objs={objs}")
        print(f"  MEDIAN X {median(xs):.2f} Y {median(ys):.2f} Z {median(zs):.2f}")
        print(f"  RANGE  X {min(xs):.2f}-{max(xs):.2f} "
              f"Y {min(ys):.2f}-{max(ys):.2f} Z {min(zs):.2f}-{max(zs):.2f}")
    else:
        print(f"{rname}: NO polygons in UV box (region empty / box wrong)")
print("FIND_CONTENT DONE")
