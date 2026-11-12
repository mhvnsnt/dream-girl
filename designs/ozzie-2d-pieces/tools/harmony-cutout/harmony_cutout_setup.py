#!/usr/bin/env python3
"""Harmony Cutout Method — scaffold builder (Blender).

Builds the starting scaffold for a Harmony cutout puppet in Blender:
  - camera (ortho, 1280x1280 frame) + production grids
  - model reference plane (the approved sheet / clean neutral pose)
  - GP overlay object (GP_OVERLAY, empty, ready for tracing ON the clean pose)
  - GP frame guides (center cross, frame border, safe area 90%, field guides, perspective rays)
  - master peg (empty) + armature with the standard bone hierarchy (T-pose)
  - empty image planes named per the Harmony standard piece list (lane loads pieces onto them)

Usage (headless):
  xvfb-run -a blender -b --python harmony_cutout_setup.py -- \
      --out /path/to/character_cutout.blend \
      --name QUEZADA \
      [--model /path/to/turnaround-front.png]

The model image, if given, is loaded onto the reference plane. The reference
plane is the CLEAN NEUTRAL POSE (T-pose, arms out, facing forward) — the base
you cut the pieces from AND place the pieces on. If the turnaround's front view
is not a clean neutral pose, make one first before running this script.

GPv3 API pattern is proven on this VM (Blender 5.2): drawing.add_strokes([sizes])
+ stroke.points[i].position (NOT .co; NOT frame.strokes.new()).
"""
import argparse
import bpy
import sys

# ---------------------------------------------------------------- args
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(description="Harmony cutout scaffold builder")
ap.add_argument("--out", required=True, help="output .blend path")
ap.add_argument("--name", required=True, help="character name (used as a prefix)")
ap.add_argument("--model", default="", help="clean-neutral-pose model image path")
args = ap.parse_args(argv)

NAME = args.name.upper()

# ---------------------------------------------------------------- scene reset
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.resolution_x = 1280
scene.render.resolution_y = 1280
scene.render.resolution_percentage = 100
scene.render.engine = "BLENDER_EEVEE"
scene.unit_settings.system = "METRIC"

# ---------------------------------------------------------------- camera (ortho, front)
cam_data = bpy.data.cameras.new(f"{NAME}_CAM")
cam_data.type = "ORTHO"
cam_data.ortho_scale = 2.35
cam = bpy.data.objects.new(f"{NAME}_CAM", cam_data)
cam.location = (0.0, -5.0, 1.03)
cam.rotation_euler = (1.5707963, 0.0, 0.0)  # look along +Y
scene.collection.objects.link(cam)
scene.camera = cam

# ---------------------------------------------------------------- GP material (black, for overlays)
def make_gp_material(name="GP_Black"):
    return bpy.data.materials.new(name)


GP_MAT = make_gp_material()


def make_gp(name):
    gp = bpy.data.grease_pencils.new(name)
    ob = bpy.data.objects.new(name, gp)
    scene.collection.objects.link(ob)
    ob.data.materials.append(GP_MAT)
    # Set the GP color AFTER the material is assigned to the GP object —
    # mat.grease_pencil is None on a fresh material until then.
    try:
        GP_MAT.grease_pencil.color = (0.0, 0.0, 0.0, 1.0)
    except Exception as e:
        print(f"GP material color set skipped: {e} (assign a color in the UI if needed)")
    return gp, ob

def add_lines(gp, layer_name, lines):
    lyr = gp.layers.new(layer_name)
    fr = lyr.frames.new(0)
    d = fr.drawing
    sizes = [len(pl) for pl in lines]
    d.add_strokes(sizes)
    for si, pl in enumerate(lines):
        s = d.strokes[si]
        for i, p in enumerate(pl):
            s.points[i].position = p
    print(f"{gp.name}/{layer_name}: {len(lines)} strokes")

# ---------------------------------------------------------------- GP overlay (EMPTY — traced on the clean pose, FIRST)
gp, ob = make_gp(f"GP_OVERLAY_{NAME}")
# One empty layer, ready for the lane to trace the model on. The overlay is
# added FIRST; pieces are placed ON it. Never the other way around.
lyr = gp.layers.new("overlay_trace")
lyr.frames.new(0)
print(f"GP_OVERLAY_{NAME}: empty overlay layer ready (trace the clean pose here)")

# ---------------------------------------------------------------- GP frame guides
ZG = -0.08
gp2, ob2 = make_gp(f"GP_FRAME_GUIDES_{NAME}")
g = []
cx, cy, half = 0.0, 1.03, 1.175
g.append([(cx - half, cy, ZG), (cx + half, cy, ZG)])  # center cross H
g.append([(cx, cy - half, ZG), (cx, cy + half, ZG)])  # center cross V
g.append([(cx - half, cy - half, ZG), (cx + half, cy - half, ZG),
          (cx + half, cy + half, ZG), (cx - half, cy + half, ZG),
          (cx - half, cy - half, ZG)])  # frame border
