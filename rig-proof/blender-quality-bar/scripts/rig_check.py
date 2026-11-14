"""RIG-CHECK (§4 step 4) on the COPY — inspect-only, never saves.
Opens tammy_proof_clip.blend, verifies: object transforms applied,
rest/default pose, edit-bone scale/lengths, pose reset, vertex-group
weights, and a no-render bend test (depsgraph-evaluated vert displacement
for small rotations of spine/head/elbow/fingers). Prints PASS/FLAG lines.
Run (solo, after memory frees):
  xvfb-run -a env -u PYTHONPATH <blender> -b --factory-startup tammy_proof_clip.blend --python scripts/rig_check.py
"""
import bpy
from mathutils import Vector

rig = bpy.data.objects["TAMMY_rig"]
arm = rig.data
print("RIG:", rig.name, "bones:", len(rig.pose.bones))

# ---- 1. object transforms applied? ----
print(f"TRANSFORM rig loc={tuple(round(v,4) for v in rig.location)} "
      f"rot={tuple(round(v,4) for v in rig.rotation_euler)} "
      f"scale={tuple(round(v,4) for v in rig.scale)}")
for o in bpy.data.objects:
    if o.type == 'MESH' and o.name.startswith("TAMMY"):
        s = tuple(round(v, 3) for v in o.scale)
        if s != (1.0, 1.0, 1.0):
            print(f"FLAG unapplied mesh scale {o.name} scale={s}")
print("TRANSFORM-CHECK done (flag lines above, if any)")

# ---- 2. bone lengths / scale sanity (arm.bones works outside Edit Mode;
#     arm.edit_bones is empty unless in Edit Mode — do NOT use it here) ----
lengths = {}
for b in arm.bones:
    lengths[b.name] = round(b.length, 4)
print("ALL-BONES:", sorted(lengths.keys()))
# print only the bones the build needs, plus any degenerate (<1mm) bones
want = [n for n in lengths if any(k in n.lower() for k in
        ("spine", "chest", "neck", "head", "hair", "brow", "eye", "ctrl",
         "upperarm", "lowerarm", "wrist", "finger", "thumb", "clavicle",
         "pelvis", "thigh", "shin", "ik_hand", "pole"))]
for n in sorted(want):
    print(f"BONE {n} len={lengths[n]}")
degen = [n for n, L in lengths.items() if L < 0.001]
print("DEGENERATE bones (<1mm):", degen if degen else "none")

# ---- 3. pose reset check: any pose bone with non-identity transform now? ----
moved = []
for pb in rig.pose.bones:
    if pb.location.length > 1e-6 or pb.rotation_quaternion.angle > 1e-4 or \
       any(abs(s - 1.0) > 1e-4 for s in pb.scale):
        moved.append(pb.name)
print("POSE-NONIDENTITY bones at load:", moved if moved else "none (rest pose clean)")

# ---- 4. weights: vertex groups present, verts with ~zero total weight ----
for o in bpy.data.objects:
    if o.type != 'MESH' or not o.name.startswith("TAMMY"):
        continue
    vg_names = {g.name for g in o.vertex_groups}
    rig_bones = {pb.name for pb in rig.pose.bones}
    missing = sorted(rig_bones - vg_names)
    # per-vert total weight (only groups that exist on this mesh)
    zero_w = 0
    total = len(o.data.vertices)
    for v in o.data.vertices:
        w = sum(g.weight for g in v.groups if o.vertex_groups[g.group].name in rig_bones)
        if w < 1e-4:
            zero_w += 1
    print(f"WEIGHTS {o.name}: verts={total} zero-weight={zero_w} "
          f"rig-bones-without-group={len(missing)} {missing[:8]}")

# ---- 5. bend test (no render): small rotations, depsgraph vert displacement.
#     Subsurf modifiers change the evaluated vert count, so disable them
#     IN-MEMORY first (no save) — the bend test measures the ARMATURE deform only.
for o in bpy.data.objects:
    for m in o.modifiers:
        if m.type == 'SUBSURF':
            m.show_viewport = False
            m.show_render = False
print("BEND-TEST: subsurf modifiers disabled in-memory for vert-count match")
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
    mx = 0.0
    for i, v in enumerate(me.vertices):
        d = (v.co - base[i].co).length
        if d > mx:
            mx = d
    ev.to_mesh_clear()
    pb.rotation_euler = (0.0, 0.0, 0.0)
    deps.update()
    return round(mx, 4)

body = "TAMMY_body"
tests = []
for bone, axis, ang in (("head", 0, 0.15), ("head", 2, 0.15),
                        ("lowerarm02.R", 0, 0.3), ("spine02", 0, 0.08)):
    if bone in rig.pose.bones:
        d = max_disp(body, bone, axis, ang)
        tests.append((bone, axis, ang, d))
        print(f"BEND {bone} axis={axis} ang={ang} rad -> max vert disp {d} m "
              f"({'REAL' if d > 0.02 else 'COLLAPSED/DEAD — FLAG'})")
    else:
        print(f"BEND SKIP {bone}: bone not in rig (name differs — see BONE list)")
print("BEND-TESTS:", tests)

# ---- 6. control bones present? ----
for ctrl in ("CTRL_face", "CTRL_eye_look", "CTRL_brow", "CTRL_view_aim",
             "IK_hand.R", "POLE_elbow.R"):
    print(f"CTRL {'FOUND' if ctrl in rig.pose.bones else 'MISSING'}: {ctrl}")
print("RIG-CHECK DONE — no save performed")
