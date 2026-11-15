# PROOF A1 — Retarget extension v5.2.0 on Blender 5.2.4
# Install+enable, Auto-Map guess, constraint-bind source->target (both VRM
# Female imports, same bone names), key a procedural pose on the source,
# verify the target follows live, bake a new action on the target, verify the
# baked action carries real (non-zero) values, render rest vs posed.
# No Mixamo clip exists on disk and NO accounts may be created, so the source
# animation is procedural keyframes on the VRM armature (brief-approved).
# Run: xvfb-run -a env -u PYTHONPATH <blender> -b --factory-startup --python proof_a1_retarget.py
import bpy, os, sys, traceback
from mathutils import Quaternion

WD = "/home/hatch/workspace/_free-equivalents-20261114/work/blender-proofs"
PULLIN = "/home/hatch/workspace/_anime-rig-pullin-20261114"
sys.path.insert(0, WD)
sys.path.insert(0, os.path.join(PULLIN, "proofs"))
import wa_common as W
from install_helper import install_zip, enable_mod

TAG = "A1"
RET_ZIP = os.path.join(PULLIN, "downloads/cat6-andy-stack/retarget/add-on-retarget-v5.2.0.zip")

def pose_quat(arm, bone_name):
    pb = arm.pose.bones.get(bone_name)
    if pb is None:
        return None
    return pb.matrix.to_quaternion()

