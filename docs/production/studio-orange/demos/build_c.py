"""Demo C — build only. Builds the Quezada Stand LAYERING scene and saves the
.blend. Renders are done one-at-a-time by render_c.py (the VM OOMs when
EEVEE renders sequences; one frame per Blender process works).
Fixes vs the first attempt: (1) background is the WORLD (diary pink) — the
first attempt used a floor plane, which a horizontal camera sees edge-on
(black frame); (2) red Stand moved BEHIND the blue one (y=+0.6, further
from the camera at y=-6); (3) blue hand moved to overlap the arm end.
Run: blender -b --python build_c.py
"""
import bpy, math, os

OUT = "/home/hatch/workspace/_studio-orange-20261112/demo/out"
os.makedirs(OUT, exist_ok=True)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'BLENDER_EEVEE'
sc.render.resolution_x = 720
sc.render.resolution_y = 720
sc.render.fps = 24
sc.frame_start = 1
sc.frame_end = 24
sc.view_settings.view_transform = 'Standard'
sc.eevee.taa_render_samples = 8

coll_bg = bpy.data.collections.new("L0_background")
coll_base = bpy.data.collections.new("L1_3d_base")
coll_fx = bpy.data.collections.new("L2_2d_effects")
for c in (coll_bg, coll_base, coll_fx):
    sc.collection.children.link(c)

def link(obj, coll):
    coll.objects.link(obj)

# L0 — diary-pink world (the painted background layer)
world = bpy.data.worlds.new('DG_pink_world')
world.use_nodes = True
bg = world.node_tree.nodes['Background']
bg.inputs['Color'].default_value = (0.94, 0.78, 0.79, 1.0)
bg.inputs['Strength'].default_value = 1.0
sc.world = world
# a marker object in the L0 collection so the layer exists in the outliner
bpy.ops.mesh.primitive_plane_add(size=0.01, location=(0, 5, -10))
marker = bpy.context.active_object
marker.name = "L0_world_marker"
for c in list(marker.users_collection):
    c.objects.unlink(marker)
link(marker, coll_bg)
bpy.ops.object.select_all(action='DESELECT')

def spectral_mat(name, color, alpha):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    emis = nt.nodes.new('ShaderNodeEmission')
    emis.inputs['Color'].default_value = (*color, 1.0)
    emis.inputs['Strength'].default_value = 1.6
    transp = nt.nodes.new('ShaderNodeBsdfTransparent')
    mix = nt.nodes.new('ShaderNodeMixShader')
    mix.inputs['Fac'].default_value = alpha
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    nt.links.new(emis.outputs['Emission'], mix.inputs[2])
    nt.links.new(transp.outputs['BSDF'], mix.inputs[1])
    nt.links.new(mix.outputs['Shader'], out.inputs['Surface'])
    return m

blue_mat = spectral_mat("L1_stand_blue", (0.15, 0.45, 1.0), 0.75)
red_mat = spectral_mat("L1_stand_red", (1.0, 0.2, 0.25), 0.75)

def capsule(name, loc, scale, rot, mat, coll):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, location=loc)
    o = bpy.context.active_object
    o.name = name
    o.scale = scale
    o.rotation_euler = tuple(math.radians(a) for a in rot)
    o.data.materials.append(mat)
    for c in list(o.users_collection):
        c.objects.unlink(o)
    link(o, coll)
    bpy.ops.object.select_all(action='DESELECT')
    return o

# blue Stand — tall humanoid, arm extended pointing (the Quezada point pose)
capsule("L1_blue_body", (0, 0, 1.5), (0.35, 0.30, 0.9), (0, 0, 0), blue_mat, coll_base)
capsule("L1_blue_head", (0, 0, 2.55), (0.22, 0.22, 0.26), (0, 0, 0), blue_mat, coll_base)
capsule("L1_blue_arm_point", (0.55, 0, 1.9), (0.55, 0.12, 0.12), (0, 0, 35), blue_mat, coll_base)
capsule("L1_blue_hand", (0.86, 0, 2.18), (0.20, 0.17, 0.17), (0, 0, 0), blue_mat, coll_base)
for i, x in enumerate([-0.25, -0.12, 0.0, 0.14, 0.26]):
    capsule(f"L1_blue_dread_{i}", (x, 0.05, 2.1), (0.06, 0.06, 0.45), (0, 0, x * 30), blue_mat, coll_base)
# red Stand — smaller, BEHIND the blue one (y=+0.6, further from camera at y=-6)
capsule("L1_red_body", (-0.9, 0.6, 1.3), (0.28, 0.24, 0.75), (0, 0, -8), red_mat, coll_base)
capsule("L1_red_head", (-0.9, 0.6, 2.2), (0.18, 0.18, 0.22), (0, 0, 0), red_mat, coll_base)
capsule("L1_red_arm", (-0.45, 0.6, 1.7), (0.45, 0.10, 0.10), (0, 0, 25), red_mat, coll_base)

