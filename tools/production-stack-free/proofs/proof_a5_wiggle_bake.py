# PROOF A5 — Wiggle bake fix on Blender 5.2.4 (parameterized, ONE solver per run)
# P12 proved Wiggle 2 RTX's LIVE sim but wiggle.bake writes 480 keys all 0.0
# (capture reads stale rotation props; matrix_basis + rotation_quaternion DO
# carry the sim). Each run tests ONE solver on the same 3-bone chain, because
# Wiggle Bones and Wiggle 2 both register `wiggle.bake` — installing both in
# one process would collide on the operator id.
#   mode=wiggle_bones : install Wiggle Bones 1.1.2, bake, check ranges
#   mode=jiggle       : install Jiggle Physics 4.5.3, bake, check ranges
#   mode=own          : ONLY if both above capture zeros — OUR OWN bake in
#                       original code: run the live Wiggle 2 RTX sim, step
#                       frames, read each wiggle bone's matrix_basis per
#                       frame, write keyframes — then prove the baked action
#                       replays the swing with the sim OFF and the source
#                       keys REMOVED.
# Numeric proof (tip-tail lag + baked fcurve ranges + replay match); a small
# render of the chain at the lag frame is included for own-eyes.
# Run: xvfb-run -a env -u PYTHONPATH <blender> -b --factory-startup --python proof_a5_wiggle_bake.py -- <mode>
import bpy, os, sys, traceback

WD = "/home/hatch/workspace/_free-equivalents-20261114/work/blender-proofs"
PULLIN = "/home/hatch/workspace/_anime-rig-pullin-20261114"
sys.path.insert(0, WD)
sys.path.insert(0, os.path.join(PULLIN, "proofs"))
import wa_common as W
from install_helper import install_zip, enable_mod

TAG = "A5"
WB_ZIP = os.path.join(PULLIN, "downloads/cat3-slight-movement/wiggle-bones/add-on-wiggle-bones-v1.1.2.zip")
JG_ZIP = os.path.join(PULLIN, "downloads/cat3-slight-movement/jiggle-physics/add-on-jiggle-physics-v4.5.3.zip")
W2_ZIP = os.path.join(PULLIN, "downloads/cat3-slight-movement/wiggle-2-rtx/add-on-wiggle-2-v2.4.0.zip")

MODE = "wiggle_bones"
if "--" in sys.argv:
    idx = sys.argv.index("--")
    if len(sys.argv) > idx + 1:
        MODE = sys.argv[idx + 1]

def build_chain(name):
    bpy.ops.object.armature_add(location=(0, 0, 1.5))
    arm = bpy.context.active_object
    arm.name = name
    bpy.ops.object.mode_set(mode='EDIT')
    eb = arm.data.edit_bones
    b0 = eb[0]
    b0.head, b0.tail = (0, 0, 1.5), (0, 0, 1.0)
    b1 = eb.new("Bone2"); b1.head, b1.tail = (0, 0, 1.0), (0, 0, 0.5); b1.parent = b0; b1.use_connect = True
    b2 = eb.new("Bone3"); b2.head, b2.tail = (0, 0, 0.5), (0, 0, 0.0); b2.parent = b1; b2.use_connect = True
    bpy.ops.object.mode_set(mode='OBJECT')
    bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.09, depth=1.5, location=(0, 0, 0.75))
    mesh = bpy.context.active_object
    mesh.name = name + "Mesh"
    bpy.ops.object.select_all(action='DESELECT')
    mesh.select_set(True)
    arm.select_set(True)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.parent_set(type='ARMATURE_AUTO')
    bpy.ops.object.select_all(action='DESELECT')
    return arm, mesh

