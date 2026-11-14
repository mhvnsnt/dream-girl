# DG Arc System demo — Tammy rig, movement clip (NOT a still).
# Arc method, wired up on a Dream Girl character:
#   * EL4CTEO toon_setup (real pulled-in tool) on body/dress/hair
#   * DG_Threshold vertex-color layer (face 0.35 / default 0.5 / hair 0.7)
#   * head/hair normal proxies via Data Transfer IF present in the file
#   * REMOVED EXTRAPOLATION: head turn + blink keyed on EVERY frame,
#     CONSTANT interpolation — no computer-invented poses
#   * BROKEN-RHYTHM action beat (companion-video study): hold -> slow turn
#     (twos) -> SNAP (ones) -> IMPACT HOLD on the turned pose -> return.
#     The snap + hold is the glitch in the cadence that makes the hit land.
#   * 3D CAMERA CUTAWAY (Arc): front 3/4 for f1-32, orbit to a side
#     close-up for f33-48. Camera keys are LINEAR (a deliberate smooth
#     camera move, not character-pose interpolation — the distinction matters).
# Renders 48f EEVEE 960x540 PNG sequence; ffmpeg assembles the mp4.
import bpy, os, sys, math, importlib.util
try:
    sys.stdout.reconfigure(line_buffering=True)  # keep DG-ARC log lines in order
except Exception:
    pass

RIG = "/home/hatch/workspace/_studio-orange-20261112/rig/tammy_rig_v3.blend"
OUT = "/home/hatch/workspace/_industry-pullin-20261112/demo"
TOON_SETUP = "/home/hatch/workspace/_industry-pullin-20261112/pull/blender-skills/skills/blender-stylized-npr/scripts/toon_setup.py"
FRAMES = 48
FPS = 24

bpy.ops.wm.open_mainfile(filepath=RIG)
scene = bpy.context.scene
scene.render.fps = FPS
scene.frame_start = 1
scene.frame_end = FRAMES
scene.render.resolution_x = 960
scene.render.resolution_y = 540
scene.render.resolution_percentage = 100
scene.render.engine = "BLENDER_EEVEE"
scene.render.filepath = os.path.join(OUT, "arc_frames", "frame_")
os.makedirs(os.path.join(OUT, "arc_frames"), exist_ok=True)
print("DG-ARC: opened rig, objects:", [o.name for o in bpy.data.objects][:12])

# ---------- toon_setup (real tool) on the three meshes ----------
try:
    spec = importlib.util.spec_from_file_location("toon_setup", TOON_SETUP)
    ts = importlib.util.module_from_spec(spec); spec.loader.exec_module(ts)
    print("DG-ARC: toon_setup.run ->",
          ts.run(objects=["TAMMY_body", "TAMMY_dress", "TAMMY_hair"],
                 bands=2, rim=0.4, outline=0.004))
except Exception as e:
    print("DG-ARC: toon_setup FAILED (%r) — continuing with existing materials" % e)

# ---------- DG_Threshold vertex-color layer ----------
def threshold_layer(obj_name, default, face_value=None):
    ob = bpy.data.objects.get(obj_name)
    if ob is None or ob.type != 'MESH':
        print("DG-ARC: threshold skip, no mesh", obj_name); return
    me = ob.data
    ca = me.color_attributes.get("DG_Threshold")
    if ca is None:
        ca = me.color_attributes.new(name="DG_Threshold", type='FLOAT_COLOR', domain='POINT')
    n = len(me.vertices)
    vals = [default] * n
    if face_value is not None:
        vg = ob.vertex_groups.get("head")
        if vg is not None:
            cnt = 0
            for v in me.vertices:
                try:
                    w = vg.weight(v.index)
                except RuntimeError:
                    w = 0.0
                if w > 0.5:
                    vals[v.index] = face_value; cnt += 1
            print("DG-ARC: face verts via 'head' group on %s: %d/%d" % (obj_name, cnt, n))
        else:
            print("DG-ARC: no 'head' vertex group on %s — face threshold NOT painted (artist step, logged)" % obj_name)
    for i, v in enumerate(vals):
        ca.data[i].color = (v, v, v, 1.0)
    print("DG-ARC: DG_Threshold on %s default=%.2f face=%s" % (obj_name, default, face_value))

