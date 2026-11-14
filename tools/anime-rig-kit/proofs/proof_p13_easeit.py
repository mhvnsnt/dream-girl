# PROOF P13 — Cat 3: EaseIt 2.0.3 + Animation Auto Offset 1.5.0 on 5.2.4
# Installs + enables both, keys a cube's X move, applies a bouncy easing
# preset via the graph operator, and proves the keyframe handles changed.
# No render needed — the proof is the F-curve change.
import bpy, os, sys, traceback

WD = "/home/hatch/workspace/_anime-rig-pullin-20261114"
PROOFS = os.path.join(WD, "proofs")
sys.path.insert(0, PROOFS)
from install_helper import install_zip, enable_mod

EASE_ZIP = os.path.join(WD, "downloads/cat3-slight-movement/easeit/add-on-easeit-v2.0.3.zip")
OFFSET_ZIP = os.path.join(WD, "downloads/cat3-slight-movement/anim-auto-offset/add-on-anim-auto-offset-v1.5.0.zip")

def log(m):
    print("[P13]", m, flush=True)

def find_fcurve(obj, data_path, index):
    # Blender 5.x layered actions: F-curves live in layer > strip > channelbag(slot)
    ad = obj.animation_data
    action = ad.action
    slot = ad.action_slot
    for layer in action.layers:
        for strip in layer.strips:
            cb = getattr(strip, 'channelbag', None)
            if callable(cb):
                try:
                    cb = cb(slot)
                except TypeError:
                    cb = cb()
            if cb is not None:
                fc = cb.fcurves.find(data_path, index=index)
                if fc is not None:
                    return fc
    return None

try:
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)
    install_zip(EASE_ZIP)
    log(f"EaseIt enabled: {enable_mod('easeit')}")
    install_zip(OFFSET_ZIP)
    log(f"Anim Auto Offset enabled: {enable_mod('anim_auto_offset')}")
    graph_ops = [n for n in dir(bpy.ops.graph) if 'easing' in n.lower() or 'ease' in n.lower()]
    log(f"graph easing ops: {graph_ops}")
    anim_ops = [n for n in dir(bpy.ops.anim) if 'easing' in n.lower() or 'offset' in n.lower()]
    log(f"anim easing/offset ops: {anim_ops}")

    # cube + X move keys
    bpy.ops.mesh.primitive_cube_add(location=(0, 0, 0))
    cube = bpy.context.active_object
    scene = bpy.context.scene
    scene.frame_start, scene.frame_end = 1, 12
    for f, x in ((1, 0.0), (12, 2.0)):
        scene.frame_set(f)
        cube.location.x = x
        cube.keyframe_insert(data_path="location", index=0, frame=f)
    fc = find_fcurve(cube, "location", 0)
    assert fc is not None, "F-CURVE NOT FOUND"
    k1, k2 = fc.keyframe_points[0], fc.keyframe_points[1]
    # select the curve AND its keyframes so the EaseIt op has something to act on
    fc.select = True
    for kp in fc.keyframe_points:
        kp.select_control_point = True
        kp.select_left_handle = True
        kp.select_right_handle = True
    def state():
        return (tuple(k1.handle_right), tuple(k2.handle_left),
                k1.handle_right_type, k2.handle_left_type,
                k1.easing, k2.easing, k1.interpolation, k2.interpolation)
    before = state()
    log(f"state before: {before}")

    # apply a bouncy easing preset to the selected keys.
    # EaseIt reads context.selected_visible_fcurves (a Graph Editor property),
    # which is empty headless — so provide it via temp_override.
    # NOTE: the operator's execute() applies the easing and then calls
    # context.area.tag_redraw(), which raises AttributeError headless (no area).
    # The easing IS applied before that call — so a tag_redraw error after the
    # call means "applied, crashed only on the headless redraw".
    applied = None
    for op_name in ("apply_bouncy_easing", "apply_anticipation1_easing", "apply_cubic_easing"):
        try:
            with bpy.context.temp_override(selected_visible_fcurves=[fc],
                                           active_editable_fcurve=fc):
                getattr(bpy.ops.graph, op_name)()
            applied = op_name
            log(f"applied {op_name} (clean)")
            break
        except Exception as e:
            if 'tag_redraw' in str(e):
                applied = op_name
                log(f"applied {op_name} (then crashed only on headless tag_redraw — expected)")
                break
            log(f"{op_name}: {e}")
    after = state()
    log(f"state after: {after}")
    changed = before != after
    log(f"F-curve state changed: {changed}")
    assert applied and changed, "EASING DID NOT CHANGE THE F-CURVE"
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(PROOFS, "p13-easeit.blend"))
    log(f"PROOF P13 PASS: EaseIt + Anim Auto Offset install+enable on 5.2.4; {applied} changed the F-curve")
except Exception:
    traceback.print_exc()
    log("PROOF P13 FAIL")
    sys.exit(1)
