# PROOF A3 — CharMorph full character create on Blender 5.2.4
# P4 proved enable-only. This proof creates a FULL character from a base.
# Bases are NOT on disk: Vitruvian CC0 (preferred, avoids AGPL propagation)
# from seenbuklee/CharMorph-Vitruvian v1.6.1 (character.zip, 1.12 GB) or,
# if that download has not finished, Antonia CC-BY from
# seenbuklee/CharMorph-Antonia v1.2 (character.zip, 28.6 MB) — both free,
# no account. The zip is extracted into a CharMorph data dir, the library is
# reloaded, and the character is created via the add-on's own import
# (wm.charmorph_ui.base_model + charmorph.import_char).
# Run: xvfb-run -a env -u PYTHONPATH <blender> -b --factory-startup --python proof_a3_charmorph.py
import bpy, os, sys, traceback, zipfile

WD = "/home/hatch/workspace/_free-equivalents-20261114/work/blender-proofs"
PULLIN = "/home/hatch/workspace/_anime-rig-pullin-20261114"
sys.path.insert(0, WD)
sys.path.insert(0, os.path.join(PULLIN, "proofs"))
import wa_common as W
from install_helper import install_zip, enable_mod

TAG = "A3"
CM_ZIP = os.path.join(PULLIN, "downloads/cat4-character-creation/charmorph/CharMorph-v0.4.0-3.zip")
DATA_DIR = os.path.join(WD, "charmorph-data")

def pick_base():
    """Vitruvian CC0 if its 1.12 GB download completed; else Antonia CC-BY."""
    vit = os.path.join(WD, "charmorph-vitruvian.zip")
    ant = os.path.join(WD, "charmorph-antonia.zip")
    if os.path.exists(vit) and os.path.getsize(vit) == 1122993038:
        return ("Vitruvian", vit, "CC0",
                "https://github.com/seenbuklee/CharMorph-Vitruvian/releases/download/v1.6.1/character.zip")
    if os.path.exists(ant) and os.path.getsize(ant) == 28619101:
        return ("Antonia", ant, "CC-BY",
                "https://github.com/seenbuklee/CharMorph-Antonia/releases/download/v1.2/character.zip")
    if os.path.exists(vit):
        return ("Vitruvian-INCOMPLETE", vit, "CC0", "download still running — see vitruvian-dl.log")
    return (None, None, None, None)

try:
    name, zpath, lic, src = pick_base()
    W.log(TAG, f"base pick: {name} licence={lic} source={src}")
    assert name and "INCOMPLETE" not in name, (
        "NO CHARMORPH BASE ON DISK: Vitruvian download incomplete and Antonia zip missing. "
        "Fetch https://github.com/seenbuklee/CharMorph-Vitruvian/releases/download/v1.6.1/character.zip "
        "or https://github.com/seenbuklee/CharMorph-Antonia/releases/download/v1.2/character.zip "
        "(free, no account) into the workdir and re-run.")
    # extract the base into the CharMorph data dir (same layout the add-on's
    # own download produces: <data>/<Name>/char.blend + config.yaml)
    os.makedirs(DATA_DIR, exist_ok=True)
    with zipfile.ZipFile(zpath) as z:
        top = set(n.split('/')[0] for n in z.namelist() if '/' in n)
        W.log(TAG, f"zip top folders: {top}")
        z.extractall(DATA_DIR)
    W.log(TAG, f"extracted {name} into {DATA_DIR}: {os.listdir(DATA_DIR)}")

    W.clean_scene()
    install_zip(CM_ZIP)
    ok = enable_mod('charmorph')
    W.log(TAG, f"charmorph enabled: {ok}")
    assert ok, "CHARMORPH ENABLE FAILED"
    prefs = bpy.context.preferences.addons['CharMorph'].preferences
    W.log(TAG, f"CharMorph default data_path: {prefs.data_path}")
    prefs.data_path = DATA_DIR
    W.log(TAG, f"CharMorph data_path set to: {prefs.data_path}")
    bpy.ops.charmorph.reload_library()
    from CharMorph import library
    W.log(TAG, f"library chars: {list(library.chars.keys())}")
    assert name in library.chars, f"character '{name}' not in library after reload"
    char = library.chars[name]
    W.log(TAG, f"char: name={char.name} blend={char.blend_file()} obj={char.char_obj}")

    ui = bpy.context.window_manager.charmorph_ui
    # Keep the proof light on RAM: Vitruvian ships a huge morph set; import
    # the full mesh + materials + rig path, morphs only for the small base.
    if name == "Vitruvian":
        try:
            ui.import_morphs = False
            ui.import_expressions = False
            W.log(TAG, "Vitruvian: morph/expression import OFF for the RAM-tight proof run (mesh + materials + rig still imported)")
        except Exception as e:
            W.log(TAG, f"morph toggle note: {e}")
    ui.base_model = name
    before = set(bpy.context.scene.objects)
    bpy.ops.charmorph.import_char()
    new_objs = [o for o in bpy.context.scene.objects if o not in before]
    W.log(TAG, f"import_char created {len(new_objs)} objects: {[o.name for o in new_objs]}")
    assert new_objs, "CHARMORPH IMPORT CREATED NOTHING"
    meshes = [o for o in new_objs if o.type == 'MESH']
    arms = [o for o in new_objs if o.type == 'ARMATURE']
    for m in meshes:
        sk = len(m.data.shape_keys.key_blocks) if m.data.shape_keys else 0
        W.log(TAG, f"mesh {m.name}: {len(m.data.vertices)} verts, {len(m.data.materials)} materials, {sk} shape keys")
    W.log(TAG, f"armatures: {[a.name for a in arms]}")

    scene = bpy.context.scene
    scene.render.engine = 'BLENDER_EEVEE'
    try:
        scene.eevee.taa_render_samples = 16
    except Exception:
        pass
    scene.render.resolution_x = 320
    scene.render.resolution_y = 320
    scene.render.filepath = os.path.join(WD, f"a3-charmorph-{name.lower()}.png")
    bpy.ops.object.light_add(type='SUN', location=(2, -2, 4))
    bpy.ops.object.camera_add(location=(0, -3.2, 1.2), rotation=(1.35, 0, 0))
    scene.camera = bpy.context.active_object
    bpy.ops.render.render(write_still=True)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(WD, "a3-charmorph.blend"))
    W.log(TAG, f"PROOF A3 PASS: CharMorph full character created from base '{name}' ({lic}) + rendered")
except Exception:
    traceback.print_exc()
    W.log(TAG, "PROOF A3 FAIL")
    sys.exit(1)
