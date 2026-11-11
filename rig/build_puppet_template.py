#!/usr/bin/env python3
"""
Dream Girl — 2D cutout-puppet template builder (Blender 5.2, Grease Pencil v3).

Builds, deterministically and from scratch:
  * RIG armature mirroring the Gumball production puppet structure
    (see docs/puppet-structure-gumball.md) and the house construction
    grammar (Mochiichao RIG-AND-SHEET-SPEC §3): root stack, head comp,
    eye sandwich (white / pupil / lines / lid), mouth library, per-view
    art sets (FR / TQ / BK) swapped by a control — never flipped.
  * Swap controls: CTRL_MOUTH / CTRL_EYES bones carry int custom
    properties that drive Grease Pencil Time Offset modifiers in FIX
    mode (the Blender Manual's documented mouth-swap mechanism — the
    exact equivalent of Flash's `firstFrame` keying). CTRL_VIEW drives
    per-view object visibility. CTRL_GAZE moves both pupils through
    Copy-Location constraints.
  * A pose action (STD_STAND / WAVE / AKIMBO / HEAD_TILT) with markers,
    mirroring Gumball's labeled-timeline pose library.
  * A PUPPET empty as spin root: armature + all GP objects are parented
    to it, because GP armature deformation ignores the armature object's
    own transform. Rotate PUPPET to spin the puppet in 3D.

Usage:
  blender -b --factory-startup --python build_puppet_template.py -- \
      --out /path/to/file.blend [--art test|placeholder]

--art test       draws the full test character (proof puppet).
--art placeholder draws one neutral glyph per layer (clean template).

Sources: docs/puppet-structure-gumball.md (this repo),
docs/RIG-SYSTEM.md (this repo) for the full citation list.
"""
import bpy, math, sys, os
from mathutils import Vector, Matrix

# ----------------------------------------------------------------------------
# small helpers
# ----------------------------------------------------------------------------

def argv():
    args = {}
    a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    for i in range(0, len(a) - 1, 2):
        args[a[i].lstrip("-")] = a[i + 1]
    return args

def clean_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = 'BLENDER_EEVEE'
    sc.render.fps = 25                      # Gumball production rate (XFL doc)
    sc.render.resolution_x = 800
    sc.render.resolution_y = 800
    sc.render.image_settings.file_format = 'PNG'
    # world with an explicit Background node (a bare worlds.new() renders black)
    w = bpy.data.worlds.new("World")
    w.use_nodes = True
    bg = w.node_tree.nodes.get("Background")
    bg.inputs[0].default_value = (0.93, 0.93, 0.95, 1.0)
    bg.inputs[1].default_value = 1.0
    sc.world = w
    # flat 2D look insurance: a sun so any lit GP layer still reads
    sun = bpy.data.objects.new("SUN", bpy.data.lights.new("SUN", 'SUN'))
    sun.data.energy = 3.0
    sc.collection.objects.link(sun)
    sun.rotation_euler = (0.6, 0.2, 0.0)
    return sc

def gp_material(name, stroke=None, fill=None):
    """GP material. stroke=(r,g,b,a) or None; fill=(r,g,b,a) or None."""
    m = bpy.data.materials.new(name)
    bpy.data.materials.create_gpencil_data(m)
    g = m.grease_pencil
    if stroke:
        g.color = stroke
        try: g.show_stroke = True
        except Exception: pass
    else:
        try: g.show_stroke = False
        except Exception: pass
    if fill:
        g.fill_color = fill
        try: g.show_fill = True
        except Exception: pass
    else:
        try: g.show_fill = False
        except Exception: pass
    return m

def make_widget(name, kind):
    """Control widget meshes (the 'colored cones' animators click)."""
    import bmesh
    me = bpy.data.meshes.new(name)
    if kind == 'CONE':
        # pyramid cone pointing +Y, base at origin
        verts = [(0, 0.30, 0)]
        base = [(0.09 * math.cos(a), 0, 0.09 * math.sin(a)) for a in
                [i * math.pi / 3 for i in range(6)]]
        verts += base
        faces = [(0, 1 + i, 1 + (i + 1) % 6) for i in range(6)] + [(1, 2, 3, 4, 5, 6)]
        me.from_pydata(verts, [], faces)
    elif kind == 'CIRCLE':
        n = 16
        verts = [(0.09 * math.cos(i * 2 * math.pi / n), 0, 0.09 * math.sin(i * 2 * math.pi / n))
                 for i in range(n)]
        me.from_pydata(verts, [(i, (i + 1) % n) for i in range(n)], [])
    else:  # BOX
        s = 0.07
        verts = [(x, y, z) for x in (-s, s) for y in (0, 2 * s) for z in (-s, s)]
        faces = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
        me.from_pydata(verts, [], faces)
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    ob.hide_render = True
    return ob

