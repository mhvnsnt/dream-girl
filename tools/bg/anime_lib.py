"""DREAM GIRL BG pipeline - Blender-side helpers (runs inside Blender 5.2).

Anime-BG look recipe (see docs/production/BG-PIPELINE.md §4):
  * every surface is an EMISSION shader fed by a Diffuse->Shader-to-RGB light ramp
    (2-tone cel split with a narrow soft edge) mixing a LIT colour and a hand-picked
    SHADOW colour (coloured shadows, never plain black) - the Guilty Gear / anime
    colour-design rule: shadow colours are chosen, not computed;
  * a low-frequency "brush" noise and a vertical gradient on every surface so
    planes read as painted gradients (BG painters never fill flat), not CG flats;
  * Freestyle ink lines in a tinted line colour (Junji Ito density only where the
    set adds detail geometry), excluded from sky / clouds / glows;
  * Standard view transform (no Filmic/AgX tone curve) so picked colours land as picked;
  * painted sky = camera-ray gradient + painted cloud cards (PIL-generated, BOOK-able);
  * bloom/haze/grain are added in post (tools/bg/post.py) - the 撮影 (photography) step.
"""
import bpy, math, os, json, random
from mathutils import Vector, Euler, Matrix

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DONORS = os.path.join(ROOT, "production", "backgrounds", "donors")
TEX = os.path.join(ROOT, "production", "backgrounds", "textures")

# ---------------------------------------------------------------- time-of-day palettes
# lit/shadow tints are multipliers on each material's base colour; picked per TOD like a 美術ボード.
TOD = {
    "morning":   dict(sky_top=(0.42,0.66,0.95), sky_hor=(0.98,0.86,0.86), sun=(1.0,0.95,0.86), sun_e=38, sun_a=-55,
                      shadow=(0.52,0.54,0.84), lit=(1.04,1.0,0.96), line=(0.20,0.16,0.30), ambient=0.0, clouds="day",  haze=(1.0,0.86,0.9), haze_k=0.18, stars=False),
    "day":       dict(sky_top=(0.30,0.56,0.95), sky_hor=(0.86,0.92,1.00), sun=(1.0,0.98,0.92), sun_e=55, sun_a=-70,
                      shadow=(0.48,0.52,0.82), lit=(1.05,1.03,1.0), line=(0.18,0.16,0.28), ambient=0.0, clouds="day",  haze=(0.9,0.94,1.0), haze_k=0.15, stars=False),
    "late_afternoon": dict(sky_top=(0.40,0.55,0.90), sky_hor=(1.0,0.82,0.62), sun=(1.0,0.86,0.66), sun_e=22, sun_a=-100,
                      shadow=(0.46,0.42,0.76), lit=(1.08,0.98,0.86), line=(0.24,0.16,0.26), ambient=0.0, clouds="gold", haze=(1.0,0.84,0.7), haze_k=0.2, stars=False),
    "golden":    dict(sky_top=(0.36,0.38,0.78), sky_hor=(1.0,0.62,0.42), sun=(1.0,0.72,0.45), sun_e=9,  sun_a=150,
                      shadow=(0.40,0.28,0.62), lit=(1.18,0.86,0.62), line=(0.26,0.12,0.22), ambient=0.0, clouds="gold", haze=(1.0,0.66,0.5), haze_k=0.28, stars=False),
    "evening":   dict(sky_top=(0.16,0.16,0.42), sky_hor=(0.95,0.48,0.55), sun=(0.95,0.62,0.62), sun_e=5,  sun_a=120,
                      shadow=(0.36,0.30,0.58), lit=(0.92,0.74,0.80), line=(0.14,0.08,0.20), ambient=0.0, clouds="dusk", haze=(0.9,0.5,0.6), haze_k=0.25, stars=False),
    "night":     dict(sky_top=(0.02,0.02,0.07), sky_hor=(0.10,0.08,0.22), sun=(0.45,0.52,0.85), sun_e=40, sun_a=150,
                      shadow=(0.16,0.15,0.30), lit=(0.42,0.44,0.66), line=(0.03,0.02,0.06), ambient=0.0, clouds="night", haze=(0.2,0.18,0.4), haze_k=0.2, stars=True),
    # dark pole (Bible): Ito / Tokyo Ghoul / Psycho-Pass light grammar, 2D way - drowned darks, hard light. Style only.
    "dark_pole": dict(sky_top=(0.05,0.03,0.07), sky_hor=(0.28,0.10,0.14), sun=(1.0,0.85,0.75), sun_e=24, sun_a=-80,
                      shadow=(0.10,0.07,0.14), lit=(0.95,0.80,0.80), line=(0.02,0.0,0.02), ambient=0.0, clouds="night", haze=(0.3,0.06,0.1), haze_k=0.12, stars=False),
    "interior_morning": dict(sky_top=(0.55,0.75,0.98), sky_hor=(1.0,0.92,0.92), sun=(1.0,0.93,0.86), sun_e=30, sun_a=-20,
                      shadow=(0.72,0.62,0.86), lit=(1.04,1.0,0.98), line=(0.28,0.14,0.30), ambient=0.0, clouds="day", haze=(1.0,0.86,0.92), haze_k=0.10, stars=False),
    "interior_night": dict(sky_top=(0.03,0.02,0.10), sky_hor=(0.14,0.08,0.26), sun=(0.55,0.45,0.95), sun_e=35, sun_a=-20,
                      shadow=(0.26,0.18,0.42), lit=(0.70,0.58,0.92), line=(0.06,0.02,0.10), ambient=0.0, clouds="night", haze=(0.4,0.2,0.6), haze_k=0.10, stars=True),
}

