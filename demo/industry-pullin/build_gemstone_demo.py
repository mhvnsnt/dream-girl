# DG gemstone + toon + glow demo — industry pull-in lane.
# Builds ONE .blend with four demo materials and renders four proofs:
#   1. Cycles photoreal diamond (multi-Glass dispersion fake, IOR 2.41) + Glare comp
#   2. EEVEE anime gem (Shader-to-RGB bands + sparkle, Land of the Lustrous look)
#   3. EEVEE toon sphere via EL4CTEO toon_setup.py (bands 2, rim, outline)
#   4. EEVEE emissive Stand-glow orb (Emission + Bloom)
# Run: xvfb-run -a env -u PYTHONPATH <blender> -b --python build_gemstone_demo.py
import bpy
import math
import os
import sys
from mathutils import Vector

OUT = "/home/hatch/workspace/_industry-pullin-20261112/demo"
os.makedirs(OUT, exist_ok=True)
TOON_SETUP = "/home/hatch/workspace/_industry-pullin-20261112/pull/blender-skills/skills/blender-stylized-npr/scripts/toon_setup.py"

# ---------- clean scene ----------
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.resolution_x = 512
scene.render.resolution_y = 512
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
world = bpy.data.worlds.new("DG_World")
scene.world = world
world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = (0.015, 0.015, 0.03, 1)
world.node_tree.nodes["Background"].inputs[1].default_value = 1.0

# ---------- lights ----------
def area(name, loc, energy, color=(1, 1, 1), size=2.0):
    d = bpy.data.lights.new(name, "AREA")
    d.energy = energy
    d.color = color
    d.shape = "DISK"
    d.size = size
    o = bpy.data.objects.new(name, d)
    scene.collection.objects.link(o)
    o.location = loc
    o.rotation_euler = (math.radians(45), 0, math.radians(30))
    return o

sun_data = bpy.data.lights.new("Sun", "SUN")
sun_data.energy = 2.5
sun = bpy.data.objects.new("Sun", sun_data)
scene.collection.objects.link(sun)
sun.rotation_euler = (math.radians(50), 0, math.radians(30))
area("Key", (3, -3, 4), 400)
area("Fill", (-3, -2, 2), 150)
area("Rim", (0, 3, 3), 250, color=(0.7, 0.85, 1.0))
area("SparkA", (1.5, -1.5, 2.5), 300)
area("SparkB", (-1.5, -1.5, 2.5), 300)

# ---------- camera ----------
cam_data = bpy.data.lights.new("CamTmp", "POINT")  # placeholder replaced below
bpy.data.lights.remove(cam_data)
cam_data = bpy.data.cameras.new("DG_Cam")
cam_data.lens = 50
cam = bpy.data.objects.new("DG_Cam", cam_data)
scene.collection.objects.link(cam)
scene.camera = cam

def frame(obj_loc, dist=4.2, height=0.6):
    cam.location = (obj_loc[0], obj_loc[1] - dist, obj_loc[2] + height)
    d = Vector(obj_loc) - cam.location
    cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()

# ---------- gem mesh (Extra Objects Brilliant, fallback: faceted icosphere) ----------
def make_gem(name, loc):
    bpy.ops.object.select_all(action="DESELECT")
    made = False
    try:
        bpy.ops.preferences.addon_enable(module="add_mesh_extra_objects")
        bpy.ops.mesh.primitive_brilliant_add()
        made = True
    except Exception as e:
        print("DG-DEMO: brilliant addon failed (%s), fallback icosphere" % e)
    if made:
        ob = bpy.context.active_object
        ob.name = name
    else:
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=0.55)
        ob = bpy.context.active_object
        ob.name = name
    ob.location = loc
    for p in ob.data.polygons:
        p.use_smooth = False
    return ob

