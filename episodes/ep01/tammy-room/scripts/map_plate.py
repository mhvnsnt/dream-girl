# map_plate.py — systematic plate-pixel -> 3D map.
# For a grid of plate pixels, find the nearest evaluated polygon by UV
# centre and report its 3D centre + object. This is the ground truth for
# where each piece of the plate art actually sits in the room, so the
# camera-path keys can aim at the REAL content instead of the assumed boxes.
import bpy
from mathutils import Vector

WORKDIR = "/home/hatch/workspace/_tammy-room-cameramap-20261112"
bpy.ops.wm.open_mainfile(filepath=WORKDIR + "/tammy_room_cameramap.blend")

IW, IH = 2352, 1008

deps = bpy.context.evaluated_depsgraph_get()
polys = []  # (u, v, x, y, z, obj)
for ob in bpy.data.objects:
    if ob.type != "MESH" or "UVProject" not in ob.data.uv_layers:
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
        w = ob.matrix_world @ poly.center
        polys.append((sum(us) / len(us), sum(vs) / len(vs),
                      w.x, w.y, w.z, ob.name))
    ev.to_mesh_clear()
print(f"indexed {len(polys)} polygons")


def lookup(px, py):
    tu, tv = px / IW, 1.0 - py / IH
    best, bd = None, 1e9
    for (u, v, x, y, z, name) in polys:
        d = (u - tu) ** 2 + (v - tv) ** 2
        if d < bd:
            bd, best = d, (x, y, z, name)
    return best, bd ** 0.5


# grid: every 300px in x, every 150px in y
print("px,py -> X,Y,Z,obj (duv=distance in UV space, small=reliable)")
for py in (75, 225, 375, 475, 525, 625, 775, 925):
    row = []
    for px in (150, 450, 575, 750, 1050, 1350, 1650, 1950, 2200):
        (x, y, z, name), duv = lookup(px, py)
        row.append(f"({px},{py})=({x:.1f},{y:.1f},{z:.1f},{name[:6]},d{duv:.2f})")
    print(" | ".join(row))
print("MAP DONE")