STATE = {"tod": "day", "mats": {}}

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    STATE["mats"] = {}
    sc = bpy.context.scene
    sc.render.engine = "BLENDER_EEVEE"
    sc.eevee.taa_render_samples = 16
    sc.eevee.use_shadows = True
    sc.eevee.shadow_resolution_scale = 1.0
    sc.view_settings.view_transform = "Standard"
    sc.view_settings.look = "None"
    sc.render.resolution_x, sc.render.resolution_y = 1920, 1080
    sc.render.film_transparent = False
    sc.render.fps = 24
    for c in ("SET", "BOOK", "SKY", "GLOW", "MARKERS"):
        col = bpy.data.collections.new(c); sc.collection.children.link(col)
    return sc

def col(name):
    return bpy.data.collections[name]

def _link(ob, collection="SET"):
    for c in ob.users_collection: c.objects.unlink(ob)
    col(collection).objects.link(ob)
    return ob

# ---------------------------------------------------------------- materials
def _in(node, ident):
    return next(i for i in node.inputs if i.identifier == ident)

def _out(node, ident="Result_Color"):
    return next(o for o in node.outputs if o.identifier == ident)

def toon(name, base, shadow=None, paint=0.10, grad=0.12, edge=0.03, split=0.33, emit_boost=1.0, unlit=False, img=None):
    """Anime BG material. base: (r,g,b) lit colour before TOD tint. shadow: explicit shadow colour or None (TOD tint)."""
    key = (name, tuple(round(x,3) for x in base), STATE["tod"], img)
    if key in STATE["mats"]: return STATE["mats"][key]
    p = TOD[STATE["tod"]]
    m = bpy.data.materials.new(name)
    try: m.use_nodes = True
    except Exception: pass
    nt = m.node_tree; N = nt.nodes; L = nt.links
    for n in list(N): N.remove(n)
    out = N.new("ShaderNodeOutputMaterial")
    em = N.new("ShaderNodeEmission")
    lit = tuple(min(1.0, base[i]*p["lit"][i]) for i in range(3))
    sh = shadow if shadow else tuple(base[i]*p["shadow"][i] for i in range(3))
    # painterly variation: low-freq noise in object space
    tc = N.new("ShaderNodeTexCoord")
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 1.6; nz.inputs["Detail"].default_value = 3.0
    nz.inputs["Roughness"].default_value = 0.55
    L.new(tc.outputs["Object"], nz.inputs["Vector"])
    # vertical gradient (world Z) - painted falloff toward the floor
    geo = N.new("ShaderNodeNewGeometry")
    sep = N.new("ShaderNodeSeparateXYZ"); L.new(geo.outputs["Position"], sep.inputs[0])
    gmap = N.new("ShaderNodeMapRange"); gmap.inputs["From Min"].default_value = 0.0; gmap.inputs["From Max"].default_value = 4.0
    gmap.inputs["To Min"].default_value = 1.0 - grad; gmap.inputs["To Max"].default_value = 1.0
    L.new(sep.outputs["Z"], gmap.inputs["Value"])
    nmap = N.new("ShaderNodeMapRange"); nmap.inputs["To Min"].default_value = 1.0 - paint; nmap.inputs["To Max"].default_value = 1.0 + paint*0.6
    nmap.inputs["From Min"].default_value = 0.3; nmap.inputs["From Max"].default_value = 0.7
    L.new(nz.outputs["Fac"], nmap.inputs["Value"])
    mul = N.new("ShaderNodeMath"); mul.operation = "MULTIPLY"
    L.new(nmap.outputs["Result"], mul.inputs[0]); L.new(gmap.outputs["Result"], mul.inputs[1])
    if unlit:
        mix_fac = None
        cmix = N.new("ShaderNodeMix"); cmix.data_type = "RGBA"; cmix.blend_type = "MULTIPLY"
        _in(cmix,"Factor_Float").default_value = 1.0
        _in(cmix,"A_Color").default_value = (*lit,1)
        L.new(mul.outputs[0], _in(cmix,"B_Color"))
    else:
        dif = N.new("ShaderNodeBsdfDiffuse"); dif.inputs["Color"].default_value = (1,1,1,1)
        s2r = N.new("ShaderNodeShaderToRGB"); L.new(dif.outputs[0], s2r.inputs[0])
        bw = N.new("ShaderNodeRGBToBW"); L.new(s2r.outputs["Color"], bw.inputs[0])
        ramp = N.new("ShaderNodeValToRGB"); cr = ramp.color_ramp; cr.interpolation = "EASE"
        cr.elements[0].position = max(0.0, split-edge); cr.elements[0].color = (0,0,0,1)
        cr.elements[1].position = min(1.0, split+edge); cr.elements[1].color = (1,1,1,1)
        L.new(bw.outputs[0], ramp.inputs[0])
        lmix = N.new("ShaderNodeMix"); lmix.data_type = "RGBA"
        _in(lmix,"A_Color").default_value = (*sh,1); _in(lmix,"B_Color").default_value = (*lit,1)
        L.new(ramp.outputs["Color"], _in(lmix,"Factor_Float"))
        cmix = N.new("ShaderNodeMix"); cmix.data_type = "RGBA"; cmix.blend_type = "MULTIPLY"
        _in(cmix,"Factor_Float").default_value = 1.0
        L.new(_out(lmix), _in(cmix,"A_Color"))
        L.new(mul.outputs[0], _in(cmix,"B_Color"))
    final = _out(cmix)
    if img:
        t = N.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(img, check_existing=True); t.extension = "CLIP"
        im = N.new("ShaderNodeMix"); im.data_type = "RGBA"; im.blend_type = "MULTIPLY"; _in(im,"Factor_Float").default_value = 1
        L.new(final, _in(im,"A_Color")); L.new(t.outputs["Color"], _in(im,"B_Color")); final = _out(im)
    L.new(final, em.inputs["Color"])
    em.inputs["Strength"].default_value = emit_boost
    L.new(em.outputs[0], out.inputs["Surface"])
    STATE["mats"][key] = m
    return m

