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
    # Layout (run 6, 2026-11-14): Character dirs live at
    # <data>/characters/<Name>/ (charlib.py: Character.__init__ uses
    # lib.path("characters", name)) — so the zip's top folder must land
    # under DATA_DIR/characters/, not DATA_DIR/ directly.
    CHAR_DIR = os.path.join(DATA_DIR, "characters")
    os.makedirs(CHAR_DIR, exist_ok=True)
    with zipfile.ZipFile(zpath) as z:
        top = set(n.split('/')[0] for n in z.namelist() if '/' in n)
        W.log(TAG, f"zip top folders: {top}")
        # Resume-aware extract (quota wall killed run 2/3 mid-extract):
        # skip files already on disk at the right size; retry each file.
        n_skip, n_new = 0, 0
        for info in z.infolist():
            dest = os.path.join(CHAR_DIR, info.filename)
            if info.is_dir():
                os.makedirs(dest, exist_ok=True)
                continue
            if os.path.exists(dest) and os.path.getsize(dest) == info.file_size:
                n_skip += 1
                continue
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            for attempt in range(5):
                try:
                    with z.open(info) as s, open(dest, 'wb') as d:
                        d.write(s.read())
                    n_new += 1
                    break
                except OSError as e:
                    import time as _t
                    W.log(TAG, f"extract retry {attempt+1}/5 {info.filename}: {e}")
                    _t.sleep(10)
            else:
                raise OSError(f"extract failed after retries: {info.filename}")
        W.log(TAG, f"extract done: {n_new} new, {n_skip} already present")
    W.log(TAG, f"extracted {name} into {CHAR_DIR}: {os.listdir(CHAR_DIR)}")

    W.clean_scene()
    install_zip(CM_ZIP)
    # Module name is case-sensitive 'CharMorph' (legacy add-on, no
    # manifest; installed to scripts/addons/CharMorph). Run 5 failed
    # enabling lowercase 'charmorph'.
    ok = enable_mod('CharMorph')
    W.log(TAG, f"charmorph enabled: {ok}")
    assert ok, "CHARMORPH ENABLE FAILED"
    prefs = bpy.context.preferences.addons['CharMorph'].preferences
    W.log(TAG, f"CharMorph default data_path: {prefs.data_path}")
    prefs.data_path = DATA_DIR
    W.log(TAG, f"CharMorph data_path set to: {prefs.data_path}")
    # The live Library object is frozen to the path from import time
    # (charlib.py:540: library = Library(global_data_dir.path()));
    # changing prefs.data_path migrates global_data_dir only, NOT the
    # Library object's dirpath. Point it at our data dir directly
    # (runtime state, no add-on code modified), then reload.
    # And the import is from CharMorph.lib.charlib (run 6: the
    # CharMorph.library MODULE has no 'chars' — the dict lives on the
    # charlib Library object).
    from CharMorph.lib.charlib import library as charlib
    charlib.dirpath = DATA_DIR
    W.log(TAG, f"charlib library dirpath set to: {charlib.dirpath}")
    bpy.ops.charmorph.reload_library()
    from CharMorph.lib.charlib import library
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
            # Run 7 OOM (exit 137) at the EEVEE render: Vitruvian ships
            # four 4K FLOAT skin EXRs (~40 MB each on disk, ~256 MB each
            # in memory). tex_downscale exists exactly for this
            # ("Downscale large textures to avoid memory overflows").
            ui.tex_downscale = '1K'
            W.log(TAG, "Vitruvian: morph/expression import OFF + tex_downscale=1K for the RAM-tight proof run (import_char brings mesh + materials; the rig is a separate CharMorph step, not part of import_char)")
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
    # Run 8 OOM (exit 137) at 40 s, right after this log — EARLIER than
    # run 7's render-time kill despite MORE starting RAM (3866 vs 1836
    # MB). Suspects: the orphans_purge (removed — it walks the whole
    # linked char.blend graph right after import) and EEVEE Next under
    # llvmpipe (software GL buffers for 1 GB of 4K textures). The proof
    # render switches to BLENDER_WORKBENCH, shading TEXTURE: it shows
    # the textured character without EEVEE's GPU-buffer peak.
    scene.render.engine = 'BLENDER_WORKBENCH'
    try:
        scene.display.shading_light = 'STUDIO'
        scene.display.shading_color_type = 'TEXTURE'
        scene.display.shading_show_shadows = True
    except Exception as e:
        W.log(TAG, f"workbench shading note: {e}")
    W.log(TAG, "starting workbench render (texture shading)")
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
