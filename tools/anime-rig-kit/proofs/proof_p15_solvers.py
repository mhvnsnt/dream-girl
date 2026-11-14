# PROOF P15 — Cat 3: alternate secondary-motion solvers, register-only
# Wiggle Bones 1.1.2, Jiggle Physics 4.5.3, Dynamic Skinning 0.1.2,
# AnimAide 1.0.39 (at-risk: licence unstated, dev stopped, 4.5 max).
# Proves each installs + enables + registers its operators on 5.2.4.
# One failure is a valid per-tool RESULT, not a lane failure.
import bpy, os, sys, traceback

WD = "/home/hatch/workspace/_anime-rig-pullin-20261114"
PROOFS = os.path.join(WD, "proofs")
sys.path.insert(0, PROOFS)
from install_helper import install_zip, enable_mod

TOOLS = [
    ("wiggle_bones", os.path.join(WD, "downloads/cat3-slight-movement/wiggle-bones/add-on-wiggle-bones-v1.1.2.zip"),
     ("wiggle", "bake")),
    ("jiggle_physics", os.path.join(WD, "downloads/cat3-slight-movement/jiggle-physics/add-on-jiggle-physics-v4.5.3.zip"),
     ("armature", "jiggle_bake")),
    ("dynamic_skinning", os.path.join(WD, "downloads/cat3-slight-movement/dynamic-skinning/add-on-dynamic-skinning-v0.1.2.zip"),
     ("dynamic_skinning", "enable")),
    ("animaide", os.path.join(WD, "downloads/cat3-slight-movement/animaide/animaide-v1.0.39.zip"),
     ("anim", "aide")),
]

def log(m):
    print("[P15]", m, flush=True)

try:
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)
    results = {}
    for mod_id, zpath, (op_group, op_prefix) in TOOLS:
        try:
            install_zip(zpath)
            ok = enable_mod(mod_id)
            ops = []
            if hasattr(bpy.ops, op_group):
                ops = [n for n in dir(getattr(bpy.ops, op_group)) if n.startswith(op_prefix)]
            log(f"{mod_id}: enabled={ok} ops={ops[:8]}")
            results[mod_id] = (ok, bool(ops))
        except Exception as e:
            log(f"{mod_id}: INSTALL/ENABLE FAILED: {e}")
            results[mod_id] = (False, False)
    for k, (en, ops) in results.items():
        log(f"RESULT {k}: enabled={en} ops_registered={ops}")
    log("PROOF P15 DONE: alternate solvers register check complete (see RESULT lines)")
except Exception:
    traceback.print_exc()
    log("PROOF P15 FAIL")
    sys.exit(1)
