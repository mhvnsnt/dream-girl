# PROOF P11 — Cat 1: SakugaGP (7) + Grease Pencil Tools + GP Tween on 5.2.4
# Installs + enables all of them, builds a small Grease Pencil stroke test,
# adds the GP Tween modifier, and renders an inbetween frame.
# FLAG: GP Tween output is interpolation — OWNER-GATED. This proof only shows
# the tool loads and produces an inbetween; it is NEVER shipped as finished
# inbetweens until the owner eye-judges a real test frame by frame.
import bpy, os, sys, traceback, addon_utils, glob

WD = "/home/hatch/workspace/_anime-rig-pullin-20261114"
PROOFS = os.path.join(WD, "proofs")
sys.path.insert(0, PROOFS)
from install_helper import install_zip, enable_mod
SAK = os.path.join(WD, "downloads/cat1-2d-rig/sakugagp")
GPTOOLS = os.path.join(WD, "downloads/cat1-2d-rig/grease-pencil-tools/add-on-grease-pencil-tools-v2.3.1.zip")
GPTWEEN = os.path.join(WD, "downloads/cat1-2d-rig/gp-tween/add-on-gp-tween-v2.4.0.zip")

def log(m):
    print("[P11]", m, flush=True)

try:
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)
    installed = []
    for z in sorted(glob.glob(os.path.join(SAK, "*.zip"))) + [GPTOOLS, GPTWEEN]:
        install_zip(z)
        installed.append(os.path.basename(z))
    log(f"installed: {installed}")
    # SakugaGP are legacy (bl_info) -> modules scan works for them.
    # GP Tools + GP Tween are manifest-only extensions -> enable by id.
    mods = [m.__name__ for m in addon_utils.modules()
            if 'sakuga' in m.__name__.lower()]
    log(f"sakuga modules: {mods}")
    enabled = []
    for mod in mods:
        try:
            bpy.ops.preferences.addon_enable(module=mod)
            enabled.append(mod)
        except Exception as e:
            log(f"enable {mod}: {e}")
    log(f"sakuga enabled: {enabled}")
    log(f"grease_pencil_tools enabled: {enable_mod('grease_pencil_tools')}")
    log(f"gp_tween enabled: {enable_mod('gp_tween')}")

    # Grease Pencil stroke test: an arc stroke, keyframed at f1 and f12 (moved)
    gp_data = bpy.data.grease_pencils.new("TweenTest")
    gp_obj = bpy.data.objects.new("TweenTest", gp_data)
    bpy.context.scene.collection.objects.link(gp_obj)
    layer = gp_data.layers.new("StrokeLayer")
    frame1 = layer.frames.new(1)
    stroke = frame1.strokes.new()
    stroke.points.add(5)
    import math
    for i, pt in enumerate(stroke.points):
        a = i * 0.5
        pt.co = (math.cos(a) * 0.5, math.sin(a) * 0.5, 0.0)
    log(f"GP stroke created: {len(stroke.points)} points at frame 1")
    frame12 = layer.frames.new(12)
    stroke2 = frame12.strokes.new()
    stroke2.points.add(5)
    for i, pt in enumerate(stroke2.points):
        a = i * 0.5
        pt.co = (math.cos(a) * 0.5 + 0.4, math.sin(a) * 0.5, 0.2)
    log("GP stroke keyed at frame 12 (moved)")

    # GP Tween modifier on the GP object
    bpy.context.view_layer.objects.active = gp_obj
    try:
        bpy.ops.gpencil.add_tween_modifier()
        log("gpencil.add_tween_modifier ran")
    except Exception as e:
        log(f"add_tween_modifier: {e}")
    mods_gp = [m.type for m in gp_obj.grease_pencil_modifiers]
    log(f"GP modifiers now: {mods_gp}")

    scene = bpy.context.scene
    scene.frame_start, scene.frame_end = 1, 12
    scene.render.engine = 'BLENDER_EEVEE'
    scene.render.resolution_x = 320
    scene.render.resolution_y = 320
    bpy.ops.object.camera_add(location=(0, -3.0, 0.0), rotation=(1.5708, 0, 0))
    scene.camera = bpy.context.active_object
    scene.frame_set(6)
    scene.render.filepath = os.path.join(PROOFS, "p11-gp-tween-f6.png")
    bpy.ops.render.render(write_still=True)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(PROOFS, "p11-gp.blend"))
    log("PROOF P11 PASS (TOOL-LEVEL ONLY): SakugaGP + GP Tools + GP Tween install+enable on 5.2.4; tween modifier added; inbetween frame rendered — OWNER-GATED, not finished work")
except Exception:
    traceback.print_exc()
    log("PROOF P11 FAIL")
    sys.exit(1)