s = half * 0.90
g.append([(cx - s, cy - s, ZG), (cx + s, cy - s, ZG),
          (cx + s, cy + s, ZG), (cx - s, cy + s, ZG),
          (cx - s, cy - s, ZG)])  # safe area 90%
for f in [10, 8, 6]:
    h = half * f / 12.0
    g.append([(cx - h, cy - h, ZG), (cx + h, cy - h, ZG),
              (cx + h, cy + h, ZG), (cx - h, cy + h, ZG),
              (cx - h, cy - h, ZG)])  # field guides 10F/8F/6F
vp = (0.0, 2.2)
g.append([(cx - half, cy - half, ZG), (cx + half, cy - half, ZG)])  # base line
for x in [-1.0, -0.5, 0.0, 0.5, 1.0]:
    g.append([(vp[0], vp[1], ZG), (x, cy - half, ZG)])  # perspective rays
add_lines(gp2, "frame_guides", g)

# ---------------------------------------------------------------- model reference plane (clean neutral pose)
if args.model:
    img = bpy.data.images.load(args.model)
    img.name = f"{NAME}_MODEL"
    # plane sized to the image aspect, height 2.0 BU, centred on the camera frame
    aspect = img.size[0] / img.size[1] if img.size[1] else 1.0
    w, h = 2.0 * aspect, 2.0
    mesh = bpy.data.meshes.new(f"{NAME}_MODEL_MESH")
    verts = [(-w / 2, 0, 1.03 - h / 2), (w / 2, 0, 1.03 - h / 2),
             (w / 2, 0, 1.03 + h / 2), (-w / 2, 0, 1.03 + h / 2)]
    mesh.from_pydata(verts, [], [(0, 1, 2, 3)])
    mesh.update()
    ob = bpy.data.objects.new(f"{NAME}_MODEL", mesh)
    scene.collection.objects.link(ob)
    # shadeless material showing the image (Emission = reads as 2D, no CG light)
    mat = bpy.data.materials.new(f"{NAME}_MODEL_MAT")
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    tex = mat.node_tree.nodes.new("ShaderNodeTexImage")
    tex.image = img
    emit = mat.node_tree.nodes.new("ShaderNodeEmission")
    out = mat.node_tree.nodes.get("Material Output")
    mat.node_tree.links.new(tex.outputs["Color"], emit.inputs["Color"])
    mat.node_tree.links.new(emit.outputs["Emission"], out.inputs["Surface"])
    if bsdf:
        mat.node_tree.nodes.remove(bsdf)
    ob.data.materials.append(mat)
    ob.location = (0.0, -0.10, 0.0)  # behind the puppet planes
    print(f"MODEL plane: {args.model} ({img.size[0]}x{img.size[1]}, aspect {aspect:.3f})")
else:
    print("No --model given: model reference plane NOT created (load the clean pose image first)")

# ---------------------------------------------------------------- master peg + armature (T-pose hierarchy)
master = bpy.data.objects.new(f"MASTER_PEG_{NAME}", None)
master.empty_display_type = "PLAIN_AXES"
scene.collection.objects.link(master)

arm_data = bpy.data.armatures.new(f"RIG_{NAME}")
arm = bpy.data.objects.new(f"RIG_{NAME}", arm_data)
arm.parent = master
scene.collection.objects.link(arm)
bpy.context.view_layer.objects.active = arm
bpy.ops.object.mode_set(mode="EDIT")

def bone(name, head, tail, parent=None):
    b = arm_data.edit_bones.new(name)
    b.head = head
    b.tail = tail
    if parent:
        b.parent = arm_data.edit_bones[parent]
    return b

