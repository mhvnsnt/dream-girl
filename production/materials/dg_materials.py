"""Dream Girl material library (Blender 5.2, EEVEE / Cycles): anime-standard toon materials.

Custom Dream Girl layer on top of established, licensed building blocks:
  * shading model = Unity Toon Shader / UTS2 "three colour map" (base, 1st shade, 2nd shade with
    step + feather) and MToon's shade shift / toony factor, rebuilt as Blender nodes;
  * metal = banded ENVIRONMENT REFLECTION of a CC0 Poly Haven HDRI (hdri/, see README) +
    toon-banded specular (one hard N.H band) + rim glint (Layer Weight facing band);
  * outlines stay the rig's inverted hull (Guilty Gear Xrd GDC 2015 method).
Every function returns a bpy Material whose surface is Emission (flat anime colour, no
physically-based light falloff), so the art-directed key light is the rig's light_az/light_el
(optional `light` = (az_deg, el_deg) or a rig object with CTRL_master["light_az"/"light_el"]).

Presets: PRESETS below (colours are sRGB). Docs: production/materials/README.md.
"""
import math
import os

import bpy

HERE = os.path.dirname(os.path.abspath(__file__))
HDRI = {"studio_blue": os.path.join(HERE, "hdri", "blue_photo_studio_1k.hdr"),
        "studio_small": os.path.join(HERE, "hdri", "studio_small_09_1k.hdr")}

PRESETS = {
    # metals: env bands (dark -> light), tint, spec band colour, rim
    "chrome":       dict(kind="metal", bands=[(0.0, (0.10, 0.11, 0.14)), (0.30, (0.42, 0.45, 0.52)), (0.62, (0.80, 0.83, 0.90)), (0.86, (1.0, 1.0, 1.0))],
                         spec=(1.0, 1.0, 1.0), spec_size=0.93, rim=(0.92, 0.96, 1.0), rim_band=0.78, hdri="studio_blue"),
    "silver":       dict(kind="metal", bands=[(0.0, (0.30, 0.30, 0.34)), (0.35, (0.58, 0.58, 0.63)), (0.70, (0.84, 0.84, 0.88)), (0.90, (0.98, 0.98, 1.0))],
                         spec=(1.0, 1.0, 1.0), spec_size=0.90, rim=(1.0, 1.0, 1.0), rim_band=0.80, hdri="studio_small"),
    "gold":         dict(kind="metal", bands=[(0.0, (0.30, 0.17, 0.04)), (0.35, (0.70, 0.48, 0.14)), (0.70, (0.95, 0.80, 0.40)), (0.90, (1.0, 0.96, 0.80))],
                         spec=(1.0, 0.98, 0.88), spec_size=0.90, rim=(1.0, 0.92, 0.70), rim_band=0.80, hdri="studio_small"),
    # dielectrics (UTS 3-colour): base, 1st shade, 2nd shade, step, feather, spec, rim
    "leather_black": dict(kind="toon", base=(0.10, 0.09, 0.10), shade1=(0.045, 0.04, 0.05), shade2=(0.02, 0.02, 0.025),
                          step=0.15, feather=0.02, spec=(0.62, 0.62, 0.70), spec_size=0.965, rim=(0.35, 0.35, 0.42), rim_band=0.82),
    "knit_black":   dict(kind="toon", base=(0.12, 0.115, 0.13), shade1=(0.06, 0.058, 0.07), shade2=(0.035, 0.034, 0.042),
                         step=0.10, feather=0.06, spec=None, rim=(0.24, 0.23, 0.28), rim_band=0.86),
    "skin_tammy":   dict(kind="toon", base=(0.69, 0.47, 0.36), shade1=(0.52, 0.31, 0.25), shade2=(0.40, 0.22, 0.19),
                         step=0.12, feather=0.015, spec=None, rim=(0.86, 0.64, 0.54), rim_band=0.88),
    "hair_cobalt":  dict(kind="toon", base=(0.13, 0.25, 0.78), shade1=(0.07, 0.13, 0.48), shade2=(0.04, 0.07, 0.30),
                         step=0.10, feather=0.01, spec=(0.55, 0.70, 1.0), spec_size=0.97, rim=(0.35, 0.50, 1.0), rim_band=0.85),
    "eye_white":    dict(kind="toon", base=(0.97, 0.95, 0.96), shade1=(0.80, 0.78, 0.84), shade2=(0.70, 0.68, 0.76),
                         step=0.30, feather=0.05, spec=None, rim=None),
    "gem_pink":     dict(kind="gem", base=(0.97, 0.66, 0.76), deep=(0.70, 0.30, 0.45), core=(1.0, 0.86, 0.92),
                         spec=(1.0, 1.0, 1.0), spec_size=0.94, rim=(1.0, 0.92, 0.96), rim_band=0.70),
}


