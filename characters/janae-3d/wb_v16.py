#!/usr/bin/env python3
"""Workbench one-view render from any janae blend into renders-v1_6.
Usage: blender -b --python wb_v16.py -- <view> [blend]
  view: front | threeq | side | back | neckzoom | facezoom
Round-4 successor: the wb_* in renders-v1_6 were round-2 (stale) — re-render
them from the round-4 v1.6 blend so the board shows the landed build.
"""
import os
import sys
from math import radians

import bpy

try:
    sys.stdout.reconfigure(line_buffering=True)
except Exception:
    pass

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
VIEW = argv[0] if argv else "front"
BLEND = argv[1] if len(argv) > 1 else "janae_v1_6.blend"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "renders-v1_6")
os.makedirs(OUT, exist_ok=True)
TOTAL = 1.66
MID_Z = TOTAL * 0.52
DIST = 3.4
NC_X, NC_Y = 0.0, -0.089
CUT_Z_SCALED = 1.404

VIEWS = {
    "front": ((NC_X, -DIST, MID_Z), (radians(90), 0, 0), None),
    "threeq": ((NC_X - DIST * 0.72, -DIST * 0.72, MID_Z), (radians(90), 0, radians(-45)), None),
    "side": ((NC_X - DIST, NC_Y, MID_Z), (radians(90), 0, radians(-90)), None),
    "back": ((NC_X, DIST, MID_Z), (radians(90), 0, radians(180)), None),
    "neckzoom": ((NC_X - 1.2, NC_Y, CUT_Z_SCALED), (radians(90), 0, radians(-90)), 0.38),
    "facezoom": ((NC_X, -DIST, 1.53), (radians(90), 0, 0), 0.45),
}
loc, rot, ortho = VIEWS[VIEW]

bpy.ops.wm.open_mainfile(filepath=os.path.join(HERE, BLEND))
scene = bpy.context.scene
scene.render.engine = "BLENDER_WORKBENCH"
scene.display.shading.light = "STUDIO"
scene.display.shading.color_type = "MATERIAL"
scene.render.resolution_x = 700
scene.render.resolution_y = 1000
scene.render.image_settings.file_format = "PNG"
cd = bpy.data.cameras.new("wb_" + VIEW)
cd.type = "ORTHO"
cd.ortho_scale = ortho if ortho else TOTAL * 1.12
co = bpy.data.objects.new("wb_" + VIEW, cd)
co.location = loc
co.rotation_euler = rot
scene.collection.objects.link(co)
scene.camera = co
scene.render.filepath = os.path.join(OUT, "wb_" + VIEW + ".png")
bpy.ops.render.render(write_still=True)
print("WB_V16 DONE:", VIEW, BLEND, flush=True)