# T-pose, character faces +Y, up is +Z. Heights in metres (182cm character).
bone("pelvis", (0, 0, 1.00), (0, 0, 1.10))
bone("spine", (0, 0, 1.10), (0, 0, 1.35), "pelvis")
bone("neck", (0, 0, 1.35), (0, 0, 1.48), "spine")
bone("head", (0, 0, 1.48), (0, 0, 1.72), "neck")
bone("shoulder.L", (-0.22, 0, 1.42), (-0.50, 0, 1.42), "spine")
bone("forearm.L", (-0.50, 0, 1.42), (-0.78, 0, 1.42), "shoulder.L")
bone("hand.L", (-0.78, 0, 1.42), (-0.95, 0, 1.42), "forearm.L")
bone("shoulder.R", (0.22, 0, 1.42), (0.50, 0, 1.42), "spine")
bone("forearm.R", (0.50, 0, 1.42), (0.78, 0, 1.42), "shoulder.R")
bone("hand.R", (0.78, 0, 1.42), (0.95, 0, 1.42), "forearm.R")
bone("thigh.L", (-0.12, 0, 1.00), (-0.12, 0, 0.55), "pelvis")
bone("shin.L", (-0.12, 0, 0.55), (-0.12, 0, 0.10), "thigh.L")
bone("foot.L", (-0.12, 0, 0.10), (-0.12, 0.08, 0.02), "shin.L")
bone("thigh.R", (0.12, 0, 1.00), (0.12, 0, 0.55), "pelvis")
bone("shin.R", (0.12, 0, 0.55), (0.12, 0, 0.10), "thigh.R")
bone("foot.R", (0.12, 0, 0.10), (0.12, 0.08, 0.02), "shin.R")
bpy.ops.object.mode_set(mode="OBJECT")
print(f"RIG_{NAME}: 17 bones, T-pose hierarchy, parented to MASTER_PEG_{NAME}")

# ---------------------------------------------------------------- empty piece planes (Harmony standard list)
# One plane per piece, named, positioned at the clean-pose location, NO image
# loaded — the lane loads each piece image onto its plane. Draw order is set
# by Z-offset (front pieces closer to the camera, i.e. more negative Y here
# since the camera looks along +Y from -Y). Order below is back → front.
PIECES = [
    # (name, centre (x, z), size (w, h), y-offset [front = more negative])
    ("BODY", (0.0, 0.95), (0.70, 1.10), 0.00),
    ("HEAD_BASE", (0.0, 1.60), (0.42, 0.48), -0.01),
    ("EAR_L", (-0.22, 1.58), (0.08, 0.12), -0.015),
    ("EAR_R", (0.22, 1.58), (0.08, 0.12), -0.015),
    ("NOSE", (0.0, 1.56), (0.08, 0.10), -0.02),
    ("EYE_L", (-0.09, 1.63), (0.10, 0.06), -0.02),
    ("EYE_R", (0.09, 1.63), (0.10, 0.06), -0.02),
    ("BROW_L", (-0.09, 1.70), (0.12, 0.04), -0.02),
    ("BROW_R", (0.09, 1.70), (0.12, 0.04), -0.02),
    ("MOUTH", (0.0, 1.48), (0.14, 0.05), -0.02),
    ("HAIR_BACK", (0.0, 1.62), (0.50, 0.60), 0.01),
    ("HAIR_FRONT", (0.0, 1.62), (0.50, 0.60), -0.03),
    ("ARM_L", (-0.36, 1.20), (0.16, 0.55), 0.00),
    ("ARM_R", (0.36, 1.20), (0.16, 0.55), 0.00),
    ("HAND_L", (-0.52, 0.92), (0.12, 0.16), -0.01),
    ("HAND_R", (0.52, 0.92), (0.12, 0.16), -0.01),
    ("LEG_L", (-0.12, 0.55), (0.20, 0.90), 0.00),
    ("LEG_R", (0.12, 0.55), (0.20, 0.90), 0.00),
    ("FOOT_L", (-0.12, 0.08), (0.14, 0.10), -0.01),
    ("FOOT_R", (0.12, 0.08), (0.14, 0.10), -0.01),
]
for pname, (cx, cz), (w, h), yoff in PIECES:
    mesh = bpy.data.meshes.new(f"{NAME}_{pname}_MESH")
    verts = [(-w / 2, 0, -h / 2), (w / 2, 0, -h / 2),
             (w / 2, 0, h / 2), (-w / 2, 0, h / 2)]
    mesh.from_pydata(verts, [], [(0, 1, 2, 3)])
    mesh.update()
    # UVs 0-1 so a loaded image maps cleanly
    uv = mesh.uv_layers.new(name="UVMap")
    uv.data[0].uv = (0, 0)
    uv.data[1].uv = (1, 0)
    uv.data[2].uv = (1, 1)
    uv.data[3].uv = (0, 1)
    ob = bpy.data.objects.new(f"{NAME}_{pname}", mesh)
    ob.location = (cx, yoff, cz)
    ob.parent = master
    scene.collection.objects.link(ob)
print(f"Piece planes: {len(PIECES)} created (no images — lane loads pieces onto them)")

# ---------------------------------------------------------------- save
bpy.ops.wm.save_as_mainfile(filepath=args.out)
print(f"SAVED scaffold: {args.out}")
print("NEXT: trace the clean pose onto GP_OVERLAY, load piece images onto the")
print("piece planes, place the pieces ON the overlay, then run the audit.")