threshold_layer("TAMMY_body", 0.5, face_value=0.35)
threshold_layer("TAMMY_dress", 0.5)
threshold_layer("TAMMY_hair", 0.7)

# ---------- handcrafted normals via proxy (Data Transfer) if proxies exist ----------
proxies = [o for o in bpy.data.objects if "proxy" in o.name.lower() or "normal" in o.name.lower()]
print("DG-ARC: normal proxies found:", [o.name for o in proxies])
for target_name in ("TAMMY_body", "TAMMY_hair"):
    tgt = bpy.data.objects.get(target_name)
    if tgt is None:
        continue
    # The head is part of TAMMY_body, so its proxy is the HEAD proxy.
    want = "head" if target_name == "TAMMY_body" else "hair"
    src = None
    for p in proxies:
        if want in p.name.lower():
            src = p; break
    if src is None:
        print("DG-ARC: no normal proxy for %s — handcrafted-normals step SKIPPED (logged, not faked)" % target_name)
        continue
    mod = tgt.modifiers.new("DG_NormalProxy", 'DATA_TRANSFER')
    mod.object = src
    mod.use_loop_data = True
    mod.data_types_loops = {'CUSTOM_NORMAL'}
    mod.loop_mapping = 'NEAREST_POLYNOR'
    bpy.context.view_layer.objects.active = tgt
    try:
        bpy.ops.object.modifier_apply(modifier=mod.name)
        print("DG-ARC: applied normal proxy %s -> %s" % (src.name, target_name))
    except Exception as e:
        print("DG-ARC: normal proxy apply FAILED (%r)" % e)

# ---------- world / lights / camera (rig ships with NONE) ----------
world = bpy.data.worlds.new("DG_Pink")
world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = (1.0, 0.82, 0.88, 1.0)  # pastel pink (DG intro anchor)
world.node_tree.nodes["Background"].inputs[1].default_value = 1.0
scene.world = world
# key sun (toon_setup may have added one already — reuse if present)
sun = bpy.data.objects.get("Sun")
if sun is None:
    bpy.ops.object.light_add(type='SUN', location=(2, -3, 4))
    sun = bpy.context.object
    sun.data.energy = 3.0
    sun.rotation_euler = (math.radians(50), 0, math.radians(30))
fill = bpy.data.objects.get("DG_Fill")
if fill is None:
    bpy.ops.object.light_add(type='AREA', location=(-2, -2, 1.5))
    fill = bpy.context.object
    fill.name = "DG_Fill"
    fill.data.energy = 120.0
    fill.data.shape = 'DISK'
    fill.rotation_euler = (math.radians(80), 0, math.radians(-30))

# camera + look-at empty at head height
bpy.ops.object.empty_add(location=(0, 0, 1.45))
look = bpy.context.object; look.name = "DG_Look"
bpy.ops.object.camera_add(location=(0, -2.5, 1.55))
cam = bpy.context.object; cam.name = "DG_Cam"
cam.data.lens = 50
con = cam.constraints.new('TRACK_TO')
con.target = look
con.track_axis = 'TRACK_NEGATIVE_Z'
con.up_axis = 'UP_Y'
scene.camera = cam
print("DG-ARC: camera DG_Cam + look DG_Look created")

# ---------- animation: head turn + blink, EVERY frame keyed, CONSTANT ----------
rig = bpy.data.objects.get("TAMMY_rig")
assert rig is not None, "TAMMY_rig not found"
pb_head = rig.pose.bones.get("head")
pb_neck = rig.pose.bones.get("neck02")
pb_face = rig.pose.bones.get("CTRL_face")
assert pb_head and pb_neck and pb_face, "head/neck02/CTRL_face bones missing"

def set_constant(fcurves):
    for fc in fcurves:
        for kp in fc.keyframe_points:
            kp.interpolation = 'CONSTANT'

