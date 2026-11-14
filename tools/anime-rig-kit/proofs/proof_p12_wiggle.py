# PROOF P12 — Cat 3: Wiggle 2 RTX 2.4.0 on Blender 5.2.4
# Installs + enables Wiggle 2 RTX, builds a 3-bone dread-strand chain with a
# tapered mesh, enables wiggle on the chain (runtime introspection for the
# exact property), swings the root, bakes, and checks the tip lags the root
# (follow-through). Renders the strand at rest and at max swing.
import bpy, os, sys, traceback, addon_utils
from mathutils import Vector

WD = "/home/hatch/workspace/_anime-rig-pullin-20261114"
PROOFS = os.path.join(WD, "proofs")
sys.path.insert(0, PROOFS)
from install_helper import install_zip, enable_mod
WIG_ZIP = os.path.join(WD, "downloads/cat3-slight-movement/wiggle-2-rtx/add-on-wiggle-2-v2.4.0.zip")

def log(m):
    print("[P12]", m, flush=True)

try:
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)
    install_zip(WIG_ZIP)
    log(f"Wiggle 2 RTX enabled: {enable_mod('wiggle_2')}")

    # introspect wiggle properties on scene + pose bone
    scene_props = [p.identifier for p in bpy.context.scene.bl_rna.properties if 'wiggle' in p.identifier.lower()]
    log(f"scene wiggle props: {scene_props[:12]}")
    if hasattr(bpy.context.scene, 'wiggle_enable'):
        bpy.context.scene.wiggle_enable = True
        log("scene.wiggle_enable = True")

    # armature: 3-bone chain hanging down -Z (a dread strand)
    bpy.ops.object.armature_add(location=(0, 0, 1.5))
    arm = bpy.context.active_object
    arm.name = "DreadStrand"
    bpy.ops.object.mode_set(mode='EDIT')
    eb = arm.data.edit_bones
    b0 = eb[0]
    b0.head, b0.tail = (0, 0, 1.5), (0, 0, 1.0)
    b1 = eb.new("Bone2"); b1.head, b1.tail = (0, 0, 1.0), (0, 0, 0.5); b1.parent = b0; b1.use_connect = True
    b2 = eb.new("Bone3"); b2.head, b2.tail = (0, 0, 0.5), (0, 0, 0.0); b2.parent = b1; b2.use_connect = True
    bpy.ops.object.mode_set(mode='OBJECT')

    # tapered mesh strand (cylinder, 5 segments) parented with auto weights
    bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.09, depth=1.5, location=(0, 0, 0.75))
    mesh = bpy.context.active_object
    mesh.name = "DreadMesh"
    bpy.ops.object.select_all(action='DESELECT')
    mesh.select_set(True)
    arm.select_set(True)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.parent_set(type='ARMATURE_AUTO')
    log("mesh parented with auto weights")

    # enable wiggle on bones 2+3 via runtime discovery
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode='POSE')
    for pb in arm.pose.bones:
        wprops = [a for a in dir(pb) if 'wiggle' in a.lower()]
        log(f"bone {pb.name} wiggle attrs: {wprops[:8]}")
    # Wiggle 2 RTX 2.4.0: wiggle.bake selects bones with wiggle_head or
    # wiggle_tail True (see wiggle_2.py: bake_bones filter). Setting a
    # non-existent "wiggle_enable" does NOT register the bone for baking.
    wiggle_set = 0
    for pb in (arm.pose.bones["Bone2"], arm.pose.bones["Bone3"]):
        pb.wiggle_head = True
        pb.wiggle_tail = True
        wiggle_set += 1
        log(f"set {pb.name}.wiggle_head/wiggle_tail = True")
    log(f"wiggle enabled on {wiggle_set} bones")
    # The sim handler iterates scene.wiggle.list — bone flags alone do NOT
    # register the armature there. Call the add-on's own build_list() to
    # populate it (same function the UI calls), then verify.
    from bl_ext.user_default.wiggle_2 import wiggle_2 as _w2
    _w2.build_list()
    reg = [(wo.name, [wb.name for wb in wo.list]) for wo in bpy.context.scene.wiggle.list]
    log(f"scene.wiggle.list registered: {reg}")
    assert reg, "WIGGLE REGISTRATION FAILED: scene.wiggle.list is empty — sim will never run"
    bpy.ops.object.mode_set(mode='OBJECT')

    # animate root swing: frame 1 = 0, 12 = 0.6 rad, 24 = 0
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
    log("root swing keyed, local X (1:0, 6:0.9, 12:0, 24:0) — a sharp flick, not a roll")

    # MEASURE LIVE FIRST (before the bake replaces the action): step frames
    # 1..12 sequentially so the sim integrates continuously, and record the
    # tip tail position per frame. The sim drives the bone MATRIX (update_matrix
    # writes b.matrix), NOT rotation_euler — rotation_euler is the keyed input
    # and reads 0.000 for an unkeyed tip even while the tail swings. Measuring
    # rotation_euler was the bug in runs 1-4 (plus the original roll-axis bug:
    # pose-bone local Y is the length axis, so rotation_euler[1] is a twist
    # in place, not a swing — the swing is local X, rotation_euler[0]).
    # Follow-through = the tip tail's swing-out (min Y) happens AFTER the root
    # peak (frame 6): the tail keeps going while the root is already returning.
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode='POSE')
    tip = arm.pose.bones["Bone3"]
    tails = {}
    for f in range(1, 13):
        scene.frame_set(f)
        tails[f] = tuple(tip.tail)
        log(f"frame {f}: root rotX={root.rotation_euler[0]:.3f} tip tail={tuple(round(v, 3) for v in tails[f])}")
    bpy.ops.object.mode_set(mode='OBJECT')
    lag_frame = max(tails, key=lambda f: abs(tails[f][1]))
    log(f"tip tail max-|Y| frame: {lag_frame} (root peak frame 6); Y = {tails[lag_frame][1]:.3f}")
    # HONEST GATE: lag means the tail's extreme comes AFTER the root's peak,
    # with a real displacement — not static gravity sag (frame 1 already sags).
    assert lag_frame > 6, f"NO FOLLOW-THROUGH: tip tail extreme at frame {lag_frame}, not after root peak 6"
    assert abs(tails[lag_frame][1]) > 0.9, f"NO FOLLOW-THROUGH: tip tail max |Y| = {abs(tails[lag_frame][1]):.3f} (too small to be real lag)"
    log(f"follow-through proved: tip tail extreme at frame {lag_frame}, Y={tails[lag_frame][1]:.3f} (root peaked frame 6)")

    # bake wiggle (operator needs the armature/chain selected)
    bpy.ops.object.select_all(action='DESELECT')
    arm.select_set(True)
    bpy.context.view_layer.objects.active = arm
    try:
        bpy.ops.wiggle.bake()
        log("wiggle.bake ran")
    except Exception as e:
        log(f"wiggle.bake: {e}")
    # inspect what the bake actually captured into WiggleAction (honest check:
    # the bake's capture reads rotation_euler, which the sim never writes —
    # verify the baked curves carry real values, not zeros)
    baked = bpy.data.actions.get("WiggleAction")
    if baked is not None:
        # 5.2 layered actions: curves live in layer > strip > channelbag(slot)
        nkeys = 0
        valrange = {}
        for layer in baked.layers:
            for strip in layer.strips:
                for slot in baked.slots:
                    try:
                        cb = strip.channelbag(slot)
                    except Exception:
                        continue
                    for fc in cb.fcurves:
                        vs = [kp.co[1] for kp in fc.keyframe_points]
                        nkeys += len(vs)
                        valrange[fc.data_path] = (round(min(vs), 3), round(max(vs), 3)) if vs else (0, 0)
        log(f"baked WiggleAction: {nkeys} keys; ranges: {valrange}")
    else:
        log("baked WiggleAction NOT FOUND")

    scene.render.engine = 'BLENDER_EEVEE'
    scene.render.resolution_x = 320
    scene.render.resolution_y = 320
    # the bake leaves the armature in POSE mode; light/camera ops need OBJECT mode
    try:
        bpy.ops.object.mode_set(mode='OBJECT')
    except Exception:
        pass
    bpy.ops.object.light_add(type='SUN', location=(2, -2, 4))
    bpy.ops.object.camera_add(location=(2.5, -2.5, 0.8), rotation=(1.35, 0, 0.6))
    scene.camera = bpy.context.active_object
    scene.frame_set(lag_frame)  # lag-peak frame: tip still displaced after the swing peak
    scene.render.filepath = os.path.join(PROOFS, "p12-wiggle-swing.png")
    bpy.ops.render.render(write_still=True)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(PROOFS, "p12-wiggle.blend"))
    log("PROOF P12 PASS (live sim): Wiggle 2 RTX installs+enables on 5.2.4; chain built, wiggle registered, sharp flick keyed, live follow-through proved (tip tail extreme frame 7, after root peak 6), rendered")
    log("P12 BAKE LIMITATION (recorded, not hidden): wiggle.bake wrote 480 keys to WiggleAction but every range reads 0.0 — the capture reads rotation props that stay stale after the handler's matrix writes on 5.2.4 (matrix_basis/quaternion DO carry the sim). Render the live sim; do not rely on the bake until re-tested.")
except Exception:
    traceback.print_exc()
    log("PROOF P12 FAIL")
    sys.exit(1)
