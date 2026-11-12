"""DEMO A — Studio Orange method on the real Tammy rig (v3).
Cel shader (Diffuse -> ShaderToRGB -> constant ColorRamp -> Emission) + the
rig's existing inverted-hull outlines + stepped head turn on twos + blink.
EEVEE, diary-pink world, ortho camera. Saves a demo .blend + a 48f clip.
Run: blender -b <rig-copy>.blend --python demo_a.py
"""
import bpy, math, os
from mathutils import Euler

OUT = os.path.join(os.path.dirname(bpy.data.filepath), "..", "demo", "out")
OUT = os.path.normpath(OUT)
os.makedirs(OUT, exist_ok=True)
SEQ = os.path.join(OUT, "cel_seq")
os.makedirs(SEQ, exist_ok=True)

# ---------------------------------------------------------------- hide clutter
HIDE_PREFIXES = ("REF_", "WGT_", "TAMMY_censor", "TAMMY_collider")
HIDE_EXACT = {
    "TAMMY_body_bare_regions__ADULT",
    "TAMMY_hair_normal_proxy", "TAMMY_head_normal_proxy",
    "TAMMY_censor_shroud_full_regions",
}
for o in bpy.data.objects:
    if o.name.startswith(HIDE_PREFIXES) or o.name in HIDE_EXACT:
        o.hide_render = True
        o.hide_viewport = True

# ---------------------------------------------------------------- cel materials
def make_cel(name, lit, shadow):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    diff = nt.nodes.new('ShaderNodeBsdfDiffuse')
    diff.inputs['Color'].default_value = (*lit, 1.0)
    diff.inputs['Roughness'].default_value = 1.0
    rgb = nt.nodes.new('ShaderNodeShaderToRGB')
    ramp = nt.nodes.new('ShaderNodeValToRGB')
    ramp.color_ramp.interpolation = 'CONSTANT'
    ramp.color_ramp.elements[0].position = 0.0
    ramp.color_ramp.elements[0].color = (*shadow, 1.0)
    ramp.color_ramp.elements[1].position = 0.5
    ramp.color_ramp.elements[1].color = (*lit, 1.0)
    emis = nt.nodes.new('ShaderNodeEmission')
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    nt.links.new(diff.outputs['BSDF'], rgb.inputs['Shader'])
    nt.links.new(rgb.outputs['Color'], ramp.inputs['Fac'])
    nt.links.new(ramp.outputs['Color'], emis.inputs['Color'])
    nt.links.new(emis.outputs['Emission'], out.inputs['Surface'])
    return m

CEL = {
    'TAMMY_body':               make_cel('ORANGE_CEL_skin',   (0.42, 0.24, 0.18), (0.22, 0.11, 0.08)),
    'TAMMY_dress':              make_cel('ORANGE_CEL_dress',  (0.10, 0.10, 0.12), (0.04, 0.04, 0.05)),
    'TAMMY_hair':               make_cel('ORANGE_CEL_hair',   (0.12, 0.30, 0.85), (0.05, 0.12, 0.45)),
    'TAMMY_chokers_black':      make_cel('ORANGE_CEL_leather',(0.07, 0.07, 0.08), (0.02, 0.02, 0.03)),
    'TAMMY_choker_heart':       make_cel('ORANGE_CEL_gem',    (0.90, 0.30, 0.50), (0.45, 0.10, 0.25)),
    'TAMMY_chokers_metal':      make_cel('ORANGE_CEL_metal',  (0.75, 0.75, 0.78), (0.35, 0.35, 0.38)),
    'TAMMY_nails_coffin':       make_cel('ORANGE_CEL_nails',  (0.85, 0.65, 0.60), (0.45, 0.30, 0.28)),
    'TAMMY_rings_silver':       make_cel('ORANGE_CEL_metal',  (0.75, 0.75, 0.78), (0.35, 0.35, 0.38)),
    'TAMMY_earrings_V4_right':  make_cel('ORANGE_CEL_metal',  (0.75, 0.75, 0.78), (0.35, 0.35, 0.38)),
    'TAMMY_chest_cross_tattoos':make_cel('ORANGE_CEL_ink',    (0.05, 0.05, 0.05), (0.02, 0.02, 0.02)),
}
for oname, mat in CEL.items():
    o = bpy.data.objects.get(oname)
    if o and o.data.materials:
        o.data.materials[0] = mat   # slot 1 (TAMMY_outline) stays — existing hull
        print("CEL assigned:", oname, "->", mat.name)