# Timing map (BROKEN RHYTHM — 3-hit action beat on a head turn):
#   f1-12  HOLD center (anticipation, twos feel — no new pose)
#   f13-20 slow turn right (twos: new pose every 2nd frame is still keyed
#           every frame, CONSTANT holds carry the in-between frames)
#   f21-24 SNAP to full turn (ones: pose changes every frame)
#   f25-36 IMPACT HOLD on the turned pose (the glitch — expected motion stops)
#   f37-48 return to center (ones, then settle)
# Blink: eyes 0->1->2->1->0 across f20-24 (the snap frames).
def head_yaw(f):
    if f <= 12: return 0.0
    if f <= 20: return -0.12 * (f - 12) / 8.0          # slow: 0 -> -0.12
    if f <= 24: return -0.12 - 0.21 * (f - 20) / 4.0   # snap: -0.12 -> -0.33
    if f <= 36: return -0.33                            # impact hold
    return -0.33 * (48 - f) / 12.0                      # return

def eyes_val(f):
    return {20: 0, 21: 1, 22: 2, 23: 1}.get(f, 0)

for f in range(1, FRAMES + 1):
    scene.frame_set(f)
    yaw = head_yaw(f)
    pb_head.rotation_mode = 'XYZ'
    pb_neck.rotation_mode = 'XYZ'
    pb_head.rotation_euler.z = yaw * 0.6
    pb_neck.rotation_euler.z = yaw * 0.4
    pb_head.keyframe_insert(data_path="rotation_euler", index=2, frame=f)
    pb_neck.keyframe_insert(data_path="rotation_euler", index=2, frame=f)
    pb_face["eyes"] = eyes_val(f)
    pb_face["mouth"] = 0
    pb_face["brows"] = 0
    pb_face.keyframe_insert(data_path='["eyes"]', frame=f)
    pb_face.keyframe_insert(data_path='["mouth"]', frame=f)
    pb_face.keyframe_insert(data_path='["brows"]', frame=f)
    # camera: front 3/4 f1-32, orbit to side close-up f33-48 (LINEAR = deliberate)
    if f <= 32:
        cam.location = (0, -2.5, 1.55)
    else:
        t = (f - 32) / 16.0
        cam.location = (1.8 * t, -2.5 + 1.3 * t, 1.55 + 0.05 * t)
    cam.keyframe_insert(data_path="location", frame=f)
# force interpolation modes — Blender 5.2 uses LAYERED actions:
# action.fcurves no longer exists; fcurves live in
# action.layers[].strips[].channelbag.fcurves.
def iter_fcurves(action):
    if action is None:
        return
    try:
        fc = action.fcurves
    except AttributeError:
        fc = None
    if fc:
        yield from fc
        return
    for layer in getattr(action, 'layers', []):
        for strip in getattr(layer, 'strips', []):
            cb = getattr(strip, 'channelbag', None)
            if callable(cb):
                # Blender 5.2: strip.channelbag can be a method, not a property
                try:
                    cb = cb()
                except Exception:
                    cb = None
            if cb is not None and hasattr(cb, 'fcurves'):
                yield from cb.fcurves

if rig.animation_data and rig.animation_data.action:
    for fc in iter_fcurves(rig.animation_data.action):
        if 'rotation_euler' in fc.data_path or 'eyes' in fc.data_path or 'mouth' in fc.data_path or 'brows' in fc.data_path:
            set_constant([fc])
if cam.animation_data and cam.animation_data.action:
    for fc in iter_fcurves(cam.animation_data.action):
        for kp in fc.keyframe_points:
            kp.interpolation = 'LINEAR'
print("DG-ARC: keyed 48f — head turn 60/40, blink f20-24, camera cutaway f33-48")

# ---------- render ----------
bpy.ops.render.render(animation=True)
print("DG-ARC: frames rendered to", os.path.join(OUT, "arc_frames"))
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "dg_arc_tammy_demo.blend"))
print("DG-ARC done.")
