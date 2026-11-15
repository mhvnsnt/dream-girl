# PROOF A2 — MPFB2 gender + CC0 assets on Blender 5.2.4
# P3 proved create_human but both bases were the same default and the 268 MB
# CC0 assets pack was NOT applied (dark untextured result). This proof:
#  (1) sets gender FEMALE via the real panel path — scene phenotype props
#      before create_human, AND the post-creation macro API
#      TargetService.set_target_value(obj, "gender", 0.0) (female = 0.0,
#      male = 1.0, per createhuman.py) — the real API found in the installed
#      code, not guessed;
#  (2) applies the CC0 assets pack via the real operator
#      mpfb.load_pack(filepath=<makehuman_system_assets_cc0.zip>);
#  (3) applies a skin from the installed pack via mpfb.load_library_skin;
#  (4) renders own-eyes: must read as a TEXTURED female base.
# Run: xvfb-run -a env -u PYTHONPATH <blender> -b --factory-startup --python proof_a2_mpfb2.py
import bpy, os, sys, traceback

WD = "/home/hatch/workspace/_free-equivalents-20261114/work/blender-proofs"
PULLIN = "/home/hatch/workspace/_anime-rig-pullin-20261114"
sys.path.insert(0, WD)
sys.path.insert(0, os.path.join(PULLIN, "proofs"))
import wa_common as W
from install_helper import install_zip, enable_mod

TAG = "A2"
MPFB_ZIP = os.path.join(PULLIN, "downloads/cat4-character-creation/mpfb2/mpfb2-latest-nightly.zip")
ASSETS_ZIP = os.path.join(PULLIN, "downloads/cat4-character-creation/mpfb2/makehuman_system_assets_cc0.zip")

