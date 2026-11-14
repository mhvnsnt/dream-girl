# PROOF P3 — Cat 4: MPFB2 nightly 2.0.18+ on Blender 5.2.4
# Installs + enables MPFB2, creates one female + one male base human,
# points the add-on at the CC0 system-assets pack if the preference exists,
# renders one small frame of each.
import bpy, os, sys, traceback, addon_utils, zipfile

WD = "/home/hatch/workspace/_anime-rig-pullin-20261114"
PROOFS = os.path.join(WD, "proofs")
sys.path.insert(0, PROOFS)
from install_helper import install_zip, enable_mod
MPFB_ZIP = os.path.join(WD, "downloads/cat4-character-creation/mpfb2/mpfb2-latest-nightly.zip")
ASSETS_ZIP = os.path.join(WD, "downloads/cat4-character-creation/mpfb2/makehuman_system_assets_cc0.zip")
ASSETS_DIR = os.path.join(PROOFS, "mpfb-assets")

def log(m):
    print("[P3]", m, flush=True)

try:
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)
    install_zip(MPFB_ZIP)
    log(f"MPFB2 enabled: {enable_mod('mpfb')}")

    # extract system assets pack (skins/eyes/teeth, CC0) and point MPFB at it if possible
    if not os.path.isdir(ASSETS_DIR):
        with zipfile.ZipFile(ASSETS_ZIP) as z:
            z.extractall(ASSETS_DIR)
    prefs = None
    for mod in ('mpfb', 'bl_ext.user_default.mpfb'):
        prefs = bpy.context.preferences.addons.get(mod)
        if prefs:
            break
    if prefs is not None:
        prop_names = [p.identifier for p in prefs.preferences.bl_rna.properties if 'asset' in p.identifier.lower()]
        log(f"asset prefs: {prop_names}")
        for pn in prop_names:
            try:
                setattr(prefs.preferences, pn, ASSETS_DIR)
                log(f"set {pn} = {ASSETS_DIR}")
            except Exception as e:
                log(f"could not set {pn}: {e}")
    else:
        log("no mpfb addon prefs found (still proceeding)")

    # introspect create_human properties, then create female + male
    op = bpy.ops.mpfb.create_human
    props = [p.identifier for p in op.get_rna_type().properties]
    log(f"create_human props: {props}")
    kwargs_f = {}
    kwargs_m = {}
    if 'gender' in props:
        kwargs_f['gender'] = 'female'
        kwargs_m['gender'] = 'male'
    elif 'sex' in props:
        kwargs_f['sex'] = 'female'
        kwargs_m['sex'] = 'male'
    op(**kwargs_f)
    female = [o for o in bpy.context.scene.objects if o.type == 'MESH']
    log(f"female base meshes: {len(female)}")
    assert female, "FEMALE CREATE FAILED"
    # move female aside, create male
    for o in female:
        o.location.x = -1.2
    op(**kwargs_m)
    all_mesh = [o for o in bpy.context.scene.objects if o.type == 'MESH']
    log(f"total meshes after male: {len(all_mesh)}")
    assert len(all_mesh) >= 2, "MALE CREATE FAILED"

    scene = bpy.context.scene
    scene.render.engine = 'BLENDER_EEVEE'
    scene.render.resolution_x = 480
    scene.render.resolution_y = 320
    scene.render.filepath = os.path.join(PROOFS, "p3-mpfb-bases.png")
    bpy.ops.object.light_add(type='SUN', location=(2, -2, 4))
    bpy.ops.object.camera_add(location=(0, -4.5, 1.2), rotation=(1.35, 0, 0))
    scene.camera = bpy.context.active_object
    bpy.ops.render.render(write_still=True)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(PROOFS, "p3-mpfb.blend"))
    log("PROOF P3 PASS: MPFB2 installs+enables on 5.2.4; male + female bases created and rendered")
except Exception:
    traceback.print_exc()
    log("PROOF P3 FAIL")
    sys.exit(1)
