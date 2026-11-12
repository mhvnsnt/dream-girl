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

STATE = {"tod": "day", "mats": {}, "style": "paint"}  # style: "paint" (v002 TV-BG look) | "cel" (v001 toon/ink, kept for manga B&W cuts)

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
    if STATE.get("style") == "paint":
        ee = sc.eevee
        for k, v in (("use_raytracing", True), ("ray_tracing_method", "SCREEN"), ("fast_gi_method", "GLOBAL_ILLUMINATION"),
                     ("use_fast_gi", True), ("fast_gi_distance", 2.5), ("volumetric_tile_size", "4"),
                     ("volumetric_samples", 64), ("use_volumetric_shadows", True), ("volumetric_end", 60.0),
                     ("shadow_ray_count", 2), ("shadow_step_count", 8)):
            try: setattr(ee, k, v)
            except Exception as e: print("eevee setting skipped", k, e)
        try: ee.ray_tracing_options.resolution_scale = "2"
        except Exception: pass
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

FOG = {"k": 0.0, "color": (1,1,1)}
LIB = os.path.join(ROOT, "production", "backgrounds", "library")
_PIN = json.load(open(os.path.join(ROOT, "tools", "bg", "library.json")))
# Dream Girl material map: which vendored CC0 texture carries surface detail for which painted material.
# (regex on material name, Poly Haven asset, detail strength). The painted base colour is kept; the texture only
# modulates value/hue around its own mean, then Kuwahara turns it into brushwork.
import re as _re
TEXMAP = [
    (r"^(Q_FLOOR|T_FLOOR|floor_wood|rs_floor|plank)", "wood_floor", 0.55),
    (r"^(q_wall|wall_pink|rs_wall|pwall)", "painted_plaster_wall", 0.35),
    (r"^(q_ceil|rs_ceil|wall_pink2|q_out_house|stoop)", "plastered_wall_04", 0.30),
    (r"^(concrete|coping|ramp|walk|curb|alley_ground)", "concrete_floor_worn_001", 0.55),
    (r"^(asphalt|road)", "asphalt_02", 0.55),
    (r"^(brick|gwall)", "red_brick_03", 0.60),
    (r"^(wall_|parapet|fascia|far_bld|cap)", "plastered_wall_04", 0.35),
    (r"^(shed|shed_door|fence)", "corrugated_iron_02", 0.45),
]
_TEXMEAN = {}
def _tex_for(name):
    for rx, asset, k in TEXMAP:
        if _re.match(rx, name):
            pth = os.path.join(LIB, "textures", f"{asset}_diff_1k.jpg")
            if os.path.exists(pth): return pth, _PIN["textures"][asset]["scale_m"], k
    return None

