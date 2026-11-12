# Hero re-render at the plate's NATIVE resolution (2352x1008).
# Diagnosis: the 960x412 hero lost the ink (dark px 13.6% plate -> 2.9% hero,
# gradient halved) because the 2352px plate was minified 2.45x with Linear
# interpolation + mipmaps. Native res removes the minification blur.
# Does NOT overwrite hero_v1.png (kept as the low-res record).
import bpy

WORKDIR = "/home/hatch/workspace/_tammy-room-cameramap-20261112"
bpy.ops.wm.open_mainfile(filepath=WORKDIR + "/tammy_room_cameramap.blend")
scene = bpy.context.scene
scene.render.resolution_x = 2352
scene.render.resolution_y = 1008
scene.render.resolution_percentage = 100
scene.render.filepath = WORKDIR + "/renders/hero_v2_fullres.png"
scene.eevee.taa_render_samples = 8
bpy.context.scene.camera = bpy.data.objects["HeroCam"]
bpy.ops.render.render(write_still=True)
print("HERO FULLRES DONE:", scene.render.filepath)
