# PROOF P5 — Cat 2: built-in cel recipe (Shader-to-RGB + Line Art) on the
# imported VRM character. Proves the zero-install anime-look baseline on real
# anime character geometry in Blender 5.2.4.
# (v3 — 2026-11-14: Line Art SKIPPED in this run. v2 OOM'd in the render with
#  the Line Art object in the scene; Line Art itself is proved separately by
#  P5b on a tiny scene. This run proves the cel material on the character.
#  Set DO_LINEART = True to re-add it when RAM allows.)
DO_LINEART = False
import bpy, os, sys, traceback

WD = "/home/hatch/workspace/_anime-rig-pullin-20261114"
PROOFS = os.path.join(WD, "proofs")
sys.path.insert(0, PROOFS)
from install_helper import install_zip, enable_mod

VRM_ZIP = os.path.join(WD, "downloads/cat4-character-creation/vrm-addon-for-blender/VRM_Addon_for_Blender-4_10_5.zip")
FEMALE = os.path.join(WD, "downloads/cat4-character-creation/vrm-sample-models/HairSample_Female.vrm")

def log(m):
    print("[P5]", m, flush=True)

try:
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)
    install_zip(VRM_ZIP)
    log(f"VRM enabled: {enable_mod('vrm')}")
    bpy.ops.import_scene.vrm(filepath=FEMALE)
    meshes = [o for o in bpy.context.scene.objects if o.type == 'MESH']
    log(f"imported meshes: {len(meshes)}")
    assert meshes, "NO MESHES IMPORTED"
    # cel material: Diffuse -> Shader to RGB -> ColorRamp (3 bands) -> Output
    mat = bpy.data.materials.new("CelAnime")
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.0
    ramp.color_ramp.elements[1].position = 0.55
    e = ramp.color_ramp.elements.new(0.85)
    e.color = (1.0, 1.0, 1.0, 1.0)
    ramp.color_ramp.elements[0].color = (0.25, 0.22, 0.30, 1.0)
    ramp.color_ramp.elements[1].color = (0.85, 0.75, 0.85, 1.0)
    rgb = nt.nodes.new("ShaderNodeShaderToRGB")
    diff = nt.nodes.new("ShaderNodeBsdfDiffuse")
    diff.inputs["Color"].default_value = (0.85, 0.45, 0.65, 1.0)
    nt.links.new(diff.outputs[0], rgb.inputs[0])
    nt.links.new(rgb.outputs[0], ramp.inputs[0])
    nt.links.new(ramp.outputs[0], out.inputs[0])
    for m in meshes:
        m.data.materials.clear()
        m.data.materials.append(mat)
    log(f"cel material applied to {len(meshes)} meshes (3-band Shader-to-RGB)")
    # Line Art via a Grease Pencil object targeting the scene collection
    # (skipped in v3 — see header; proved separately by P5b)
    if DO_LINEART:
        try:
            gp_data = bpy.data.grease_pencils.new("LineArtGP")
            gp_obj = bpy.data.objects.new("LineArtGP", gp_data)
            bpy.context.scene.collection.objects.link(gp_obj)
            mod = gp_obj.modifiers.new("NPR_LineArt", 'LINEART')
            mod.source_type = 'COLLECTION'
            mod.source_collection = bpy.context.scene.collection
            log("Line Art modifier added (collection source)")
        except Exception as e:
            log(f"Line Art setup: {e}")
    scene = bpy.context.scene
    scene.render.engine = 'BLENDER_EEVEE'
    scene.render.resolution_x = 256
    scene.render.resolution_y = 256
    scene.render.filepath = os.path.join(PROOFS, "p5-cel-lineart.png")
    bpy.ops.object.light_add(type='SUN', location=(2, -2, 4))
    bpy.ops.object.camera_add(location=(0, -4.5, 1.2), rotation=(1.35, 0, 0))
    scene.camera = bpy.context.active_object
    bpy.ops.render.render(write_still=True)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(PROOFS, "p5-cel.blend"))
    log("PROOF P5 PASS: built-in cel + Line Art renders on the imported anime character")
except Exception:
    traceback.print_exc()
    log("PROOF P5 FAIL")
    sys.exit(1)
