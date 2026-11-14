# PROOF P4 — Cat 4: CharMorph v0.4.0-3 enable attempt on Blender 5.2.4
# Installs + tries to enable. A clean FAIL is a valid result (declares 4.4 only).
import bpy, os, sys, traceback, addon_utils

WD = "/home/hatch/workspace/_anime-rig-pullin-20261114"
PROOFS = os.path.join(WD, "proofs")
sys.path.insert(0, PROOFS)
from install_helper import install_zip, enable_mod
CM_ZIP = os.path.join(WD, "downloads/cat4-character-creation/charmorph/CharMorph-v0.4.0-3.zip")

def log(m):
    print("[P4]", m, flush=True)

try:
    install_zip(CM_ZIP)
    mods = [m.__name__ for m in addon_utils.modules() if 'charmorph' in m.__name__.lower() or 'char_morph' in m.__name__.lower()]
    log(f"charmorph modules: {mods}")
    if not mods and not enable_mod('charmorph'):
        log("PROOF P4 RESULT: CharMorph module not found after install on 5.2.4 — NOT USABLE")
        sys.exit(0)
    for mod in mods:
        try:
            bpy.ops.preferences.addon_enable(module=mod)
            log(f"PROOF P4 PASS: CharMorph enabled on 5.2.4 via {mod}")
        except Exception as e:
            log(f"PROOF P4 RESULT: CharMorph enable FAILED on 5.2.4 ({mod}): {e} — fall back to MPFB2")
except Exception:
    traceback.print_exc()
    log("PROOF P4 RESULT: CharMorph install/enable failed on 5.2.4 — fall back to MPFB2")
    sys.exit(0)