def _paint_mat(m, N, L, out, base, shadow, paint, grad, img, emit_boost, facade=None):
    """v002 'TV BG' material: lit by real lights (sun / window / practicals + coloured sky fill),
    painterly value+hue mottling at two scales, directional brush streaks, vertical value falloff,
    aerial-perspective haze mixed in by camera distance. Brushwork is finished in post (Kuwahara)."""
    for n in list(N):
        if n != out: N.remove(n)
    tc = N.new("ShaderNodeTexCoord")
    def noise(scale, detail, vec=None, stretch=None):
        nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = scale
        nz.inputs["Detail"].default_value = detail; nz.inputs["Roughness"].default_value = 0.6
        src = tc.outputs["Object"]
        if stretch:
            mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = stretch
            L.new(src, mp.inputs["Vector"]); src = mp.outputs["Vector"]
        L.new(src, nz.inputs["Vector"]); return nz
    def rng(sock, a, b, lo=0.3, hi=0.7):
        r = N.new("ShaderNodeMapRange"); r.inputs["From Min"].default_value = lo; r.inputs["From Max"].default_value = hi
        r.inputs["To Min"].default_value = a; r.inputs["To Max"].default_value = b; r.clamp = True
        L.new(sock, r.inputs["Value"]); return r.outputs["Result"]
    def mul(a, b):
        x = N.new("ShaderNodeMath"); x.operation = "MULTIPLY"
        for i, v in enumerate((a, b)):
            if isinstance(v, (int, float)): x.inputs[i].default_value = v
            else: L.new(v, x.inputs[i])
        return x.outputs[0]
    pk = max(paint, 0.06)
    broad = rng(noise(0.9, 2.0).outputs["Fac"], 1 - pk*1.4, 1 + pk*0.9)
    brush = rng(noise(4.0, 1.0, stretch=(1.0, 1.0, 2.5)).outputs["Fac"], 1 - pk*0.35, 1 + pk*0.25)
    geo = N.new("ShaderNodeNewGeometry"); sep = N.new("ShaderNodeSeparateXYZ"); L.new(geo.outputs["Position"], sep.inputs[0])
    vg = rng(sep.outputs["Z"], 1.0 - max(grad, 0.10), 1.0, 0.0, 3.0)
    val = mul(mul(broad, brush), vg)
    # hue drift: warm <-> cool versions of the base, painted in big patches
    hue = rng(noise(0.5, 1.0).outputs["Fac"], 0.0, 1.0, 0.35, 0.65)
    hm = N.new("ShaderNodeMix"); hm.data_type = "RGBA"
    _in(hm, "A_Color").default_value = (min(1, base[0]*1.06), base[1]*1.0, base[2]*0.90, 1)
    _in(hm, "B_Color").default_value = (base[0]*0.92, base[1]*0.98, min(1, base[2]*1.08), 1)
    L.new(hue, _in(hm, "Factor_Float"))
    cm = N.new("ShaderNodeMix"); cm.data_type = "RGBA"; cm.blend_type = "MULTIPLY"; _in(cm, "Factor_Float").default_value = 1
    L.new(_out(hm), _in(cm, "A_Color")); L.new(val, _in(cm, "B_Color")); col_ = _out(cm)
    alpha = None
    tx = _tex_for(m.name)
    if tx and STATE.get("library", True):
        pth, scale_m, k = tx
        img_ = bpy.data.images.load(pth, check_existing=True)
        if pth not in _TEXMEAN:
            px = list(img_.pixels[:]) if img_.size[0] * img_.size[1] < 2_000_000 else []
            _TEXMEAN[pth] = (sum(px[0::4]) + sum(px[1::4]) + sum(px[2::4])) / max(1, 3 * len(px) / 4) if px else 0.5
        mp2 = N.new("ShaderNodeMapping"); mp2.inputs["Scale"].default_value = (1/scale_m, 1/scale_m, 1/scale_m)
        L.new(tc.outputs["Object"], mp2.inputs["Vector"])
        t2 = N.new("ShaderNodeTexImage"); t2.image = img_; t2.projection = "BOX"; t2.projection_blend = 0.25
        L.new(mp2.outputs["Vector"], t2.inputs["Vector"])
        nrm = N.new("ShaderNodeMix"); nrm.data_type = "RGBA"; nrm.blend_type = "DIVIDE"; _in(nrm, "Factor_Float").default_value = 1
        bwt = N.new("ShaderNodeRGBToBW"); L.new(t2.outputs["Color"], bwt.inputs[0])   # value detail only: hue stays the board's
        L.new(bwt.outputs[0], _in(nrm, "A_Color")); m_ = max(_TEXMEAN[pth], 0.05); _in(nrm, "B_Color").default_value = (m_, m_, m_, 1)
        det = N.new("ShaderNodeMix"); det.data_type = "RGBA"; det.blend_type = "MULTIPLY"; _in(det, "Factor_Float").default_value = k
        L.new(col_, _in(det, "A_Color")); L.new(_out(nrm), _in(det, "B_Color")); col_ = _out(det)
    if facade:
        wc, cw, ch = facade
        geo2 = N.new("ShaderNodeNewGeometry"); sp = N.new("ShaderNodeSeparateXYZ"); L.new(geo2.outputs["Position"], sp.inputs[0])
        ad = N.new("ShaderNodeMath"); ad.operation = "ADD"; L.new(sp.outputs["X"], ad.inputs[0]); L.new(sp.outputs["Y"], ad.inputs[1])
        cb = N.new("ShaderNodeCombineXYZ"); L.new(ad.outputs[0], cb.inputs["X"]); L.new(sp.outputs["Z"], cb.inputs["Y"])
        br = N.new("ShaderNodeTexBrick"); br.offset = 0.0; br.squash = 1.0
        br.inputs["Scale"].default_value = 1.0; br.inputs["Brick Width"].default_value = cw; br.inputs["Row Height"].default_value = ch
        br.inputs["Mortar Size"].default_value = min(cw, ch)*0.32; br.inputs["Mortar Smooth"].default_value = 0.1
        br.inputs["Color1"].default_value = (*wc, 1); br.inputs["Color2"].default_value = (wc[0]*0.8, wc[1]*0.85, wc[2]*0.95, 1)
        br.inputs["Bias"].default_value = 0.0
        L.new(cb.outputs[0], br.inputs["Vector"])
        # mortar (= wall) keeps the painted wall colour, bricks (= windows) take the glass colour
        fm = N.new("ShaderNodeMix"); fm.data_type = "RGBA"
        L.new(br.outputs["Fac"], _in(fm, "Factor_Float")); L.new(br.outputs["Color"], _in(fm, "A_Color")); L.new(col_, _in(fm, "B_Color"))
        col_ = _out(fm)
    if img:
        t = N.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(img, check_existing=True); t.extension = "CLIP"
        im = N.new("ShaderNodeMix"); im.data_type = "RGBA"; im.blend_type = "MULTIPLY"; _in(im, "Factor_Float").default_value = 1
        L.new(col_, _in(im, "A_Color")); L.new(t.outputs["Color"], _in(im, "B_Color")); col_ = _out(im)
    bs = N.new("ShaderNodeBsdfPrincipled")
    L.new(col_, bs.inputs["Base Color"])
    bs.inputs["Roughness"].default_value = 0.82
    try: bs.inputs["Specular IOR Level"].default_value = 0.25
    except Exception: pass
    shader = bs.outputs[0]
    if emit_boost and emit_boost > 1.0:   # self-lit surfaces (screens, signs) keep a share of emission
        try:
            L.new(col_, bs.inputs["Emission Color"]); bs.inputs["Emission Strength"].default_value = (emit_boost - 1.0)
        except Exception: pass
    if FOG["k"] > 0:
        cd = N.new("ShaderNodeCameraData")
        f = N.new("ShaderNodeMath"); f.operation = "MULTIPLY"; f.inputs[1].default_value = -FOG["k"]
        L.new(cd.outputs["View Distance"], f.inputs[0])
        e = N.new("ShaderNodeMath"); e.operation = "EXPONENT"; L.new(f.outputs[0], e.inputs[0])
        inv = N.new("ShaderNodeMath"); inv.operation = "SUBTRACT"; inv.inputs[0].default_value = 0.92; L.new(e.outputs[0], inv.inputs[1])
        cl = N.new("ShaderNodeClamp"); L.new(inv.outputs[0], cl.inputs["Value"])
        he = N.new("ShaderNodeEmission"); he.inputs["Color"].default_value = (*FOG["color"], 1); he.inputs["Strength"].default_value = 1.0
        ms = N.new("ShaderNodeMixShader"); L.new(cl.outputs[0], ms.inputs[0]); L.new(shader, ms.inputs[1]); L.new(he.outputs[0], ms.inputs[2])
        shader = ms.outputs[0]
    L.new(shader, out.inputs["Surface"])
    return m