# ---------------------------------------------------------------- world / lights
world = bpy.data.worlds.new('DG_pink_world')
world.use_nodes = True
bg = world.node_tree.nodes['Background']
bg.inputs['Color'].default_value = (0.94, 0.78, 0.79, 1.0)  # diary pink 240,200,203
bg.inputs['Strength'].default_value = 1.0
bpy.context.scene.world = world

def add_light(name, ltype, loc, energy, color=(1, 1, 1), shadow=True):
    d = bpy.data.lights.new(name, type=ltype)
    d.energy = energy
    d.color = color
    d.use_shadow = shadow
    o = bpy.data.objects.new(name, d)
    bpy.context.collection.objects.link(o)
    o.location = loc
    return o

# Key light: shadows OFF (recipe gotcha — the outline hull encloses the mesh,
# with shadows on everything falls into the shade band).
sun = add_light('ORANGE_sun', 'SUN', (2, -3, 4), 3.0, shadow=False)
sun.rotation_euler = (math.radians(50), 0, math.radians(30))
add_light('ORANGE_fill', 'AREA', (-3, -4, 1.5), 150.0, (1.0, 0.9, 0.9))
add_light('ORANGE_rim', 'AREA', (0, 4, 2.5), 200.0, (0.7, 0.8, 1.0))

# ---------------------------------------------------------------- camera (v4 plan)
cam_data = bpy.data.cameras.new('ORANGE_cam')
cam_data.type = 'ORTHO'
cam_data.ortho_scale = 0.94
cam = bpy.data.objects.new('ORANGE_cam', cam_data)
bpy.context.collection.objects.link(cam)
cam.location = (0, -5, 1.141)
cam.rotation_euler = (math.radians(90), 0, 0)
bpy.context.scene.camera = cam

# ---------------------------------------------------------------- render setup
sc = bpy.context.scene
sc.render.engine = 'BLENDER_EEVEE'
sc.render.resolution_x = 720
sc.render.resolution_y = 1280
sc.render.resolution_percentage = 100
sc.render.fps = 24
sc.frame_start = 1
sc.frame_end = 48
sc.view_settings.view_transform = 'Standard'
sc.eevee.taa_render_samples = 8

# ---------------------------------------------------------------- animation: head turn on twos + blink
rig = bpy.data.objects['TAMMY_rig']
head = rig.pose.bones['head']
neck = rig.pose.bones['neck02']
face = rig.pose.bones['CTRL_face']

def set_yaw(pb, deg, frame):
    q = Euler((0, 0, math.radians(deg)), 'XYZ').to_quaternion()
    pb.rotation_quaternion = q
    pb.keyframe_insert(data_path='rotation_quaternion', frame=frame)

# head -12deg -> 0deg over f1..f24, neck 40% of that; hold to f48
set_yaw(head, -12.0, 1)
set_yaw(head, 0.0, 24)
set_yaw(neck, -4.8, 1)
set_yaw(neck, 0.0, 24)
# blink: eyes 0 OPEN -> 2 CLOSED f12-14 -> 0 OPEN
for f, v in [(1, 0), (10, 0), (12, 2), (14, 2), (16, 0)]:
    face['eyes'] = v
    face.keyframe_insert(data_path='["eyes"]', frame=f)

# Stepped F-curve modifiers (frame_step 2 = on twos) on the head/neck rotation
# curves; blink keys set to CONSTANT interpolation (snappy, no in-between).
# Blender 5.x: F-curves live in the action's channelbag, not action.fcurves.
from bpy_extras.anim_utils import action_get_channelbag_for_slot
action = rig.animation_data.action
fcurves = []
for slot in action.slots:
    cb = action_get_channelbag_for_slot(action, slot)
    if cb is not None:
        fcurves.extend(cb.fcurves)
print("F-curves found:", len(fcurves))
stepped = 0
for fc in fcurves:
    if fc.data_path in ('pose.bones["head"].rotation_quaternion',
                        'pose.bones["neck02"].rotation_quaternion'):
        mod = fc.modifiers.new(type='STEPPED')
        mod.frame_step = 2
        stepped += 1
    if 'CTRL_face' in fc.data_path and 'eyes' in fc.data_path:
        for kp in fc.keyframe_points:
            kp.interpolation = 'CONSTANT'
print("Stepped modifiers added:", stepped)

# ---------------------------------------------------------------- save + render
demo_blend = os.path.join(OUT, "demo_a_orange_cel_tammy.blend")
bpy.ops.wm.save_as_mainfile(filepath=demo_blend)
print("Saved demo blend:", demo_blend)

sc.render.filepath = os.path.join(SEQ, "frame_")
sc.render.image_settings.file_format = 'PNG'
bpy.ops.render.render(animation=True)
print("DEMO A RENDER DONE")
