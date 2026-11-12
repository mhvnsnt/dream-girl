"""Blender 5.2 scene builder for Dream Girl CUT 001R v2.

v2 changes: one BODY composite plane (no chest/hip inter-plane seams);
character planes trimmed to alpha bbox + 32px pad so canvas-edge mesh
lines cannot show. Animation / camera match v1 so frames are comparable.

Invoked by tools/cuts/build_cut.py via:
  blender -b --factory-startup --python cut001r_blender.py -- --repo ROOT --out OUT

2.5D cutout puppet: the approved Tammy pieces (same 940x2282 canvas) are
image planes, depth-sorted, parented to CHAR / HEAD empties, posed on twos
for 96 frames @ 24 fps, 1920x1080. Camera trucks in 4% and drifts 2% left.
Multiplane BG plates. EEVEE + compositor (bloom, grain, slight diffusion).
"""
from __future__ import annotations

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
    out = repo / "episodes/ep01/cut001r-tammy-puppet/cut001r-v2"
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
PIECES = REPO / "episodes/ep01/cut001r-tammy-puppet/pieces"
DERIVED = OUT / "derived"
PLATES = OUT / "plates"
FRAMES = OUT / "frames"
BLEND = OUT / "cut001r_v2.blend"
FRAMES.mkdir(parents=True, exist_ok=True)

# Figure: 940x2282 px. 2.28 BU tall, feet at z=0.
FIG_H = 2.28
FIG_W = FIG_H * (940 / 2282)

# Mid-shot: head to mid-thigh. Mid-thigh is ~0.45 of height from the feet
# (boots + legs end ~ y=1755/2282, mid-thigh a bit above that).
# Camera looks at z ≈ 1.45, covers z 0.85–2.28.


def clear_scene():
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)
    for block in list(bpy.data.meshes) + list(bpy.data.materials) + list(bpy.data.images) + list(bpy.data.cameras) + list(bpy.data.lights):
        if block.users == 0:
            bpy.data.batch_remove([block]) if False else None


def image_plane(name, path, depth, collection, location=(0.0, 0.0, FIG_H / 2), scale=None):
    path = Path(path)
    img = bpy.data.images.load(str(path), check_existing=True)
    w, h = img.size
    aspect = w / float(h)
    bpy.ops.mesh.primitive_plane_add(size=1, location=(location[0], depth, location[2]))
    obj = bpy.context.active_object
    obj.name = name
    # Default plane lies in XY. Rotate so it stands in XZ, facing -Y (camera).
    obj.rotation_euler = (math.pi / 2, 0, 0)
    if scale is None:
        obj.scale = (aspect * FIG_H, FIG_H, 1)
    else:
        obj.scale = scale
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    obj.location.y = depth

    mat = bpy.data.materials.new(name=f"{name}_MAT")
    mat.use_nodes = True
    nt = mat.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = img
    tex.interpolation = "Closest"  # keep the ink crisp
    nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
    nt.links.new(tex.outputs["Alpha"], bsdf.inputs["Alpha"])
    if "Emission Color" in bsdf.inputs:
        nt.links.new(tex.outputs["Color"], bsdf.inputs["Emission Color"])
        bsdf.inputs["Emission Strength"].default_value = 0.15
    elif "Emission" in bsdf.inputs:
        nt.links.new(tex.outputs["Color"], bsdf.inputs["Emission"])
        if "Emission Strength" in bsdf.inputs:
            bsdf.inputs["Emission Strength"].default_value = 0.15
    if "Roughness" in bsdf.inputs:
        bsdf.inputs["Roughness"].default_value = 0.7
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.1
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    mat.blend_method = "BLEND"
    if hasattr(mat, "surface_render_method"):
        mat.surface_render_method = "BLENDED"
    if hasattr(mat, "shadow_method"):
        mat.shadow_method = "NONE"
    obj.data.materials.append(mat)
    # no shadow caster
    if hasattr(obj, "visible_shadow"):
        obj.visible_shadow = False
    collection.objects.link(obj)
    if obj.name in bpy.context.scene.collection.objects:
        bpy.context.scene.collection.objects.unlink(obj)
    return obj


def empty(name, loc, collection):
    e = bpy.data.objects.new(name, None)
    e.empty_display_type = "PLAIN_AXES"
    e.location = loc
    collection.objects.link(e)
    return e


def action_fcurves(action):
    """Yield fcurves from a legacy or Blender 5 layered Action."""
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


