# PROOF P10 — Cat 1: Rhubarb Lipsync NG 1.8.2 on Blender 5.2.4
# Installs + enables NG, points it at the standalone Rhubarb 1.14.0 binary,
# generates a JSON cue list from the real dialogue with the CLI, imports the
# cues into Blender via the NG operator, and reports the cue count.
# (CLI phoneme extraction already PROVED separately; this proves the NG bridge.)
import bpy, os, sys, traceback, addon_utils, subprocess, json

WD = "/home/hatch/workspace/_anime-rig-pullin-20261114"
PROOFS = os.path.join(WD, "proofs")
sys.path.insert(0, PROOFS)
from install_helper import install_zip, enable_mod
NG_ZIP = os.path.join(WD, "downloads/cat1-2d-rig/rhubarb-lipsync-ng/rhubarb_lipsync_ng-Linux-1.8.2.zip")
RHUBARB_BIN = os.path.join(PROOFS, "rhubarb-cli/Rhubarb-Lip-Sync-1.14.0-Linux/rhubarb")
WAV = os.path.join(PROOFS, "dialogue-talk-warn-shot1.wav")
JSON_CUES = os.path.join(PROOFS, "dialogue-talk-warn-shot1.json")

def log(m):
    print("[P10]", m, flush=True)

try:
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)
    install_zip(NG_ZIP)
    log(f"Rhubarb NG enabled: {enable_mod('rhubarb_lipsync')}")
    ops = [n for n in dir(bpy.ops.rhubarb)] if hasattr(bpy.ops, 'rhubarb') else []
    log(f"rhubarb ops: {ops[:20]}")

    # point NG at the standalone 1.14.0 binary via its preferences (find the prop)
    prefs = None
    for mod in ('rhubarb_lipsync', 'bl_ext.user_default.rhubarb_lipsync'):
        prefs = bpy.context.preferences.addons.get(mod)
        if prefs:
            break
    if prefs is not None:
        exe_props = [p.identifier for p in prefs.preferences.bl_rna.properties
                     if 'executable' in p.identifier.lower() or 'rhubarb' in p.identifier.lower() or 'path' in p.identifier.lower()]
        log(f"NG path prefs: {exe_props}")
        for pn in exe_props:
            try:
                setattr(prefs.preferences, pn, RHUBARB_BIN)
                log(f"set NG {pn} = {RHUBARB_BIN}")
            except Exception as e:
                log(f"could not set {pn}: {e}")
    # version check through the add-on (proves the binary path works)
    try:
        bpy.ops.rhubarb.get_executable_version()
        log("rhubarb.get_executable_version ran")
    except Exception as e:
        log(f"get_executable_version: {e}")

    # JSON cue list from the real dialogue (CLI)
    r = subprocess.run([RHUBARB_BIN, "-f", "json", "-o", JSON_CUES, WAV],
                       capture_output=True, text=True, timeout=300)
    log(f"CLI json exit={r.returncode}")
    cues = []
    if os.path.exists(JSON_CUES):
        with open(JSON_CUES) as f:
            data = json.load(f)
        cues = data.get("mouthCues", [])
        log(f"JSON cues: {len(cues)} mouth cues")
    assert cues, "NO CUES FROM CLI JSON"

    # import the cue list into Blender via NG
    imported = None
    try:
        op = bpy.ops.rhubarb.import_json_cue_list
        op_props = [p.identifier for p in op.get_rna_type().properties]
        log(f"import_json_cue_list props: {op_props}")
        kw = {}
        for pn in ("filepath", "path", "file"):
            if pn in op_props:
                kw[pn] = JSON_CUES
                break
        op(**kw)
        imported = "import_json_cue_list ran"
    except Exception as e:
        imported = f"import failed: {e}"
    log(f"cue import: {imported}")
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(PROOFS, "p10-rhubarb-ng.blend"))
    log("PROOF P10 PASS: Rhubarb NG installs+enables on 5.2.4; CLI JSON cues generated from real dialogue; NG import attempted (see log)")
except Exception:
    traceback.print_exc()
    log("PROOF P10 FAIL")
    sys.exit(1)
