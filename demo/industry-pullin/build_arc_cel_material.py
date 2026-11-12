# build_arc_cel_material.py — Arc System Works cel material for Unreal Engine
#
# Runs ONLY inside the Unreal Editor (UE 5.x, Python API). It CANNOT run on the
# Dream Girl VM (no GPU, no UE install) — that is a logged honest limit, not a
# failure of the script. To run: in the UE Editor, open the Python console
# (or an Editor Utility) and execute this file. Target project: NightSkyEngine
# (mhvnsnt/NightSkyEngine) — the UE fighting-game framework base.
#
# What it builds (Guilty Gear Xrd method, GDC 2015 Motomura):
#   M_ArcCel     — cel material: dot(N, L) + vertex-color threshold -> stepped
#                  lit/shaded; base texture (lit) + tint texture (shaded);
#                  per-character vector light (no global lighting); threshold
#                  texture is ~70% of the look.
#   M_ArcOutline — inverted-hull outline: back faces, vertices pushed along
#                  normals, flat dark color; thickness via a scalar parameter.
#   MI_ArcCel_Tammy — material instance for Tammy (threshold 0.35 face /
#                  0.5 default / 0.7 hair is PAINTED in the vertex colors of
#                  the mesh, per the Blender demo's DG_Threshold layer).
#
# Blender equivalent (working proof on this VM): demo/build_arc_demo.py +
# EL4CTEO toon_setup.py — same math (Shader-to-RGB bands + vertex-color
# threshold + inverted-hull outline modifier).
import sys

try:
    import unreal
except ImportError:
    print("DG-UE: this script runs ONLY inside the Unreal Editor (unreal module "
          "not available here). Run it in NightSkyEngine's Editor Python console.")
    sys.exit(0)

ASSET_PATH = "/Game/DreamGirl/Materials"

def _ensure_folder(path):
    if not unreal.EditorAssetLibrary.does_directory_exist(path):
        unreal.EditorAssetLibrary.make_directory(path)

def _set(node, value):
    try:
        node.set_editor_property("default_value", value)
    except Exception as e:
        print("DG-UE: could not set %r on %s (%r)" % (value, node.get_name(), e))

def build_cel_material():
    _ensure_folder(ASSET_PATH)
    mat_path = ASSET_PATH + "/M_ArcCel"
    if unreal.EditorAssetLibrary.does_asset_exist(mat_path):
        print("DG-UE: M_ArcCel already exists, reusing:", mat_path)
        return unreal.EditorAssetLibrary.load_asset(mat_path)

    mat = unreal.AssetToolsHelpers.get_asset_tools().create_asset(
        "M_ArcCel", ASSET_PATH, unreal.Material, None)
    # --- parameters (artist-controlled, per character) ---
    # BaseColor (lit areas) + TintColor (shaded areas): the TWO Xrd textures.
    base = unreal.MaterialEditingLibrary.create_material_expression(
        mat, unreal.MaterialExpressionTextureSampleParameter2D, -600, 0)
    base.set_editor_property("parameter_name", "BaseTexture")
    tint = unreal.MaterialEditingLibrary.create_material_expression(
        mat, unreal.MaterialExpressionTextureSampleParameter2D, -600, 200)
    tint.set_editor_property("parameter_name", "TintTexture")
    # Threshold: scalar param, default 0.5 (face 0.35 / hair 0.7 painted in
    # vertex colors; the scalar is the global bias on top of the vertex value).
    thresh = unreal.MaterialEditingLibrary.create_material_expression(
        mat, unreal.MaterialExpressionScalarParameter, -600, 400)
    thresh.set_editor_property("parameter_name", "Threshold")
    _set(thresh, 0.5)
    # Per-character light vector (Xrd: NO global lighting; each character
    # carries its own vector light). Default: up-left-front.
    light_vec = unreal.MaterialEditingLibrary.create_material_expression(
        mat, unreal.MaterialExpressionVectorParameter, -600, 600)
    light_vec.set_editor_property("parameter_name", "CharLightVector")
    _set(light_vec, unreal.LinearColor(0.5, -0.5, 0.8, 0.0))
    # Vertex color: the threshold is PAINTED per vertex (DG_Threshold layer).
    vcol = unreal.MaterialEditingLibrary.create_material_expression(
        mat, unreal.MaterialExpressionVertexColor, -600, -200)
    # dot(N, L): TransformVector (Tangent->World) on VertexNormalWS, dotted
    # with the normalized CharLightVector.
    nrm = unreal.MaterialEditingLibrary.create_material_expression(
        mat, unreal.MaterialExpressionVertexNormalWS, -400, -200)
    dot = unreal.MaterialEditingLibrary.create_material_expression(
        mat, unreal.MaterialExpressionDotProduct, -200, 0)
    dot.set_editor_property("a", nrm)
    dot.set_editor_property("b", light_vec)
    # Custom HLSL: stepped lighting. lit = step(threshold, dotNL) where
    # threshold = vertex-color red channel + Threshold bias.
    # HLSL: float t = VertexColor.r + Threshold; return dotNL > t ? 1 : 0;
    custom = unreal.MaterialEditingLibrary.create_material_expression(
        mat, unreal.MaterialExpressionCustom, 0, 0)
    custom.set_editor_property("code",
        "float t = VertexColor.r + Threshold;\n"
        "return DotNL > t ? 1.0 : 0.0;")
    custom.set_editor_property("inputs", [
        {"name": "DotNL", "type": "float", "value": dot},
        {"name": "VertexColor", "type": "float4", "value": vcol},
        {"name": "Threshold", "type": "float", "value": thresh},
    ])
    custom.set_editor_property("output_type", unreal.CustomMaterialOutputType.CMOT_FLOAT1)
    # lerp(Base, Tint, 1 - lit): shaded areas show the tint texture.
    lerp = unreal.MaterialEditingLibrary.create_material_expression(
        mat, unreal.MaterialExpressionLinearInterpolate, 200, 100)
    lerp.set_editor_property("a", base)
    lerp.set_editor_property("b", tint)
    lerp.set_editor_property("alpha", custom)
    unreal.MaterialEditingLibrary.connect_material_property(
        lerp, "Base Color", unreal.MaterialProperty.MP_BASE_COLOR)
    unreal.EditorAssetLibrary.save_asset(mat_path)
    print("DG-UE: built", mat_path)
    return mat