def set_all_interp(obj, interp):
    ad = obj.animation_data
    if not ad or not ad.action:
        return
    for fc in action_fcurves(ad.action):
        for kp in fc.keyframe_points:
            kp.interpolation = interp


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


def ensure_engine(scene):
    engines = {e.bl_idname for e in bpy.types.RenderEngine.__subclasses__()} if False else set()
    # Prefer the 5.x name, then EEVEE Next (4.2).
    for name in ("BLENDER_EEVEE", "BLENDER_EEVEE_NEXT"):
        try:
            scene.render.engine = name
            return name
        except Exception:
            continue
    scene.render.engine = "BLENDER_EEVEE"
    return scene.render.engine


def build():
    # factory-startup already gave us a clean default scene; just wipe objects.
    clear_scene()
    scene = bpy.context.scene
    if scene.world is None:
        world = bpy.data.worlds.new("World")
        scene.world = world
    engine = ensure_engine(scene)
    print("ENGINE", engine)
    scene.render.resolution_x = 1920
    scene.render.resolution_y = 1080
    scene.render.resolution_percentage = 100
    scene.render.fps = 24
    scene.render.fps_base = 1.0
    scene.frame_start = 1
    scene.frame_end = 96
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.render.filepath = str(FRAMES / "f")
    scene.render.film_transparent = False
    scene.eevee.taa_render_samples = 8
    if hasattr(scene.eevee, "use_shadows"):
        scene.eevee.use_shadows = False
    scene.render.use_compositing = True
    scene.render.use_sequencer = False
    scene.world.use_nodes = True
    bg = scene.world.node_tree.nodes.get("Background")
    if bg:
        bg.inputs[0].default_value = (0.95, 0.82, 0.88, 1)
        bg.inputs[1].default_value = 0.6

    col = bpy.data.collections.new("CUT001R")
    scene.collection.children.link(col)

    # Multiplane depths (Y, camera at negative Y looking +Y? we'll put camera at -Y)
    # far BG more negative? Camera at y=-cam, looking toward +Y (world origin).
    # So larger Y = closer to camera? If camera is at y=-3 looking at 0, objects
    # at y=0 are further than objects at y=-1. Wait: camera at -3, look at 0:
    # objects at y=-0.5 are closer to camera than objects at y=0.
    Y_BG1 = 1.6
    Y_BG2 = 0.35
    Y_HAIR_BACK = 0.06
    Y_BODY = 0.00
    Y_ARM = -0.01
    Y_HEAD = -0.02
    Y_HAIR_FRONT = -0.04
    Y_FX = -0.08

    # BG plates: 2304x1296 (16:9). Make them large enough for overscan + truck.
    # At z centered ~1.45, width covers more than the frame.
    def plate(name, path, depth, width=5.4):
        img = bpy.data.images.load(str(path), check_existing=True)
        w, h = img.size
        aspect = w / float(h)
        bpy.ops.mesh.primitive_plane_add(size=1, location=(0.0, depth, 1.35))
        obj = bpy.context.active_object
        obj.name = name
        obj.rotation_euler = (math.pi / 2, 0, 0)
        obj.scale = (width, width / aspect, 1)
        bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
        obj.location = (0.0, depth, 1.35)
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
        nt.links.new(bsdf.outputs["BSDF"], outn.inputs["Surface"])
        mat.blend_method = "BLEND"
        if hasattr(mat, "surface_render_method"):
            mat.surface_render_method = "BLENDED"
        obj.data.materials.append(mat)
        col.objects.link(obj)
        if obj.name in scene.collection.objects:
            scene.collection.objects.unlink(obj)
        return obj

    plate("BG1_FAR", PLATES / "bg1-far-wall.png", Y_BG1, width=6.2)
    plate("BG2_NEAR", PLATES / "bg2-near-shelf.png", Y_BG2, width=5.6)

    char = empty("CHAR", (0.0, 0.0, 0.0), col)
    head_ctl = empty("HEAD", (0.0, 0.0, 1.80), col)
    head_ctl.parent = char
    hairb_ctl = empty("HAIR_BACK", (0.0, 0.0, 1.6), col)
    hairb_ctl.parent = char
    hairf_ctl = empty("HAIR_FRONT", (0.0, 0.0, 1.9), col)
    hairf_ctl.parent = head_ctl

    def add_piece(name, path, depth, parent):
        obj = image_plane(name, path, depth, col)
        # unparented plane is already at z=FIG_H/2, y=depth. Parent to empty
        # without moving in world space.
        obj.parent = parent
        # keep world transform
        obj.matrix_parent_inverse = parent.matrix_world.inverted()
        return obj

    import json
    man = json.loads((DERIVED / "plane_manifest.json").read_text())
    CANVAS_W, CANVAS_H = man["canvas"]
    PAD = man["pad"]
    FIG_W = FIG_H * (CANVAS_W / CANVAS_H)

    def place_layer(name, key, depth, parent):
        info = man["layers"][key]
        path = OUT / info["file"]
        l, t, r, b = info["bbox"]
        pw, ph = r - l + 2 * PAD, b - t + 2 * PAD
        cx = (l + r) / 2.0
        cy = (t + b) / 2.0
        world_x = (cx / CANVAS_W - 0.5) * FIG_W
        world_z = FIG_H * (1.0 - cy / CANVAS_H)
        plane_w = pw / CANVAS_W * FIG_W
        plane_h = ph / CANVAS_H * FIG_H
        obj = image_plane(
            name,
            path,
            depth,
            col,
            location=(world_x, 0.0, world_z),
            scale=(plane_w, plane_h, 1),
        )
        # image_plane uses size=1 then scale (aspect*FIG_H, FIG_H) by default;
        # we passed scale=(plane_w, plane_h, 1) which is applied before
        # transform_apply. Re-set location after apply (image_plane overwrites y).
        obj.location = (world_x, depth, world_z)
        obj.parent = parent
        obj.matrix_parent_inverse = parent.matrix_world.inverted()
        return obj

    place_layer("HAIR_BACK", "HAIR_BACK", Y_HAIR_BACK, hairb_ctl)
    place_layer("BODY", "BODY", Y_BODY, char)
    head_open = place_layer("HEAD_OPEN", "HEAD_OPEN", Y_HEAD, head_ctl)
    head_half = place_layer("HEAD_HALF", "HEAD_HALF", Y_HEAD, head_ctl)
    head_closed = place_layer("HEAD_CLOSED", "HEAD_CLOSED", Y_HEAD, head_ctl)
    place_layer("HAIR_FRONT", "HAIR_FRONT", Y_HAIR_FRONT, hairf_ctl)

    # Petal / sparkle FX — small colored disks, on threes, drifting
    def disk(name, color, radius, loc):
        bpy.ops.mesh.primitive_circle_add(vertices=16, radius=radius, fill_type="NGON", location=loc)
        obj = bpy.context.active_object
        obj.name = name
        obj.rotation_euler = (math.pi / 2, 0, 0)
        mat = bpy.data.materials.new(name=f"{name}_MAT")
        mat.use_nodes = True
        bsdf = mat.node_tree.nodes.get("Principled BSDF")
        if bsdf:
            bsdf.inputs["Base Color"].default_value = (*color, 1)
            if "Emission Color" in bsdf.inputs:
                bsdf.inputs["Emission Color"].default_value = (*color, 1)
                bsdf.inputs["Emission Strength"].default_value = 2.0
            if "Alpha" in bsdf.inputs:
                bsdf.inputs["Alpha"].default_value = 0.85
        mat.blend_method = "BLEND"
        if hasattr(mat, "surface_render_method"):
            mat.surface_render_method = "BLENDED"
        obj.data.materials.append(mat)
        col.objects.link(obj)
        if obj.name in scene.collection.objects:
            scene.collection.objects.unlink(obj)
        return obj

    # Petals stay in the left/right margins and sit BEHIND the character
    # (Y=0.15) so they never occlude her body.
    Y_PETAL = 0.15
    petals = [
        disk("PETAL1", (1.0, 0.55, 0.7), 0.025, (-1.45, Y_PETAL, 1.95)),
        disk("PETAL2", (1.0, 0.7, 0.8), 0.02, (1.40, Y_PETAL, 2.00)),
        disk("PETAL3", (1.0, 0.6, 0.75), 0.018, (-1.25, Y_PETAL, 1.25)),
    ]
    sparkle = disk("SPARKLE", (1.0, 0.95, 0.8), 0.018, (0.12, Y_FX - 0.02, 1.95))
    sparkle.hide_render = True

    # ---- animation on twos (stepped) ----
    def hold(obj, path, frame, value):
        key(obj, path, frame, value, interp="CONSTANT")

    # CHAR weight shift + breath. Values are small, in BU.
    # G1 f1 settle weight L; G2 f13 breath peak; G3 f25 shift start;
    # G4 f37 mid; G5 f48 settled right; G6 f72 turned (char body stays).
    # Animate every 2 frames from a simple lerp of the keys, stepped.

    def lerp(a, b, t):
        return a + (b - a) * t

    # Body x (weight), z scale-ish via z location for breath (tiny), rotation z for counter
    # We'll key location and rotation_euler on CHAR every 2 frames.
    keys = {
        1:  dict(x=-0.015, z=0.0,  rz=0.0,   breath=0.0),
        13: dict(x=-0.015, z=0.008, rz=0.0,   breath=1.0),
        25: dict(x=-0.010, z=0.0,  rz=0.0,   breath=0.0),
        37: dict(x=0.015,  z=0.0,  rz=-0.04, breath=0.2),
        48: dict(x=0.030,  z=0.0,  rz=-0.052, breath=0.0),
        72: dict(x=0.030,  z=0.0,  rz=-0.052, breath=0.0),
        96: dict(x=0.030,  z=0.0,  rz=-0.052, breath=0.0),
    }
    kframes = sorted(keys)
    for f in range(1, 97, 2):
        # find segment
        a = max(k for k in kframes if k <= f)
        b = min((k for k in kframes if k >= f), default=a)
        t = 0 if b == a else (f - a) / (b - a)
        ka, kb = keys[a], keys[b]
        x = lerp(ka["x"], kb["x"], t)
        z = lerp(ka["z"], kb["z"], t)
        rz = lerp(ka["rz"], kb["rz"], t)
        hold(char, "location", f, Vector((x, 0.0, z)))
        hold(char, "rotation_euler", f, (0.0, 0.0, rz))

    # Head turn: f49-72 from 3/4-away (small +Y rot) to facing camera (0).
    # We only have a front drawing, so this is a modest 2.5D yaw, labeled as such.
    # Yaw is around Z (up). Rotation around Y would just spin the drawing
    # in screen space. Start ~16° off-axis so the front drawing reads as
    # slightly away; settle to 0 (facing camera) by G6 / f72.
    YAW0, YAW1 = 0.28, 0.0
    PITCH0, PITCH1 = 0.0, -0.035  # slight chin lift
    for f in range(1, 49, 2):
        hold(head_ctl, "rotation_euler", f, (PITCH0, 0.0, YAW0))
    for f in range(49, 73, 2):
        tt = (f - 49) / (72 - 49)
        te = tt * tt * (3 - 2 * tt)
        yaw = lerp(YAW0, YAW1, te)
        pitch = lerp(PITCH0, PITCH1, te)
        hold(head_ctl, "rotation_euler", f, (pitch, 0.0, yaw))
    for f in range(73, 97, 2):
        hold(head_ctl, "rotation_euler", f, (PITCH1, 0.0, YAW1))

    # Hair lag: H-01 at f33-34, H-02 at f95-96, plus a little continuous sway
    for f in range(1, 97, 2):
        sway = 0.012 * math.sin((f - 1) / 96 * math.pi * 2)
        lag = 0.0
        if 33 <= f <= 34:
            lag = 0.025  # H-01
        if 95 <= f <= 96:
            lag = 0.018  # H-02
        hold(hairb_ctl, "rotation_euler", f, (0.0, 0.0, sway + lag))
        hold(hairf_ctl, "rotation_euler", f, (0.0, 0.0, sway * 0.6))

    # Blink visibility: open default; half f73-76, closed f77-84, half f85-88, open f89-96
    def vis(obj, frame, hidden):
        # Scale-to-zero is reliable in Blender 5; hide_render keys were
        # written correctly but did not evaluate on these layered actions.
        hold(obj, "scale", frame, (0.0, 0.0, 0.0) if hidden else (1.0, 1.0, 1.0))
        hold(obj, "hide_render", frame, hidden)

    for f in range(1, 97):
        # only need keys at state changes and start
        pass
    def set_eyes(frame, state):
        vis(head_open, frame, state != "open")
        vis(head_half, frame, state != "half")
        vis(head_closed, frame, state != "closed")

    set_eyes(1, "open")
    set_eyes(73, "half")
    set_eyes(77, "closed")
    set_eyes(85, "half")
    set_eyes(89, "open")

    # Petal drift on threes (simple path)
    petal_paths = [
        ((-1.45, 1.95), (-1.15, 1.55)),
        ((1.40, 2.00), (1.55, 1.55)),
        ((-1.25, 1.25), (-1.00, 0.90)),
    ]
    for p, ((x0, z0), (x1, z1)) in zip(petals, petal_paths):
        p.animation_data_clear()
        for f in range(1, 97, 3):
            tt = (f - 1) / 95
            hold(p, "location", f, Vector((x0 + (x1 - x0) * tt, 0.15, z0 + (z1 - z0) * tt)))
    # sparkle appears f85-92
    vis(sparkle, 1, True)
    vis(sparkle, 85, False)
    vis(sparkle, 93, True)
    hold(sparkle, "location", 85, Vector((0.42, Y_FX - 0.02, 2.05)))
    hold(sparkle, "location", 92, Vector((0.48, Y_FX - 0.02, 2.10)))

    # Camera — mid-shot, eye-level, truck in 4%, drift 2% left
    cam_data = bpy.data.cameras.new("CAM")
    cam_data.lens = 50
    cam_data.sensor_width = 36
    cam = bpy.data.objects.new("CAM", cam_data)
    col.objects.link(cam)
    scene.camera = cam
    # Start: y = -3.35, z = 1.52, x = 0.05 (character slightly right of center)
    # End: 4% closer (y *= 0.96), 2% left (x -= 0.08)
    # Aim at an eye-height target so we don't depend on Euler-order memory.
    target = empty("CAM_TARGET", (0.0, 0.0, 1.58), col)
    con = cam.constraints.new("TRACK_TO")
    con.target = target
    con.track_axis = "TRACK_NEGATIVE_Z"
    con.up_axis = "UP_Y"
    start = Vector((0.04, -3.15, 1.62))
    end = Vector((0.04 - 0.08, -3.15 * 0.96, 1.62))
    for f in range(1, 97):
        t = (f - 1) / 95
        loc = start.lerp(end, t)
        cam.location = loc
        cam.keyframe_insert("location", frame=f)
        # linear camera (real drift, not stepped)
    set_all_interp(cam, "LINEAR")

    # Light
    sun = bpy.data.lights.new("KEY", "SUN")
    sun.energy = 1.2
    sun.color = (1.0, 0.96, 0.94)
    sun_o = bpy.data.objects.new("KEY", sun)
    sun_o.rotation_euler = (math.radians(55), math.radians(-20), math.radians(15))
    col.objects.link(sun_o)
    fill = bpy.data.lights.new("FILL", "AREA")
    fill.energy = 40
    fill.color = (1.0, 0.85, 0.95)
    fill_o = bpy.data.objects.new("FILL", fill)
    fill_o.location = (-1.6, -2.0, 2.0)
    col.objects.link(fill_o)

    # Compositor (Blender 5.2: compositing_node_group, no Scene.node_tree)
    ng = bpy.data.node_groups.new("CUT001R_COMP", "CompositorNodeTree")
    scene.compositing_node_group = ng
    rl = ng.nodes.new("CompositorNodeRLayers")
    rl.location = (0, 0)
    glare = ng.nodes.new("CompositorNodeGlare")
    glare.location = (240, 40)
    try:
        glare.inputs["Type"].default_value = "Bloom"
        glare.inputs["Quality"].default_value = "Medium"
        glare.inputs["Highlights Threshold"].default_value = 0.75
        glare.inputs["Strength"].default_value = 0.45
        glare.inputs["Size"].default_value = 0.45
    except Exception as e:
        print("glare sockets:", e)
    blur = ng.nodes.new("CompositorNodeBlur")
    blur.location = (240, -200)
    try:
        blur.inputs["Size"].default_value = (1.0, 1.0)
        blur.inputs["Type"].default_value = "Gaussian"
    except Exception as e:
        print("blur sockets:", e)
    mixb = ng.nodes.new("ShaderNodeMixRGB")
    mixb.blend_type = "MIX"
    mixb.inputs[0].default_value = 0.08  # slight diffusion
    mixb.location = (500, 0)
    # Film grain: overlay white noise (stable enough; ffmpeg also adds a little)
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

    # Color management
    scene.view_settings.view_transform = "Standard"
    scene.view_settings.look = "None"
    scene.view_settings.exposure = 0.05
    scene.view_settings.gamma = 1.0

    bpy.ops.wm.save_as_mainfile(filepath=str(BLEND))
    print(f"SAVED {BLEND}")


if __name__ == "__main__":
    build()
    # Render is done by the orchestrator (so we can time / resume).
    print("SCENE-READY")