# ----------------------------------------------------------------------------
# armature
# ----------------------------------------------------------------------------

# (name, head, tail, parent, palette, widget)
BONES = [
    ("ROOT",        (0, 0.00, 0),      (0, 0.14, 0),      None,    'THEME09', 'BOX'),
    ("hips",        (0, 0.90, 0),      (0, 1.02, 0),      "ROOT",  'THEME04', None),
    ("spine",       (0, 1.02, 0),      (0, 1.22, 0),      "hips",  'THEME04', None),
    ("chest",       (0, 1.22, 0),      (0, 1.42, 0),      "spine", 'THEME04', None),
    ("neck",        (0, 1.42, 0),      (0, 1.50, 0),      "chest", 'THEME04', None),
    ("head",        (0, 1.50, 0),      (0, 1.72, 0),      "neck",  'THEME04', None),
    ("head_top",    (0, 1.72, 0),      (0, 1.86, 0),      "head",  'THEME07', None),
    ("ear.L",       (-0.150, 1.58, 0), (-0.185, 1.62, 0), "head",  'THEME07', None),
    ("ear.R",       (0.150, 1.58, 0),  (0.185, 1.62, 0),  "head",  'THEME07', None),
    ("brow.L",      (-0.070, 1.665, -0.02), (-0.070, 1.695, -0.02), "head", 'THEME08', None),
    ("brow.R",      (0.070, 1.665, -0.02),  (0.070, 1.695, -0.02),  "head", 'THEME08', None),
    ("eye.L",       (-0.072, 1.585, -0.02), (-0.072, 1.635, -0.02), "head", 'THEME08', None),
    ("eye.R",       (0.072, 1.585, -0.02),  (0.072, 1.635, -0.02),  "head", 'THEME08', None),
    ("pupil.L",     (-0.072, 1.600, -0.03), (-0.072, 1.625, -0.03), "eye.L", 'THEME08', None),
    ("pupil.R",     (0.072, 1.600, -0.03),  (0.072, 1.625, -0.03),  "eye.R", 'THEME08', None),
    ("mouth",       (-0.035, 1.520, -0.02), (0.035, 1.520, -0.02),  "head", 'THEME08', None),
    ("hair_front",  (0, 1.845, -0.02), (0, 1.700, -0.02), "head_top", 'THEME07', None),
    ("hair_back",   (0, 1.860, 0.035), (0, 1.620, 0.035), "head_top", 'THEME07', None),
    ("hair_side.L", (-0.150, 1.800, 0), (-0.165, 1.560, 0), "head_top", 'THEME07', None),
    ("hair_side.R", (0.150, 1.800, 0),  (0.165, 1.560, 0),  "head_top", 'THEME07', None),
    ("arm_upper.L", (-0.150, 1.395, 0), (-0.300, 1.235, 0), "chest", 'THEME05', None),
    ("arm_fore.L",  (-0.300, 1.235, 0), (-0.365, 1.030, 0), "arm_upper.L", 'THEME05', None),
    ("hand.L",      (-0.365, 1.030, 0), (-0.385, 0.955, 0), "arm_fore.L", 'THEME05', None),
    ("arm_upper.R", (0.150, 1.395, 0),  (0.300, 1.235, 0),  "chest", 'THEME05', None),
    ("arm_fore.R",  (0.300, 1.235, 0),  (0.365, 1.030, 0),  "arm_upper.R", 'THEME05', None),
    ("hand.R",      (0.365, 1.030, 0),  (0.385, 0.955, 0),  "arm_fore.R", 'THEME05', None),
    ("leg_thigh.L", (-0.075, 0.905, 0), (-0.082, 0.510, 0), "hips", 'THEME06', None),
    ("leg_shin.L",  (-0.082, 0.510, 0), (-0.082, 0.095, 0), "leg_thigh.L", 'THEME06', None),
    ("foot.L",      (-0.082, 0.095, 0), (-0.082, 0.030, -0.085), "leg_shin.L", 'THEME06', None),
    ("leg_thigh.R", (0.075, 0.905, 0),  (0.082, 0.510, 0),  "hips", 'THEME06', None),
    ("leg_shin.R",  (0.082, 0.510, 0),  (0.082, 0.095, 0),  "leg_thigh.R", 'THEME06', None),
    ("foot.R",      (0.082, 0.095, 0),  (0.082, 0.030, -0.085), "leg_shin.R", 'THEME06', None),
    ("tail",        (0, 0.930, 0.030), (0.130, 0.780, 0.070), "hips", 'THEME07', None),
    # --- controls (the colored cones) ---
    ("CTRL_MOUTH",  (0.300, 1.560, -0.28), (0.300, 1.660, -0.28), "ROOT", 'THEME01', 'CONE'),
    ("CTRL_EYES",   (-0.300, 1.560, -0.28), (-0.300, 1.660, -0.28), "ROOT", 'THEME02', 'CONE'),
    ("CTRL_VIEW",   (0, 2.020, -0.28), (0, 2.120, -0.28), "ROOT", 'THEME03', 'CONE'),
    ("CTRL_GAZE",   (0, 1.610, -0.34), (0, 1.680, -0.34), "ROOT", 'THEME10', 'CIRCLE'),
]

