"""DEMO B — Land of the Lustrous gemstone hair, free Blender equivalent.
V-Ray gemstone recipe (IOR 2.417 diamond, dispersion via Abbe number,
subsurface, sparkle) rebuilt with Cycles' free trick: THREE Glass BSDFs with
slightly different IOR (R 2.40 / G 2.417 / B 2.44), tinted R/G/B, combined
with ADD shaders — the Kirado dispersion method (Blendernation 2012).
Applied to TAMMY_hair only, on a copy of the real Tammy rig v3.
One character only (Tammy) — the owner decides who gets it.
Run: blender -b <rig-copy>.blend --python demo_b.py
"""
import bpy, math, os

OUT = os.path.join(os.path.dirname(bpy.data.filepath), "..", "demo", "out")
OUT = os.path.normpath(OUT)
os.makedirs(OUT, exist_ok=True)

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

# ---------------------------------------------------------------- gem material
def make_gem_hair(name):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    def glass(label, color, ior):
        n = nt.nodes.new('ShaderNodeBsdfGlass')
        n.label = label
        n.inputs['Color'].default_value = (*color, 1.0)
        n.inputs['Roughness'].default_value = 0.02
        n.inputs['IOR'].default_value = ior
        n.distribution = 'GGX'  # Blender 5.x: no 'SHARP' — GGX + roughness 0.02 is the sharp setting
        return n
    g_r = glass('Glass_R', (1.0, 0.15, 0.15), 2.40)
    g_g = glass('Glass_G', (0.15, 1.0, 0.20), 2.417)
    g_b = glass('Glass_B', (0.25, 0.45, 1.0), 2.44)  # blue-biased: Tammy's cobalt
    add1 = nt.nodes.new('ShaderNodeAddShader')
    add2 = nt.nodes.new('ShaderNodeAddShader')
    glossy = nt.nodes.new('ShaderNodeBsdfGlossy')
    glossy.inputs['Color'].default_value = (0.9, 0.95, 1.0, 1.0)
    glossy.inputs['Roughness'].default_value = 0.05
    fres = nt.nodes.new('ShaderNodeFresnel')
    fres.inputs['IOR'].default_value = 2.417
    mix = nt.nodes.new('ShaderNodeMixShader')
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    nt.links.new(g_r.outputs['BSDF'], add1.inputs[0])
    nt.links.new(g_g.outputs['BSDF'], add1.inputs[1])
    nt.links.new(add1.outputs['Shader'], add2.inputs[0])
    nt.links.new(g_b.outputs['BSDF'], add2.inputs[1])
    nt.links.new(fres.outputs['Fac'], mix.inputs['Fac'])
    nt.links.new(add2.outputs['Shader'], mix.inputs[1])
    nt.links.new(glossy.outputs['BSDF'], mix.inputs[2])
    nt.links.new(mix.outputs['Shader'], out.inputs['Surface'])
    return m

hair = bpy.data.objects.get('TAMMY_hair')
gem = make_gem_hair('GEMSTONE_HAIR_cobalt')
hair.data.materials[0] = gem   # slot 1 (TAMMY_outline) stays
print("GEM material assigned to TAMMY_hair")

# ---------------------------------------------------------------- world / lights
world = bpy.data.worlds.new('DG_gem_world')
world.use_nodes = True
bg = world.node_tree.nodes['Background']
bg.inputs['Color'].default_value = (1.0, 1.0, 1.0, 1.0)
bg.inputs['Strength'].default_value = 0.6
bpy.context.scene.world = world

def add_light(name, ltype, loc, energy, color=(1, 1, 1)):
    d = bpy.data.lights.new(name, type=ltype)
    d.energy = energy
    d.color = color
    o = bpy.data.objects.new(name, d)
    bpy.context.collection.objects.link(o)
    o.location = loc
    return o

# several small area lights = faceted sparkle (jewelry-render practice)
add_light('GEM_key',  'AREA', (1.5, -2.0, 2.2), 400.0, (1.0, 0.98, 0.95))
add_light('GEM_fill', 'AREA', (-2.0, -1.5, 1.2), 250.0, (0.9, 0.95, 1.0))
add_light('GEM_rim',  'AREA', (0, 2.5, 2.0), 500.0, (0.75, 0.85, 1.0))
add_light('GEM_top',  'POINT', (0, -0.5, 3.0), 200.0, (1.0, 1.0, 1.0))

# ---------------------------------------------------------------- cameras: front 3/4 close-up + back of hair
def make_cam(name, loc, rot_deg, ortho_scale):
    cd = bpy.data.cameras.new(name)
    cd.type = 'ORTHO'
    cd.ortho_scale = ortho_scale
    o = bpy.data.objects.new(name, cd)
    bpy.context.collection.objects.link(o)
    o.location = loc
    o.rotation_euler = tuple(math.radians(a) for a in rot_deg)
    return o

# head sits ~z 1.45; hair falls to ~z 1.1. Front 3/4 from -Y.
cam_front = make_cam('GEM_cam_front', (0.35, -2.0, 1.42), (90, 0, 8), 0.62)
cam_back = make_cam('GEM_cam_back', (-0.3, 2.0, 1.42), (90, 0, 188), 0.62)

# ---------------------------------------------------------------- render setup (Cycles, low samples for speed)
sc = bpy.context.scene
sc.render.engine = 'BLENDER_WORKBENCH'  # placeholder, set per render below
sc.render.engine = 'CYCLES'
sc.cycles.device = 'CPU'
sc.cycles.samples = 32
sc.cycles.use_denoising = True
sc.cycles.max_bounces = 12
sc.cycles.glossy_bounces = 8
sc.cycles.transmission_bounces = 12
sc.cycles.transparent_max_bounces = 8
sc.render.resolution_x = 640
sc.render.resolution_y = 640
sc.render.resolution_percentage = 100
sc.render.fps = 24
sc.frame_start = 1
sc.frame_end = 1
sc.view_settings.view_transform = 'AgX'
sc.render.image_settings.file_format = 'PNG'

demo_blend = os.path.join(OUT, "demo_b_gemstone_hair_tammy.blend")
bpy.ops.wm.save_as_mainfile(filepath=demo_blend)
print("Saved demo blend:", demo_blend)

for cam, tag in [(cam_front, 'front'), (cam_back, 'back')]:
    sc.camera = cam
    sc.render.filepath = os.path.join(OUT, f"gem_hair_tammy_{tag}.png")
    bpy.ops.render.render(write_still=True)
    print("GEM RENDER DONE:", tag)
print("DEMO B RENDER DONE")
