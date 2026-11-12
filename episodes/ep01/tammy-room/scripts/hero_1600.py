# Hero re-render at INTERMEDIATE res (1600x686) with TAA 1.
# Full native res (2352x1008) OOM'd: two other lanes' Blenders hold ~2.5GB.
# 1600px = 1.47x minification (vs 2.45x at 960px) + TAA 1 (no temporal
# softening) — tests the sharpness hypothesis with modest memory.
# Full-res re-render stays owed for when the VM is quieter.
import bpy

WORKDIR = "/home/hatch/workspace/_tammy-room-cameramap-20261112"
bpy.ops.wm.open_mainfile(filepath=WORKDIR + "/tammy_room_cameramap.blend")
scene = bpy.context.scene
scene.render.resolution_x = 1600
scene.render.resolution_y = 686
scene.render.resolution_percentage = 100
scene.render.filepath = WORKDIR + "/renders/hero_v2_1600.png"
scene.eevee.taa_render_samples = 1
bpy.context.scene.camera = bpy.data.objects["HeroCam"]
bpy.ops.render.render(write_still=True)
print("HERO 1600 DONE:", scene.render.filepath)
