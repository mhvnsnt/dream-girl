"""CUT 001R step 2: Tammy puppet — her separated pieces as image planes on an armature
(rig/template-v1 architecture: vertex group named exactly as its bone + Armature modifier,
PUPPET root empty as the move/spin handle). Run: blender -b --python build_tammy_puppet.py"""
import bpy, math, os
BASE = '/home/hatch/workspace/dream-girl/episodes/ep01/cut001r-tammy-puppet'
PIECES = f'{BASE}/pieces'
OUT = f'{BASE}/proof'
os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = 'BLENDER_EEVEE'
scene.render.resolution_x, scene.render.resolution_y = 470, 1141
scene.render.film_transparent = False
w = bpy.data.worlds.new('W'); scene.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = (0.969, 0.718, 0.780, 1)

def W2(x, y):  # figure px (940x2282) -> world
    return ((x - 470) / 1000.0, (1141 - y) / 1000.0)

# ---- armature ----
arm_data = bpy.data.armatures.new('TammyArmature')
arm = bpy.data.objects.new('TammyArmature', arm_data)
bpy.context.collection.objects.link(arm)
bpy.context.view_layer.objects.active = arm
bpy.ops.object.mode_set(mode='EDIT')
BONES = {  # name: (pivot px, parent)
    'root':      ((410, 1240), None),
    'spine':     ((410, 900), 'root'),
    'head':      ((410, 505), 'spine'),
    'hair_back': ((410, 300), 'head'),
    'hair_front': ((410, 260), 'head'),
    'armL':      ((215, 650), 'spine'),
    'armR':      ((615, 640), 'spine'),
    'legL':      ((300, 1230), 'root'),
    'legR':      ((520, 1230), 'root'),
    'bootL':     ((300, 1780), 'legL'),
    'bootR':     ((520, 1780), 'legR'),
}
ebs = {}
for name, ((px, py), parent) in BONES.items():
    eb = arm_data.edit_bones.new(name)
    x, y = W2(px, py)
    eb.head = (x, y, 0); eb.tail = (x, y + 0.12, 0)
    ebs[name] = eb
for name, (_, parent) in BONES.items():
    if parent: ebs[name].parent = ebs[parent]
bpy.ops.object.mode_set(mode='OBJECT')

# ---- piece planes ----
MAP = [  # (piece file, bone, z draw offset)
    ('hair_back', 'hair_back', -0.030), ('legs_L', 'legL', -0.012), ('legs_R', 'legR', -0.012),
    ('boots_L', 'bootL', -0.010), ('boots_R', 'bootR', -0.010), ('torso', 'spine', 0.0),
    ('armL', 'armL', 0.010), ('armR_tablet', 'armR', 0.016), ('head', 'head', 0.020),
    ('hair_front', 'hair_front', 0.030),
]
for piece, bone, z in MAP:
    bpy.ops.mesh.primitive_plane_add(location=(0, 0, z))
    obj = bpy.context.active_object
    obj.name = f'piece_{piece}'
    obj.scale = (0.47, 1.141, 1)
    bpy.ops.object.transform_apply(scale=True)
    # this Blender build's plane UVs already match image orientation — no V flip (two failed proof rounds)
    img = bpy.data.images.load(f'{PIECES}/tammy-{piece}.png')
    mat = bpy.data.materials.new(f'mat_{piece}'); mat.use_nodes = True
    nt = mat.node_tree; nt.nodes.clear()
    tex = nt.nodes.new('ShaderNodeTexImage'); tex.image = img
    emi = nt.nodes.new('ShaderNodeEmission')
    emi.inputs['Strength'].default_value = 1.0
    tra = nt.nodes.new('ShaderNodeBsdfTransparent')
    gt = nt.nodes.new('ShaderNodeMath'); gt.operation = 'GREATER_THAN'
    gt.inputs[1].default_value = 0.05
    mix = nt.nodes.new('ShaderNodeMixShader')
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    nt.links.new(tex.outputs['Color'], emi.inputs['Color'])
    nt.links.new(tex.outputs['Alpha'], gt.inputs[0])
    nt.links.new(gt.outputs['Value'], mix.inputs['Fac'])
    nt.links.new(tra.outputs['BSDF'], mix.inputs[1])
    nt.links.new(emi.outputs['Emission'], mix.inputs[2])
    nt.links.new(mix.outputs['Shader'], out.inputs['Surface'])
    try: mat.surface_render_method = 'DITHERED'
    except Exception: pass
    obj.data.materials.append(mat)
    vg = obj.vertex_groups.new(name=bone)
    vg.add([0, 1, 2, 3], 1.0, 'REPLACE')
    mod = obj.modifiers.new('Armature', 'ARMATURE'); mod.object = arm

# PUPPET root empty (template spin-fix: armature + pieces parented to it)
root = bpy.data.objects.new('PUPPET', None)
bpy.context.collection.objects.link(root)
for o in [arm] + [o for o in bpy.data.objects if o.name.startswith('piece_')]:
    o.parent = root

cam = bpy.data.cameras.new('Cam'); cam.type = 'ORTHO'; cam.ortho_scale = 2.45
co = bpy.data.objects.new('Cam', cam); bpy.context.collection.objects.link(co)
co.location = (0, 0, 5); scene.camera = co

# ---- poses + proof renders ----
def set_pose(spec):
    arm.location = (0, 0, 0); arm.rotation_euler = (0, 0, 0)
    for pb in arm.pose.bones:
        pb.rotation_mode = 'XYZ'; pb.rotation_euler = (0, 0, 0); pb.location = (0, 0, 0)
    for name, (rz, lx) in spec.items():
        pb = arm.pose.bones[name]
        pb.rotation_euler.z = math.radians(rz); pb.location.x = lx
    bpy.context.view_layer.update()
POSES = {
    'stand':     {},
    'shift_L':   {'root': (0, -0.020), 'head': (-3, 0), 'armL': (4, 0), 'hair_back': (-1, 0)},
    'shift_R':   {'root': (0, 0.020), 'head': (3, 0), 'armL': (-3, 0), 'hair_back': (1, 0)},
    'head_tilt': {'head': (6, 0), 'hair_front': (3, 0.006), 'hair_back': (1.5, 0), 'spine': (-1, 0)},
}
for name, spec in POSES.items():
    set_pose({})          # stand identity first — Blender holds the previous pose otherwise
    set_pose(spec)
    scene.render.filepath = f'{OUT}/pose-{name}.png'
    bpy.ops.render.render(write_still=True)
    print('rendered', name)
bpy.ops.wm.save_as_mainfile(filepath=f'{BASE}/DG_TAMMY_PUPPET.blend')
print('saved DG_TAMMY_PUPPET.blend')
