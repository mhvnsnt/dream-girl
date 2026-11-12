#!/usr/bin/env python3
"""Face profile render — one still, EEVEE, lean. Nose profile check.
Usage: xvfb-run -a env -u PYTHONPATH blender -b --factory-startup
  --python scripts/render_profile.py -- --blend <blend> --out <png>
Camera at +X, target head centre (0,0,1.46), ORTHO 0.38. Character faces -Y,
so +X is the profile view (nose points left in frame).
"""
import bpy, sys, argparse, os
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser()
ap.add_argument("--blend", required=True)
ap.add_argument("--out", required=True)
ap.add_argument("--scale", type=float, default=0.5)
ap.add_argument("--taa", type=int, default=2)
args = ap.parse_args(argv)

bpy.ops.wm.open_mainfile(filepath=args.blend)
print("LOADED", args.blend, flush=True)

for o in bpy.data.objects:
    if o.type == 'GREASEPENCIL':
        o.hide_render = True

world = bpy.data.worlds.get("World") or bpy.data.worlds.new("World")
bpy.context.scene.world = world
world.use_nodes = True
bg = world.node_tree.nodes.get("Background")
if bg:
    bg.inputs[0].default_value = (0.5, 0.5, 0.5, 1.0)
    bg.inputs[1].default_value = 1.0

sc = bpy.context.scene
cam_data = bpy.data.cameras.new("PROFILE")
cam_data.type = 'ORTHO'
cam_data.ortho_scale = 0.38
cam = bpy.data.objects.new("PROFILE", cam_data)
sc.collection.objects.link(cam)
cam.location = Vector((5.0, 0.0, 1.46))
direction = Vector((0.0, 0.0, 1.46)) - Vector((5.0, 0.0, 1.46))
cam.rotation_euler = direction.to_track_quat('-Z', 'Y').to_euler()
sc.camera = cam

sc.render.engine = "BLENDER_EEVEE"
sc.eevee.taa_render_samples = args.taa
sc.render.resolution_x = int(640 * args.scale)
sc.render.resolution_y = int(640 * args.scale)
sc.render.resolution_percentage = 100
sc.render.film_transparent = False
sc.render.filepath = args.out
bpy.ops.render.render(write_still=True)
print("PROFILE RENDER OK -> %s (%d B)" % (args.out, os.path.getsize(args.out)), flush=True)
