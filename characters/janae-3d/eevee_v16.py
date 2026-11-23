#!/usr/bin/env python3
"""Render ONE view in EEVEE (toon materials) from any janae blend into any outdir.
Usage: blender -b --python eevee_v16.py -- <view> <blend> <outdir>
  view: front | threeq | side | back | neckzoom | facezoom | facetight
One view per invocation (peak memory); EEVEE was OOM-killed twice while
other lanes' Blenders ran — run only when the VM is quiet.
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
VIEW = argv[0] if argv else "facezoom"
BLEND = argv[1] if len(argv) > 1 else "janae_v1_6.blend"
OUTDIR = argv[2] if len(argv) > 2 else "renders-v1_6"
SCALE = float(argv[3]) if len(argv) > 3 else 1.0  # 0.6 = 420x600, lighter on memory
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, OUTDIR)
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
    "facetight": ((NC_X, -DIST, 1.55), (radians(90), 0, 0), 0.30),
}
loc, rot, ortho = VIEWS[VIEW]

bpy.ops.wm.open_mainfile(filepath=os.path.join(HERE, BLEND))
scene = bpy.context.scene
# hide the Grease Pencil Line Art object for EEVEE: it is a Workbench-only
# decoration, it costs memory, and its black outlines are not part of the
# colour gate.
for ob in bpy.data.objects:
    if ob.type == "GPENCIL":
        ob.hide_render = True
        print("EEVEE_V16 hid GPENCIL:", ob.name)
scene.render.engine = "BLENDER_EEVEE"
scene.render.resolution_x = int(700 * SCALE)
scene.render.resolution_y = int(1000 * SCALE)
scene.render.image_settings.file_format = "PNG"
cd = bpy.data.cameras.new("ee_" + VIEW)
cd.type = "ORTHO"
cd.ortho_scale = ortho if ortho else TOTAL * 1.12
co = bpy.data.objects.new("ee_" + VIEW, cd)
co.location = loc
co.rotation_euler = rot
scene.collection.objects.link(co)
scene.camera = co
scene.render.filepath = os.path.join(OUT, "ee_" + VIEW + ".png")
bpy.ops.render.render(write_still=True)
print("EEVEE_V16 DONE:", VIEW, BLEND, OUTDIR, flush=True)
