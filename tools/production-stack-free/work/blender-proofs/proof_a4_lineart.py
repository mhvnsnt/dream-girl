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
    assert W.install_vrm(TAG), "VRM install failed"
    arm, meshes = W.import_vrm(TAG)
    assert arm and meshes, "VRM IMPORT INCOMPLETE"

    # --- Grease Pencil object + Line Art modifier (collection source) ---
    gp_data = bpy.data.grease_pencils.new("LineArtGP")
    gp_obj = bpy.data.objects.new("LineArtGP", gp_data)
    bpy.context.scene.collection.objects.link(gp_obj)
    mod = gp_obj.modifiers.new("NPR_LineArt", 'LINEART')
    mod.source_type = 'COLLECTION'
    mod.source_collection = bpy.context.scene.collection
    props = [p.identifier for p in mod.bl_rna.properties]
    W.log(TAG, f"LineArt modifier props: {props}")
    # edge types: contour is the silhouette; crease gives inner folds
    for name, val in (('use_contour', True), ('use_crease', True),
                      ('use_material', False), ('use_edge_marks', False),
                      ('use_loose', False), ('use_intersection', False),
                      ('use_silhouette', True)):
        if set_if(mod, name, val):
            W.log(TAG, f"  {name} = {val}")
    for name, val in (('crease_threshold', 2.4), ('thickness', 3.0),
                      ('angle_threshold', 2.4), ('chaining_threshold', 0.1)):
        if set_if(mod, name, val):
            W.log(TAG, f"  {name} = {val}")
    # black stroke material for the GP object (GPv3: material.grease_pencil)
    mat = bpy.data.materials.new("LineMat")
    try:
        gp = mat.grease_pencil
        gp.show_stroke = True
        gp.color = (0.0, 0.0, 0.0, 1.0)
        try:
            gp.stroke_style = 'SOLID'
        except Exception:
            pass
        W.log(TAG, "GP stroke material set black")
    except Exception as e:
        W.log(TAG, f"GP material setup note: {e}")
    gp_data.materials.append(mat)

    scene = bpy.context.scene
    scene.render.engine = 'BLENDER_EEVEE'
    try:
        scene.eevee.taa_render_samples = 16
    except Exception:
        pass
    scene.render.resolution_x = 320
    scene.render.resolution_y = 320
    scene.render.filepath = os.path.join(WD, "a4-lineart-character.png")
    bpy.ops.object.light_add(type='SUN', location=(2, -2, 4))
    bpy.ops.object.light_add(type='SUN', location=(-2, -1, 2))
    bpy.ops.object.camera_add(location=(0, -3.2, 1.0), rotation=(1.35, 0, 0))
    scene.camera = bpy.context.active_object
    bpy.ops.render.render(write_still=True)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(WD, "a4-lineart.blend"))
    W.log(TAG, "PROOF A4 RENDER DONE: a4-lineart-character.png — read own-eyes for clean contour lines on the character")
except Exception:
    traceback.print_exc()
    W.log(TAG, "PROOF A4 FAIL")
    sys.exit(1)
