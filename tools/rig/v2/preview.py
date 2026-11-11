"""Quick orthographic preview renders of a Tammy rig .blend (small JPGs for look-checks).
  <blender> -b --factory-startup -P tools/rig/v2/preview.py -- --blend X.blend --out DIR [--frame N]
        --view name:yaw_deg:centre_z:height_m[:w:h]  (repeatable; yaw 0 = front, 90 = her left side to camera)
"""
import math
import os
import sys

import bpy
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
blend, out, views, frame, hide, sets = None, None, [], None, [], []
for i, a in enumerate(argv):
    if a == "--blend":
        blend = argv[i + 1]
    if a == "--out":
        out = argv[i + 1]
    if a == "--view":
        views.append(argv[i + 1])
    if a == "--hide":
        hide = argv[i + 1].split(",")
    if a == "--set":
        sets.append(argv[i + 1])
    if a == "--frame":
        frame = int(argv[i + 1])
bpy.ops.wm.open_mainfile(filepath=os.path.abspath(blend))
sc = bpy.context.scene
for o in bpy.data.objects:
    if o.name.startswith("TAMMY_refs") or o.name.startswith("REF_") or (o.users_collection and any(c.name.startswith("TAMMY_refs") for c in o.users_collection)):
        o.hide_render = True
for c in bpy.data.collections:
    if "refs" in c.name.lower() or "widget" in c.name.lower() or c.name.startswith("WGT"):
        c.hide_render = True
for kv in sets:
    k, v = kv.split("=")
    bpy.data.objects["TAMMY_rig"].pose.bones["CTRL_master"][k] = int(v)
bpy.context.view_layer.update()
for n in hide:
    if n in bpy.data.objects:
        bpy.data.objects[n].hide_render = True
if frame is not None:
    sc.frame_set(frame)
sc.render.engine = "BLENDER_EEVEE"
sc.render.film_transparent = False
w = sc.world or bpy.data.worlds.new("w")
sc.world = w
w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.93, 0.92, 0.90, 1)
sc.view_settings.view_transform = "Standard"
cam_d = bpy.data.cameras.new("pv")
cam_d.type = "ORTHO"
cam = bpy.data.objects.new("pv", cam_d)
sc.collection.objects.link(cam)
sc.camera = cam
os.makedirs(out, exist_ok=True)
for v in views:
    p = v.split(":")
    name, yaw, cz, hgt = p[0], math.radians(float(p[1])), float(p[2]), float(p[3])
    W, H = (int(p[4]), int(p[5])) if len(p) > 5 else (480, 640)
    cx = float(p[6]) if len(p) > 6 else 0.0
    sc.render.resolution_x, sc.render.resolution_y = W, H
    cam_d.ortho_scale = hgt * max(W, H) / H
    d = Vector((math.sin(yaw), -math.cos(yaw), 0.0))
    cam.location = Vector((cx, 0, cz)) + d * 4.0
    cam.rotation_euler = (math.pi / 2, 0, yaw)
    sc.render.filepath = os.path.join(out, name + ".png")
    bpy.ops.render.render(write_still=True)
    print("PREVIEW", sc.render.filepath)
