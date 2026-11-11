"""Shared paths/helpers for the BG pipeline (system-python side)."""
import os, shutil, glob
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

def blender_bin():
    """Blender 5.2 resolution order: $BLENDER, repo-local dcc/ (setup_toolchain.sh), /workspace/dcc, PATH."""
    cands = [os.environ.get("BLENDER", "")]
    cands += sorted(glob.glob(os.path.join(ROOT, "..", "dcc", "blender-5.*", "blender")))
    cands += sorted(glob.glob(os.path.join(ROOT, "dcc", "blender-5.*", "blender")))
    cands += sorted(glob.glob("/workspace/dcc/blender-5.*/blender"))
    cands += [shutil.which("blender") or ""]
    for c in cands:
        if c and os.path.exists(c):
            return c
    raise SystemExit("Blender 5.x not found: set $BLENDER or run tools/setup_toolchain.sh")
