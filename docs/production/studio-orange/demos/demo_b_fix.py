"""Demo B fix — diagnose + repair the gem-hair demo .blend.
Findings from the first gate (15:51 CT): the hair rendered as black mass /
chrome-frosted glass and the FACE/BODY rendered as a black void, so the
gemstone look did not read. Suspected cause: TAMMY_skin's procedural node
tree is EEVEE-only (ShaderToRGB) and renders black in Cycles; the glass
hair then has nothing bright behind it to refract.
Fix (demo .blend ONLY — the rig is untouched):
  1. Print TAMMY_skin node types (diagnosis for the report).
  2. Replace TAMMY_body slot 0 with a plain Principled skin tone so the
     face reads in Cycles (demo backdrop, not a rig change).
  3. World strength 0.6 -> 1.5 (bright environment for the glass to refract).
  4. Add two small coloured lights near the head (blue + warm) so the
     dispersion has colour to split.
Saves demo_b_gemstone_hair_tammy_v2.blend.
"""
import bpy, os

OUT = "/home/hatch/workspace/_studio-orange-20261112/demo/out"

skin = bpy.data.materials.get('TAMMY_skin')
if skin and skin.use_nodes:
    types = {}
    for n in skin.node_tree.nodes:
        types[n.bl_idname] = types.get(n.bl_idname, 0) + 1
    print("TAMMY_skin node types:", types)

body = bpy.data.objects.get('TAMMY_body')
if body:
    m = bpy.data.materials.new('DEMO_skin_principled')
    m.use_nodes = True
    bsdf = m.node_tree.nodes.get('Principled BSDF')
    bsdf.inputs['Base Color'].default_value = (0.45, 0.28, 0.20, 1.0)
    bsdf.inputs['Roughness'].default_value = 0.6
    body.data.materials[0] = m
    print("Body material replaced with Principled skin (demo only)")

world = bpy.data.worlds.get('DG_gem_world')
if world:
    bg = world.node_tree.nodes['Background']
    bg.inputs['Strength'].default_value = 1.5
    print("World strength -> 1.5")

def add_light(name, ltype, loc, energy, color):
    d = bpy.data.lights.new(name, type=ltype)
    d.energy = energy
    d.color = color
    o = bpy.data.objects.new(name, d)
    bpy.context.collection.objects.link(o)
    o.location = loc
    return o

add_light('GEM_blue_pop', 'POINT', (0.8, -1.2, 2.0), 150.0, (0.2, 0.5, 1.0))
add_light('GEM_warm_pop', 'POINT', (-0.8, -1.0, 1.6), 120.0, (1.0, 0.6, 0.3))
print("Coloured pop lights added")

bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "demo_b_gemstone_hair_tammy_v2.blend"))
print("DEMO B FIX DONE")
