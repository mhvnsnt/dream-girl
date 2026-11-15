# PROOF A4 — Line Art clean-contour eye-check on the VRM character (Blender 5.2.4)
# P5b proved the modifier registers+renders on a sphere+cube but the outline
# read was ambiguous. This run does it on the VRM character with proper setup
# (collection source, contour+crease edges, thickness that reads, black GP
# stroke material) and renders own-eyes. The check passes ONLY if clean
# contour lines are actually visible on the character.
# Run: xvfb-run -a env -u PYTHONPATH <blender> -b --factory-startup --python proof_a4_lineart.py
import bpy, os, sys, traceback

WD = "/home/hatch/workspace/_free-equivalents-20261114/work/blender-proofs"
PULLIN = "/home/hatch/workspace/_anime-rig-pullin-20261114"
sys.path.insert(0, WD)
sys.path.insert(0, os.path.join(PULLIN, "proofs"))
import wa_common as W

TAG = "A4"

def set_if(obj, name, value):
    try:
        setattr(obj, name, value)
        return True
    except Exception:
        return False

try:
    W.clean_scene()
    # Protect the factory startup GP material "Dots Stroke" BEFORE the
    # VRM import: W.import_vrm runs orphans_purge after import, and an
    # unused datablock gets purged — that is what killed run 2 (the
    # purge deleted Dots Stroke, material.new() only makes REGULAR
    # materials, is_grease_pencil is read-only, and
    # bpy.ops.gpencil.material_add does not exist in background mode).
    _dots = bpy.data.materials.get("Dots Stroke")
    if _dots is not None:
        _dots.use_fake_user = True
        W.log(TAG, "startup GP material 'Dots Stroke' protected with fake user")
    assert W.install_vrm(TAG), "VRM install failed"
    arm, meshes = W.import_vrm(TAG)
    assert arm and meshes, "VRM IMPORT INCOMPLETE"

    # --- Grease Pencil object + Line Art modifier (collection source) ---
    gp_data = bpy.data.grease_pencils.new("LineArtGP")
    # Run 3 fix: a data-block-created GP object has NO layers, and the
    # LineArt modifier writes its generated strokes into a layer — with
    # zero layers the strokes go nowhere (run 1/3 renders: 0 near-black
    # pixels in the whole 640x640 image). Create the target layer first.
    layer = gp_data.layers.new("Lines")
    W.log(TAG, f"GP layers: {[l.name for l in gp_data.layers]}")
    gp_obj = bpy.data.objects.new("LineArtGP", gp_data)
    bpy.context.scene.collection.objects.link(gp_obj)
    mod = gp_obj.modifiers.new("NPR_LineArt", 'LINEART')
    # source_type SCENE, not COLLECTION: probe P11 (SCENE) generated 76
    # strokes in the evaluated GP data; the COLLECTION runs never had
    # their evaluated stroke count verified, and the visible result was
    # identical (no lines) under the old radius. SCENE is the proven
    # path for this single-character scene.
    mod.source_type = 'SCENE'
    mod.target_layer = "Lines"
    props = [p.identifier for p in mod.bl_rna.properties]
    W.log(TAG, f"LineArt modifier props: {props}")
    # edge types: contour is the silhouette; crease gives inner folds
    for name, val in (('use_contour', True), ('use_crease', True),
                      ('use_material', False), ('use_edge_marks', False),
                      ('use_loose', False), ('use_intersection', False),
                      ('use_silhouette', True)):
        if set_if(mod, name, val):
            W.log(TAG, f"  {name} = {val}")
    for name, val in (('crease_threshold', 2.4), ('radius', 0.02),
                      ('angle_threshold', 2.4), ('chaining_threshold', 0.1)):
        if set_if(mod, name, val):
            W.log(TAG, f"  {name} = {val}")
    # 'thickness' does NOT exist on the 5.2.4 LineArt modifier (nor does
    # 'use_silhouette'); the stroke width is mod.radius ("The radius for
    # the generated strokes", default 0.0025 -> point radii 0.001 =
    # invisible). radius 0.02 -> point radii 0.01 -> clean visible
    # contours (probe P12, own-eyes confirmed).
    # black stroke material for the GP object.
    # Blender 5.2.4 / GPv3 facts (probed 2026-11-15, probes P1-P8):
    # - The ONLY GP material in a fresh scene is the factory startup
    #   "Dots Stroke" (is_grease_pencil=True). bpy.data.materials.new()
    #   makes REGULAR materials (.grease_pencil is None even after
    #   appending to the GP object — run 1's failure), is_grease_pencil
    #   is READ-ONLY, and bpy.ops.gpencil.material_add is not callable
    #   in background mode. Probe 5's "success" was the startup file's
    #   built-in Dots Stroke, not the operator.
    # - W.import_vrm's orphans_purge deletes the unused Dots Stroke, so
    #   it is protected with a fake user before the import (above).
    # - Its default mode is 'DOTS'; LineArt strokes need mode='LINE'.
    # - There is NO thickness prop on the LineArt modifier in 5.2.4 and
    #   no width attr on MaterialGPencilStyle (pixel_size default 100
    #   left alone — its meaning is unclear, do not touch).
    # - The material must be in the GP object's slot BEFORE assigning
    #   mod.target_material ("Cannot assign material ... it has to be
    #   used by the Grease Pencil object already").
    # - LineArt strokes are render-time only: the evaluated depsgraph
    #   shows 0 GP layers even with a camera (probes P2/P3) — the render
    #   itself is the only test.
    mat = bpy.data.materials.get("Dots Stroke")
    if mat is None:
        mat = next((m for m in bpy.data.materials if m.is_grease_pencil), None)
    assert mat is not None, "NO GREASE PENCIL MATERIAL AVAILABLE"
    bpy.context.view_layer.objects.active = gp_obj
    gp_obj.select_set(True)
    if not gp_obj.material_slots:
        bpy.ops.object.material_slot_add()
    gp_obj.material_slots[0].material = mat
    mat.name = "LineMat"
    gp = mat.grease_pencil
    gp.mode = 'LINE'
    gp.show_stroke = True
    gp.color = (0.0, 0.0, 0.0, 1.0)
    W.log(TAG, f"GP stroke material: {mat.name} mode={gp.mode} color={tuple(gp.color)}")
    mod.target_material = mat
    W.log(TAG, f"LineArt target_material: {mod.target_material.name}")

    scene = bpy.context.scene
    scene.render.engine = 'BLENDER_EEVEE'
    try:
        scene.eevee.taa_render_samples = 16
    except Exception:
        pass
    scene.render.resolution_x = 640
    scene.render.resolution_y = 640
    scene.render.filepath = os.path.join(WD, "a4-lineart-character.png")
    bpy.ops.object.light_add(type='SUN', location=(2, -2, 4))
    bpy.ops.object.light_add(type='SUN', location=(-2, -1, 2))
    bpy.ops.object.camera_add(location=(0, -2.2, 1.0), rotation=(1.35, 0, 0))
    scene.camera = bpy.context.active_object
    # Self-check (GPv3 API: frame.drawing.strokes): LineArt strokes live
    # only in the EVALUATED GP data; the original data stays empty even
    # with use_cache. Assert generation happened BEFORE rendering.
    bpy.context.view_layer.update()
    _dg = bpy.context.evaluated_depsgraph_get()
    _ev = gp_obj.evaluated_get(_dg)
    _n = 0
    for _lyr in _ev.data.layers:
        for _fr in _lyr.frames:
            _d = _fr.drawing
            _n += len(_d.strokes) if _d else 0
    W.log(TAG, f"evaluated LineArt strokes: {_n}")
    assert _n >= 10, f"LINEART GENERATED ONLY {_n} STROKES"
    bpy.ops.render.render(write_still=True)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(WD, "a4-lineart.blend"))
    W.log(TAG, "PROOF A4 RENDER DONE: a4-lineart-character.png — read own-eyes for clean contour lines on the character")
except Exception:
    traceback.print_exc()
    W.log(TAG, "PROOF A4 FAIL")
    sys.exit(1)
