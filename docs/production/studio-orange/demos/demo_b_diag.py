"""Demo B diagnostic — renders the v2 .blend with the inverted-hull outline
SOLIDIFY modifiers disabled (they are an EEVEE technique; suspect they
render as a solid black shell in Cycles) to find out what the black mass is.
Writes gem_hair_diag_nohull.png (front). If the face/body then read warm
brown, the hull is the culprit and the lowmem script gains a hull-disable
for the Cycles gem demo.
"""
import bpy, os, sys

OUT = "/home/hatch/workspace/_studio-orange-20261112/demo/out"
sc = bpy.context.scene

for o in bpy.data.objects:
    for mod in o.modifiers:
        if mod.type == 'SOLIDIFY':
            mod.show_render = False
        if mod.type == 'SUBSURF':
            mod.render_levels = 0
        if mod.type == 'DATA_TRANSFER':
            mod.show_render = False

dress = bpy.data.objects.get('TAMMY_dress')
if dress:
    dress.hide_render = True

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
sc.view_settings.view_transform = 'AgX'
sc.render.image_settings.file_format = 'PNG'
sc.camera = bpy.data.objects.get('GEM_cam_front')
sc.render.filepath = os.path.join(OUT, "gem_hair_diag_nohull.png")
sc.frame_set(1)
bpy.ops.render.render(write_still=True)
print("DEMO B DIAG DONE: no-hull front")
sys.stdout.flush()