def build_rig(widgets):
    arm = bpy.data.armatures.new("DG_RIG")
    rig = bpy.data.objects.new("RIG", arm)
    bpy.context.collection.objects.link(rig)
    bpy.context.view_layer.objects.active = rig
    bpy.ops.object.mode_set(mode='EDIT')
    for name, head, tail, parent, palette, wgt in BONES:
        eb = arm.edit_bones.new(name)
        eb.head = head; eb.tail = tail
        if parent:
            eb.parent = arm.edit_bones[parent]
    bpy.ops.object.mode_set(mode='OBJECT')
    for name, head, tail, parent, palette, wgt in BONES:
        pb = rig.pose.bones[name]
        try: pb.color.palette = palette
        except Exception: pass
        if wgt:
            pb.custom_shape = widgets[wgt]
            pb.custom_shape_scale_xyz = (1.4, 1.4, 1.4)
    # swap-control properties (the "click through the library" sliders)
    def set_prop(bone, prop, val, lo, hi, desc):
        pb = rig.pose.bones[bone]
        pb[prop] = val
        ui = pb.id_properties_ui(prop)
        ui.update(min=lo, max=hi, description=desc)
    set_prop("CTRL_MOUTH", "MOUTH", 1, 1, 10,
             "Mouth library frame: 1 REST 2 B/MBP 3 P/M 4 N/S/T/D 5 F/V 6 O1 7 O2 8 U/W/Q 9 L 10 SMILE")
    set_prop("CTRL_EYES", "EYES", 0, 0, 3,
             "Eye library: 0 OPEN 1 HALF 2 CLOSED/BLINK 3 HAPPY")
    set_prop("CTRL_VIEW", "VIEW", 1, 0, 2,
             "View set: 0 FRONT 1 THREE-QUARTER (master) 2 BACK")
    # gaze: pupils copy CTRL_GAZE offsets
    for side in ("L", "R"):
        c = rig.pose.bones[f"pupil.{side}"].constraints.new('COPY_LOCATION')
        c.target = rig; c.subtarget = "CTRL_GAZE"; c.use_offset = True
        c.target_space = 'WORLD'; c.owner_space = 'WORLD'
    return rig

def add_driver(obj, prop, rig, bone, cprop, expr, index=-1):
    fc = obj.driver_add(prop, index) if index >= 0 else obj.driver_add(prop)
    d = fc.driver; d.type = 'SCRIPTED'
    v = d.variables.new(); v.name = 'V'; v.type = 'SINGLE_PROP'
    v.targets[0].id_type = 'OBJECT'; v.targets[0].id = rig
    v.targets[0].data_path = f'pose.bones["{bone}"]["{cprop}"]'
    d.expression = expr
    return fc

def add_mod_driver(mod, rig, bone, cprop, expr):
    fc = mod.driver_add("offset")
    d = fc.driver; d.type = 'SCRIPTED'
    v = d.variables.new(); v.name = 'V'; v.type = 'SINGLE_PROP'
    v.targets[0].id_type = 'OBJECT'; v.targets[0].id = rig
    v.targets[0].data_path = f'pose.bones["{bone}"]["{cprop}"]'
    d.expression = expr
    return fc

# ----------------------------------------------------------------------------
# GP object construction
# ----------------------------------------------------------------------------

def new_gp(name, mats):
    bpy.ops.object.grease_pencil_add(type='EMPTY')
    ob = bpy.context.active_object
    ob.name = name
    for m in mats:
        ob.data.materials.append(m)
    return ob

def add_layer(ob, name):
    lay = ob.data.layers.new(name)
    lay.use_lights = False   # flat 2D cutout look — fills render at face value
    return lay

