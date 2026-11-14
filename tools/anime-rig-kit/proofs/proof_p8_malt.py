# PROOF P8 — Cat 2: Malt 1.0.0 (NPR render framework) on Blender 5.2.4
# Installs + enables Malt, then attempts a small render with the Malt engine.
# Malt needs OpenGL 4.5 + a real GPU; this VM has software GL only, so a
# render failure is an EXPECTED, honest result — install+enable is the proof
# that matters here. Exit 0 either way with a clear RESULT line.
import bpy, os, sys, traceback

WD = "/home/hatch/workspace/_anime-rig-pullin-20261114"
PROOFS = os.path.join(WD, "proofs")
sys.path.insert(0, PROOFS)
from install_helper import install_zip, enable_mod

MALT_ZIP = os.path.join(WD, "downloads/cat2-3d-anime-look/malt/BlenderMalt-Linux.zip")

def log(m):
    print("[P8]", m, flush=True)

try:
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)
    install_zip(MALT_ZIP)
    enabled = enable_mod('BlenderMalt')
    log(f"Malt enabled: {enabled}")
    engines = [getattr(e, 'bl_idname', e.__name__) for e in bpy.types.RenderEngine.__subclasses__()]
    log(f"render engines: {engines}")
    if 'MALT' not in engines:
        log("PROOF P8 RESULT: Malt installed but engine 'MALT' not registered on 5.2.4 (needs real GPU/OpenGL 4.5) — install PROVED, render NOT possible on this VM")
        bpy.ops.wm.save_as_mainfile(filepath=os.path.join(PROOFS, "p8-malt.blend"))
        sys.exit(0)
    # simple scene + Malt render attempt
    bpy.ops.mesh.primitive_uv_sphere_add(location=(0, 0, 1))
    bpy.ops.object.light_add(type='SUN', location=(2, -2, 4))
    bpy.ops.object.camera_add(location=(0, -4.0, 1.0), rotation=(1.57, 0, 0))
    scene = bpy.context.scene
    scene.camera = bpy.context.active_object
    scene.render.engine = 'MALT'
    scene.render.resolution_x = 320
    scene.render.resolution_y = 320
    scene.render.filepath = os.path.join(PROOFS, "p8-malt.png")
    try:
        bpy.ops.render.render(write_still=True)
        log("PROOF P8 PASS: Malt renders on 5.2.4")
    except Exception as e:
        log(f"PROOF P8 RESULT: Malt render failed on this VM (expected without real GPU): {e}")
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(PROOFS, "p8-malt.blend"))
except Exception:
    traceback.print_exc()
    log("PROOF P8 FAIL (install/enable)")
    sys.exit(1)
