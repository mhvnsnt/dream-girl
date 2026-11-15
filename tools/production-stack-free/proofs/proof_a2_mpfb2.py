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
    # REAL prop names (run 1, 2026-11-14): the create-human panel's props
    # live under prefix NH_ (newhumanpanel.py: NEW_HUMAN_PROPERTIES, prefix
    # "NH_") — scene attrs MPFB_NH_phenotype_gender etc. (MPFB_FPR_* is a
    # different panel). createhuman.py: gender macro = 0.5 - influence*0.5
    # for female, so gender='female' + influence=1.0 -> macro 0.0 = FEMALE.
    scene = bpy.context.scene
    pheno = [a for a in dir(scene) if 'phenotype' in a.lower() or a in ('add_phenotype',)]
    W.log(TAG, f"scene phenotype props: {pheno}")
    for name, val in (('MPFB_NH_phenotype_gender', 'female'), ('MPFB_NH_phenotype_age', 'young'),
                      ('MPFB_NH_add_phenotype', True), ('MPFB_NH_phenotype_influence', 1.0)):
        if name in pheno:
            try:
                setattr(scene, name, val)
                W.log(TAG, f"scene.{name} = {val}")
            except Exception as e:
                W.log(TAG, f"could not set scene.{name}: {e}")
        else:
            W.log(TAG, f"scene prop {name} NOT PRESENT")

    bpy.ops.mpfb.create_human()
    meshes = [o for o in bpy.context.scene.objects if o.type == 'MESH']
    W.log(TAG, f"meshes after create_human: {[o.name for o in meshes]}")
    assert meshes, "CREATE_HUMAN FAILED"
    base = meshes[0]
    W.log(TAG, f"base object: {base.name}, verts={len(base.data.vertices)}")

    # --- (1b) gender via the post-creation macro API ---
    # MPFB2 installs as an EXTENSION (bl_ext.user_default.mpfb), so the
    # import path is bl_ext.user_default.mpfb.services (run 1: plain
    # 'mpfb.services' raised ModuleNotFoundError even though the add-on
    # was enabled and its operators worked).
    # NOTE (run 1): TargetService.set_target_value only sets an EXISTING
    # shape key by name (targetservice.py:774-803) — the fresh base has
    # NO plain 'gender' key, only macro-combo keys ($md-$as-$fe-$yn
    # etc.). The REAL gender control is the phenotype props in (1a)
    # (macro gender 0.0 = female). So (1b) attempts the API call (honest
    # no-op when the key is absent) and VERIFIES femaleness from the
    # macro keys: female ($fe) keys must dominate male ($ma) keys.
    try:
        from bl_ext.user_default.mpfb.services import TargetService
    except ImportError:
        from mpfb.services import TargetService
    keys = base.data.shape_keys.key_blocks if base.data.shape_keys else []
    key_names = [k.name for k in keys]
    key_vals = {k.name: round(k.value, 4) for k in keys}
    W.log(TAG, f"shape keys ({len(key_names)}): {key_names[:20]}")
    W.log(TAG, f"shape key values: {key_vals}")
    if 'gender' in key_names:
        TargetService.set_target_value(base, "gender", 0.0)
        W.log(TAG, f"gender macro set to 0.0 (FEMALE); shape-key value now: {base.data.shape_keys.key_blocks['gender'].value}")
    else:
        W.log(TAG, "no plain 'gender' shape key on the base (expected: gender lives in the macro-combo keys) — attempting set_target_value anyway (no-op if absent)")
        try:
            TargetService.set_target_value(base, "gender", 0.0)
        except Exception as e:
            W.log(TAG, f"set_target_value('gender') note: {e}")
    fe = sum(v for n, v in key_vals.items() if '-$fe-' in n or n.endswith('-$fe') or '$fe-' in n)
    ma = sum(v for n, v in key_vals.items() if '-$ma-' in n or n.endswith('-$ma') or '$ma-' in n)
    W.log(TAG, f"female ($fe) macro key total: {fe:.4f}; male ($ma) macro key total: {ma:.4f}")
    assert fe > ma, f"GENDER CHECK FAILED: female macro keys ({fe}) do not dominate male ({ma})"

    # --- (2) apply the CC0 assets pack ---
    try:
        from bl_ext.user_default.mpfb.services import LocationService, AssetService
    except ImportError:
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
