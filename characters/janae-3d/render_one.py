#!/usr/bin/env python3
"""Render ONE v1 view from the saved janae_v1.blend (single-view invocation
keeps peak memory down — the 5-view rerender was OOM-killed during threeq
while other lanes' Blenders ran concurrently).

Usage: blender -b --python render_one.py -- <view>
  view: front | threeq | side | back | neckzoom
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
VIEW = argv[0] if argv else "side"
BLEND = argv[1] if len(argv) > 1 else "janae_v1.blend"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "renders-v1")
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
}
loc, rot, ortho = VIEWS[VIEW]

bpy.ops.wm.open_mainfile(filepath=os.path.join(HERE, BLEND))
scene = bpy.context.scene
scene.render.engine = "BLENDER_EEVEE"
scene.render.resolution_x = 700
scene.render.resolution_y = 1000
scene.render.image_settings.file_format = "PNG"
cd = bpy.data.cameras.new(VIEW)
cd.type = "ORTHO"
cd.ortho_scale = ortho if ortho else TOTAL * 1.12
co = bpy.data.objects.new(VIEW, cd)
co.location = loc
co.rotation_euler = rot
scene.collection.objects.link(co)
scene.camera = co
scene.render.filepath = os.path.join(OUT, VIEW + ".png")
bpy.ops.render.render(write_still=True)
print("RENDER_ONE DONE:", VIEW, flush=True)