def draw_strokes(ob, layer, frame_no, strokes, group):
    """strokes: list of dicts {pts:[(x,y,z)...], mat:int, cyclic:bool, radius:float}
       Assigns weight 1.0 to `group` for every point."""
    lay = ob.data.layers[layer]
    fr = lay.frames.new(frame_no)
    dr = fr.drawing
    if not strokes:
        return dr
    dr.add_strokes([len(s["pts"]) for s in strokes])
    pos = dr.attributes['position']
    idx = 0
    all_idx = []
    for si, s in enumerate(strokes):
        st = dr.strokes[si]
        st.material_index = s.get("mat", 0)
        st.cyclic = s.get("cyclic", False)
        # GPv3 (Blender >= 5.1): fill is geometry, not material. A curve only
        # fills when its fill_id != 0 (Blender developer docs, GP release
        # notes), and the fill takes the STROKE's own fill_color. Unique id
        # per stroke so overlapping shapes in one drawing don't punch
        # even-odd holes in each other.
        matname = [k for k, v in MI.items() if v == s.get("mat", 0)][0]
        if matname != "INK":
            st.fill_id = si + 1
            st.fill_color = FILLS[matname]
        if matname in ("PUPIL", "BLUSH"):
            st.hide_stroke = True
        for p in s["pts"]:
            pos.data[idx].vector = p
            try: st.points[idx - sum(len(x["pts"]) for x in strokes[:si])].radius = s.get("radius", 0.008)
            except Exception: pass
            all_idx.append(idx); idx += 1
    if group:
        if group not in ob.vertex_groups:
            ob.vertex_groups.new(name=group)
        dr.set_vertex_weights(group, all_idx, [1.0] * len(all_idx))
    dr.tag_positions_changed()
    return dr

def armature_bind(ob, rig):
    mod = ob.modifiers.new("Armature", type='GREASE_PENCIL_ARMATURE')
    mod.object = rig
    return mod

# --- 2D shape helpers (character space: x right, y up, z toward camera is -) ---
def ellipse(cx, cy, z, rx, ry, n=24):
    return [(cx + rx * math.cos(2 * math.pi * i / n), cy + ry * math.sin(2 * math.pi * i / n), z)
            for i in range(n)]

def arc(cx, cy, z, r, a0, a1, n=12, ry=None):
    ry = r if ry is None else ry
    return [(cx + r * math.cos(a0 + (a1 - a0) * i / n), cy + ry * math.sin(a0 + (a1 - a0) * i / n), z)
            for i in range(n + 1)]

def capsule(p1, p2, z, w):
    import mathutils
    a, b = Vector(p1), Vector(p2)
    d = (b - a); d.normalize()
    n = Vector((-d.y, d.x, 0)) * (w / 2)
    return [(a.x + n.x, a.y + n.y, z), (b.x + n.x, b.y + n.y, z),
            (b.x - n.x, b.y - n.y, z), (a.x - n.x, a.y - n.y, z)]

def quad(pts, z):
    return [(x, y, z) for (x, y) in pts]

# ----------------------------------------------------------------------------
# test art — one simple original character (structure validation only)
# materials index map (order matters, shared by all GP objects)
# ----------------------------------------------------------------------------
MATS = None
MI = {}
FILLS = {}

def build_materials():
    global MATS, MI
    defs = [
        ("INK",    dict(stroke=(0.05, 0.05, 0.08, 1))),
        ("SKIN",   dict(stroke=(0.05, 0.05, 0.08, 1), fill=(0.96, 0.76, 0.58, 1))),
        ("HAIR",   dict(stroke=(0.05, 0.05, 0.08, 1), fill=(0.16, 0.42, 0.62, 1))),
        ("WHITE",  dict(stroke=(0.05, 0.05, 0.08, 1), fill=(1, 1, 1, 1))),
        ("PUPIL",  dict(fill=(0.08, 0.08, 0.12, 1))),
        ("MOUTH",  dict(stroke=(0.05, 0.05, 0.08, 1), fill=(0.48, 0.20, 0.16, 1))),
        ("TORSO",  dict(stroke=(0.05, 0.05, 0.08, 1), fill=(0.87, 0.32, 0.22, 1))),
        ("LEG",    dict(stroke=(0.05, 0.05, 0.08, 1), fill=(0.20, 0.24, 0.36, 1))),
        ("BLUSH",  dict(fill=(0.95, 0.55, 0.55, 0.45))),
        ("SHOE",   dict(stroke=(0.05, 0.05, 0.08, 1), fill=(0.12, 0.12, 0.14, 1))),
    ]
    MATS = []
    for i, (n, kw) in enumerate(defs):
        MATS.append(gp_material("MAT_" + n, **kw)); MI[n] = i
        FILLS[n] = kw.get("fill")
    return MATS

def S(pts, mat, cyclic=True, radius=0.0075):
    return {"pts": pts, "mat": MI[mat], "cyclic": cyclic, "radius": radius}

EYE_X = 0.072; EYE_Y = 1.612; MOUTH_Y = 1.520

