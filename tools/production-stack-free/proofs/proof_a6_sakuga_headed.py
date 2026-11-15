# PROOF A6 — SakugaGP_Extras headed enable (Blender 5.2.4, headed under Xvfb)
# P11: SakugaGP_Extras does NOT enable headless ("GPU functions for drawing
# requires the gpu module to be initialized"). This run launches HEADED
# Blender under its OWN Xvfb display (xvfb-run -a picks a free display —
# NEVER the parent's live :10) with NO -b flag, installs + enables the
# add-on, and screenshots the window as own-eyes evidence.
# Run (headed, no -b):
#   xvfb-run -a -s "-screen 0 1280x800x24" <blender> --factory-startup --python proof_a6_sakuga_headed.py
# The script quits Blender itself at the end (bpy.ops.wm.quit_blender).
import bpy, os, sys, traceback

WD = "/home/hatch/workspace/_free-equivalents-20261114/work/blender-proofs"
PULLIN = "/home/hatch/workspace/_anime-rig-pullin-20261114"
sys.path.insert(0, WD)
sys.path.insert(0, os.path.join(PULLIN, "proofs"))
import wa_common as W
from install_helper import install_zip, enable_mod

TAG = "A6"
EXTRAS_ZIP = os.path.join(PULLIN, "downloads/cat1-2d-rig/sakugagp/SakugaGP_Extras_5.0-v1.2.zip")

def log(m):
    print(f"[{TAG}]", m, flush=True)

try:
    log(f"DISPLAY={os.environ.get('DISPLAY')} (must NOT be the parent's live display)")
    log(f"background mode: {bpy.app.background} (must be False — headed run)")
    assert not bpy.app.background, "NOT HEADED: bpy.app.background is True — rerun without -b"
    W.clean_scene()
    kind = install_zip(EXTRAS_ZIP)
    log(f"install kind: {kind}")
    ok = enable_mod('sakugagp_extras')
    log(f"sakugagp_extras enabled: {ok}")
    # try alternate module spellings if the first enable failed
    if not ok:
        for cand in ('SakugaGP_Extras', 'sakuga_gp_extras', 'bl_ext.user_default.sakugagp_extras'):
            try:
                bpy.ops.preferences.addon_enable(module=cand)
                log(f"enabled via {cand}")
                ok = True
                break
            except Exception as e:
                log(f"enable {cand} failed: {e}")
    prefs = [a.module for a in bpy.context.preferences.addons if 'sakuga' in a.module.lower()]
    log(f"sakuga addons in preferences: {prefs}")
    import addon_utils
    mods = [m.__name__ for m in addon_utils.modules() if 'sakuga' in m.__name__.lower()]
    log(f"sakuga modules: {mods}")
    # the add-on's own operators, if any registered
    try:
        ops = [n for n in dir(bpy.ops) if 'sakuga' in n.lower() or 'gp' in n.lower() and 'extras' in n.lower()]
        log(f"sakuga-related op groups: {ops}")
    except Exception as e:
        log(f"op scan note: {e}")
    # own-eyes: screenshot the headed window. Run 1's screenshot was
    # all black: the op ran before the window's first draw under Xvfb.
    # Force a draw and wait briefly first.
    import time as _time
    try:
        bpy.ops.wm.redraw_timer(type='DRAW', iterations=1)
    except Exception as e:
        log(f"redraw note: {e}")
    _time.sleep(2)
    shot = os.path.join(WD, "a6-sakugagp-extras-headed.png")
    try:
        bpy.ops.screen.screenshot(filepath=shot)
        log(f"screenshot written: {shot} ({os.path.getsize(shot)} bytes)")
    except Exception as e:
        log(f"screenshot failed: {e}")
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(WD, "a6-sakugagp-extras.blend"))
    if ok:
        log("PROOF A6 PASS: SakugaGP_Extras ENABLES under a headed Blender (Xvfb display) — headed-only wire-in, documented.")
    else:
        log("PROOF A6 RESULT: SakugaGP_Extras still does NOT enable even headed — record as blocked, with the exact error above.")
    log("quitting headed Blender")
    bpy.ops.wm.quit_blender()
except Exception:
    traceback.print_exc()
    log("PROOF A6 FAIL")
    try:
        bpy.ops.wm.quit_blender()
    except Exception:
        pass
    sys.exit(1)