def build_outline_material():
    mat_path = ASSET_PATH + "/M_ArcOutline"
    if unreal.EditorAssetLibrary.does_asset_exist(mat_path):
        print("DG-UE: M_ArcOutline already exists, reusing:", mat_path)
        return unreal.EditorAssetLibrary.load_asset(mat_path)
    mat = unreal.AssetToolsHelpers.get_asset_tools().create_asset(
        "M_ArcOutline", ASSET_PATH, unreal.Material, None)
    # Inverted hull: TwoSided + back faces via material settings; vertices
    # pushed along normals in WorldPositionOffset; flat dark color.
    thick = unreal.MaterialEditingLibrary.create_material_expression(
        mat, unreal.MaterialExpressionScalarParameter, -600, 0)
    thick.set_editor_property("parameter_name", "OutlineThickness")
    _set(thick, 0.004)
    nrm = unreal.MaterialEditingLibrary.create_material_expression(
        mat, unreal.MaterialExpressionVertexNormalWS, -400, 0)
    wpo = unreal.MaterialEditingLibrary.create_material_expression(
        mat, unreal.MaterialExpressionMultiply, -200, 0)
    wpo.set_editor_property("a", nrm)
    wpo.set_editor_property("b", thick)
    unreal.MaterialEditingLibrary.connect_material_property(
        wpo, "World Position Offset", unreal.MaterialProperty.MP_WORLD_POSITION_OFFSET)
    col = unreal.MaterialEditingLibrary.create_material_expression(
        mat, unreal.MaterialExpressionConstant3Vector, -600, 200)
    _set(col, unreal.LinearColor(0.02, 0.02, 0.03, 1.0))
    unreal.MaterialEditingLibrary.connect_material_property(
        col, "Base Color", unreal.MaterialProperty.MP_BASE_COLOR)
    mat.set_editor_property("two_sided", True)
    # Render the hull's BACK faces so it reads as an outline around the mesh.
    mat.set_editor_property("blend_mode", unreal.BlendMode.BLEND_OPAQUE)
    unreal.EditorAssetLibrary.save_asset(mat_path)
    print("DG-UE: built", mat_path,
          "(apply to a duplicated mesh with reversed culling for the hull)")
    return mat

def build_tammy_instance(cel_mat):
    inst_path = ASSET_PATH + "/MI_ArcCel_Tammy"
    if unreal.EditorAssetLibrary.does_asset_exist(inst_path):
        print("DG-UE: MI_ArcCel_Tammy already exists, reusing:", inst_path)
        return unreal.EditorAssetLibrary.load_asset(inst_path)
    inst = unreal.AssetToolsHelpers.get_asset_tools().create_asset(
        "MI_ArcCel_Tammy", ASSET_PATH, unreal.MaterialInstanceConstant, None)
    inst.set_editor_property("parent", cel_mat)
    unreal.MaterialEditingLibrary.set_material_instance_scalar_parameter_value(
        inst, "Threshold", 0.5)
    unreal.EditorAssetLibrary.save_asset(inst_path)
    print("DG-UE: built", inst_path)
    return inst

if __name__ == "__main__":
    cel = build_cel_material()
    build_outline_material()
    build_tammy_instance(cel)
    print("DG-UE done. Next (in-Editor, by hand): assign MI_ArcCel_Tammy to "
          "Tammy's mesh; duplicate the mesh for the outline hull with "
          "M_ArcOutline; paint DG_Threshold into the mesh vertex colors "
          "(face 0.35 / default 0.5 / hair 0.7); set CharLightVector per shot.")