def eye_state_strokes(state, side, view):
    """Returns dict layer->strokes for one eye in one state.
       state: 0 open, 1 half, 2 closed, 3 happy-arc."""
    sgn = -1 if side == 'L' else 1
    cx = sgn * EYE_X
    if view == 'TQ':
        cx -= 0.018
        if side == 'R': cx -= 0.006
    w_scale = 0.78 if (view == 'TQ' and side == 'R') else 1.0
    z_w, z_p, z_l = -0.028, -0.034, -0.040
    out = {"eye_white": [], "pupil": [], "eye_lines": [], "lid": []}
    if state == 0:  # open
        out["eye_white"] = [S(ellipse(cx, EYE_Y, z_w, 0.030 * w_scale, 0.042), "WHITE")]
        out["pupil"] = [S(ellipse(cx, EYE_Y - 0.002, z_p, 0.0155 * w_scale, 0.021), "PUPIL")]
        out["eye_lines"] = [S(arc(cx, EYE_Y + 0.004, z_l, 0.031 * w_scale, 0.15, math.pi - 0.15, ry=0.043), "INK", cyclic=False, radius=0.009)]
        out["lid"] = [S(arc(cx, EYE_Y + 0.030, z_l, 0.028 * w_scale, 0.3, math.pi - 0.3, ry=0.030), "INK", cyclic=False, radius=0.005)]
    elif state == 1:  # half
        out["eye_white"] = [S(ellipse(cx, EYE_Y - 0.006, z_w, 0.030 * w_scale, 0.020), "WHITE")]
        out["pupil"] = [S(ellipse(cx, EYE_Y - 0.008, z_p, 0.0150 * w_scale, 0.012), "PUPIL")]
        out["eye_lines"] = [S(arc(cx, EYE_Y + 0.012, z_l, 0.031 * w_scale, 0.2, math.pi - 0.2, ry=0.024), "INK", cyclic=False, radius=0.009)]
        out["lid"] = [S([(cx - 0.030 * w_scale, EYE_Y + 0.016, z_l), (cx, EYE_Y + 0.013, z_l), (cx + 0.030 * w_scale, EYE_Y + 0.016, z_l)], "INK", cyclic=False, radius=0.006)]
    elif state == 2:  # closed (blink)
        out["eye_lines"] = [S(arc(cx, EYE_Y + 0.010, z_l, 0.030 * w_scale, math.pi + 0.25, 2 * math.pi - 0.25, ry=0.020), "INK", cyclic=False, radius=0.009)]
        out["lid"] = [S(arc(cx, EYE_Y + 0.016, z_l, 0.028 * w_scale, math.pi + 0.4, 2 * math.pi - 0.4, ry=0.016), "INK", cyclic=False, radius=0.005)]
    else:  # happy arc (^ ^)
        out["eye_lines"] = [S(arc(cx, EYE_Y - 0.004, z_l, 0.029 * w_scale, 0.15, math.pi - 0.15, ry=0.034), "INK", cyclic=False, radius=0.010)]
    return out

def mouth_strokes(idx, view):
    """Blair-order mouth library, frames 1..10. Anchor (0, MOUTH_Y)."""
    cx = -0.018 if view == 'TQ' else 0.0
    z = -0.036
    line = lambda pts, m="INK", c=False, r=0.0085: [S([(x + cx, y, z) for (x, y) in pts], m, cyclic=c, radius=r)]
    if idx == 1:   # REST
        return line([(-0.026, MOUTH_Y), (0, MOUTH_Y - 0.003), (0.026, MOUTH_Y)])
    if idx == 2:   # B / M-B-P closed pressed
        return line([(-0.020, MOUTH_Y), (0, MOUTH_Y + 0.001), (0.020, MOUTH_Y)], r=0.0095)
    if idx == 3:   # P/M small flat
        return line([(-0.014, MOUTH_Y), (0.014, MOUTH_Y)])
    if idx == 4:   # N/S/T/D small open
        return [S(ellipse(cx, MOUTH_Y - 0.004, z, 0.016, 0.009), "MOUTH")]
    if idx == 5:   # F/V teeth over lip
        return line([(-0.024, MOUTH_Y + 0.004), (0.024, MOUTH_Y + 0.004)]) + \
               line([(-0.018, MOUTH_Y - 0.006), (0, MOUTH_Y - 0.009), (0.018, MOUTH_Y - 0.006)])
    if idx == 6:   # O 01 small round
        return [S(ellipse(cx, MOUTH_Y - 0.006, z, 0.013, 0.015), "MOUTH")]
    if idx == 7:   # O 02 big round
        return [S(ellipse(cx, MOUTH_Y - 0.010, z, 0.020, 0.026), "MOUTH")]
    if idx == 8:   # U/W/Q pucker
        return [S(ellipse(cx, MOUTH_Y - 0.004, z, 0.009, 0.011), "MOUTH")]
    if idx == 9:   # L open smile w/ tongue
        return [S(arc(cx, MOUTH_Y + 0.006, z, 0.030, math.pi + 0.2, 2 * math.pi - 0.2, ry=0.024), "MOUTH"),
                S(ellipse(cx, MOUTH_Y - 0.012, z, 0.016, 0.007), "BLUSH")]
    # 10 SMILE hold
    return [S(arc(cx, MOUTH_Y + 0.008, z, 0.034, math.pi + 0.15, 2 * math.pi - 0.15, ry=0.026), "INK", cyclic=False, radius=0.009)]