def toon(name, base, shadow=None, paint=0.10, grad=0.12, edge=0.03, split=0.33, emit_boost=1.0, unlit=False, img=None, facade=None):
    """Anime BG material. base: (r,g,b) lit colour before TOD tint. shadow: explicit shadow colour or None (TOD tint).
    facade: (window_rgb, cell_w_m, cell_h_m) paints a window grid procedurally (paint style only) - distant buildings."""
    key = (name, tuple(round(x,3) for x in base), STATE["tod"], img, facade)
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
    if STATE.get("style") == "paint" and not unlit:
        m = _paint_mat(m, N, L, out, base, shadow, paint, grad, img, emit_boost, facade)
        STATE["mats"][key] = m
        return m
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

def torus(name, R, r, loc, mat, rot=(0,0,0), collection="SET", segs=32):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, location=loc, rotation=[math.radians(x) for x in rot], major_segments=segs, minor_segments=8)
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
    if STATE.get("style") == "paint": strength *= 0.62   # real-light exposure (cel ramp ignored absolute level)
    ld = bpy.data.lights.new("SUN", "SUN"); ld.energy = strength; ld.angle = math.radians(angle_deg)
    ld.color = p["sun"]
    ob = bpy.data.objects.new("SUN", ld); bpy.context.scene.collection.objects.link(ob)
    ob.rotation_euler = Euler((math.radians(90 - p["sun_e"]), 0, math.radians(p["sun_a"])), "XYZ")
    return ob

