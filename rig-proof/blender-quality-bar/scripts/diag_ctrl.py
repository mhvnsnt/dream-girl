"""DIAG-CTRL — do CTRL_brow / CTRL_eye_look actually drive anything?
Prints: constraints on the two control bones; drivers whose data_path or
expression mentions brow/eye/iris; constraints on face-piece objects
(TAMMY_brow_*, TAMMY_iris_*, TAMMY_eye_*); children of CTRL_face.
Inspect-only, never saves.
"""
import bpy

rig = bpy.data.objects["TAMMY_rig"]
pb = rig.pose.bones
for name in ("CTRL_brow", "CTRL_eye_look", "CTRL_face", "CTRL_view_aim"):
    b = pb.get(name)
    print(f"{name}: constraints={[(c.type, c.name) for c in b.constraints] if b else 'MISSING'} "
          f"children={[c.name for c in b.children] if b else ''}", flush=True)
if rig.animation_data:
    for d in rig.animation_data.drivers:
        p = d.data_path.lower()
        if any(k in p for k in ("brow", "eye", "iris", "ctrl")):
            print(f"DRIVER {d.data_path}: expr={d.driver.expression!r}", flush=True)
for o in bpy.data.objects:
    if any(k in o.name for k in ("brow", "iris")) and o.type == 'MESH':
        cons = [(c.type, c.name, getattr(c, 'subtarget', None)) for c in o.constraints] if hasattr(o, 'constraints') else []
        print(f"OBJ {o.name}: constraints={cons}", flush=True)
print("DIAG-CTRL DONE", flush=True)