def body_layers(view):
    """layer name -> (bone group, strokes) for the BODY object of a view."""
    fx = -0.018 if view == 'TQ' else 0.0   # feature shift for 3/4
    back = (view == 'BK')
    L = {}
    # back hair / back head coverage
    if back:
        L["hair_back"] = ("hair_back", [S(ellipse(0, 1.640, 0.030, 0.172, 0.170), "HAIR"),
                                        S(quad([(-0.172, 1.640), (0.172, 1.640), (0.150, 1.470), (-0.150, 1.470)], 0.030), "HAIR")])
        L["head_base"] = ("head", [S(ellipse(0, 1.615, 0.012, 0.158, 0.143), "HAIR")])
    else:
        L["hair_back"] = ("hair_back", [S(ellipse(0, 1.645, 0.030, 0.175, 0.160), "HAIR"),
                                        S(quad([(-0.175, 1.645), (-0.128, 1.645), (-0.140, 1.470), (-0.168, 1.470)], 0.030), "HAIR"),
                                        S(quad([(0.128, 1.645), (0.175, 1.645), (0.168, 1.470), (0.140, 1.470)], 0.030), "HAIR")])
        L["head_base"] = ("head", [S(ellipse(0, 1.615, 0.0, 0.158, 0.143), "SKIN")])
    L["ear.L"] = ("ear.L", [S(ellipse(-0.156, 1.600, 0.006, 0.034, 0.042), "SKIN")])
    L["ear.R"] = ("ear.R", [S(ellipse(0.156, 1.600, 0.006, 0.034, 0.042), "SKIN")])
    if not back:
        L["neck_cover"] = ("neck", [S(quad([(-0.036, 1.500), (0.036, 1.500), (0.036, 1.428), (-0.036, 1.428)], -0.004), "SKIN")])
        L["nose"] = ("head", [S([(fx - 0.004, 1.592, -0.040), (fx + 0.007, 1.578, -0.040), (fx - 0.002, 1.572, -0.040)], "INK", cyclic=False, radius=0.006)])
        L["blush"] = ("head", [S(ellipse(fx - 0.105, 1.566, -0.012, 0.026, 0.012), "BLUSH"),
                               S(ellipse(fx + 0.105, 1.566, -0.012, 0.026, 0.012), "BLUSH")])
        L["brow.L"] = ("brow.L", [S(arc(fx - EYE_X, 1.676, -0.038, 0.030, 0.25, math.pi - 0.35, ry=0.016), "INK", cyclic=False, radius=0.007)])
        L["brow.R"] = ("brow.R", [S(arc(fx + (0.066 if view == 'TQ' else EYE_X), 1.676, -0.038, 0.026 if view == 'TQ' else 0.030, 0.35, math.pi - 0.25, ry=0.016), "INK", cyclic=False, radius=0.007)])
        # front hair: cap + fringe + side locks
        L["hair_front"] = ("hair_front", [
            S(arc(0, 1.628, -0.030, 0.163, 0.05, math.pi - 0.05, n=24, ry=0.150), "HAIR"),
            S(quad([(-0.163, 1.700), (-0.06, 1.782), (0.0, 1.700), (0.05, 1.788), (0.163, 1.700),
                    (0.150, 1.742), (0.05, 1.726), (0.0, 1.762), (-0.055, 1.720), (-0.150, 1.742)], -0.030), "HAIR")])
        L["hair_side.L"] = ("hair_side.L", [S(quad([(-0.168, 1.720), (-0.128, 1.720), (-0.138, 1.500), (-0.160, 1.500)], -0.014), "HAIR")])
        L["hair_side.R"] = ("hair_side.R", [S(quad([(0.128, 1.720), (0.168, 1.720), (0.160, 1.500), (0.138, 1.500)], -0.014), "HAIR")])
    # torso + limbs (all views; back view = plain fills, same shapes)
    L["torso"] = ("chest", [S(quad([(-0.105, 1.435), (0.105, 1.435), (0.135, 1.180), (0.120, 0.945),
                                    (-0.120, 0.945), (-0.135, 1.180)], -0.002), "TORSO")])
    L["armB.L1"] = ("arm_upper.L", [S(capsule((-0.150, 1.395), (-0.300, 1.235), 0.012, 0.085), "TORSO")])
    L["armB.L2"] = ("arm_fore.L", [S(capsule((-0.300, 1.235), (-0.365, 1.030), 0.012, 0.070), "SKIN"),
                                  S(ellipse(-0.378, 0.985, 0.012, 0.034, 0.048), "SKIN")])
    L["armF.R1"] = ("arm_upper.R", [S(capsule((0.150, 1.395), (0.300, 1.235), -0.016, 0.085), "TORSO")])
    L["armF.R2"] = ("arm_fore.R", [S(capsule((0.300, 1.235), (0.365, 1.030), -0.016, 0.070), "SKIN"),
                                  S(ellipse(0.378, 0.985, -0.016, 0.034, 0.048), "SKIN")])
    L["leg.L1"] = ("leg_thigh.L", [S(capsule((-0.075, 0.905), (-0.082, 0.510), 0.004, 0.105), "LEG")])
    L["leg.L2"] = ("leg_shin.L", [S(capsule((-0.082, 0.510), (-0.082, 0.095), 0.004, 0.088), "LEG"),
                                  S(ellipse(-0.095, 0.048, -0.006, 0.052, 0.026), "SHOE")])
    L["leg.R1"] = ("leg_thigh.R", [S(capsule((0.075, 0.905), (0.082, 0.510), 0.004, 0.105), "LEG")])
    L["leg.R2"] = ("leg_shin.R", [S(capsule((0.082, 0.510), (0.082, 0.095), 0.004, 0.088), "LEG"),
                                  S(ellipse(0.095, 0.048, -0.006, 0.052, 0.026), "SHOE")])
    L["tail"] = ("tail", [S(arc(0.02, 0.860, 0.045, 0.110, -0.6, 2.2, n=14, ry=0.085), "HAIR", cyclic=False, radius=0.016)])
    return L