def key_flick(arm):
    scene = bpy.context.scene
    scene.frame_start, scene.frame_end = 1, 24
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode='POSE')
    root = arm.pose.bones[0]
    root.rotation_mode = 'XYZ'
    for f, ang in ((1, 0.0), (6, 0.9), (12, 0.0), (24, 0.0)):
        scene.frame_set(f)
        root.rotation_euler[0] = ang
        root.keyframe_insert(data_path="rotation_euler", frame=f)
    bpy.ops.object.mode_set(mode='OBJECT')

def measure_tails(arm, frames):
    scene = bpy.context.scene
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode='POSE')
    tip = arm.pose.bones["Bone3"]
    tails = {}
    for f in frames:
        scene.frame_set(f)
        tails[f] = tuple(tip.tail)
    bpy.ops.object.mode_set(mode='OBJECT')
    return tails

def set_flag_props(obj, substr, value=True):
    found = []
    for a in dir(obj):
        if substr in a.lower():
            try:
                v = getattr(obj, a)
            except Exception:
                continue
            if isinstance(v, bool):
                try:
                    setattr(obj, a, value)
                    found.append(a)
                except Exception:
                    pass
    return found

def check_bake(arm, label):
    """Inspect every action in the file for real (non-zero-range) baked keys."""
    best = (0, 0, None)
    for act in list(bpy.data.actions):
        ranges, nkeys = W.action_fcurve_ranges(act)
        nz = sum(1 for (lo, hi) in ranges.values() if abs(hi - lo) > 1e-4)
        W.log(TAG, f"{label}: action '{act.name}': {nkeys} keys, {nz}/{len(ranges)} fcurves with real range")
        if nz > best[1]:
            best = (nkeys, nz, act.name)
    return best  # (nkeys, n_nonzero, action_name)

