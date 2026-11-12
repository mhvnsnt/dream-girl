"""Blender 5.2 scene for CUT 101 (Quezada, morning) — Pipeline V2.

Invoked as `python3 tools/cuts/build_cut.py cut101-v2`.

The character is a sequence of distinct drawn cels (genga + douga), not a
cutout puppet. Optional Grease Pencil line frames are imported from the
same on-model stroke construction when the 5.2 API allows it. Multiplane
BG + 50 mm MS eye-level camera, slow push-in on the mirror, CU last 2 s.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import bpy
from mathutils import Vector


def _args():
    argv = sys.argv
    if "--" in argv:
        argv = argv[argv.index("--") + 1 :]
    else:
        argv = []
    repo = Path(".").resolve()
    out = repo / "episodes/ep01/cut101-quezada-morning/cut101-v2"
    i = 0
    while i < len(argv):
        if argv[i] == "--repo":
            repo = Path(argv[i + 1]).resolve(); i += 2
        elif argv[i] == "--out":
            out = Path(argv[i + 1]).resolve(); i += 2
        else:
            i += 1
    return repo, out


REPO, OUT = _args()
DERIVED = OUT / "derived"
PLATES = OUT / "plates"
FRAMES = OUT / "frames"
BLEND = OUT / "cut101_v2.blend"
FRAMES.mkdir(parents=True, exist_ok=True)

FIG_H = 1.80  # 180 cm on the approved sheet


def clear_scene():
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)


def action_fcurves(action):
    if action is None:
        return
    fcurves = getattr(action, "fcurves", None)
    if fcurves is not None:
        yield from fcurves
        return
    for layer in getattr(action, "layers", []):
        for strip in layer.strips:
            for bag in getattr(strip, "channelbags", []):
                yield from bag.fcurves


def key(obj, data_path, frame, value, interp="CONSTANT"):
    if data_path.startswith("rotation"):
        obj.rotation_euler = value
    elif data_path == "location":
        obj.location = value
    elif data_path == "hide_render":
        obj.hide_render = value
        obj.hide_viewport = value
    elif data_path == "scale":
        obj.scale = value
    obj.keyframe_insert(data_path=data_path, frame=frame)
    ad = obj.animation_data
    if not ad or not ad.action:
        return
    base = data_path.split("[")[0]
    for fc in action_fcurves(ad.action):
        if fc.data_path != base and fc.data_path != data_path:
            continue
        for kp in fc.keyframe_points:
            if int(kp.co.x) == int(frame):
                kp.interpolation = interp


def empty(name, loc, collection):
    e = bpy.data.objects.new(name, None)
    e.empty_display_type = "PLAIN_AXES"
    e.location = loc
    collection.objects.link(e)
    return e


def ensure_engine(scene):
    for name in ("BLENDER_EEVEE", "BLENDER_EEVEE_NEXT"):
        try:
            scene.render.engine = name
            return name
        except Exception:
            continue
    scene.render.engine = "BLENDER_EEVEE"
    return scene.render.engine


def plate(name, path, depth, collection, width, z_center, emission=0.05):
    img = bpy.data.images.load(str(path), check_existing=True)
    w, h = img.size
    aspect = w / float(h)
    height = width / aspect
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0.0, depth, z_center))
    obj = bpy.context.active_object
    obj.name = name
    obj.rotation_euler = (math.pi / 2, 0, 0)
    obj.scale = (width, height, 1)
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    obj.location = (0.0, depth, z_center)
    mat = bpy.data.materials.new(name=f"{name}_MAT")
    mat.use_nodes = True
    nt = mat.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    outn = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = img
    tex.interpolation = "Linear"
    nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
    if "Alpha" in tex.outputs and "Alpha" in bsdf.inputs:
        nt.links.new(tex.outputs["Alpha"], bsdf.inputs["Alpha"])
    if "Roughness" in bsdf.inputs:
        bsdf.inputs["Roughness"].default_value = 1.0
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.0
    if "Emission Color" in bsdf.inputs:
        nt.links.new(tex.outputs["Color"], bsdf.inputs["Emission Color"])
        bsdf.inputs["Emission Strength"].default_value = emission
    nt.links.new(bsdf.outputs["BSDF"], outn.inputs["Surface"])
    mat.blend_method = "BLEND"
    if hasattr(mat, "surface_render_method"):
        mat.surface_render_method = "BLENDED"
    obj.data.materials.append(mat)
    collection.objects.link(obj)
    if obj.name in bpy.context.scene.collection.objects:
        bpy.context.scene.collection.objects.unlink(obj)
    return obj


def image_sequence_plane(name, first_path, frame_start, duration, depth, collection,
                         location, scale, emission=0.15, interpolation="Closest"):
    """A plane whose texture is a numbered PNG sequence (one cel per playback frame)."""
    img = bpy.data.images.load(str(first_path), check_existing=False)
    img.source = "SEQUENCE"
    img.filepath = str(first_path)
    bpy.ops.mesh.primitive_plane_add(size=1, location=(location[0], depth, location[2]))
    obj = bpy.context.active_object
    obj.name = name
    obj.rotation_euler = (math.pi / 2, 0, 0)
    obj.scale = scale
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    obj.location = (location[0], depth, location[2])
    mat = bpy.data.materials.new(name=f"{name}_MAT")
    mat.use_nodes = True
    nt = mat.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    outn = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = img
    tex.interpolation = interpolation
    iu = tex.image_user
    iu.frame_duration = duration
    iu.frame_start = frame_start
    iu.frame_offset = 0
    if hasattr(iu, "use_auto_refresh"):
        iu.use_auto_refresh = True
    nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
    nt.links.new(tex.outputs["Alpha"], bsdf.inputs["Alpha"])
    if "Emission Color" in bsdf.inputs:
        nt.links.new(tex.outputs["Color"], bsdf.inputs["Emission Color"])
        bsdf.inputs["Emission Strength"].default_value = emission
    if "Roughness" in bsdf.inputs:
        bsdf.inputs["Roughness"].default_value = 0.8
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.04
    nt.links.new(bsdf.outputs["BSDF"], outn.inputs["Surface"])
    mat.blend_method = "BLEND"
    if hasattr(mat, "surface_render_method"):
        mat.surface_render_method = "BLENDED"
    obj.data.materials.append(mat)
    if hasattr(obj, "visible_shadow"):
        obj.visible_shadow = False
    collection.objects.link(obj)
    if obj.name in bpy.context.scene.collection.objects:
        bpy.context.scene.collection.objects.unlink(obj)
    return obj


def add_stand_gp(collection, location):
    try:
        bpy.ops.object.grease_pencil_add(type="EMPTY")
    except Exception as e:
        print("GP add failed:", e)
        return None
    gp_obj = bpy.context.active_object
    gp_obj.name = "GP_STAND"
    gp_obj.location = location
    gp = gp_obj.data
    try:
        layer = gp.layers.new(name="Energy") if hasattr(gp, "layers") and hasattr(gp.layers, "new") else (
            gp.layers[0] if hasattr(gp, "layers") and len(list(gp.layers)) else None
        )
        if layer is None:
            print("GP: no layer API")
            return gp_obj
        for i in range(48):
            fr = 289 + i * 3
            if not (hasattr(layer, "frames") and hasattr(layer.frames, "new")):
                print("GP: no frames.new")
                break
            frame = layer.frames.new(fr)
            drawing = getattr(frame, "drawing", None)
            n_strokes = 8
            pts_all = []
            for s in range(n_strokes):
                pts = []
                ang0 = s * (math.tau / n_strokes)
                radius = 0.15 + 0.55 * (i / 47.0)
                for k in range(8):
                    ang = ang0 + k * 0.35
                    r = radius * (0.4 + k / 8.0)
                    pts.append((math.cos(ang) * r, 0.0, math.sin(ang) * r * 1.6))
                pts_all.append(pts)
            if drawing is not None and hasattr(drawing, "add_strokes"):
                drawing.add_strokes(sizes=[len(p) for p in pts_all])
                for si, pts in enumerate(pts_all):
                    stroke = drawing.strokes[si]
                    for pi, (x, y, z) in enumerate(pts):
                        stroke.points[pi].position = (x, y, z)
                        if hasattr(stroke.points[pi], "radius"):
                            stroke.points[pi].radius = 0.008
                        if hasattr(stroke.points[pi], "opacity"):
                            stroke.points[pi].opacity = 0.3 + 0.7 * (i / 47.0)
        print("GP: wrote energy drawings")
    except Exception as e:
        print("GP energy failed:", type(e).__name__, e)
    try:
        collection.objects.link(gp_obj)
        if gp_obj.name in bpy.context.scene.collection.objects:
            bpy.context.scene.collection.objects.unlink(gp_obj)
    except Exception as e:
        print("GP collection:", e)
    return gp_obj


def build():
    clear_scene()
    scene = bpy.context.scene
    if scene.world is None:
        scene.world = bpy.data.worlds.new("World")
    engine = ensure_engine(scene)
    print("ENGINE", engine)
    scene.render.resolution_x = 1920
    scene.render.resolution_y = 1080
    scene.render.resolution_percentage = 100
    scene.render.fps = 24
    scene.render.fps_base = 1.0
    scene.frame_start = 1
    scene.frame_end = 480
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.render.filepath = str(FRAMES / "f")
    scene.render.film_transparent = False
    scene.eevee.taa_render_samples = 4
    if hasattr(scene.eevee, "use_shadows"):
        scene.eevee.use_shadows = False
    scene.render.use_compositing = True
    scene.render.use_sequencer = False
    scene.world.use_nodes = True
    bg = scene.world.node_tree.nodes.get("Background")
    if bg:
        bg.inputs[0].default_value = (0.22, 0.20, 0.22, 1)
        bg.inputs[1].default_value = 0.7

    col = bpy.data.collections.new("CUT101")
    scene.collection.children.link(col)

    Y_BG, Y_REFLECT, Y_STAND, Y_SHAFT = 1.70, 1.10, 1.18, 0.45
    Y_SHADOW, Y_CEL, Y_FG = 0.20, 0.00, -1.15

    PLATE_W = 6.50
    PLATE_H = PLATE_W * (1440 / 2560)
    Z_CENTER = 0.28 * PLATE_H
    print(f"PLATE_W={PLATE_W:.3f} PLATE_H={PLATE_H:.3f} Z_CENTER={Z_CENTER:.3f}")

    plate("BG_ROOM", PLATES / "bg-room-v2.png", Y_BG, col, PLATE_W, Z_CENTER, emission=0.22)
    plate("MID_SHAFT", PLATES / "mid-shaft-v2.png", Y_SHAFT, col, PLATE_W, Z_CENTER, emission=0.40)
    plate("MID_SHADOW", PLATES / "mid-shadow-v2.png", Y_SHADOW, col, PLATE_W, Z_CENTER, emission=0.0)
    plate("FG_BED", PLATES / "fg-bed-v2.png", Y_FG, col, PLATE_W, Z_CENTER, emission=0.04)

    man_path = OUT / "drawings" / "MANIFEST.json"
    man = json.loads(man_path.read_text())
    CANVAS_W, CANVAS_H = man["canvas"]
    PAD = man["pad"]
    # Padded cel size
    cel_w, cel_h = CANVAS_W + 2 * PAD, CANVAS_H + 2 * PAD
    world_h = FIG_H * (cel_h / CANVAS_H)
    world_w = world_h * (cel_w / cel_h)
    # The source feet are at the bottom of the unpadded canvas; after pad, the
    # visual feet sit PAD px above the plane's bottom.
    # Plane center z so that unpadded feet land at z=0:
    # bottom of padded plane at z = center - world_h/2
    # feet are PAD/cel_h up from the bottom → z_feet = center - world_h/2 + world_h*(PAD/cel_h)
    # set z_feet = 0 → center = world_h/2 - world_h*(PAD/cel_h)
    z_center_cel = world_h / 2 - world_h * (PAD / cel_h)

    CHAR_X = -0.18
    q_first = OUT / "drawings" / "hold" / "f0001.png"
    if not q_first.exists():
        raise FileNotFoundError(f"Quezada sequence missing: {q_first}")
    print(f"QUEZADA first={q_first} resolve={q_first.resolve()}")
    quezada = image_sequence_plane(
        "QUEZADA_CELS",
        q_first,
        1, 480,
        Y_CEL, col,
        location=(CHAR_X, Y_CEL, z_center_cel),
        scale=(world_w, world_h, 1),
        emission=0.12,
    )

    # Reflection: a darkened, X-flipped copy of the same cel sequence, in the mirror.
    refl = image_sequence_plane(
        "REFLECTION_CELS",
        q_first,
        1, 480,
        Y_REFLECT, col,
        location=(1.28, Y_REFLECT, z_center_cel * 0.92),
        scale=(-world_w * 0.92, world_h * 0.92, 1),
        emission=0.05,
    )
    try:
        mat = refl.data.materials[0]
        nt = mat.node_tree
        bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
        hue = nt.nodes.new("ShaderNodeHueSaturation")
        hue.inputs["Value"].default_value = 0.55
        hue.inputs["Saturation"].default_value = 0.7
        tex = next(n for n in nt.nodes if n.type == "TEX_IMAGE")
        for link in list(nt.links):
            if link.from_node == tex and link.from_socket.name == "Color":
                nt.links.remove(link)
        nt.links.new(tex.outputs["Color"], hue.inputs["Color"])
        nt.links.new(hue.outputs["Color"], bsdf.inputs["Base Color"])
        if "Emission Color" in bsdf.inputs:
            nt.links.new(hue.outputs["Color"], bsdf.inputs["Emission Color"])
    except Exception as e:
        print("reflection tint:", e)

    # Stand cel sequence is f0001–f0480 (transparent until f289) so Blender
    # never looks for a missing numbered file (v1 magenta missing-texture).
    s_first = OUT / "drawings" / "stand" / "hold" / "f0001.png"
    if not s_first.exists():
        raise FileNotFoundError(f"Stand sequence missing: {s_first}")
    s_img = bpy.data.images.load(str(OUT / "drawings" / "stand" / "S-48.png"), check_existing=True)
    sw, sh = s_img.size
    print(f"STAND source size={sw}x{sh} first={s_first} exists={s_first.exists()}")
    stand_h = FIG_H * 1.05
    stand_w = stand_h * (sw / float(sh))
    stand_loc = (1.22, Y_STAND, stand_h / 2 + 0.08)
    stand = image_sequence_plane(
        "STAND_CELS",
        s_first,
        1, 480,
        Y_STAND, col,
        location=stand_loc,
        scale=(-stand_w, stand_h, 1),  # X-flip: match the reflection's handedness
        emission=0.65,
        interpolation="Linear",
    )
    key(stand, "scale", 1, (0.0, 0.0, 0.0), interp="CONSTANT")
    key(stand, "scale", 288, (0.0, 0.0, 0.0), interp="CONSTANT")
    key(stand, "scale", 289, (1.0, 1.0, 1.0), interp="CONSTANT")
    key(stand, "location", 289, Vector(stand_loc), interp="CONSTANT")
    key(stand, "location", 432, Vector(stand_loc), interp="CONSTANT")
    overlap = (1.32, Y_STAND, stand_h / 2 + 0.10)
    # Hand-overlap drift is a CAMERA + Stand placement move for the CU ending,
    # not a substitute for the T- drawings (those already include the head tilt).
    for i in range(24):
        fr = 433 + i * 2
        t = i / 23.0
        loc = (
            stand_loc[0] + (overlap[0] - stand_loc[0]) * t,
            stand_loc[1],
            stand_loc[2] + (overlap[2] - stand_loc[2]) * t,
        )
        key(stand, "location", fr, Vector(loc), interp="CONSTANT")
        key(stand, "scale", fr, (1.0, 1.0, 1.0), interp="CONSTANT")

    # Grease Pencil energy was tried in v1 and an earlier v2 pass; the strokes
    # read as black polygonal scribbles over the CU and fought the sheet art.
    # The Stand cel already carries the fire. Leave GP off.
    gp = None

    # Camera: MS eye-level 50 mm, slow push-in on the mirror, CU last 2 s.
    cam_data = bpy.data.cameras.new("CAM")
    cam_data.lens = 50
    cam_data.sensor_width = 36
    cam = bpy.data.objects.new("CAM", cam_data)
    col.objects.link(cam)
    scene.camera = cam
    target = empty("CAM_TARGET", (0.35, 0.9, 1.35), col)
    cns = cam.constraints.new("TRACK_TO")
    cns.target = target
    cns.track_axis = "TRACK_NEGATIVE_Z"
    cns.up_axis = "UP_Y"

    def cam_keys(frame, loc, tgt, interp="LINEAR"):
        key(cam, "location", frame, Vector(loc), interp=interp)
        key(target, "location", frame, Vector(tgt), interp=interp)

    cam_keys(1, (0.20, -3.30, 1.50), (0.35, 0.90, 1.32), interp="LINEAR")
    cam_keys(432, (0.55, -2.40, 1.48), (0.95, 1.05, 1.40), interp="LINEAR")
    cam_keys(433, (0.55, -2.38, 1.48), (0.95, 1.05, 1.40), interp="LINEAR")
    cam_keys(480, (0.95, -1.65, 1.58), (1.15, 1.15, 1.55), interp="LINEAR")

    # Compositor: bloom, diffusion, grain (Blender 5 compositing_node_group)
    try:
        ng = bpy.data.node_groups.new("CUT101_COMP", "CompositorNodeTree")
        scene.compositing_node_group = ng
        rl = ng.nodes.new("CompositorNodeRLayers")
        rl.location = (0, 0)
        glare = ng.nodes.new("CompositorNodeGlare")
        glare.location = (240, 80)
        try:
            glare.glare_type = "BLOOM"
        except Exception:
            try:
                glare.glare_type = "FOG_GLOW"
            except Exception:
                pass
        blur = ng.nodes.new("CompositorNodeBlur")
        blur.location = (240, -200)
        try:
            blur.inputs["Size"].default_value = (1.0, 1.0)
        except Exception as e:
            print("blur sockets:", e)
        mixb = ng.nodes.new("ShaderNodeMixRGB")
        mixb.blend_type = "MIX"
        mixb.inputs[0].default_value = 0.07
        mixb.location = (500, 0)
        noise = ng.nodes.new("ShaderNodeTexWhiteNoise")
        noise.location = (500, -240)
        mixg = ng.nodes.new("ShaderNodeMixRGB")
        mixg.blend_type = "OVERLAY"
        mixg.inputs[0].default_value = 0.05
        mixg.location = (720, 0)
        ng.interface.new_socket("Image", in_out="OUTPUT", socket_type="NodeSocketColor")
        go = ng.nodes.new("NodeGroupOutput")
        go.location = (960, 0)
        ng.links.new(rl.outputs["Image"], glare.inputs["Image"])
        ng.links.new(glare.outputs["Image"], mixb.inputs["Color1"])
        ng.links.new(rl.outputs["Image"], blur.inputs["Image"])
        ng.links.new(blur.outputs["Image"], mixb.inputs["Color2"])
        ng.links.new(mixb.outputs["Color"], mixg.inputs["Color1"])
        ng.links.new(noise.outputs["Color"], mixg.inputs["Color2"])
        ng.links.new(mixg.outputs["Color"], go.inputs["Image"])
        print("COMP: bloom+diffusion+grain")
    except Exception as e:
        print("COMP failed:", type(e).__name__, e)

    scene.view_settings.view_transform = "Standard"
    scene.view_settings.look = "None"
    scene.view_settings.exposure = 0.35
    scene.view_settings.gamma = 1.0

    bpy.ops.wm.save_as_mainfile(filepath=str(BLEND))
    print(f"SAVED {BLEND}")


if __name__ == "__main__":
    build()
    print("SCENE-READY")