# layer draw order, front-most first (list order in the GP layer stack)
BODY_ORDER = ["hair_front", "hair_side.L", "hair_side.R", "brow.L", "brow.R", "nose", "blush",
              "neck_cover", "ear.L", "ear.R", "head_base", "hair_back",
              "armF.R1", "armF.R2", "torso", "armB.L1", "armB.L2",
              "leg.L1", "leg.L2", "leg.R1", "leg.R2", "tail"]
EYE_ORDER = ["lid.L", "lid.R", "eye_lines.L", "eye_lines.R", "pupil.L", "pupil.R",
             "eye_white.L", "eye_white.R"]

def build_view(view, rig, mats, art):
    objs = {}
    # BODY
    ob = new_gp(f"GP_{view}_BODY", mats)
    layers = body_layers(view) if art == 'test' else {}
    # Blender renders the FIRST-added GP layer at the BOTTOM of the stack,
    # so append back-to-front: BODY_ORDER is declared front-to-back.
    for lname in reversed(BODY_ORDER):
        if lname not in layers and art != 'test':
            add_layer(ob, lname); continue
        if lname not in layers:
            continue
        add_layer(ob, lname)
        grp, strokes = layers[lname]
        draw_strokes(ob, lname, 1, strokes, grp)
    armature_bind(ob, rig)
    objs['BODY'] = ob
    # EYES
    ob = new_gp(f"GP_{view}_EYES", mats)
    for lname in reversed(EYE_ORDER):  # back-to-front append, see BODY note
        add_layer(ob, lname)
    if art == 'test' and view != 'BK':
        for state in range(4):
            for side in ('L', 'R'):
                st = eye_state_strokes(state, side, view)
                grp_map = {"eye_white": f"eye.{side}", "pupil": f"pupil.{side}",
                           "eye_lines": f"eye.{side}", "lid": f"eye.{side}"}
                for part, strokes in st.items():
                    draw_strokes(ob, f"{part}.{side}", state + 1, strokes, grp_map[part])
    mod = ob.modifiers.new("EYES_TimOffset", type='GREASE_PENCIL_TIME')
    mod.mode = 'FIX'
    add_mod_driver(mod, rig, "CTRL_EYES", "EYES", "V + 1")
    armature_bind(ob, rig)
    objs['EYES'] = ob
    # MOUTH
    ob = new_gp(f"GP_{view}_MOUTH", mats)
    add_layer(ob, "mouth")
    if art == 'test' and view != 'BK':
        for i in range(1, 11):
            draw_strokes(ob, "mouth", i, mouth_strokes(i, view), "mouth")
    mod = ob.modifiers.new("MOUTH_TimeOffset", type='GREASE_PENCIL_TIME')
    mod.mode = 'FIX'
    add_mod_driver(mod, rig, "CTRL_MOUTH", "MOUTH", "V")
    armature_bind(ob, rig)
    objs['MOUTH'] = ob
    # view visibility drivers
    code = {"FR": 0, "TQ": 1, "BK": 2}[view]
    for ob in objs.values():
        add_driver(ob, "hide_render", rig, "CTRL_VIEW", "VIEW", f"V != {code}")
        add_driver(ob, "hide_viewport", rig, "CTRL_VIEW", "VIEW", f"V != {code}")
    return objs