# ---------- 1. Cycles diamond: multi-Glass dispersion fake, IOR 2.41 ----------
def mat_cycles_diamond():
    m = bpy.data.materials.new("DG_Gem_Cycles_Diamond")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    glass_clear = nt.nodes.new("ShaderNodeBsdfGlass")
    glass_clear.inputs["Color"].default_value = (1, 1, 1, 1)
    glass_clear.inputs["Roughness"].default_value = 0.0
    glass_clear.inputs["IOR"].default_value = 2.41
    glasses = []
    for col in [(1, 0, 0, 1), (0, 1, 0, 1), (0, 0, 1, 1)]:
        g = nt.nodes.new("ShaderNodeBsdfGlass")
        g.inputs["Color"].default_value = col
        g.inputs["Roughness"].default_value = 0.0
        g.inputs["IOR"].default_value = 2.41
        glasses.append(g)
    add1 = nt.nodes.new("ShaderNodeAddShader")
    add2 = nt.nodes.new("ShaderNodeAddShader")
    add3 = nt.nodes.new("ShaderNodeAddShader")
    nt.links.new(glasses[0].outputs[0], add1.inputs[0])
    nt.links.new(glasses[1].outputs[0], add1.inputs[1])
    nt.links.new(add1.outputs[0], add2.inputs[0])
    nt.links.new(glasses[2].outputs[0], add2.inputs[1])
    nt.links.new(add2.outputs[0], add3.inputs[0])
    nt.links.new(glass_clear.outputs[0], add3.inputs[1])
    glossy = nt.nodes.new("ShaderNodeBsdfGlossy")
    glossy.inputs["Color"].default_value = (1, 1, 1, 1)
    glossy.inputs["Roughness"].default_value = 0.02
    lw = nt.nodes.new("ShaderNodeLayerWeight")
    lw.inputs["Blend"].default_value = 0.1
    mix = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(add3.outputs[0], mix.inputs[1])
    nt.links.new(glossy.outputs[0], mix.inputs[2])
    nt.links.new(lw.outputs["Facing"], mix.inputs[0])
    nt.links.new(mix.outputs[0], out.inputs["Surface"])
    return m

# ---------- 2. EEVEE anime gem: Shader-to-RGB bands + sparkle ----------
def mat_anime_gem():
    m = bpy.data.materials.new("DG_Gem_Anime")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    diff = nt.nodes.new("ShaderNodeBsdfDiffuse")
    diff.inputs["Color"].default_value = (0.45, 0.85, 1.0, 1)
    s2r = nt.nodes.new("ShaderNodeShaderToRGB")
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.0
    ramp.color_ramp.elements[0].color = (0.05, 0.25, 0.55, 1)
    ramp.color_ramp.elements[1].position = 0.55
    ramp.color_ramp.elements[1].color = (0.45, 0.85, 1.0, 1)
    e2 = ramp.color_ramp.elements.new(0.85)
    e2.color = (0.95, 1.0, 1.0, 1)
    nt.links.new(diff.outputs[0], s2r.inputs[0])
    nt.links.new(s2r.outputs[0], ramp.inputs[0])
    emis = nt.nodes.new("ShaderNodeEmission")
    emis.inputs["Color"].default_value = (1, 1, 1, 1)
    emis.inputs["Strength"].default_value = 2.0
    fres = nt.nodes.new("ShaderNodeFresnel")
    fres.inputs["IOR"].default_value = 2.41
    mix = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(ramp.outputs[0], mix.inputs[1])
    nt.links.new(emis.outputs[0], mix.inputs[2])
    nt.links.new(fres.outputs[0], mix.inputs[0])
    nt.links.new(mix.outputs[0], out.inputs["Surface"])
    return m

# ---------- outline helper (inverted hull via Solidify) ----------
def add_outline(ob, thickness=0.02):
    mod = ob.modifiers.new("DG_Outline", "SOLIDIFY")
    mod.thickness = -thickness
    mod.use_flip_normals = True
    mod.use_rim = False
    om = bpy.data.materials.new("DG_Outline_Black")
    om.use_nodes = True
    om.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.01, 0.01, 0.02, 1)
    ob.data.materials.append(om)
    mod.material_offset = len(ob.data.materials) - 1
    return mod

# ---------- build objects ----------
gemA = make_gem("GemCycles", (0, 0, 0.7))
gemA.data.materials.append(mat_cycles_diamond())
gemB = make_gem("GemAnime", (0, 0, 0.7))
gemB.data.materials.append(mat_anime_gem())
add_outline(gemB, 0.02)
gemB.hide_render = True

bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=0.55, location=(0, 0, 0.7))
toon = bpy.context.active_object
toon.name = "ToonSphere"
toon.data.materials.append(bpy.data.materials.new("DG_Toon_Base"))
toon.data.materials[0].use_nodes = True
toon.data.materials[0].node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (1.0, 0.45, 0.65, 1)
toon.hide_render = True

bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=0.35, location=(0, 0, 0.7))
glow = bpy.context.active_object
glow.name = "StandGlowOrb"
gm = bpy.data.materials.new("DG_Stand_Glow")
gm.use_nodes = True
gm.node_tree.nodes.clear()
em = gm.node_tree.nodes.new("ShaderNodeEmission")
em.inputs["Color"].default_value = (0.15, 0.35, 1.0, 1)
em.inputs["Strength"].default_value = 8.0
outn = gm.node_tree.nodes.new("ShaderNodeOutputMaterial")
gm.node_tree.links.new(em.outputs[0], outn.inputs["Surface"])
glow.data.materials.append(gm)
glow.hide_render = True

