# PROOF P7-render — Cat 2: render the EL4CTEO toon_setup.py output blend.
# p7-toon.blend already holds the converted materials (14 materials, NPR_Key
# light, NPR_Outline 0.004 m) from the P7 apply run. This script only opens it,
# adds a camera + sun if missing, renders 256px EEVEE, and saves the image.
import bpy, os, sys, traceback

WD = "/home/hatch/workspace/_anime-rig-pullin-20261114"
PROOFS = os.path.join(WD, "proofs")

def log(m):
    print("[P7R]", m, flush=True)

try:
    bpy.ops.wm.open_mainfile(filepath=os.path.join(PROOFS, "p7-toon.blend"))
    meshes = [o for o in bpy.context.scene.objects if o.type == 'MESH']
    log(f"meshes in p7-toon.blend: {[o.name for o in meshes]}")
    assert len(meshes) == 3, "P7-RENDER: expected 3 meshes (Face/Body/Hair001)"
    log(f"materials: {len(bpy.data.materials)} total")
    scene = bpy.context.scene
    if not scene.camera:
        bpy.ops.object.camera_add(location=(0, -4.5, 1.2), rotation=(1.35, 0, 0))
        scene.camera = bpy.context.active_object
        log("camera added")
    if not any(o.type == 'LIGHT' for o in scene.objects):
        bpy.ops.object.light_add(type='SUN', location=(2, -2, 4))
        log("sun added")
    scene.render.engine = 'BLENDER_EEVEE'
    scene.render.resolution_x = 256
    scene.render.resolution_y = 256
    scene.render.filepath = os.path.join(PROOFS, "p7-toon.png")
    bpy.ops.render.render(write_still=True)
    log("PROOF P7-RENDER PASS: EL4CTEO toon_setup.py output renders on 5.2.4")
except Exception:
    traceback.print_exc()
    log("PROOF P7-RENDER FAIL")
    sys.exit(1)
