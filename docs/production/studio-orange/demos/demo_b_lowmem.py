"""Demo B low-memory render — opens the SAVED demo_b .blend (gem material,
lights, cameras already in it) and renders ONE angle at reduced settings.
The full-settings run OOM'd (exit 137) with 4 other lanes' Blender
processes alive; this cuts resolution/samples/bounces and disables the
heaviest modifiers, same pattern as Demo A's render_one_lowmem.py.
Usage: blender -b demo/out/demo_b_gemstone_hair_tammy.blend --python demo_b_lowmem.py -- front|back
"""
import bpy, os, sys

argv = sys.argv[sys.argv.index("--") + 1:]
tag = argv[0] if argv else 'front'
OUT = "/home/hatch/workspace/_studio-orange-20261112/demo/out"

sc = bpy.context.scene
sc.render.engine = 'CYCLES'
sc.cycles.device = 'CPU'
sc.cycles.samples = 16
sc.cycles.use_denoising = True
sc.cycles.max_bounces = 6
sc.cycles.glossy_bounces = 4
sc.cycles.transmission_bounces = 6
sc.cycles.transparent_max_bounces = 4
sc.render.resolution_x = 480
sc.render.resolution_y = 480
sc.render.resolution_percentage = 100
# (Blender 5.x removed render.tile_x/tile_y — Cycles tiles adaptively now)
sc.view_settings.view_transform = 'AgX'
sc.render.image_settings.file_format = 'PNG'

# low-memory: no subdivision at render, no data-transfer modifiers
for o in bpy.data.objects:
    for mod in o.modifiers:
        if mod.type == 'SUBSURF':
            mod.render_levels = 0
        if mod.type == 'DATA_TRANSFER':
            mod.show_render = False

# dress is out of the head close-up frame — hide it to shrink the BVH
dress = bpy.data.objects.get('TAMMY_dress')
if dress:
    dress.hide_render = True

cam = bpy.data.objects.get('GEM_cam_front' if tag == 'front' else 'GEM_cam_back')
sc.camera = cam
sc.render.filepath = os.path.join(OUT, f"gem_hair_tammy_{tag}.png")
sc.frame_set(1)
bpy.ops.render.render(write_still=True)
print(f"DEMO B LOWMEM RENDER DONE: {tag}")
sys.stdout.flush()