# pulse driver: emission strength steps on twos (floor(frame/2))
for m in (blue_mat, red_mat):
    emis = next(n for n in m.node_tree.nodes if n.bl_idname == 'ShaderNodeEmission')
    drv = emis.inputs['Strength'].driver_add('default_value')
    d = drv.driver
    d.type = 'SCRIPTED'
    d.expression = "1.4 + 0.9 * sin(floor(frame / 2) * 0.6)"
    print("Pulse driver added to", m.name)

def energy_line(name, points, color, coll):
    cu = bpy.data.curves.new(name, type='CURVE')
    cu.dimensions = '3D'
    cu.bevel_depth = 0.02
    cu.bevel_resolution = 2
    spline = cu.splines.new('BEZIER')
    spline.bezier_points.add(len(points) - 1)
    for bp, p in zip(spline.bezier_points, points):
        bp.co = p
        bp.handle_left_type = 'AUTO'
        bp.handle_right_type = 'AUTO'
    o = bpy.data.objects.new(name, cu)
    m = bpy.data.materials.new(name + "_mat")
    m.use_nodes = True
    nt = m.node_tree
    emis = nt.nodes.get('Emission') or nt.nodes.new('ShaderNodeEmission')
    bsdf = nt.nodes.get('Principled BSDF')
    if bsdf:
        nt.nodes.remove(bsdf)
    emis.inputs['Color'].default_value = (*color, 1.0)
    emis.inputs['Strength'].default_value = 3.0
    nt.links.new(emis.outputs['Emission'], nt.nodes['Material Output'].inputs['Surface'])
    o.data.materials.append(m)
    link(o, coll)
    return o

energy_line("L2_wisp_blue_1", [(-0.6, 0.1, 1.0), (-0.3, 0.15, 1.8), (0.1, 0.1, 2.5), (0.5, 0.05, 2.9)], (0.6, 0.85, 1.0), coll_fx)
energy_line("L2_wisp_blue_2", [(0.7, 0.1, 0.9), (0.9, 0.05, 1.7), (0.7, 0.1, 2.4)], (0.6, 0.85, 1.0), coll_fx)
energy_line("L2_wisp_red_1", [(-1.4, 0.5, 1.0), (-1.1, 0.55, 1.8), (-0.8, 0.5, 2.3)], (1.0, 0.5, 0.5), coll_fx)
energy_line("L2_ring", [(0, 0.1, 2.9), (0.5, 0.1, 2.7), (0.7, 0.1, 2.2), (0.3, 0.1, 1.9), (-0.2, 0.1, 2.2), (-0.4, 0.1, 2.7)], (1.0, 1.0, 1.0), coll_fx)
for i, (x, y, z) in enumerate([(0.9, 0.1, 2.6), (-0.7, 0.1, 2.8), (0.3, 0.1, 3.0), (-1.2, 0.5, 2.4), (1.2, 0.1, 1.4)]):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=0.04, location=(x, y, z))
    o = bpy.context.active_object
    o.name = f"L2_spark_{i}"
    m = bpy.data.materials.new(f"L2_spark_{i}_mat")
    m.use_nodes = True
    nt = m.node_tree
    emis = nt.nodes.get('Emission') or nt.nodes.new('ShaderNodeEmission')
    bsdf = nt.nodes.get('Principled BSDF')
    if bsdf:
        nt.nodes.remove(bsdf)
    emis.inputs['Color'].default_value = (1.0, 1.0, 1.0, 1.0)
    emis.inputs['Strength'].default_value = 5.0
    nt.links.new(emis.outputs['Emission'], nt.nodes['Material Output'].inputs['Surface'])
    o.data.materials.append(m)
    for c in list(o.users_collection):
        c.objects.unlink(o)
    link(o, coll_fx)
    bpy.ops.object.select_all(action='DESELECT')

cam_data = bpy.data.cameras.new('L_cam')
cam_data.type = 'ORTHO'
cam_data.ortho_scale = 3.4
cam = bpy.data.objects.new('L_cam', cam_data)
sc.collection.objects.link(cam)
cam.location = (0, -6, 1.8)
cam.rotation_euler = (math.radians(90), 0, 0)
sc.camera = cam

sun = bpy.data.lights.new('L_sun', type='SUN')
sun.energy = 2.0
sun.use_shadow = False
so = bpy.data.objects.new('L_sun', sun)
sc.collection.objects.link(so)
so.rotation_euler = (math.radians(50), 0, math.radians(30))

sc.compositing_node_group = None
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "demo_c_stand_layering.blend"))
print("DEMO C BUILD DONE")
