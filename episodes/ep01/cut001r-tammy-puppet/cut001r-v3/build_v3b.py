#!/usr/bin/env python3
"""CUT 001R v3 — FIXED Blender scene build (run inside Blender 5.2.4).
Fixes build_v3.py's plane-mapping bug: that script mapped the FULL 940x2282
canvas image onto small planes, squashing every piece (frame 0 rendered as
disconnected fragments). This build uses CROPPED pieces (pieces_crop/, content
bbox + 4px pad) mapped 1:1 onto planes sized to the crop, centered at the
crop's true canvas center — so content lands at its true canvas position.
Also fixes sensor_fit: AUTO on a portrait render made ortho_scale the VERTICAL
extent (zoomed view). HORIZONTAL makes ortho_scale the width (full canvas).
Same as build_v3.py otherwise: ortho camera 940x2282, REF empties, GP overlay,
19-bone armature, BG far/near planes. Saves cut001r_v3.blend, renders frame 0.
Run: blender --factory-startup -b --python build_v3b.py
"""
import bpy, math, os

WORK = '/home/hatch/workspace/_cut001r-v3-20261111'
CROP = WORK + '/pieces_crop'
V1 = '/home/hatch/workspace/_deepwire-cut001r-20261111'
CW, CH = 940, 2282

def px(x, y):
    return ((x - 470) / 1000.0, (CH - y) / 1000.0)

def pxw(x):
    return (x - 470) / 1000.0

def pxz(y):
    return (CH - y) / 1000.0

# ---------------------------------------------------------------- reset
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = 'BLENDER_EEVEE'
scene.render.resolution_x = CW
scene.render.resolution_y = CH
scene.render.resolution_percentage = 100
scene.render.film_transparent = False
scene.render.image_settings.file_format = 'PNG'
scene.frame_start = 0
scene.frame_end = 95
scene.eevee.use_shadows = False
try:
    scene.eevee.taa_render_samples = 16
except Exception:
    pass

# ---------------------------------------------------------------- camera
cam_data = bpy.data.cameras.new('CAM')
cam_data.type = 'ORTHO'
cam_data.ortho_scale = 0.94
cam_data.sensor_fit = 'HORIZONTAL'  # FIX: ortho_scale = canvas WIDTH (full frame)
cam = bpy.data.objects.new('CAM', cam_data)
scene.collection.objects.link(cam)
cam.location = (0, -5, 1.141)
cam.rotation_euler = (math.radians(90), 0, 0)
scene.camera = cam

# ---------------------------------------------------------------- lights
light_data = bpy.data.lights.new('SUN', 'SUN')
light_data.energy = 2.0
light = bpy.data.objects.new('SUN', light_data)
scene.collection.objects.link(light)
light.rotation_euler = (math.radians(45), 0, math.radians(30))

# ---------------------------------------------------------------- reference empties (viewport-only)
def add_ref(name, img_path, size_world, center_wx, center_wz, depth_y=0.0):
    img = bpy.data.images.load(img_path)
    e = bpy.data.objects.new(name, None)
    e.empty_display_type = 'IMAGE'
    e.data = img
    e.empty_display_size = size_world
    e.location = (center_wx, depth_y, center_wz)
    scene.collection.objects.link(e)
    return e

V4 = '/home/hatch/workspace/dream-girl/designs/media-generation-tammy-character-sheet-v4-0-c9cc25d6-663c-4921-a8e5-e4211ec358e6.webp'
add_ref('REF_V4', V4, 2.5256, -0.055 - 323 * 0.0013846, 2.272 + 532 * 0.0013846, -0.08)
BB = '/home/hatch/workspace/dream-girl/designs/tammy-basebody-OWNER-20261111.jpg'
add_ref('REF_BASEBODY', BB, 4.572, -0.09 - 704 * 0.004, 2.272 + 466 * 0.004, -0.09)
print('refs added')