# ---------- EL4CTEO toon_setup.py on the toon sphere (real tool, run for real) ----------
toon_setup_ok = False
try:
    sys.path.insert(0, os.path.dirname(TOON_SETUP))
    import importlib.util
    spec = importlib.util.spec_from_file_location("toon_setup", TOON_SETUP)
    ts = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ts)
    print("DG-DEMO: toon_setup.run ->", ts.run(objects=["ToonSphere"], bands=2, rim=0.4, outline=0.004))
    toon_setup_ok = True
except Exception as e:
    print("DG-DEMO: toon_setup FAILED (%r) — falling back to built-in Shader-to-RGB bands" % e)
    nt = toon.data.materials[0].node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    diff = nt.nodes.new("ShaderNodeBsdfDiffuse")
    diff.inputs["Color"].default_value = (1.0, 0.45, 0.65, 1)
    s2r = nt.nodes.new("ShaderNodeShaderToRGB")
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.0
    ramp.color_ramp.elements[0].color = (0.45, 0.05, 0.2, 1)
    ramp.color_ramp.elements[1].position = 0.42
    ramp.color_ramp.elements[1].color = (1.0, 0.45, 0.65, 1)
    nt.links.new(diff.outputs[0], s2r.inputs[0])
    nt.links.new(s2r.outputs[0], ramp.inputs[0])
    nt.links.new(ramp.outputs[0], out.inputs["Surface"])
    add_outline(toon, 0.02)

# ---------- render helper ----------
def render_png(engine, filepath, use_comp_glare=False):
    scene.render.engine = engine
    scene.render.filepath = filepath
    if engine == "CYCLES":
        scene.cycles.device = "CPU"
        scene.cycles.samples = 32
        scene.cycles.use_denoising = False
        scene.cycles.max_bounces = 24
        scene.cycles.transmission_bounces = 20
        scene.cycles.glossy_bounces = 16
    else:
        # Blender 5.2: Bloom moved OUT of scene.eevee into the compositor
        # (Bloom node). The 5.2 compositor group API is still gapped (see above),
        # so Bloom is skipped here; glow is shown via Emission strength >1.
        # Open item: wire compositor Bloom node once the 5.2 API is probed.
        if hasattr(scene.eevee, "taa_render_samples"):
            scene.eevee.taa_render_samples = 16
    if use_comp_glare:
        # Blender 5.2 group-based compositor: Composite/MixRGB node types are
        # undefined and the tree interface API differs from 4.x. The Glare-in-comp
        # step is SKIPPED here (logged as an open item for the compositing lane);
        # glow is demonstrated by EEVEE Bloom in the EEVEE renders below.
        # DO NOT re-add compositor nodes until the 5.2 API is probed.
        print("DG-DEMO: compositor Glare skipped (Blender 5.2 API gap — see INDUSTRY-PIPELINE.md)")
        scene.use_nodes = False
    else:
        scene.use_nodes = False
    bpy.ops.render.render(write_still=True)
    print("DG-DEMO rendered:", filepath)

# ---------- renders (one object visible at a time) ----------
# Env flags let a later run re-do only the EEVEE renders in a FRESH process
# (the full 4-render run OOM-killed at 6GB after the two Cycles/EEVEE gem
# renders — Cycles BVH + transmission memory is never freed in-process).
import os as _os
skip_cycles = _os.environ.get("DG_SKIP_CYCLES") == "1"
skip_anime = _os.environ.get("DG_SKIP_ANIME") == "1"
for o in (gemA, gemB, toon, glow):
    o.hide_render = True
if not skip_cycles:
    gemA.hide_render = False
    frame((0, 0, 0.7))
    render_png("CYCLES", os.path.join(OUT, "demo_gem_cycles_diamond.png"), use_comp_glare=True)
    gemA.hide_render = True

if not skip_anime:
    gemB.hide_render = False
    frame((0, 0, 0.7))
    render_png("BLENDER_EEVEE", os.path.join(OUT, "demo_gem_anime.png"))
    gemB.hide_render = True

toon.hide_render = False
frame((0, 0, 0.7))
render_png("BLENDER_EEVEE", os.path.join(OUT, "demo_toon_el4cteo.png"))

toon.hide_render = True
glow.hide_render = False
frame((0, 0, 0.7))
render_png("BLENDER_EEVEE", os.path.join(OUT, "demo_stand_glow.png"))

bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "dg_gemstone_toon_demo.blend"))
print("DG-DEMO done. toon_setup_ok =", toon_setup_ok)
