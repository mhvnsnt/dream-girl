"""BEND-TEST ONLY (rig_check.py follow-up). Disables every NON-armature
modifier in-memory (SOLIDIFY outline hull also doubles vert count — that was
the IndexError), then measures depsgraph vert displacement for small
rotations. Inspect-only, never saves.
"""
import bpy

rig = bpy.data.objects["TAMMY_rig"]
for o in bpy.data.objects:
    for m in o.modifiers:
        if m.type != 'ARMATURE':
            m.show_viewport = False
            m.show_render = False
print("BEND-TEST: only ARMATURE modifiers active in-memory", flush=True)
deps = bpy.context.evaluated_depsgraph_get()

def max_disp(obj_name, bone_name, axis, angle):
    o = bpy.data.objects[obj_name]
    pb = rig.pose.bones[bone_name]
    pb.rotation_mode = 'XYZ'
    e = list(pb.rotation_euler)
    e[axis] += angle
    pb.rotation_euler = e
    deps.update()
    ev = o.evaluated_get(deps)
    me = ev.to_mesh()
    base = o.data.vertices
    print(f"  {bone_name}: evaluated verts={len(me.vertices)} base verts={len(base)}", flush=True)
    mx = 0.0
    n = min(len(me.vertices), len(base))
    for i in range(n):
        d = (me.vertices[i].co - base[i].co).length
        if d > mx:
            mx = d
    ev.to_mesh_clear()
    pb.rotation_euler = (0.0, 0.0, 0.0)
    deps.update()
    return round(mx, 4)

body = "TAMMY_body"
for bone, axis, ang in (("head", 0, 0.15), ("head", 2, 0.15),
                        ("lowerarm02.R", 0, 0.3), ("spine02", 0, 0.08),
                        ("neck01", 0, 0.1)):
    if bone in rig.pose.bones:
        d = max_disp(body, bone, axis, ang)
        print(f"BEND {bone} axis={axis} ang={ang} rad -> max vert disp {d} m "
              f"({'REAL' if d > 0.02 else 'COLLAPSED/DEAD - FLAG'})", flush=True)
    else:
        print(f"BEND SKIP {bone}: bone not in rig", flush=True)
print("BEND-TEST DONE", flush=True)