# ---------------------------------------------------------------- GP overlay (viewport-only)
gp_data = bpy.data.grease_pencils.new('OVERLAY_V3')
gp_obj = bpy.data.objects.new('OVERLAY_V3', gp_data)
scene.collection.objects.link(gp_obj)
gp_obj.hide_render = True
mat = bpy.data.materials.new('overlay_red')
bpy.data.materials.create_gpencil_data(mat)
mat.grease_pencil.color = (1.0, 0.05, 0.05, 1.0)
gp_data.materials.append(mat)
layer = gp_data.layers.new('overlay')
frame = layer.frames.new(0)
STROKES = [
    [(275, 10), (555, 10), (555, 370), (275, 370), (275, 10)],
    [(170, 490), (600, 490)],
    [(220, 1181), (640, 1181)],
    [(300, 1372), (525, 1372)],
    [(300, 1780), (525, 1780)],
    [(230, 1825), (395, 1825), (395, 2277), (230, 2277), (230, 1825)],
    [(485, 1825), (650, 1825), (650, 2277), (485, 2277), (485, 1825)],
    [(565, 490), (835, 490), (835, 730), (565, 730), (565, 490)],
    [(10, 120), (220, 120), (220, 520), (10, 520), (10, 120)],
    [(700, 60), (930, 60), (930, 440), (700, 440), (700, 60)],
    [(205, 530), (195, 850), (190, 1250), (185, 1310)],
    [(415, 0), (415, 2282)],
    [(0, 2080), (940, 2080)],
]
drawing = frame.drawing
drawing.add_strokes([len(pts) for pts in STROKES])
for si, pts in enumerate(STROKES):
    st = drawing.strokes[si]
    st.material_index = 0
    for i, (x, y) in enumerate(pts):
        wx, wz = px(x, y)
        st.points[i].position = (wx, -0.025, wz)
        st.points[i].radius = 0.008
print('overlay strokes:', len(STROKES))

# ---------------------------------------------------------------- armature (19 bones, same as build_v3.py)
BONES = {
    'root':       ((410, 1240), (410, 900), None),
    'P_torso':    ((410, 900), (410, 470), 'root'),
    'P_pelvis':   ((410, 1372), (410, 1780), 'P_torso'),
    'P_thigh_L':  ((300, 1372), (300, 1780), 'P_pelvis'),
    'P_shin_L':   ((300, 1780), (300, 2030), 'P_thigh_L'),
    'P_foot_L':   ((300, 2030), (300, 2277), 'P_shin_L'),
    'P_thigh_R':  ((520, 1372), (520, 1780), 'P_pelvis'),
    'P_shin_R':   ((520, 1780), (520, 2030), 'P_thigh_R'),
    'P_foot_R':   ((520, 2030), (520, 2277), 'P_shin_R'),
    'P_upperarm_L': ((205, 530), (195, 850), 'P_torso'),
    'P_lowerarm_L': ((195, 850), (190, 1250), 'P_upperarm_L'),
    'P_hand_L':   ((190, 1250), (185, 1310), 'P_lowerarm_L'),
    'P_upperarm_R': ((615, 640), (700, 610), 'P_torso'),
    'P_lowerarm_R': ((700, 610), (760, 615), 'P_upperarm_R'),
    'P_hand_R':   ((800, 560), (820, 615), 'P_hand_R'),
    'P_neck':     ((410, 470), (410, 505), 'P_torso'),
    'P_head':     ((410, 505), (410, 300), 'P_neck'),
    'P_hair_front': ((410, 300), (410, 200), 'P_head'),
    'P_hair_back': ((410, 300), (410, 100), 'P_head'),
}
arm_data = bpy.data.armatures.new('CUT_TAMMY_V3_data')
arm = bpy.data.objects.new('CUT_TAMMY_V3', arm_data)
scene.collection.objects.link(arm)
bpy.context.view_layer.objects.active = arm
arm.select_set(True)
bpy.ops.object.mode_set(mode='EDIT')
for name, (head_px, tail_px, parent) in BONES.items():
    b = arm_data.edit_bones.new(name)
    hx, hz = px(*head_px)
    tx, tz = px(*tail_px)
    b.head = (hx, 0.0, hz)
    b.tail = (tx, 0.0, tz)
    if parent:
        b.parent = arm_data.edit_bones[parent]
bpy.ops.object.mode_set(mode='OBJECT')
print('armature built:', len(BONES), 'bones')

# ---------------------------------------------------------------- image planes (CROPPED pieces, 1:1 mapping)
from mathutils import Matrix, Vector

def make_plane_mat(img_path):
    img = bpy.data.images.load(img_path)
    mat = bpy.data.materials.new('MAT_' + os.path.basename(img_path)[:24])
    mat.use_nodes = True
    mat.blend_method = 'BLEND'
    try:
        mat.use_transparency_overlap = True
    except Exception:
        pass
    nt = mat.node_tree
    bsdf = nt.nodes.get('Principled BSDF')
    if bsdf:
        nt.nodes.remove(bsdf)
    out = nt.nodes.get('Material Output')
    tex = nt.nodes.new('ShaderNodeTexImage')
    tex.image = img
    emis = nt.nodes.new('ShaderNodeEmission')
    emis.inputs['Strength'].default_value = 1.0
    trans = nt.nodes.new('ShaderNodeBsdfTransparent')
    mix = nt.nodes.new('ShaderNodeMixShader')
    nt.links.new(tex.outputs['Color'], emis.inputs['Color'])
    nt.links.new(tex.outputs['Alpha'], mix.inputs[0])
    nt.links.new(trans.outputs[0], mix.inputs[1])
    nt.links.new(emis.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs['Surface'])
    return mat, img

