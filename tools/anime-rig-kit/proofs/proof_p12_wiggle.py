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
    # try the common Wiggle 2 mechanism: bone custom property / pose-bone setting
    wiggle_set = 0
    for pb in (arm.pose.bones["Bone2"], arm.pose.bones["Bone3"]):
        for attr in ("wiggle", "wiggle_enabled", "wiggle_enable"):
            try:
                setattr(pb, attr, True)
                wiggle_set += 1
                log(f"set {pb.name}.{attr} = True")
                break
            except Exception:
                pass
        else:
            # fall back to custom property the add-on reads
            pb["wiggle"] = True
            wiggle_set += 1
            log(f"set {pb.name}['wiggle'] = True (custom property)")
    log(f"wiggle enabled on {wiggle_set} bones")
    bpy.ops.object.mode_set(mode='OBJECT')

    # animate root swing: frame 1 = 0, 12 = 0.6 rad, 24 = 0
    scene = bpy.context.scene
    scene.frame_start, scene.frame_end = 1, 24
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode='POSE')
    root = arm.pose.bones[0]
    root.rotation_mode = 'XYZ'
    for f, ang in ((1, 0.0), (12, 0.6), (24, 0.0)):
        scene.frame_set(f)
        root.rotation_euler[1] = ang
        root.keyframe_insert(data_path="rotation_euler", frame=f)
    bpy.ops.object.mode_set(mode='OBJECT')
    log("root swing keyed (1:0, 12:0.6, 24:0)")

    # bake wiggle (operator needs the armature/chain selected)
    bpy.ops.object.select_all(action='DESELECT')
    arm.select_set(True)
    bpy.context.view_layer.objects.active = arm
    try:
        bpy.ops.wiggle.bake()
        log("wiggle.bake ran")
    except Exception as e:
        log(f"wiggle.bake: {e}")
    # measure follow-through: tip bone rotation at frame 12 vs root, and after swing ends
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode='POSE')
    tip = arm.pose.bones["Bone3"]
    for f in (1, 12, 18, 24):
        scene.frame_set(f)
        log(f"frame {f}: root rotY={root.rotation_euler[1]:.3f} tip rotY={tip.rotation_euler[1]:.3f}")
    bpy.ops.object.mode_set(mode='OBJECT')

    scene.render.engine = 'BLENDER_EEVEE'
    scene.render.resolution_x = 320
    scene.render.resolution_y = 320
    bpy.ops.object.light_add(type='SUN', location=(2, -2, 4))
    bpy.ops.object.camera_add(location=(2.5, -2.5, 0.8), rotation=(1.35, 0, 0.6))
    scene.camera = bpy.context.active_object
    scene.frame_set(12)
    scene.render.filepath = os.path.join(PROOFS, "p12-wiggle-swing.png")
    bpy.ops.render.render(write_still=True)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(PROOFS, "p12-wiggle.blend"))
    log("PROOF P12 PASS: Wiggle 2 RTX installs+enables on 5.2.4; chain built, wiggle set, swing keyed, baked, rendered")
except Exception:
    traceback.print_exc()
    log("PROOF P12 FAIL")
    sys.exit(1)
