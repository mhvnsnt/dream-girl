#!/usr/bin/env python3
"""TAMMY RIG v4 FIX — gate render: one still per invocation (EEVEE, lean).
Usage: xvfb-run -a env -u PYTHONPATH blender -b --factory-startup \
  --python scripts/render_gate.py -- --blend <blend> --shot face_front \
  --out renders/gate_face_front.png [--scale 0.5] [--taa 2] [--no-shadows] [--no-subsurf]
Shots: face_front, face_34, body_front, body_side. ORTHO cameras, head target
(0,0,1.46) for face; body target (0,0,0.85). Character faces -Y.
"""
import bpy, sys, argparse, os
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser()
ap.add_argument("--blend", required=True)
ap.add_argument("--shot", required=True,
                choices=["face_front", "face_34", "body_front", "body_side"])
ap.add_argument("--out", required=True)
ap.add_argument("--scale", type=float, default=0.5)
ap.add_argument("--taa", type=int, default=2)
ap.add_argument("--no-shadows", action="store_true")
ap.add_argument("--no-subsurf", action="store_true")
ap.add_argument("--subsurf-one", action="store_true",
                help="keep only ONE subsurf at level 1 (set the other to 0) — 4x, not 16x")
ap.add_argument("--no-datatransfer", action="store_true",
                help="disable DATA_TRANSFER modifiers (test if the Xrd proxy normals are stale)")
args = ap.parse_args(argv)

bpy.ops.wm.open_mainfile(filepath=args.blend)
print("LOADED", args.blend, flush=True)
print("OBJECTS:", sorted(o.name for o in bpy.data.objects), flush=True)

# Hide all grease-pencil overlays/guides.
for o in bpy.data.objects:
    if o.type == 'GREASEPENCIL':
        o.hide_render = True
        print("HIDE GP", o.name, flush=True)

# Subsurf: none / one (4x) / both (16x, OOMs on this VM).
subsurfs = [m for o in bpy.data.objects for m in o.modifiers if m.type == 'SUBSURF']
for o in bpy.data.objects:
    for m in o.modifiers:
        if m.type == 'SUBSURF':
            print("SUBSURF %s.%s render=%d" % (o.name, m.name, m.render_levels), flush=True)
            if args.no_subsurf:
                m.render_levels = 0
                m.levels = 0
if args.subsurf_one and len(subsurfs) >= 2:
    subsurfs[0].render_levels = 0
    subsurfs[0].levels = 0
    print("SUBSURF-ONE: %s set to 0, %s stays %d" % (
        subsurfs[0].name, subsurfs[1].name, subsurfs[1].render_levels), flush=True)

# Data-transfer test: disable the Xrd proxy normal transfer.
if args.no_datatransfer:
    for o in bpy.data.objects:
        for m in o.modifiers:
            if m.type == 'DATA_TRANSFER':
                m.show_render = False
                m.show_viewport = False
                print("DT DISABLED %s.%s" % (o.name, m.name), flush=True)

# Lights: use v4 lights if present.
for name, energy in (("v4_key", 800.0), ("v4_fill", 300.0), ("v4_rim", 500.0)):
    li = bpy.data.objects.get(name)
    if li and li.type == 'LIGHT':
        li.data.energy = energy
        print("LIGHT %s energy=%s" % (name, energy), flush=True)

# Neutral grey world (judge skin tone honestly).
world = bpy.data.worlds.get("World") or bpy.data.worlds.new("World")
bpy.context.scene.world = world
world.use_nodes = True
bg = world.node_tree.nodes.get("Background")
if bg:
    bg.inputs[0].default_value = (0.5, 0.5, 0.5, 1.0)
    bg.inputs[1].default_value = 1.0

SHOTS = {
    # name: (cam_loc, target, ortho_scale, res_x, res_y)
    "face_front": ((0.0, -5.0, 1.46), (0.0, 0.0, 1.46), 0.38, 640, 640),
    "face_34":    ((2.5, -4.330, 1.46), (0.0, 0.0, 1.46), 0.38, 640, 640),
    "body_front": ((0.0, -5.0, 0.85), (0.0, 0.0, 0.85), 1.95, 640, 960),
    "body_side":  ((5.0, 0.0, 0.85), (0.0, 0.0, 0.85), 1.95, 640, 960),
}
loc, tgt, ortho, rx, ry = SHOTS[args.shot]
sc = bpy.context.scene
cam_data = bpy.data.cameras.new("GATE_" + args.shot)
cam_data.type = 'ORTHO'
cam_data.ortho_scale = ortho
cam = bpy.data.objects.new("GATE_" + args.shot, cam_data)
sc.collection.objects.link(cam)
cam.location = Vector(loc)
direction = Vector(tgt) - Vector(loc)
cam.rotation_euler = direction.to_track_quat('-Z', 'Y').to_euler()
sc.camera = cam

sc.render.engine = "BLENDER_EEVEE"
sc.eevee.taa_render_samples = args.taa
if args.no_shadows:
    sc.eevee.use_shadows = False
    print("SHADOWS OFF", flush=True)
sc.render.resolution_x = int(rx * args.scale)
sc.render.resolution_y = int(ry * args.scale)
sc.render.resolution_percentage = 100
sc.render.film_transparent = False
print("SHOT %s RES %dx%d ORTHO %.2f TAA %d" % (
    args.shot, sc.render.resolution_x, sc.render.resolution_y, ortho, args.taa), flush=True)
sc.render.filepath = args.out
bpy.ops.render.render(write_still=True)
print("GATE RENDER OK -> %s (%d B)" % (args.out, os.path.getsize(args.out)), flush=True)