def glow(name, color, strength=3.0):
    m = bpy.data.materials.new(name)
    try: m.use_nodes = True
    except Exception: pass
    nt = m.node_tree
    for n in list(nt.nodes): nt.nodes.remove(n)
    o = nt.nodes.new("ShaderNodeOutputMaterial"); e = nt.nodes.new("ShaderNodeEmission")
    e.inputs["Color"].default_value = (*color, 1); e.inputs["Strength"].default_value = strength
    nt.links.new(e.outputs[0], o.inputs["Surface"])
    return m

def image_mat(name, path, alpha=True, strength=1.0, tint=(1,1,1)):
    m = bpy.data.materials.new(name)
    try: m.use_nodes = True
    except Exception: pass
    nt = m.node_tree; N = nt.nodes
    for n in list(N): N.remove(n)
    o = N.new("ShaderNodeOutputMaterial"); e = N.new("ShaderNodeEmission")
    t = N.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(path, check_existing=True)
    t.extension = "CLIP"
    mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = "MULTIPLY"; _in(mx,"Factor_Float").default_value = 1
    nt.links.new(t.outputs["Color"], _in(mx,"A_Color")); _in(mx,"B_Color").default_value = (*tint,1)
    nt.links.new(_out(mx), e.inputs["Color"]); e.inputs["Strength"].default_value = strength
    if alpha:
        tr = N.new("ShaderNodeBsdfTransparent"); ms = N.new("ShaderNodeMixShader")
        nt.links.new(t.outputs["Alpha"], ms.inputs[0]); nt.links.new(tr.outputs[0], ms.inputs[1]); nt.links.new(e.outputs[0], ms.inputs[2])
        nt.links.new(ms.outputs[0], o.inputs["Surface"])
        try: m.surface_render_method = "BLENDED"
        except Exception: pass
    else:
        nt.links.new(e.outputs[0], o.inputs["Surface"])
    return m

