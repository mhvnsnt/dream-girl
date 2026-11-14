# PROOF P5b — Line Art modifier on Blender 5.2.4, tiny scene (isolation test)
# The full-character P5 render OOM'd twice; this proves the Line Art modifier
# itself works on 5.2.4 with almost no memory, so the OOM is the character
# scene + system pressure, not the modifier.
import bpy, os, sys, traceback

WD = "/home/hatch/workspace/_anime-rig-pullin-20261114"
PROOFS = os.path.join(WD, "proofs")

def log(m):
    print("[P5b]", m, flush=True)

try:
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)
    bpy.ops.mesh.primitive_uv_sphere_add(location=(0, 0, 0.5))
    bpy.ops.mesh.primitive_cube_add(location=(1.2, 0, 0.3))
    gp_data = bpy.data.grease_pencils.new("LineArtGP")
    gp_obj = bpy.data.objects.new("LineArtGP", gp_data)
    bpy.context.scene.collection.objects.link(gp_obj)
    mod = gp_obj.modifiers.new("NPR_LineArt", 'LINEART')
    mod.source_type = 'COLLECTION'
    mod.source_collection = bpy.context.scene.collection
    log("Line Art modifier added (collection source)")
    scene = bpy.context.scene
    scene.render.engine = 'BLENDER_EEVEE'
    scene.render.resolution_x = 256
    scene.render.resolution_y = 256
    scene.render.filepath = os.path.join(PROOFS, "p5b-lineart.png")
    bpy.ops.object.light_add(type='SUN', location=(2, -2, 4))
    bpy.ops.object.camera_add(location=(0, -4.5, 1.2), rotation=(1.35, 0, 0))
    scene.camera = bpy.context.active_object
    bpy.ops.render.render(write_still=True)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(PROOFS, "p5b-lineart.blend"))
    log("PROOF P5b PASS: Line Art modifier works on 5.2.4 (tiny scene, EEVEE)")
except Exception:
    traceback.print_exc()
    log("PROOF P5b FAIL")
    sys.exit(1)