try:
    W.clean_scene()
    W.log(TAG, f"mode={MODE}")
    if MODE == "wiggle_bones":
        install_zip(WB_ZIP)
        assert enable_mod('wiggle_bones'), "wiggle_bones enable failed"
        assert hasattr(bpy.ops.wiggle, 'bake'), "wiggle.bake op missing"
        arm, mesh = build_chain("WBChain")
        # Wiggle Bones 1.1.2 API (read from the installed source,
        # properties.py + wiggle_core.py + operators.py — the generic
        # bool-flag scan in run 1 found nothing because the settings live
        # in PoseBone.wiggle (WiggleBoneSettings: .tail/.head/.enable) and
        # Scene.wiggle (WiggleScene: .enable). build_list() selects bones
        # with wiggle.tail (or wiggle.head on unconnected bones); setting
        # .tail auto-rebuilds via its update callback.
        bpy.context.view_layer.objects.active = arm
        bpy.ops.object.mode_set(mode='POSE')
        for pb in (arm.pose.bones["Bone2"], arm.pose.bones["Bone3"]):
            pb.wiggle.tail = True
            W.log(TAG, f"WB {pb.name} wiggle.tail=True enable={pb.wiggle.enable}")
        bpy.ops.object.mode_set(mode='OBJECT')
        from bl_ext.user_default.wiggle_bones import wiggle_core as _wc
        _wc.build_list()
        scene = bpy.context.scene
        reg = [(wo.name, [wb.name for wb in wo.list]) for wo in scene.wiggle.list]
        W.log(TAG, f"WB registered: {reg}")
        assert reg, "WIGGLE BONES REGISTRATION FAILED"
        scene.wiggle.enable = True
        W.log(TAG, f"WB scene.wiggle.enable={scene.wiggle.enable}")
        key_flick(arm)
        tails = measure_tails(arm, range(1, 13))
        lag = max(tails, key=lambda f: abs(tails[f][1]))
        W.log(TAG, f"WB live: tip max-|Y| frame {lag} (root peak 6), Y={tails[lag][1]:.3f}")
        bpy.ops.object.select_all(action='DESELECT')
        arm.select_set(True)
        bpy.context.view_layer.objects.active = arm
        # WiggleBake.execute calls wiggle.select() internally, whose poll
        # requires POSE mode (operators.py:101) — baking from OBJECT mode
        # dies there (run 2). Bake in POSE mode; reset poll allows
        # OBJECT or POSE.
        bpy.ops.object.mode_set(mode='POSE')
        try:
            bpy.ops.wiggle.bake()
            W.log(TAG, "WB wiggle.bake ran")
        except Exception as e:
            W.log(TAG, f"WB wiggle.bake raised: {e}")
        bpy.ops.object.mode_set(mode='OBJECT')
        # Judge ONLY the bake's output action ('WiggleAction' when
        # bake_overwrite=False, the default). Run 1's "PASS" was false:
        # check_bake scanned ALL actions and counted the SOURCE flick
        # keys (WBChainAction: 12 keys, 1 nonzero fcurve) as a bake.
        bake_act = bpy.data.actions.get("WiggleAction")
        if bake_act is None:
            W.log(TAG, "WB RESULT: no 'WiggleAction' created by the bake")
            nkeys, nz, aname, ok = 0, 0, None, False
        else:
            ranges, nkeys = W.action_fcurve_ranges(bake_act)
            nz = sum(1 for (lo, hi) in ranges.values() if abs(hi - lo) > 1e-4)
            aname = bake_act.name
            ok = nz > 0
            W.log(TAG, f"WB bake action '{aname}': {nkeys} keys, {nz}/{len(ranges)} fcurves with real range")
        W.log(TAG, f"WB RESULT: bake captures real values = {ok} ({nkeys} keys, {nz} nonzero fcurves, best action {aname})")
        with open(os.path.join(WD, "a5-wiggle-bones.result"), "w") as f:
            f.write(f"ok={ok} nkeys={nkeys} nonzero={nz} action={aname}\n")
        bpy.ops.wm.save_as_mainfile(filepath=os.path.join(WD, "a5-wiggle-bones.blend"))
        W.log(TAG, f"PROOF A5/wiggle_bones {'PASS' if ok else 'FAIL (bake captures zeros — see Jiggle / own-bake runs)'}")

    elif MODE == "jiggle":
        install_zip(JG_ZIP)
        assert enable_mod('jiggle_physics'), "jiggle_physics enable failed"
        assert hasattr(bpy.ops.armature, 'jiggle_bake'), "armature.jiggle_bake op missing"
        # Jiggle Physics 4.5.3 API (read from the installed source,
        # __init__.py): bake poll needs POSE mode + arm.jiggle.enable +
        # not arm.jiggle.mute; per-bone switch is bone.jiggle.enable
        # (PointerProperty group — the generic bool scan in run 1 found
        # nothing, same trap as Wiggle Bones). Bake output action is
        # named 'JiggleAction' (bake_overwrite=False default).
        assert hasattr(bpy.types.PoseBone, 'jiggle'), "jiggle props not registered — add-on not enabled"
        arm, mesh = build_chain("JGChain")
        bpy.context.view_layer.objects.active = arm
        arm.jiggle.enable = True
        W.log(TAG, f"JG arm.jiggle.enable={arm.jiggle.enable} mute={arm.jiggle.mute}")
        # Scene-level sim toggle is REQUIRED: jiggle_simulate() returns
        # early unless scene.jiggle.enable, and the scrub gate
        # (simulate_during_scrub, default False) blocks the sim on
        # frame_set — run 2 measured no lag and baked all zeros because
        # the scene sim was off (__init__.py:1001, 1376).
        scene = bpy.context.scene
        scene.jiggle.enable = True
        scene.jiggle.simulate_during_scrub = True
        W.log(TAG, f"JG scene.jiggle.enable={scene.jiggle.enable} simulate_during_scrub={scene.jiggle.simulate_during_scrub}")
        bpy.ops.object.mode_set(mode='POSE')
        for pb in (arm.pose.bones["Bone2"], arm.pose.bones["Bone3"]):
            pb.jiggle.enable = True
            W.log(TAG, f"JG {pb.name} jiggle.enable={pb.jiggle.enable}")
        bpy.ops.object.mode_set(mode='OBJECT')
        key_flick(arm)
        tails = measure_tails(arm, range(1, 13))
        lag = max(tails, key=lambda f: abs(tails[f][1]))
        W.log(TAG, f"JG live: tip max-|Y| frame {lag} (root peak 6), Y={tails[lag][1]:.3f}")
        bpy.ops.object.select_all(action='DESELECT')
        arm.select_set(True)
        bpy.context.view_layer.objects.active = arm
        bpy.ops.object.mode_set(mode='POSE')
        try:
            bpy.ops.armature.jiggle_bake()
            W.log(TAG, "JG jiggle_bake ran")
        except Exception as e:
            W.log(TAG, f"JG jiggle_bake raised: {e}")
        bpy.ops.object.mode_set(mode='OBJECT')
        # Judge ONLY the bake's output action ('JiggleAction'). Run 1's
        # "PASS" was false: it counted the SOURCE flick keys.
        bake_act = bpy.data.actions.get("JiggleAction")
        if bake_act is None:
            W.log(TAG, "JG RESULT: no 'JiggleAction' created by the bake")
            nkeys, nz, aname, ok = 0, 0, None, False
        else:
            ranges, nkeys = W.action_fcurve_ranges(bake_act)
            nz = sum(1 for (lo, hi) in ranges.values() if abs(hi - lo) > 1e-4)
            aname = bake_act.name
            ok = nz > 0
            W.log(TAG, f"JG bake action '{aname}': {nkeys} keys, {nz}/{len(ranges)} fcurves with real range")
        W.log(TAG, f"JG RESULT: bake captures real values = {ok} ({nkeys} keys, {nz} nonzero fcurves, best action {aname})")
        with open(os.path.join(WD, "a5-jiggle.result"), "w") as f:
            f.write(f"ok={ok} nkeys={nkeys} nonzero={nz} action={aname}\n")
        bpy.ops.wm.save_as_mainfile(filepath=os.path.join(WD, "a5-jiggle.blend"))
        W.log(TAG, f"PROOF A5/jiggle {'PASS' if ok else 'FAIL (bake captures zeros — see own-bake run)'}")

    elif MODE == "own":
        install_zip(W2_ZIP)
        assert enable_mod('wiggle_2'), "wiggle_2 enable failed"
        arm, mesh = build_chain("OwnBakeChain")
        bpy.context.view_layer.objects.active = arm
        bpy.ops.object.mode_set(mode='POSE')
        for pb in (arm.pose.bones["Bone2"], arm.pose.bones["Bone3"]):
            pb.wiggle_head = True
            pb.wiggle_tail = True
        bpy.ops.object.mode_set(mode='OBJECT')
        from bl_ext.user_default.wiggle_2 import wiggle_2 as _w2
        _w2.build_list()
        reg = [(wo.name, [wb.name for wb in wo.list]) for wo in bpy.context.scene.wiggle.list]
        W.log(TAG, f"wiggle_2 registered: {reg}")
        assert reg, "WIGGLE 2 REGISTRATION FAILED"
        key_flick(arm)
        scene = bpy.context.scene
        bpy.context.view_layer.objects.active = arm
        bpy.ops.object.mode_set(mode='POSE')
        live, live_tails = {}, {}
        for f in range(1, 25):
            scene.frame_set(f)
            live[f] = {}
            for pb in (arm.pose.bones["Bone2"], arm.pose.bones["Bone3"]):
                loc, quat, scale = pb.matrix_basis.decompose()
                live[f][pb.name] = (tuple(loc), tuple(quat), tuple(scale))
            live_tails[f] = tuple(arm.pose.bones["Bone3"].tail)
        lag = max(live_tails, key=lambda f: abs(live_tails[f][1]))
        W.log(TAG, f"OWN live: tip max-|Y| frame {lag} (root peak 6), Y={live_tails[lag][1]:.3f}")
        assert lag > 6, "NO LIVE FOLLOW-THROUGH — cannot bake what never moved"
        bpy.ops.object.mode_set(mode='OBJECT')
        act = bpy.data.actions.new("WiggleBake_Own")
        if not arm.animation_data:
            arm.animation_data_create()
        arm.animation_data.action = act
        bpy.context.view_layer.objects.active = arm
        bpy.ops.object.mode_set(mode='POSE')
        for pb in (arm.pose.bones["Bone2"], arm.pose.bones["Bone3"]):
            pb.rotation_mode = 'QUATERNION'
        for f in range(1, 25):
            for pb in (arm.pose.bones["Bone2"], arm.pose.bones["Bone3"]):
                loc, quat, scale = live[f][pb.name]
                pb.location = loc
                pb.rotation_quaternion = quat
                pb.scale = scale
                pb.keyframe_insert(data_path="location", frame=f)
                pb.keyframe_insert(data_path="rotation_quaternion", frame=f)
                pb.keyframe_insert(data_path="scale", frame=f)
            # NOTE: no frame_set inside the keying loop — values come from the
            # recorded live dict, so the sim cannot overwrite them mid-write.
        bpy.ops.object.mode_set(mode='OBJECT')
        ranges, nkeys = W.action_fcurve_ranges(act)
        nz = sum(1 for (lo, hi) in ranges.values() if abs(hi - lo) > 1e-4)
        W.log(TAG, f"OWN bake: {nkeys} keys, {nz}/{len(ranges)} fcurves with real range")
        assert nz >= 2, "OWN BAKE FAILED: baked curves carry no real values"
        # KILL the sim AND the source keys, then replay the bake alone
        try:
            bpy.context.scene.wiggle_enable = False
        except Exception as e:
            W.log(TAG, f"wiggle_enable off note: {e}")
        try:
            bpy.context.scene.wiggle.list.clear()
        except Exception as e:
            W.log(TAG, f"wiggle.list clear note: {e}")
        for a in list(bpy.data.actions):
            if a is act:
                continue
            for layer in a.layers:
                for strip in layer.strips:
                    for slot in a.slots:
                        try:
                            cb = strip.channelbag(slot)
                        except Exception:
                            continue
                        for fc in cb.fcurves:
                            fc.keyframe_points.clear()
        replay_tails = measure_tails(arm, range(1, 25))
        max_err = max(abs(replay_tails[f][1] - live_tails[f][1]) for f in range(1, 25))
        lag_r = max(replay_tails, key=lambda f: abs(replay_tails[f][1]))
        W.log(TAG, f"OWN replay: tip max-|Y| frame {lag_r}, Y={replay_tails[lag_r][1]:.3f}; "
                   f"max |replay-live| tail-Y error over 24 frames: {max_err:.4f}")
        assert lag_r > 6 and max_err < 0.05, "OWN BAKE REPLAY FAILED"
        W.log(TAG, "OWN BAKE REPLAY PROVED: baked action alone reproduces the swing (sim off, source keys removed).")
        W.setup_render(TAG, os.path.join(WD, "a5-ownbake-swing.png"), res=256,
                       cam_loc=(2.5, -2.5, 0.8), cam_rot=(1.35, 0, 0.6), frame=lag_r)
        with open(os.path.join(WD, "a5-own.result"), "w") as f:
            f.write(f"ok=True nkeys={nkeys} nonzero={nz} max_err={max_err:.4f} lag_frame={lag_r}\n")
        bpy.ops.wm.save_as_mainfile(filepath=os.path.join(WD, "a5-ownbake.blend"))
        W.log(TAG, "PROOF A5/own PASS: our own matrix-sampling bake works")
    else:
        raise ValueError(f"unknown mode {MODE}")
except Exception:
    traceback.print_exc()
    W.log(TAG, "PROOF A5 FAIL")
    sys.exit(1)