# ---------------------------------------------------------------- primitives
def _finish(ob, mat, collection, bevel, lines=True):
    if mat is not None:
        ob.data.materials.clear(); ob.data.materials.append(mat)
    if bevel:
        b = ob.modifiers.new("bev", "BEVEL"); b.width = bevel; b.segments = 2; b.limit_method = "ANGLE"
    _link(ob, collection)
    if not lines:
        ob["no_lines"] = 1
    return ob

def box(name, size, loc, mat, rot=(0,0,0), collection="SET", bevel=0.0, lines=True):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=[math.radians(r) for r in rot])
    ob = bpy.context.active_object; ob.name = name; ob.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return _finish(ob, mat, collection, bevel, lines)

def cyl(name, r, h, loc, mat, rot=(0,0,0), verts=24, collection="SET", bevel=0.0, r2=None):
    if r2 is None:
        bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=h, location=loc, rotation=[math.radians(x) for x in rot])
    else:
        bpy.ops.mesh.primitive_cone_add(vertices=verts, radius1=r, radius2=r2, depth=h, location=loc, rotation=[math.radians(x) for x in rot])
    ob = bpy.context.active_object; ob.name = name
    return _finish(ob, mat, collection, bevel)

def sphere(name, r, loc, mat, scale=(1,1,1), collection="SET", seg=24):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg//2, radius=r, location=loc)
    ob = bpy.context.active_object; ob.name = name; ob.scale = scale
    bpy.ops.object.shade_smooth()
    return _finish(ob, mat, collection, 0)

def plane(name, size, loc, mat, rot=(0,0,0), collection="SET", lines=True):
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc, rotation=[math.radians(r) for r in rot])
    ob = bpy.context.active_object; ob.name = name; ob.scale = (size[0], size[1], 1)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return _finish(ob, mat, collection, 0, lines)

def torus(name, R, r, loc, mat, rot=(0,0,0), collection="SET"):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, location=loc, rotation=[math.radians(x) for x in rot], major_segments=32, minor_segments=8)
    ob = bpy.context.active_object; ob.name = name
    return _finish(ob, mat, collection, 0)

def text(name, body, loc, size, mat, rot=(90,0,0), font=None, extrude=0.01, align="CENTER", collection="SET"):
    cu = bpy.data.curves.new(name, "FONT"); cu.body = body; cu.size = size; cu.extrude = extrude
    cu.align_x = align; cu.align_y = "CENTER"
    if font and os.path.exists(font):
        cu.font = bpy.data.fonts.load(font, check_existing=True)
    ob = bpy.data.objects.new(name, cu); ob.location = loc; ob.rotation_euler = [math.radians(r) for r in rot]
    bpy.context.scene.collection.objects.link(ob)
    ob.data.materials.append(mat)
    return _link(ob, collection)

