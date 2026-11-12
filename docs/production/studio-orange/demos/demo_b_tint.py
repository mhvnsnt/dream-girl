"""Demo B tint fix — makes the gem hair read COBALT BLUE, not clear glass.
The Kirado Add-chain sums the three tinted glasses; with the original
saturated R/G/B colours the sum clips toward white. Re-tint each glass
blue-dominant so the SUM is blue while the three IORs (2.40 / 2.417 /
2.44) still split the fringe colours at the edges (the dispersion read).
Also folds in the diagnostic finding: inverted-hull outline SOLIDIFY
modifiers render as a solid black shell in Cycles (they are an EEVEE
technique) — disable them for the Cycles gem demo (demo .blend only).
Saves demo_b_gemstone_hair_tammy_v3.blend.
"""
import bpy, os

OUT = "/home/hatch/workspace/_studio-orange-20261112/demo/out"

gem = bpy.data.materials.get('GEMSTONE_HAIR_cobalt')
nt = gem.node_tree
new_colors = {
    'Glass_R': (0.45, 0.10, 0.65, 1.0),
    'Glass_G': (0.10, 0.45, 0.65, 1.0),
    'Glass_B': (0.10, 0.20, 0.95, 1.0),
}
for n in nt.nodes:
    if n.bl_idname == 'ShaderNodeBsdfGlass' and n.label in new_colors:
        n.inputs['Color'].default_value = new_colors[n.label]
        print("Retinted", n.label, "->", new_colors[n.label])
for n in nt.nodes:
    if n.bl_idname == 'ShaderNodeBsdfGlossy':
        n.inputs['Color'].default_value = (0.75, 0.85, 1.0, 1.0)
        print("Glossy tinted slightly blue")

for o in bpy.data.objects:
    for mod in o.modifiers:
        if mod.type == 'SOLIDIFY':
            mod.show_render = False
print("Outline hulls disabled for Cycles (EEVEE-only technique)")

bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "demo_b_gemstone_hair_tammy_v3.blend"))
print("DEMO B TINT FIX DONE")