class _NT:
    def __init__(self, mat):
        mat.use_nodes = True
        self.t = mat.node_tree
        self.t.nodes.clear()

    def n(self, kind, **kw):
        nd = self.t.nodes.new(kind)
        for k, v in kw.items():
            setattr(nd, k, v)
        return nd

    def l(self, a, b):
        self.t.links.new(a, b)

    def math(self, op, a, b=None):
        m = self.n("ShaderNodeMath", operation=op)
        for s, v in ((m.inputs[0], a), (m.inputs[1], b)):
            if v is None:
                continue
            if isinstance(v, (int, float)):
                s.default_value = v
            else:
                self.l(v, s)
        return m.outputs[0]

    def ramp(self, fac, stops, interp="CONSTANT"):
        r = self.n("ShaderNodeValToRGB")
        r.color_ramp.interpolation = interp
        els = r.color_ramp.elements
        while len(els) > 1:
            els.remove(els[-1])
        els[0].position, els[0].color = stops[0][0], tuple(_lin(stops[0][1])) + (1,)
        for p, c in stops[1:]:
            e = els.new(p)
            e.color = tuple(_lin(c)) + (1,)
        self.l(fac, r.inputs[0])
        return r.outputs[0]

    def mix(self, fac, a, b, blend="MIX"):
        m = self.n("ShaderNodeMix", data_type="RGBA", blend_type=blend)
        for s, v in ((m.inputs[0], fac), (m.inputs[6], a), (m.inputs[7], b)):
            if isinstance(v, (tuple, list)):
                s.default_value = tuple(_lin(v)) + (1,)
            elif isinstance(v, (int, float)):
                s.default_value = v
            else:
                self.l(v, s)
        return m.outputs[2]


def _lin(c):
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c[:3]]


def _light_vec(nt, light):
    """key light direction (world) as a vector socket; drivers from the rig when given"""
    cmb = nt.n("ShaderNodeCombineXYZ")
    if light is None or isinstance(light, tuple):
        az, el = (math.radians(v) for v in (light or (35.0, 35.0)))
        cmb.inputs[0].default_value = math.cos(el) * math.sin(az)
        cmb.inputs[1].default_value = -math.cos(el) * math.cos(az)
        cmb.inputs[2].default_value = math.sin(el)
    else:
        rig = light
        for i, expr in enumerate(("cos(radians(el))*sin(radians(az))", "-cos(radians(el))*cos(radians(az))", "sin(radians(el))")):
            fc = cmb.inputs[i].driver_add("default_value")
            d = fc.driver
            d.type = "SCRIPTED"
            for nm, prop in (("az", "light_az"), ("el", "light_el")):
                v = d.variables.new()
                v.name = nm
                v.type = "SINGLE_PROP"
                v.targets[0].id = rig
                v.targets[0].data_path = 'pose.bones["CTRL_master"]["%s"]' % prop
            d.expression = expr
    return cmb.outputs[0]


