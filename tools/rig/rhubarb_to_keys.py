#!/usr/bin/env python3
"""Rhubarb Lip Sync -> mouth swaps on a Tammy rig (3D anime rig, linked or local).

  rhubarb -f tsv -o line.tsv line.wav                 (https://github.com/DanielSWolf/rhubarb-lip-sync)
  <blender> shot.blend -b -P tools/rig/rhubarb_to_keys.py -- line.tsv [--rig TAMMY_rig] [--start 1] [--twos] [--save]

Reads Rhubarb TSV (time<TAB>shape) or JSON (-f json) and keys CTRL_face["mouth"] (an index
into the rig's mouth chart) with CONSTANT interpolation - a 2D mouth swap, never a blend.
The A-H/X -> chart index table is read from the rig itself (TAMMY_rig["dg_build"]["rhubarb"]),
so the mapping lives in one place. --twos snaps every key to an odd frame (animation on twos).
"""
import json
import sys

import bpy

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
src = argv[0]
opt = {"--rig": "TAMMY_rig", "--start": "1"}
for i, a in enumerate(argv):
    if a in opt:
        opt[a] = argv[i + 1]
TWOS, SAVE = "--twos" in argv, "--save" in argv
rig = next(o for o in bpy.data.objects if o.type == "ARMATURE" and o.name.startswith(opt["--rig"]))
build = json.loads(rig["dg_build"])
states = build["mouths"]
rh = build["rhubarb"]             # e.g. {"A": "CLOSED", ...}
fps = bpy.context.scene.render.fps / bpy.context.scene.render.fps_base
start = int(opt["--start"])
if src.endswith(".json"):
    cues = [(c["start"], c["value"]) for c in json.load(open(src))["mouthCues"]]
else:
    cues = []
    for ln in open(src):
        p = ln.strip().split("\t")
        if len(p) >= 2:
            cues.append((float(p[0]), p[1].strip()))
pb = rig.pose.bones["CTRL_face"]
last = None
n = 0
for t, shape in cues:
    f = start + round(t * fps)
    if TWOS and (f - start) % 2:
        f -= 1
    idx = states.index(rh.get(shape, "CLOSED"))
    if idx == last:
        continue
    pb["mouth"] = idx
    pb.keyframe_insert('["mouth"]', frame=f)
    last = idx
    n += 1
act = rig.animation_data.action if rig.animation_data else None
if act:
    for fc in getattr(act, "fcurves", []):
        if fc.data_path.endswith('["mouth"]'):
            for k in fc.keyframe_points:
                k.interpolation = "CONSTANT"
    try:     # Blender 4.4+ layered actions
        for layer in act.layers:
            for strip in layer.strips:
                for cb in strip.channelbags:
                    for fc in cb.fcurves:
                        if fc.data_path.endswith('["mouth"]'):
                            for k in fc.keyframe_points:
                                k.interpolation = "CONSTANT"
    except AttributeError:
        pass
print("RHUBARB: %d mouth swaps keyed on %s from %s (fps %.2f, twos=%s)" % (n, rig.name, src, fps, TWOS))
if SAVE:
    bpy.ops.wm.save_mainfile()
