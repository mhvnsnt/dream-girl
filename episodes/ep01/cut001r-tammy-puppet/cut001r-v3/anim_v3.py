import bpy, math
# CUT 001R v3 — animation: head turn + blink + weight-shift + sway, 96f @24fps.
# Opens cut001r_v3.blend (fixed static scene), adds keyframes, saves, renders
# a 3-frame motion check (f0, f37, f65) for own-eyes verification.
# Konte beats (1-based): A f1 start, B ~f37 weight-shift, C ~f65 head-turn
# (eyes arrive at camera), D f96 post-blink end pose (eyes open, on camera).
# Blender frames are 0-based: konte f -> blender f-1.
bpy.ops.wm.open_mainfile(filepath='/home/hatch/workspace/_cut001r-v3-20261111/cut001r_v3.blend')
scene = bpy.context.scene
arm = bpy.data.objects['CUT_TAMMY_V3']
pb = arm.pose.bones

def rot(bone_name, frame, x_deg=0.0, y_deg=0.0, z_deg=0.0):
    b = pb[bone_name]
    b.rotation_mode = 'XYZ'
    b.rotation_euler = (math.radians(x_deg), math.radians(y_deg), math.radians(z_deg))
    b.keyframe_insert(data_path='rotation_euler', frame=frame)

def loc(bone_name, frame, x=0.0, y=0.0, z=0.0):
    b = pb[bone_name]
    b.location = (x, y, z)
    b.keyframe_insert(data_path='location', frame=frame)

# ---- head turn (P_head local Z = in-plane tilt; verified by axis test) ----
# f0 turned slightly away (+5deg), arrives at camera (0deg) by f64, holds.
rot('P_head', 0,  z_deg=5.0)
rot('P_head', 36, z_deg=3.0)
rot('P_head', 64, z_deg=0.0)
rot('P_head', 95, z_deg=0.0)
# hair lags the head (secondary motion): more tilt, catches up a few frames later.
rot('P_hair_back', 0,  z_deg=8.0)
rot('P_hair_back', 36, z_deg=5.0)
rot('P_hair_back', 70, z_deg=0.0)
rot('P_hair_back', 95, z_deg=0.0)
rot('P_hair_front', 0,  z_deg=6.0)
rot('P_hair_front', 36, z_deg=4.0)
rot('P_hair_front', 68, z_deg=0.0)
rot('P_hair_front', 95, z_deg=0.0)

# ---- weight-shift (beat B, ~f37): hips shift + torso counter-lean, ease back by f64 ----
# pelvis shifts +6px in world X (0.006 units) at f36, back to 0 at f64.
loc('P_pelvis', 0,  x=0.0)
loc('P_pelvis', 36, x=0.006)
loc('P_pelvis', 64, x=0.0)
loc('P_pelvis', 95, x=0.0)
# torso counter-lean (local Z): 0 -> -1.2deg at f36 -> 0 at f64.
rot('P_torso', 0,  z_deg=0.0)
rot('P_torso', 36, z_deg=-1.2)
rot('P_torso', 64, z_deg=0.0)
rot('P_torso', 95, z_deg=0.0)
# gentle sway (breathing): tiny torso roll through the whole cut.
rot('P_torso', 24, z_deg=0.6)
rot('P_torso', 48, z_deg=-0.6)
rot('P_torso', 72, z_deg=0.4)

# ---- blink (eye-swap planes; hide_render keyframes = hard cuts) ----
# d45 open: visible 0-85, hidden 86-92, visible 93-95.
# half: hidden 0-85, visible 86-87 + 91-92, hidden 93-95.
# blink (closed): hidden 0-87, visible 88-90, hidden 91-95.
def vis(obj_name, frame, hide):
    o = bpy.data.objects[obj_name]
    o.hide_render = hide
    o.keyframe_insert(data_path='hide_render', frame=frame)

for f in (0, 86, 93):
    vis('PL_head', f, False if f != 86 else True)
vis('PL_head', 93, False)
for f, h in ((0, True), (86, False), (88, True), (91, False), (93, True)):
    vis('PL_head_half', f, h)
for f, h in ((0, True), (88, False), (91, True)):
    vis('PL_head_blink', f, h)

bpy.ops.wm.save_as_mainfile(filepath='/home/hatch/workspace/_cut001r-v3-20261111/cut001r_v3.blend')
print('animation keyframed + saved')

# motion check: render f0, f36 (beat B), f64 (beat C), f88 (blink closed), f95 (end)
for f, tag in ((0, 'f000'), (36, 'f036'), (64, 'f064'), (88, 'f088'), (95, 'f095')):
    scene.frame_set(f)
    scene.render.filepath = '/home/hatch/workspace/_cut001r-v3-20261111/anim_check_%s.png' % tag
    bpy.ops.render.render(write_still=True)
    print('rendered', tag)
print('DONE')