def _spec_rim(nt, col, p, L):
    """toon spec band (N.H) + rim glint band (facing) added over col"""
    geo = nt.n("ShaderNodeNewGeometry")
    if p.get("spec"):
        H = nt.n("ShaderNodeVectorMath", operation="ADD")
        nt.l(L, H.inputs[0])
        nt.l(geo.outputs["Incoming"], H.inputs[1])
        Hn = nt.n("ShaderNodeVectorMath", operation="NORMALIZE")
        nt.l(H.outputs[0], Hn.inputs[0])
        nh = nt.n("ShaderNodeVectorMath", operation="DOT_PRODUCT")
        nt.l(geo.outputs["Normal"], nh.inputs[0])
        nt.l(Hn.outputs[0], nh.inputs[1])
        band = nt.math("GREATER_THAN", nh.outputs["Value"], p.get("spec_size", 0.95))
        col = nt.mix(band, col, p["spec"])
    if p.get("rim"):
        lw = nt.n("ShaderNodeLayerWeight")
        lw.inputs[0].default_value = 0.5
        band = nt.math("GREATER_THAN", lw.outputs["Facing"], p.get("rim_band", 0.85))
        col = nt.mix(nt.math("MULTIPLY", band, 0.85), col, p["rim"])
    return col


def _finish(nt, col, alpha=None):
    em = nt.n("ShaderNodeEmission")
    nt.l(col, em.inputs["Color"])
    out = nt.n("ShaderNodeOutputMaterial")
    nt.l(em.outputs[0], out.inputs["Surface"])


def make(name, preset, light=None, overrides=None):
    """build a library material. preset: key of PRESETS; light: None | (az, el) | rig object"""
    p = dict(PRESETS[preset])
    p.update(overrides or {})
    mat = bpy.data.materials.new(name)
    mat["dg_material_library"] = "production/materials/dg_materials.py:%s" % preset
    nt = _NT(mat)
    L = _light_vec(nt, light)
    geo = nt.n("ShaderNodeNewGeometry")
    if p["kind"] == "metal":
        tc = nt.n("ShaderNodeTexCoord")
        env = nt.n("ShaderNodeTexEnvironment")
        img_path = HDRI[p["hdri"]]
        env.image = bpy.data.images.load(img_path, check_existing=True)
        nt.l(tc.outputs["Reflection"], env.inputs["Vector"])
        bw = nt.n("ShaderNodeRGBToBW")
        nt.l(env.outputs["Color"], bw.inputs[0])
        # normalise HDR luminance into 0..1 and add a little N.L so the key light reads on the metal
        lum = nt.math("DIVIDE", bw.outputs[0], nt.math("ADD", bw.outputs[0], 0.6))
        ndl = nt.n("ShaderNodeVectorMath", operation="DOT_PRODUCT")
        nt.l(geo.outputs["Normal"], ndl.inputs[0])
        nt.l(L, ndl.inputs[1])
        f = nt.math("ADD", nt.math("MULTIPLY", lum, 0.8), nt.math("MULTIPLY", ndl.outputs["Value"], 0.25))
        col = nt.ramp(f, p["bands"])
        col = _spec_rim(nt, col, p, L)
    elif p["kind"] == "gem":
        lw = nt.n("ShaderNodeLayerWeight")
        lw.inputs[0].default_value = 0.4
        col = nt.ramp(lw.outputs["Facing"], [(0.0, p["core"]), (0.35, p["base"]), (0.75, p["deep"])])
        col = _spec_rim(nt, col, p, L)
    else:
        ndl = nt.n("ShaderNodeVectorMath", operation="DOT_PRODUCT")
        nt.l(geo.outputs["Normal"], ndl.inputs[0])
        nt.l(L, ndl.inputs[1])
        s1 = nt.math("SUBTRACT", ndl.outputs["Value"], p["step"])
        s2 = nt.math("SUBTRACT", ndl.outputs["Value"], p["step"] - 0.45)
        f1 = nt.n("ShaderNodeMapRange")
        nt.l(s1, f1.inputs["Value"])
        f1.inputs["From Min"].default_value = -p["feather"]
        f1.inputs["From Max"].default_value = p["feather"]
        f2 = nt.math("GREATER_THAN", s2, 0.0)
        col = nt.mix(f2, p["shade2"], p["shade1"])
        col = nt.mix(f1.outputs["Result"], col, p["base"])
        col = _spec_rim(nt, col, p, L)
    _finish(nt, col)
    return mat