def make_plane(name, img_path, cx_px, cy_px, w_px, h_px, depth_y, rot_deg=0.0):
    mat, img = make_plane_mat(img_path)
    bpy.ops.mesh.primitive_plane_add(size=1.0)
    o = bpy.context.active_object
    o.name = name
    o.data.materials.append(mat)
    loc = Vector((pxw(cx_px), depth_y, pxz(cy_px)))
    rot = Matrix.Rotation(math.radians(90), 4, 'X') @ Matrix.Rotation(math.radians(rot_deg), 4, 'Z')
    o.matrix_world = Matrix.Translation(loc) @ rot @ Matrix.Diagonal((w_px / 1000.0, h_px / 1000.0, 1.0, 1.0))
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return o

# (name, crop file, cx, cy, w, h, depth_y, rot_deg, bone)
# cx/cy/w/h are the TRUE content-bbox centers/sizes from crop_pieces.py MANIFEST.
PLANES = [
    ('PL_hairback',  CROP + '/hairback.png',   415.5, 379.0, 353, 758, 0.030, 0, 'P_hair_back'),
    ('PL_head',      CROP + '/head_d45.png',   387.5, 230.0, 411, 454, -0.014, 0, 'P_head'),
    ('PL_head_half', CROP + '/head_half.png',  387.5, 230.0, 411, 454, -0.014, 0, 'P_head'),
    ('PL_head_blink',CROP + '/head_blink.png', 387.5, 230.0, 411, 454, -0.014, 0, 'P_head'),
    ('PL_choker',    CROP + '/choker.png',     418.0, 448.5, 420, 127, -0.012, 0, 'P_neck'),
    ('PL_torso',     CROP + '/torso.png',      405.0, 810.0, 608, 768,  0.000, 0, 'P_torso'),
    ('PL_leg_L',     CROP + '/leg_L.png',      290.0, 1535.0, 218, 1038, 0.012, 0, 'P_thigh_L'),
    ('PL_leg_R',     CROP + '/leg_R.png',      540.0, 1535.0, 218, 1038, 0.012, 0, 'P_thigh_R'),
    ('PL_boot_L',    CROP + '/boot_L.png',     317.0, 2051.5, 236, 461, 0.010, 0, 'P_foot_L'),
    ('PL_boot_R',    CROP + '/boot_R.png',     517.0, 2042.5, 204, 469, 0.010, 0, 'P_foot_R'),
    ('PL_tablet',    CROP + '/tablet.png',     753.0, 578.0, 374, 332, -0.018, -15, 'P_hand_R'),
    ('PL_hand_R',    CROP + '/hand_R.png',     825.5, 620.0, 197, 194, -0.020, 0, 'P_hand_R'),
    ('PL_sleeve_R',  CROP + '/sleeve_R.png',   658.0, 779.0, 320, 412,  0.014, 0, 'P_lowerarm_R'),
    ('PL_arm_L',     CROP + '/arm_L.png',      184.0, 603.0, 112, 166, -0.006, 0, 'P_upperarm_L'),
    ('PL_arm_L_fr',  CROP + '/arm_L_fr.png',   159.0, 798.0, 256, 212, -0.010, 45, 'P_lowerarm_L'),
    ('PL_arm_R',     CROP + '/arm_R.png',      682.5, 603.0, 111, 166,  0.006, 0, 'P_upperarm_R'),
]
created = {}
for name, path, cx, cy, w, h, depth, rot, bone in PLANES:
    if not os.path.exists(path):
        print('MISSING PIECE:', path)
        continue
    created[name] = make_plane(name, path, cx, cy, w, h, depth, rot)
    print('plane', name, 'bone', bone)

bg_far = make_plane('BG_far', WORK + '/bg_far_v3.png', 470, 1141, 940, 2282, 0.060)
bg_near = make_plane('BG_near', WORK + '/bg_near_v3.png', 470, 1141, 940, 2282, 0.040)

for name, path, cx, cy, w, h, depth, rot, bone in PLANES:
    o = created.get(name)
    if o is None:
        continue
    bpy.ops.object.select_all(action='DESELECT')
    o.select_set(True)
    arm.select_set(True)
    bpy.context.view_layer.objects.active = arm
    arm.data.bones.active = arm.data.bones[bone]
    bpy.ops.object.parent_set(type='BONE', keep_transform=True)
print('parenting done')

for n in ('PL_head_half', 'PL_head_blink'):
    if n in created:
        created[n].hide_render = True

blend_path = WORK + '/cut001r_v3.blend'
bpy.ops.wm.save_as_mainfile(filepath=blend_path)
print('saved', blend_path)
scene.frame_set(0)
scene.render.filepath = WORK + '/v3b_test_f000.png'
bpy.ops.render.render(write_still=True)
print('test frame rendered')