def build_poses(rig):
    """Pose library as a marker-labeled action (Gumball POSES_LABELS equivalent)."""
    act = bpy.data.actions.new("POSES_LIBRARY")
    rig.animation_data_create()
    rig.animation_data.action = act
    def key(bone, frame, loc=None, rotz=None):
        pb = rig.pose.bones[bone]
        if loc: pb.location = loc; pb.keyframe_insert("location", frame=frame)
        if rotz is not None:
            pb.rotation_mode = 'XYZ'; pb.rotation_euler = (0, 0, rotz)
            pb.keyframe_insert("rotation_euler", frame=frame)
    # STD_STAND @1 (identity keys)
    for b in ("arm_upper.R", "arm_fore.R", "arm_upper.L", "arm_fore.L", "head"):
        key(b, 1, rotz=0.0)
    act.pose_markers.new("STD_STAND").frame = 1
    # WAVE @10
    key("arm_upper.R", 10, rotz=-2.35); key("arm_fore.R", 10, rotz=-0.5)
    key("arm_upper.L", 10, rotz=0.0); key("head", 10, rotz=0.06)
    act.pose_markers.new("WAVE").frame = 10
    # AKIMBO @20
    key("arm_upper.R", 20, rotz=-0.85); key("arm_fore.R", 20, rotz=-1.9)
    key("arm_upper.L", 20, rotz=0.85); key("arm_fore.L", 20, rotz=1.9)
    key("head", 20, rotz=0.0)
    act.pose_markers.new("AKIMBO").frame = 20
    # HEAD_TILT @30
    key("head", 30, rotz=0.16)
    for b in ("arm_upper.R", "arm_fore.R", "arm_upper.L", "arm_fore.L"):
        key(b, 30, rotz=0.0)
    act.pose_markers.new("HEAD_TILT").frame = 30
    return act

def build_camera(sc):
    cam = bpy.data.cameras.new("CAM")
    cam.type = 'ORTHO'; cam.ortho_scale = 2.35
    ob = bpy.data.objects.new("CAM", cam)
    sc.collection.objects.link(ob)
    ob.location = (0, 1.03, -4.5)
    ob.rotation_euler = (Vector((0, 1.03, 0)) - ob.location).to_track_quat('-Z', 'Y').to_euler()
    sc.camera = ob
    return ob

def main():
    args = argv()
    art = args.get("art", "test")
    out = args.get("out", "/tmp/DG_PUPPET.blend")
    sc = clean_scene()
    mats = build_materials()
    widgets = {k: make_widget("WGT_" + k, k) for k in ("CONE", "CIRCLE", "BOX")}
    rig = build_rig(widgets)
    for v in ("FR", "TQ", "BK"):
        build_view(v, rig, mats, art)
    build_poses(rig)
    # Spin root. GP Armature-modifier deformation is invariant to the
    # armature object's OWN transform (bones and their reference frame
    # move together — rotating RIG alone renders pixel-identical, found
    # in proof). So the whole assembly (armature + every GP object) is
    # parented to one EMPTY: rotating PUPPET spins the puppet in 3D
    # with true parallax from the pieces' z-offsets. All puppet objects
    # sit at the origin, so parenting is transform-neutral.
    root = bpy.data.objects.new("PUPPET", None)
    sc.collection.objects.link(root)
    root.empty_display_type = 'CIRCLE'
    root.empty_display_size = 1.1
    for ob in [rig] + [o for o in list(bpy.data.objects) if o.type == 'GREASEPENCIL']:
        ob.parent = root
        ob.matrix_parent_inverse = Matrix.Identity(4)
    build_camera(sc)
    # widgets into a hidden collection
    wc = bpy.data.collections.new("WIDGETS")
    sc.collection.children.link(wc)
    for w in widgets.values():
        sc.collection.objects.unlink(w); wc.objects.link(w)
    wc.hide_render = True
    sc.frame_set(1)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=out)
    print("BUILT", out, "art=", art)

if __name__ == "__main__":
    main()