def room_air(center, size, density=0.012, color=(1,1,1), anisotropy=0.55):
    """Interior atmosphere: a low-density scatter volume so window/sun light draws visible shafts (光線)."""
    bpy.ops.mesh.primitive_cube_add(size=1, location=center); ob = bpy.context.active_object
    ob.name = "ROOM_AIR"; ob.scale = size
    m = bpy.data.materials.new("room_air"); m.use_nodes = True; nt = m.node_tree
    for n in list(nt.nodes): nt.nodes.remove(n)
    o = nt.nodes.new("ShaderNodeOutputMaterial"); v = nt.nodes.new("ShaderNodeVolumePrincipled")
    v.inputs["Density"].default_value = density; v.inputs["Color"].default_value = (*color, 1)
    v.inputs["Anisotropy"].default_value = anisotropy
    nt.links.new(v.outputs[0], o.inputs["Volume"]); ob.data.materials.append(m)
    _link(ob, "GLOW"); return ob

def light_shaft(name, corners, direction, length, color=(1.0,0.85,0.6), strength=0.35):
    """撮影-style light shaft (光線): additive, fading prism extruded from an opening along the sun direction.
    Studios add these in photography as a separate light layer rather than simulating volumes."""
    import bmesh
    d = Vector(direction).normalized()
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    a = [bm.verts.new(Vector(c)) for c in corners]; b = [bm.verts.new(Vector(c) + d*length) for c in corners]
    n = len(corners)
    for i in range(n):
        bm.faces.new((a[i], a[(i+1)%n], b[(i+1)%n], b[i]))
    bm.normal_update(); bm.to_mesh(me); bm.free()
    uv = me.uv_layers.new(name="fade")
    for poly in me.polygons:
        for li in poly.loop_indices:
            vi = me.loops[li].vertex_index; uv.data[li].uv = (0.0 if vi < n else 1.0, 0.0)
    ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob)
    m = bpy.data.materials.new(name + "_mat"); m.use_nodes = True; nt = m.node_tree
    for x in list(nt.nodes): nt.nodes.remove(x)
    o = nt.nodes.new("ShaderNodeOutputMaterial"); uvn = nt.nodes.new("ShaderNodeUVMap"); uvn.uv_map = "fade"
    sep = nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(uvn.outputs[0], sep.inputs[0])
    mr = nt.nodes.new("ShaderNodeMapRange"); mr.inputs["To Min"].default_value = strength; mr.inputs["To Max"].default_value = 0.0
    nt.links.new(sep.outputs["X"], mr.inputs["Value"])
    e = nt.nodes.new("ShaderNodeEmission"); e.inputs["Color"].default_value = (*color, 1)
    lw = nt.nodes.new("ShaderNodeLayerWeight"); lw.inputs["Blend"].default_value = 0.5
    inv = nt.nodes.new("ShaderNodeMath"); inv.operation = "SUBTRACT"; inv.inputs[0].default_value = 1.0
    nt.links.new(lw.outputs["Facing"], inv.inputs[1])
    pw = nt.nodes.new("ShaderNodeMath"); pw.operation = "POWER"; pw.inputs[1].default_value = 2.5; nt.links.new(inv.outputs[0], pw.inputs[0])
    mm = nt.nodes.new("ShaderNodeMath"); mm.operation = "MULTIPLY"
    nt.links.new(mr.outputs["Result"], mm.inputs[0]); nt.links.new(pw.outputs[0], mm.inputs[1])
    nt.links.new(mm.outputs[0], e.inputs["Strength"])
    tr = nt.nodes.new("ShaderNodeBsdfTransparent"); ad = nt.nodes.new("ShaderNodeAddShader")
    nt.links.new(e.outputs[0], ad.inputs[0]); nt.links.new(tr.outputs[0], ad.inputs[1]); nt.links.new(ad.outputs[0], o.inputs["Surface"])
    try: m.surface_render_method = "BLENDED"; m.use_backface_culling = False
    except Exception: pass
    me.materials.append(m); ob.visible_shadow = False
    return _link(ob, "GLOW")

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
    hor = p["sky_hor"]
    if STATE.get("style") == "paint":   # painted skies keep colour down to the horizon
        if STATE["tod"] in ("golden", "evening"):   # magic-hour skies: warm band at the horizon, cool zenith (夕景)
            hor = tuple(0.85*hor[i] + 0.15*p["sky_top"][i] for i in range(3))
            mr.inputs["From Max"].default_value = 0.50
        else:
            hor = tuple(0.35*hor[i] + 0.65*p["sky_top"][i] for i in range(3))
            mr.inputs["From Max"].default_value = 0.30
    cr.elements[0].color = (*hor,1); cr.elements[1].color = (*p["sky_top"],1)
    cr.elements[0].position = 0.0; cr.elements[1].position = 1.0
    L.new(mr.outputs["Result"], ramp.inputs[0])
    bg_cam = N.new("ShaderNodeBackground"); L.new(ramp.outputs["Color"], bg_cam.inputs["Color"])
    if STATE.get("style") == "paint":   # coloured sky fill = the cool shadow side of a TV BG (shadow colour comes from the sky)
        ambient = p.get("fill", 0.55)
    bg_amb = N.new("ShaderNodeBackground"); bg_amb.inputs["Color"].default_value = (*p["sky_top"],1); bg_amb.inputs["Strength"].default_value = ambient
    STATE["amb_node"] = bg_amb
    hdr = next((os.path.join(LIB, "hdri", f"{k}_{v['res']}.hdr") for k, v in _PIN["hdri"].items() if STATE["tod"] in v["tods"]), None)
    if STATE.get("style") == "paint" and hdr and os.path.exists(hdr) and STATE.get("library", True):
        # vendored CC0 HDRI = the fill/bounce light's colour + directional variation; tinted 50% toward the board's sky
        env = N.new("ShaderNodeTexEnvironment"); env.image = bpy.data.images.load(hdr, check_existing=True)
        nrmz = N.new("ShaderNodeMix"); nrmz.data_type = "RGBA"; nrmz.blend_type = "MULTIPLY"; _in(nrmz, "Factor_Float").default_value = 0.5
        L.new(env.outputs["Color"], _in(nrmz, "A_Color")); _in(nrmz, "B_Color").default_value = (*[min(1.0, c*1.6) for c in p["sky_top"]], 1)
        clampc = N.new("ShaderNodeMix"); clampc.data_type = "RGBA"; clampc.clamp_result = True; _in(clampc, "Factor_Float").default_value = 0.0
        L.new(_out(nrmz), _in(clampc, "A_Color"))   # clamp the HDRI's sun hot-spot: our own sun lamp is the key
        L.new(_out(clampc), bg_amb.inputs["Color"])
        STATE["hdri"] = os.path.basename(hdr)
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