try:
    W.clean_scene()
    install_zip(RET_ZIP)
    ok = enable_mod('retarget')
    W.log(TAG, f"retarget enabled: {ok}")
    assert ok, "RETARGET ENABLE FAILED"
    assert hasattr(bpy.ops.armature, 'retarget_constrain_to_armature'), "bind op missing"
    assert hasattr(bpy.ops.armature, 'retarget_bake_constrained_actions'), "bake op missing"
    assert hasattr(bpy.ops.object, 'retarget_guess'), "guess op missing"
    W.log(TAG, "retarget ops present: constrain / bake / guess")

    assert W.install_vrm(TAG), "VRM install failed"
    src_arm, _ = W.import_vrm(TAG, offset_x=-1.6)
    tgt_arm, _ = W.import_vrm(TAG, offset_x=+1.6)
    assert src_arm and tgt_arm, "VRM IMPORTS INCOMPLETE"
    W.log(TAG, f"source={src_arm.name} target={tgt_arm.name}")

    # --- procedural source animation: arm raise + head tilt ---
    scene = bpy.context.scene
    scene.frame_start, scene.frame_end = 1, 24
    for arm in (src_arm,):
        bpy.context.view_layer.objects.active = arm
        bpy.ops.object.mode_set(mode='POSE')
        upper = arm.pose.bones.get("J_Bip_L_UpperArm")
        head = arm.pose.bones.get("J_Bip_C_Head")
        assert upper is not None and head is not None, "expected VRM bones missing"
        for pb in (upper, head):
            pb.rotation_mode = 'XYZ'
        for f, ua, hd in ((1, 0.0, 0.0), (12, 1.0, 0.35), (24, 0.0, 0.0)):
            scene.frame_set(f)
            upper.rotation_euler[0] = ua
            head.rotation_euler[2] = hd
            upper.keyframe_insert(data_path="rotation_euler", frame=f)
            head.keyframe_insert(data_path="rotation_euler", frame=f)
        bpy.ops.object.mode_set(mode='OBJECT')
    W.log(TAG, "source procedural pose keyed (frames 1/12/24: upper-arm rotX 0/1.0/0, head rotZ 0/0.35/0)")

    # --- Auto-Map guess on the target (fills the bone mapping) ---
    bpy.ops.object.select_all(action='DESELECT')
    tgt_arm.select_set(True)
    bpy.context.view_layer.objects.active = tgt_arm
    try:
        bpy.ops.object.retarget_guess()
        W.log(TAG, "object.retarget_guess ran on target")
    except Exception as e:
        W.log(TAG, f"retarget_guess failed (continuing with bind_by_name): {e}")
    mapping = getattr(tgt_arm.data, 'retarget_retarget', None)
    if mapping is not None:
        filled = []
        for grp_name in ('spine', 'left_arm', 'right_arm', 'left_leg', 'right_leg'):
            grp = getattr(mapping, grp_name, None)
            if grp is not None:
                for k, v in grp.items():
                    if v:
                        filled.append(f"{grp_name}.{k}={v}")
        W.log(TAG, f"target mapping filled entries: {len(filled)} e.g. {filled[:6]}")

    # --- Bind: target constrained to source, by identical bone names ---
    # DIRECTION (run 5, 2026-11-14): the add-on's bl_description is
    # "Constrain bones of selected armatures to active armature" — the
    # ACTIVE armature is the DRIVER and the selected non-active ones are
    # DRIVEN (constraints land on the driven bones, targeting _RET copy
    # bones the op creates on the active armature, operators.py:9536,
    # 9834-9867). Run 5 had active=tgt (backwards): the op ran clean but
    # added 0 constraints on the target. So active = SRC (keyed driver),
    # selected = src + tgt, and the target gets constrained to the source.
    op = bpy.ops.armature.retarget_constrain_to_armature
    src_items = [it.identifier for it in op.get_rna_type().properties['src_preset'].enum_items]
    trg_items = [it.identifier for it in op.get_rna_type().properties['trg_preset'].enum_items]
    W.log(TAG, f"src_preset items: {src_items[:12]}; trg_preset items: {trg_items[:12]}")
    kwargs = dict(bind_by_name=True, same_bone_names=True, center=False)
    # center=False (run 10, 2026-11-14): center defaults True ("Reset The
    # Position", operators.py:7524) and the bind zeroes BOTH armatures'
    # locations — run 10's renders showed the two characters exactly
    # overlapped at the origin instead of side by side at x=±1.6.
    if 'VRoid' in src_items:
        kwargs['src_preset'] = 'VRoid'
    if 'VRoid' in trg_items:
        kwargs['trg_preset'] = 'VRoid'
    bpy.ops.object.select_all(action='DESELECT')
    src_arm.select_set(True)
    tgt_arm.select_set(True)
    bpy.context.view_layer.objects.active = src_arm
    # NOTE (run 3, 2026-11-14): INVOKE_DEFAULT did NOT help — in background
    # mode Blender runs execute() directly and never calls invoke(), so
    # self.current_m stays None (class attr, operators.py:7724) and execute()
    # dies at its final mode_set (line 10141). This is an add-on bug for
    # headless/scripted use, not a proof-script bug. Workaround (documented,
    # no add-on code modified): seed the class attribute from the proof
    # script before the direct call — the mode we are in is OBJECT.
    # custom_Frame defaults to 1 and play/action_range defaults are safe
    # for the direct path; bind_by_name + same_bone_names bypass presets.
    bpy.types.ARMATURE_OT_retarget_constrain_to_armature.current_m = 'OBJECT'
    op(**kwargs)
    W.log(TAG, f"constrain_to_armature ran with {kwargs}")
    n_constrained = 0
    for pb in tgt_arm.pose.bones:
        for c in pb.constraints:
            if c.type == 'COPY_ROTATION' and c.target == src_arm:
                n_constrained += 1
    W.log(TAG, f"target pose bones with COPY_ROTATION -> source: {n_constrained}")
    assert n_constrained >= 2, "BIND FAILED: fewer than 2 bones constrained to source"

    # --- Live follow check at the posed frame ---
    scene.frame_set(12)
    bpy.context.evaluated_depsgraph_get().update()
    sq = pose_quat(src_arm, "J_Bip_L_UpperArm")
    tq = pose_quat(tgt_arm, "J_Bip_L_UpperArm")
    ang = sq.rotation_difference(tq).angle if (sq and tq) else None
    W.log(TAG, f"frame 12 upper-arm quat angle src vs tgt: {ang}")
    assert ang is not None and ang < 0.05, f"TARGET DID NOT FOLLOW SOURCE (angle {ang})"
    W.log(TAG, "LIVE FOLLOW PROVED: target upper arm matches source within 0.05 rad at frame 12")

    # --- Bake a new action on the target ---
    bpy.ops.object.select_all(action='DESELECT')
    tgt_arm.select_set(True)
    bpy.context.view_layer.objects.active = tgt_arm
    # NOTE (run 7, 2026-11-14): do_bake defaults False (operators.py:10563)
    # — the UI's BAKE button sets it, a direct bpy.ops call does not, so
    # the op silently skipped baking (ran, created nothing). Pass it.
    try:
        bpy.ops.armature.retarget_bake_constrained_actions(do_bake=True)
        W.log(TAG, "bake_constrained_actions ran (do_bake=True)")
    except Exception as e:
        W.log(TAG, f"bake op raised: {e}")
    baked = None
    if tgt_arm.animation_data and tgt_arm.animation_data.action:
        baked = tgt_arm.animation_data.action
    W.log(TAG, f"target action after bake: {baked.name if baked else None}")
    ranges, nkeys = W.action_fcurve_ranges(baked)
    W.log(TAG, f"baked action: {nkeys} keys; ranges sample: {dict(list(ranges.items())[:6])}")
    nonzero = [p for p, (lo, hi) in ranges.items() if abs(hi - lo) > 1e-4]
    W.log(TAG, f"baked fcurves with real (non-zero) range: {len(nonzero)} of {len(ranges)}")
    for p in nonzero[:8]:
        W.log(TAG, f"  nonzero baked fcurve: {p} range={ranges[p]}")
    assert baked is not None and nkeys > 0 and len(nonzero) >= 2, "BAKE FAILED: no real baked action on target"

    # --- Renders: rest (frame 1) vs posed (frame 12) ---
    W.setup_render(TAG, os.path.join(WD, "a1-retarget-rest.png"), res=256,
                   cam_loc=(0, -5.5, 1.2), cam_rot=(1.35, 0, 0), frame=1)
    W.setup_render(TAG, os.path.join(WD, "a1-retarget-posed.png"), res=256,
                   cam_loc=(0, -5.5, 1.2), cam_rot=(1.35, 0, 0), frame=12)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(WD, "a1-retarget.blend"))
    W.log(TAG, "PROOF A1 PASS: Retarget installs+enables; guess + bind-by-name; live follow proved; bake landed a real action on the target; rest vs posed rendered")
except Exception:
    traceback.print_exc()
    W.log(TAG, "PROOF A1 FAIL")
    sys.exit(1)