FONTS = {
    "hand": ["/usr/share/fonts/truetype/sand-box/google/Comic Relief/ComicRelief-Bold.ttf"],
    "sans": ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"],
}
def font(kind):
    for f in FONTS.get(kind, []):
        if os.path.exists(f): return f
    return None  # Blender built-in font

def donor(name, loc, rot=(0,0,0), scale=1.0, tint=None, collection="SET", height=None):
    """Import a CC0 donor GLB (production/backgrounds/donors) and re-skin it with toon materials."""
    path = os.path.join(DONORS, name + ".glb")
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=path)
    new = [o for o in bpy.data.objects if o not in before]
    meshes = [o for o in new if o.type == "MESH"]
    for o in new:
        if o.type != "MESH": bpy.data.objects.remove(o)
    ob = meshes[0]; ob.name = f"DONOR_{name}"
    if height:
        h = max(ob.dimensions.z, 1e-4); scale = height / h
    ob.location = loc; ob.rotation_euler = [math.radians(r) for r in rot]; ob.scale = (scale,)*3
    for i, slot in enumerate(ob.material_slots):
        m = slot.material
        c = (0.6,0.6,0.6)
        if m and m.node_tree:
            b = next((n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None)
            if b: c = tuple(b.inputs["Base Color"].default_value)[:3]
        if tint: c = tint
        # lift photoscan albedo toward a painted value range
        c = tuple(min(1.0, 0.18 + x*1.15) for x in c)
        slot.material = toon(f"don_{name}_{i}", c)
    return _link(ob, collection)

# ---------------------------------------------------------------- lights / world / sky
def sun(strength=4.0, angle_deg=2.0):
    p = TOD[STATE["tod"]]
    ld = bpy.data.lights.new("SUN", "SUN"); ld.energy = strength; ld.angle = math.radians(angle_deg)
    ld.color = p["sun"]
    ob = bpy.data.objects.new("SUN", ld); bpy.context.scene.collection.objects.link(ob)
    ob.rotation_euler = Euler((math.radians(90 - p["sun_e"]), 0, math.radians(p["sun_a"])), "XYZ")
    return ob

def point(name, loc, energy, color=(1,0.9,0.8), radius=0.1, kind="POINT"):
    ld = bpy.data.lights.new(name, kind); ld.energy = energy; ld.color = color
    try: ld.shadow_soft_size = radius
    except Exception: pass
    ob = bpy.data.objects.new(name, ld); ob.location = loc; bpy.context.scene.collection.objects.link(ob)
    return ob

def world_sky(ambient=0.15):
    """Camera rays see a painted vertical gradient sky; lighting rays get a weak flat ambient."""
    p = TOD[STATE["tod"]]
    w = bpy.data.worlds.new("SKY"); bpy.context.scene.world = w
    try: w.use_nodes = True
    except Exception: pass
    nt = w.node_tree; N = nt.nodes; L = nt.links
    for n in list(N): N.remove(n)
    out = N.new("ShaderNodeOutputWorld")
    lp = N.new("ShaderNodeLightPath")
    tc = N.new("ShaderNodeTexCoord"); sep = N.new("ShaderNodeSeparateXYZ")
    L.new(tc.outputs["Generated"], sep.inputs[0])
    mr = N.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = -0.05; mr.inputs["From Max"].default_value = 0.55
    L.new(sep.outputs["Z"], mr.inputs["Value"])
    ramp = N.new("ShaderNodeValToRGB"); cr = ramp.color_ramp; cr.interpolation = "EASE"
    cr.elements[0].color = (*p["sky_hor"],1); cr.elements[1].color = (*p["sky_top"],1)
    cr.elements[0].position = 0.0; cr.elements[1].position = 1.0
    L.new(mr.outputs["Result"], ramp.inputs[0])
    bg_cam = N.new("ShaderNodeBackground"); L.new(ramp.outputs["Color"], bg_cam.inputs["Color"])
    bg_amb = N.new("ShaderNodeBackground"); bg_amb.inputs["Color"].default_value = (*p["sky_top"],1); bg_amb.inputs["Strength"].default_value = ambient
    mix = N.new("ShaderNodeMixShader"); L.new(lp.outputs["Is Camera Ray"], mix.inputs[0])
    L.new(bg_amb.outputs[0], mix.inputs[1]); L.new(bg_cam.outputs[0], mix.inputs[2])
    L.new(mix.outputs[0], out.inputs["Surface"])
    return w

def cloud_cards(center, radius, count, z_range, size_range, seed=1, collection="SKY", facing=None):
    """Painted cumulus cards (textures from tools/bg/paint_textures.py) on a ring facing `facing` point."""
    p = TOD[STATE["tod"]]; rnd = random.Random(seed)
    kind = p["clouds"]
    files = sorted(f for f in os.listdir(TEX) if f.startswith(f"cloud_{kind}_"))
    if not files: return
    facing = Vector(facing or center)
    for i in range(count):
        a = rnd.uniform(-math.pi, math.pi)
        loc = Vector(center) + Vector((math.cos(a)*radius, math.sin(a)*radius, rnd.uniform(*z_range)))
        s = rnd.uniform(*size_range)
        f = files[i % len(files)]
        m = image_mat(f"cloud_{i}", os.path.join(TEX, f), alpha=True)
        ob = plane(f"CLOUD_{i}", (s, s*0.5), loc, m, collection=collection, lines=False)
        d = (facing - loc); d.z = 0
        ob.rotation_euler = (math.radians(90), 0, math.atan2(d.y, d.x) - math.radians(90))

def star_field(center, n=400, r=90, seed=3):
    rnd = random.Random(seed); m = glow("star", (1,0.95,0.9), 6)
    for i in range(n):
        th = rnd.uniform(0, 2*math.pi); ph = rnd.uniform(0.15, 1.3)
        loc = (center[0]+r*math.cos(th)*math.cos(ph), center[1]+r*math.sin(th)*math.cos(ph), r*math.sin(ph))
        sphere(f"STAR_{i}", rnd.uniform(0.04, 0.12), loc, m, collection="SKY", seg=6)

# ---------------------------------------------------------------- freestyle ink
def ink(thickness=1.3, crease=140):
    sc = bpy.context.scene; p = TOD[STATE["tod"]]
    sc.render.use_freestyle = True
    sc.render.line_thickness_mode = "ABSOLUTE"; sc.render.line_thickness = 1.0
    vl = sc.view_layers[0]; fs = vl.freestyle_settings
    fs.crease_angle = math.radians(crease)
    for ls in list(fs.linesets): fs.linesets.remove(ls)
    ls = fs.linesets.new("INK")
    ls.select_by_visibility = True; ls.select_by_edge_types = True
    ls.select_silhouette = True; ls.select_border = True; ls.select_crease = True; ls.select_contour = True
    ls.select_by_collection = True; ls.collection = col("SET"); ls.collection_negation = "INCLUSIVE"
    ls.linestyle.color = p["line"]; ls.linestyle.thickness = thickness
    ls.linestyle.alpha = 0.9
    try:
        ls.linestyle.chaining = "PLAIN"
    except Exception: pass
    return ls

# ---------------------------------------------------------------- cameras
def camera(name, loc, target, lens=35.0, shift=(0,0), roll=0.0, sensor=36.0):
    cd = bpy.data.cameras.new(name); cd.lens = lens; cd.sensor_width = sensor; cd.sensor_fit = "HORIZONTAL"
    cd.shift_x, cd.shift_y = shift; cd.clip_end = 1000; cd.clip_start = 0.05
    ob = bpy.data.objects.new(name, cd); bpy.context.scene.collection.objects.link(ob)
    ob.location = loc
    d = Vector(target) - Vector(loc)
    ob.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    ob.rotation_euler.rotate_axis("Z", math.radians(roll))
    ob["target"] = list(target); ob["lens"] = lens
    return ob

def save_cameras_json(path, cams):
    data = {}
    for c in cams:
        ob = bpy.data.objects[c]
        data[c] = {"loc": list(ob.location), "rot_euler_deg": [math.degrees(a) for a in ob.rotation_euler],
                   "lens_mm": ob.data.lens, "sensor_mm": ob.data.sensor_width,
                   "shift": [ob.data.shift_x, ob.data.shift_y], "target": list(ob.get("target", []))}
    json.dump(data, open(path, "w"), indent=1)