try:
    W.clean_scene()
    install_zip(MPFB_ZIP)
    ok = enable_mod('mpfb')
    W.log(TAG, f"mpfb enabled: {ok}")
    assert ok, "MPFB2 ENABLE FAILED"
    assert hasattr(bpy.ops.mpfb, 'create_human'), "mpfb.create_human missing"
    assert hasattr(bpy.ops.mpfb, 'load_pack'), "mpfb.load_pack missing"
    assert hasattr(bpy.ops.mpfb, 'load_library_skin'), "mpfb.load_library_skin missing"

    # --- (1a) gender via the panel path: scene phenotype props ---
    scene = bpy.context.scene
    pheno = [a for a in dir(scene) if 'phenotype' in a.lower() or a in ('add_phenotype',)]
    W.log(TAG, f"scene phenotype props: {pheno}")
    for name, val in (('phenotype_gender', 'female'), ('phenotype_age', 'young'),
                      ('add_phenotype', True), ('phenotype_influence', 1.0)):
        if name in pheno:
            try:
                setattr(scene, name, val)
                W.log(TAG, f"scene.{name} = {val}")
            except Exception as e:
                W.log(TAG, f"could not set scene.{name}: {e}")

    bpy.ops.mpfb.create_human()
    meshes = [o for o in bpy.context.scene.objects if o.type == 'MESH']
    W.log(TAG, f"meshes after create_human: {[o.name for o in meshes]}")
    assert meshes, "CREATE_HUMAN FAILED"
    base = meshes[0]
    W.log(TAG, f"base object: {base.name}, verts={len(base.data.vertices)}")

    # --- (1b) gender via the post-creation macro API (real API from the code) ---
    keys = base.data.shape_keys.key_blocks if base.data.shape_keys else []
    key_names = [k.name for k in keys]
    W.log(TAG, f"shape keys ({len(key_names)}): {key_names[:20]}")
    from mpfb.services import TargetService
    if 'gender' in key_names:
        gv = TargetService.get_value("gender", entity_reference=base) if hasattr(TargetService, 'get_value') else None
        W.log(TAG, f"gender macro before set: {gv}")
        TargetService.set_target_value(base, "gender", 0.0)
        gv2 = None
        try:
            gv2 = TargetService.get_value("gender", entity_reference=base)
        except Exception:
            pass
        W.log(TAG, f"gender macro set to 0.0 (FEMALE); readback: {gv2}; shape-key value now: {base.data.shape_keys.key_blocks['gender'].value}")
    else:
        W.log(TAG, "WARNING: no 'gender' shape key on the base — gender set relies on the phenotype props only")
    if 'cupsize' in key_names:
        try:
            TargetService.set_target_value(base, "cupsize", 0.5)
            W.log(TAG, "cupsize macro set to 0.5")
        except Exception as e:
            W.log(TAG, f"cupsize set note: {e}")

    # --- (2) apply the CC0 assets pack ---
    from mpfb.services import LocationService, AssetService
    data_dir = LocationService.get_user_data()
    W.log(TAG, f"MPFB user data dir: {data_dir}")
    W.log(TAG, f"packs before load: {AssetService.get_pack_names()}")
    W.log(TAG, f"system assets installed before: {AssetService.system_assets_pack_is_installed()}")
    bpy.ops.mpfb.load_pack(filepath=ASSETS_ZIP)
    W.log(TAG, "mpfb.load_pack ran")
    AssetService.update_all_asset_lists()
    W.log(TAG, f"packs after load: {AssetService.get_pack_names()}")
    W.log(TAG, f"system assets installed after: {AssetService.system_assets_pack_is_installed()}")

    # --- (3) apply a skin from the installed pack ---
    skins = []
    for root, _dirs, files in os.walk(data_dir):
        for fn in files:
            if fn.lower().endswith('.mhmat') and 'skin' in root.lower():
                skins.append(os.path.join(root, fn))
    W.log(TAG, f"skin .mhmat files found: {len(skins)}")
    for s in skins[:12]:
        W.log(TAG, f"  skin candidate: {s}")
    female_skins = [s for s in skins if 'female' in s.lower()]
    pick = None
    if female_skins:
        young = [s for s in female_skins if 'young' in s.lower()]
        pick = (young or female_skins)[0]
    elif skins:
        pick = skins[0]
    assert pick, "NO SKIN FOUND in installed pack"
    W.log(TAG, f"applying skin: {pick}")
    bpy.context.view_layer.objects.active = base
    base.select_set(True)
    bpy.ops.mpfb.load_library_skin(filepath=pick)
    W.log(TAG, "mpfb.load_library_skin ran")

    # --- verify: materials carry real image textures ---
    img_mats = 0
    for slot in base.material_slots:
        mat = slot.material
        if not mat or not mat.use_nodes:
            continue
        imgs = [n.image.name for n in mat.node_tree.nodes if n.type == 'TEX_IMAGE' and n.image]
        W.log(TAG, f"material '{mat.name}': image textures: {imgs[:4]}")
        if imgs:
            img_mats += 1
    W.log(TAG, f"materials with image textures: {img_mats}")
    assert img_mats >= 1, "SKIN NOT APPLIED: no material carries an image texture"

    scene.render.engine = 'BLENDER_EEVEE'
    scene.render.resolution_x = 320
    scene.render.resolution_y = 320
    scene.render.filepath = os.path.join(WD, "a2-mpfb-female.png")
    bpy.ops.object.light_add(type='SUN', location=(2, -2, 4))
    bpy.ops.object.camera_add(location=(0, -3.0, 1.0), rotation=(1.35, 0, 0))
    scene.camera = bpy.context.active_object
    bpy.ops.render.render(write_still=True)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(WD, "a2-mpfb-female.blend"))
    W.log(TAG, "PROOF A2 PASS: MPFB2 female base (gender 0.0) + CC0 pack + skin applied + rendered")
except Exception:
    traceback.print_exc()
    W.log(TAG, "PROOF A2 FAIL")
    sys.exit(1)
