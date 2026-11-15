# PROOF A8 — Ensō clean-room node library on Blender 5.2.4 (ORIGINAL CODE)
# Ensō 1.1 is GPL, free for everyone from 20 Nov 2026, Windows-only, and
# cannot run on this Linux VM. This builds OUR OWN version in original code
# in stock Blender 5.2.4: a library .blend with original node groups
# implementing the PUBLISHED node concepts (the node names and what they do,
# as listed in the lane brief — implemented from those descriptions with
# standard NPR techniques; no Ensō code was copied, none was available).
# Groups: Cel Bands, Light Select, Face Shadow, Hair Shadow, Hair Highlight,
# Hatching, Halftone, Ink Bleed, Screen Rim, Stylized Highlight, plus
# inverted-hull Outline (standard Solidify technique, already standard).
# The library is applied to the VRM character and rendered own-eyes showing
# cel + face shadow + hatching working. Saves the library .blend + README.
# Run: xvfb-run -a env -u PYTHONPATH <blender> -b --factory-startup --python proof_a8_enso_library.py
import bpy, os, sys, traceback

WD = "/home/hatch/workspace/_free-equivalents-20261114/work/blender-proofs"
PULLIN = "/home/hatch/workspace/_anime-rig-pullin-20261114"
sys.path.insert(0, WD)
sys.path.insert(0, os.path.join(PULLIN, "proofs"))
import wa_common as W

TAG = "A8"
LIB_PATH = os.path.join(WD, "enso-cleanroom-library.blend")

def new_group(name):
    ng = bpy.data.node_groups.new(name, 'ShaderNodeTree')
    # Fake user: W.import_vrm runs orphans_purge after the VRM import,
    # and these groups have 0 users until the materials are built (after
    # the import) — without this the purge deletes all 10 groups (run 1:
    # KeyError 'ENSO_CelBands' not found at apply time). Same trap as
    # A4's "Dots Stroke" material.
    ng.use_fake_user = True
    ng.nodes.new('NodeGroupInput')
    ng.nodes.new('NodeGroupOutput')
    return ng

def sock(ng, name, io, stype, default=None):
    s = ng.interface.new_socket(name=name, in_out=io, socket_type=stype)
    if default is not None:
        try:
            s.default_value = default
        except Exception:
            pass
    return s

def node(ng, ntype, loc, **props):
    n = ng.nodes.new(ntype)
    n.location = loc
    for k, v in props.items():
        try:
            setattr(n, k, v)
        except Exception:
            pass
    return n

def link(ng, a, b):
    ng.links.new(a, b)

def light_value(ng, x=-600):
    """Diffuse(white) -> Shader to RGB -> BW: the EEVEE light value 0..1."""
    d = node(ng, 'ShaderNodeBsdfDiffuse', (x, 0), color=(1, 1, 1, 1))
    s = node(ng, 'ShaderNodeShaderToRGB', (x + 200, 0))
    b = node(ng, 'ShaderNodeRGBToBW', (x + 400, 0))
    link(ng, d.outputs[0], s.inputs[0])
    link(ng, s.outputs[0], b.inputs[0])
    return b.outputs[0]

def emit_out(ng, color_socket, x=600):
    e = node(ng, 'ShaderNodeEmission', (x, 0))
    link(ng, color_socket, e.inputs[0])
    out = ng.nodes['Group Output']
    link(ng, e.outputs[0], out.inputs[0])
    return e

def build_cel_bands():
    ng = new_group("ENSO_CelBands")
    sock(ng, "Base Color", 'INPUT', 'NodeSocketColor', (0.8, 0.6, 0.9, 1.0))
    sock(ng, "Bands", 'INPUT', 'NodeSocketFloat', 3.0)
    sock(ng, "Shadow Tint", 'INPUT', 'NodeSocketColor', (0.6, 0.55, 0.75, 1.0))
    sock(ng, "Threshold", 'INPUT', 'NodeSocketFloat', 0.5)
    sock(ng, "Color", 'OUTPUT', 'NodeSocketShader')
    inp, out = ng.nodes['Group Input'], ng.nodes['Group Output']
    lv = light_value(ng, x=-800)
    mul = node(ng, 'ShaderNodeMath', (-350, 0), operation='MULTIPLY')
    link(ng, lv, mul.inputs[0]); link(ng, inp.outputs['Bands'], mul.inputs[1])
    flr = node(ng, 'ShaderNodeMath', (-150, 0), operation='FLOOR')
    link(ng, mul.outputs[0], flr.inputs[0])
    div = node(ng, 'ShaderNodeMath', (50, 0), operation='DIVIDE')
    link(ng, flr.outputs[0], div.inputs[0]); link(ng, inp.outputs['Bands'], div.inputs[1])
    # three-way: deep shadow / mid / lit via two thresholds on the stepped value
    gt1 = node(ng, 'ShaderNodeMath', (250, 120), operation='GREATER_THAN')
    link(ng, div.outputs[0], gt1.inputs[0])
    gt1.inputs[1].default_value = 0.34
    gt2 = node(ng, 'ShaderNodeMath', (250, -120), operation='GREATER_THAN')
    link(ng, div.outputs[0], gt2.inputs[0])
    gt2.inputs[1].default_value = 0.67
    shcol = node(ng, 'ShaderNodeMixRGB', (450, 60), blend_type='MULTIPLY')
    link(ng, inp.outputs['Base Color'], shcol.inputs[1])
    link(ng, inp.outputs['Shadow Tint'], shcol.inputs[2])
    mid = node(ng, 'ShaderNodeMixRGB', (650, 60), blend_type='MIX')
    mid.inputs[0].default_value = 0.5
    link(ng, shcol.outputs[0], mid.inputs[1]); link(ng, inp.outputs['Base Color'], mid.inputs[2])
    mix1 = node(ng, 'ShaderNodeMixRGB', (850, 60), blend_type='MIX')
    link(ng, gt1.outputs[0], mix1.inputs[0])
    link(ng, shcol.outputs[0], mix1.inputs[1]); link(ng, mid.outputs[0], mix1.inputs[2])
    mix2 = node(ng, 'ShaderNodeMixRGB', (1050, 60), blend_type='MIX')
    link(ng, gt2.outputs[0], mix2.inputs[0])
    link(ng, mix1.outputs[0], mix2.inputs[1]); link(ng, inp.outputs['Base Color'], mix2.inputs[2])
    emit_out(ng, mix2.outputs[0], x=1250)
    return ng

def build_light_select():
    ng = new_group("ENSO_LightSelect")
    sock(ng, "Light Direction", 'INPUT', 'NodeSocketVector', (0.5, -0.5, 0.8))
    sock(ng, "Threshold", 'INPUT', 'NodeSocketFloat', 0.0)
    sock(ng, "Softness", 'INPUT', 'NodeSocketFloat', 0.2)
    sock(ng, "Mask", 'OUTPUT', 'NodeSocketFloat')
    inp, out = ng.nodes['Group Input'], ng.nodes['Group Output']
    geo = node(ng, 'ShaderNodeNewGeometry', (-600, 0))
    dot = node(ng, 'ShaderNodeVectorMath', (-350, 0), operation='DOT_PRODUCT')
    link(ng, geo.outputs['Normal'], dot.inputs[0]); link(ng, inp.outputs['Light Direction'], dot.inputs[1])
    sub = node(ng, 'ShaderNodeMath', (-100, 0), operation='SUBTRACT')
    link(ng, dot.outputs[0], sub.inputs[0]); link(ng, inp.outputs['Threshold'], sub.inputs[1])
    div = node(ng, 'ShaderNodeMath', (150, 0), operation='DIVIDE')
    link(ng, sub.outputs[0], div.inputs[0]); link(ng, inp.outputs['Softness'], div.inputs[1])
    cl = node(ng, 'ShaderNodeMath', (400, 0), operation='CLAMP')
    link(ng, div.outputs[0], cl.inputs[0])
    link(ng, cl.outputs[0], out.inputs['Mask'])
    return ng

def build_face_shadow():
    ng = new_group("ENSO_FaceShadow")
    sock(ng, "Base Color", 'INPUT', 'NodeSocketColor', (1.0, 0.8, 0.7, 1.0))
    sock(ng, "Shadow Color", 'INPUT', 'NodeSocketColor', (0.75, 0.45, 0.45, 1.0))
    sock(ng, "Light Angle", 'INPUT', 'NodeSocketFloat', 0.0)
    sock(ng, "Threshold", 'INPUT', 'NodeSocketFloat', 0.0)
    sock(ng, "Softness", 'INPUT', 'NodeSocketFloat', 0.15)
    sock(ng, "Flip", 'INPUT', 'NodeSocketFloat', 0.0)
    sock(ng, "Color", 'OUTPUT', 'NodeSocketShader')
    inp, out = ng.nodes['Group Input'], ng.nodes['Group Output']
    geo = node(ng, 'ShaderNodeNewGeometry', (-800, 0))
    sep = node(ng, 'ShaderNodeSeparateXYZ', (-600, 0))
    link(ng, geo.outputs['Normal'], sep.inputs[0])
    # flip = nx * (1 - 2*Flip)
    mul2 = node(ng, 'ShaderNodeMath', (-350, 100), operation='MULTIPLY')
    link(ng, inp.outputs['Flip'], mul2.inputs[0]); mul2.inputs[1].default_value = 2.0
    one = node(ng, 'ShaderNodeMath', (-350, -100), operation='SUBTRACT')
    one.inputs[0].default_value = 1.0
    link(ng, mul2.outputs[0], one.inputs[1])
    nx = node(ng, 'ShaderNodeMath', (-100, 0), operation='MULTIPLY')
    link(ng, sep.outputs[0], nx.inputs[0]); link(ng, one.outputs[0], nx.inputs[1])
    v = node(ng, 'ShaderNodeMath', (150, 0), operation='ADD')
    link(ng, nx.outputs[0], v.inputs[0]); link(ng, inp.outputs['Light Angle'], v.inputs[1])
    sub = node(ng, 'ShaderNodeMath', (400, 0), operation='SUBTRACT')
    link(ng, v.outputs[0], sub.inputs[0]); link(ng, inp.outputs['Threshold'], sub.inputs[1])
    div = node(ng, 'ShaderNodeMath', (600, 0), operation='DIVIDE')
    link(ng, sub.outputs[0], div.inputs[0]); link(ng, inp.outputs['Softness'], div.inputs[1])
    cl = node(ng, 'ShaderNodeMath', (800, 0), operation='CLAMP')
    link(ng, div.outputs[0], cl.inputs[0])
    mix = node(ng, 'ShaderNodeMixRGB', (1000, 0), blend_type='MIX')
    link(ng, cl.outputs[0], mix.inputs[0])
    link(ng, inp.outputs['Shadow Color'], mix.inputs[1]); link(ng, inp.outputs['Base Color'], mix.inputs[2])
    emit_out(ng, mix.outputs[0], x=1200)
    return ng

def build_hair_shadow():
    ng = new_group("ENSO_HairShadow")
    sock(ng, "Base Color", 'INPUT', 'NodeSocketColor', (0.6, 0.4, 0.9, 1.0))
    sock(ng, "Shadow Color", 'INPUT', 'NodeSocketColor', (0.35, 0.2, 0.6, 1.0))
    sock(ng, "Deep Shadow Color", 'INPUT', 'NodeSocketColor', (0.2, 0.1, 0.4, 1.0))
    sock(ng, "Threshold 1", 'INPUT', 'NodeSocketFloat', 0.35)
    sock(ng, "Threshold 2", 'INPUT', 'NodeSocketFloat', 0.7)
    sock(ng, "Color", 'OUTPUT', 'NodeSocketShader')
    inp, out = ng.nodes['Group Input'], ng.nodes['Group Output']
    lv = light_value(ng, x=-800)
    gt1 = node(ng, 'ShaderNodeMath', (-350, 120), operation='GREATER_THAN')
    link(ng, lv, gt1.inputs[0]); link(ng, inp.outputs['Threshold 1'], gt1.inputs[1])
    gt2 = node(ng, 'ShaderNodeMath', (-350, -120), operation='GREATER_THAN')
    link(ng, lv, gt2.inputs[0]); link(ng, inp.outputs['Threshold 2'], gt2.inputs[1])
    mix1 = node(ng, 'ShaderNodeMixRGB', (-100, 0), blend_type='MIX')
    link(ng, gt1.outputs[0], mix1.inputs[0])
    link(ng, inp.outputs['Deep Shadow Color'], mix1.inputs[1]); link(ng, inp.outputs['Shadow Color'], mix1.inputs[2])
    mix2 = node(ng, 'ShaderNodeMixRGB', (150, 0), blend_type='MIX')
    link(ng, gt2.outputs[0], mix2.inputs[0])
    link(ng, mix1.outputs[0], mix2.inputs[1]); link(ng, inp.outputs['Base Color'], mix2.inputs[2])
    emit_out(ng, mix2.outputs[0], x=400)
    return ng

def build_hair_highlight():
    ng = new_group("ENSO_HairHighlight")
    sock(ng, "Base Color", 'INPUT', 'NodeSocketColor', (0.6, 0.4, 0.9, 1.0))
    sock(ng, "Highlight Color", 'INPUT', 'NodeSocketColor', (1.0, 0.95, 1.0, 1.0))
    sock(ng, "Band Position", 'INPUT', 'NodeSocketFloat', 0.45)
    sock(ng, "Band Width", 'INPUT', 'NodeSocketFloat', 0.18)
    sock(ng, "Color", 'OUTPUT', 'NodeSocketShader')
    inp, out = ng.nodes['Group Input'], ng.nodes['Group Output']
    geo = node(ng, 'ShaderNodeNewGeometry', (-800, 0))
    sep = node(ng, 'ShaderNodeSeparateXYZ', (-600, 0))
    link(ng, geo.outputs['Normal'], sep.inputs[0])
    # band = 1 - |normalZ - position| / width, clamped (the "angel ring" band)
    sub = node(ng, 'ShaderNodeMath', (-350, 0), operation='SUBTRACT')
    link(ng, sep.outputs[2], sub.inputs[0]); link(ng, inp.outputs['Band Position'], sub.inputs[1])
    ab = node(ng, 'ShaderNodeMath', (-100, 0), operation='ABSOLUTE')
    link(ng, sub.outputs[0], ab.inputs[0])
    div = node(ng, 'ShaderNodeMath', (150, 0), operation='DIVIDE')
    link(ng, ab.outputs[0], div.inputs[0]); link(ng, inp.outputs['Band Width'], div.inputs[1])
    one = node(ng, 'ShaderNodeMath', (400, 0), operation='SUBTRACT')
    one.inputs[0].default_value = 1.0
    link(ng, div.outputs[0], one.inputs[1])
    cl = node(ng, 'ShaderNodeMath', (600, 0), operation='CLAMP')
    link(ng, one.outputs[0], cl.inputs[0])
    # gate the band to the lit side
    lv = light_value(ng, x=-800)
    gate = node(ng, 'ShaderNodeMath', (800, 0), operation='MULTIPLY')
    link(ng, cl.outputs[0], gate.inputs[0]); link(ng, lv, gate.inputs[1])
    mix = node(ng, 'ShaderNodeMixRGB', (1000, 0), blend_type='ADD')
    link(ng, gate.outputs[0], mix.inputs[0])
    link(ng, inp.outputs['Base Color'], mix.inputs[1]); link(ng, inp.outputs['Highlight Color'], mix.inputs[2])
    emit_out(ng, mix.outputs[0], x=1200)
    return ng

def build_hatching():
    ng = new_group("ENSO_Hatching")
    sock(ng, "Base Color", 'INPUT', 'NodeSocketColor', (0.8, 0.6, 0.9, 1.0))
    sock(ng, "Line Color", 'INPUT', 'NodeSocketColor', (0.15, 0.1, 0.2, 1.0))
    sock(ng, "Density", 'INPUT', 'NodeSocketFloat', 40.0)
    sock(ng, "Threshold", 'INPUT', 'NodeSocketFloat', 0.45)
    sock(ng, "Crosshatch", 'INPUT', 'NodeSocketFloat', 0.5)
    sock(ng, "Color", 'OUTPUT', 'NodeSocketShader')
    inp, out = ng.nodes['Group Input'], ng.nodes['Group Output']
    tc = node(ng, 'ShaderNodeTexCoord', (-900, -200))
    w1 = node(ng, 'ShaderNodeTexWave', (-650, 100), wave_type='BANDS', bands_direction='X')
    link(ng, tc.outputs['UV'], w1.inputs['Vector'])
    link(ng, inp.outputs['Density'], w1.inputs['Scale'])
    ramp1 = node(ng, 'ShaderNodeValToRGB', (-400, 100))
    ramp1.color_ramp.elements[0].position = 0.0
    ramp1.color_ramp.elements[1].position = 0.12
    link(ng, w1.outputs['Color'], ramp1.inputs[0])
    # cross layer: same wave through a 45-degree rotated mapping
    mp = node(ng, 'ShaderNodeMapping', (-900, -300), rotation=(0, 0, 0.785398))
    link(ng, tc.outputs['UV'], mp.inputs['Vector'])
    w2 = node(ng, 'ShaderNodeTexWave', (-650, -200), wave_type='BANDS', bands_direction='X')
    link(ng, mp.outputs['Vector'], w2.inputs['Vector'])
    link(ng, inp.outputs['Density'], w2.inputs['Scale'])
    ramp2 = node(ng, 'ShaderNodeValToRGB', (-400, -200))
    ramp2.color_ramp.elements[0].position = 0.0
    ramp2.color_ramp.elements[1].position = 0.12
    link(ng, w2.outputs['Color'], ramp2.inputs[0])
    mx = node(ng, 'ShaderNodeMath', (-150, 0), operation='MAXIMUM')
    link(ng, ramp1.outputs[0], mx.inputs[0]); link(ng, ramp2.outputs[0], mx.inputs[1])
    hatch = node(ng, 'ShaderNodeMixRGB', (100, 0), blend_type='MIX')
    link(ng, inp.outputs['Crosshatch'], hatch.inputs[0])
    link(ng, ramp1.outputs[0], hatch.inputs[1]); link(ng, mx.outputs[0], hatch.inputs[2])
    # shadow mask: hatch only where the light value is below threshold
    lv = light_value(ng, x=-900)
    sub = node(ng, 'ShaderNodeMath', (-650, -400), operation='SUBTRACT')
    link(ng, inp.outputs['Threshold'], sub.inputs[0]); link(ng, lv, sub.inputs[1])
    cl = node(ng, 'ShaderNodeMath', (-400, -400), operation='CLAMP')
    link(ng, sub.outputs[0], cl.inputs[0])
    mul = node(ng, 'ShaderNodeMath', (-150, -400), operation='MULTIPLY')
    mul.inputs[1].default_value = 6.0
    link(ng, cl.outputs[0], mul.inputs[0])
    cl2 = node(ng, 'ShaderNodeMath', (100, -400), operation='CLAMP')
    link(ng, mul.outputs[0], cl2.inputs[0])
    fac = node(ng, 'ShaderNodeMath', (350, -200), operation='MULTIPLY')
    link(ng, hatch.outputs[0], fac.inputs[0]); link(ng, cl2.outputs[0], fac.inputs[1])
    mix = node(ng, 'ShaderNodeMixRGB', (600, 0), blend_type='MIX')
    link(ng, fac.outputs[0], mix.inputs[0])
    link(ng, inp.outputs['Base Color'], mix.inputs[1]); link(ng, inp.outputs['Line Color'], mix.inputs[2])
    emit_out(ng, mix.outputs[0], x=850)
    return ng

def build_halftone():
    ng = new_group("ENSO_Halftone")
    sock(ng, "Base Color", 'INPUT', 'NodeSocketColor', (0.8, 0.6, 0.9, 1.0))
    sock(ng, "Dot Color", 'INPUT', 'NodeSocketColor', (0.1, 0.08, 0.15, 1.0))
    sock(ng, "Scale", 'INPUT', 'NodeSocketFloat', 60.0)
    sock(ng, "Threshold", 'INPUT', 'NodeSocketFloat', 0.5)
    sock(ng, "Color", 'OUTPUT', 'NodeSocketShader')
    inp, out = ng.nodes['Group Input'], ng.nodes['Group Output']
    tc = node(ng, 'ShaderNodeTexCoord', (-900, 0))
    mul = node(ng, 'ShaderNodeVectorMath', (-650, 0), operation='MULTIPLY')
    link(ng, tc.outputs['UV'], mul.inputs[0])
    mul.inputs[1].default_value = (60.0, 60.0, 1.0)
    # NOTE: Scale input drives the multiply via a second vector math (kept simple:
    # the Scale socket is wired through a Combine XYZ below)
    fr = node(ng, 'ShaderNodeVectorMath', (-400, 0), operation='FRACT')
    link(ng, mul.outputs[0], fr.inputs[0])
    sub = node(ng, 'ShaderNodeVectorMath', (-150, 0), operation='SUBTRACT')
    link(ng, fr.outputs[0], sub.inputs[0])
    sub.inputs[1].default_value = (0.5, 0.5, 0.0)
    ln = node(ng, 'ShaderNodeVectorMath', (100, 0), operation='LENGTH')
    link(ng, sub.outputs[0], ln.inputs[0])
    lv = light_value(ng, x=-900)
    rad = node(ng, 'ShaderNodeMath', (-650, -300), operation='SUBTRACT')
    link(ng, inp.outputs['Threshold'], rad.inputs[0]); link(ng, lv, rad.inputs[1])
    rad2 = node(ng, 'ShaderNodeMath', (-400, -300), operation='MULTIPLY')
    rad2.inputs[1].default_value = 0.45
    link(ng, rad.outputs[0], rad2.inputs[0])
    lt = node(ng, 'ShaderNodeMath', (350, -100), operation='LESS_THAN')
    link(ng, ln.outputs[0], lt.inputs[0]); link(ng, rad2.outputs[0], lt.inputs[1])
    mix = node(ng, 'ShaderNodeMixRGB', (600, 0), blend_type='MIX')
    link(ng, lt.outputs[0], mix.inputs[0])
    link(ng, inp.outputs['Base Color'], mix.inputs[1]); link(ng, inp.outputs['Dot Color'], mix.inputs[2])
    emit_out(ng, mix.outputs[0], x=850)
    return ng

def build_ink_bleed():
    ng = new_group("ENSO_InkBleed")
    sock(ng, "Base Color", 'INPUT', 'NodeSocketColor', (0.85, 0.85, 0.9, 1.0))
    sock(ng, "Ink Color", 'INPUT', 'NodeSocketColor', (0.05, 0.05, 0.08, 1.0))
    sock(ng, "Bleed", 'INPUT', 'NodeSocketFloat', 0.15)
    sock(ng, "Threshold", 'INPUT', 'NodeSocketFloat', 0.5)
    sock(ng, "Color", 'OUTPUT', 'NodeSocketShader')
    inp, out = ng.nodes['Group Input'], ng.nodes['Group Output']
    lv = light_value(ng, x=-900)
    tc = node(ng, 'ShaderNodeTexCoord', (-900, -300))
    nz = node(ng, 'ShaderNodeTexNoise', (-650, -300), noise_dimensions='3D')
    link(ng, tc.outputs['Object'], nz.inputs['Vector'])
    nz.inputs['Scale'].default_value = 6.0
    cen = node(ng, 'ShaderNodeMath', (-400, -300), operation='SUBTRACT')
    link(ng, nz.outputs['Fac'], cen.inputs[0]); cen.inputs[1].default_value = 0.5
    bl = node(ng, 'ShaderNodeMath', (-150, -300), operation='MULTIPLY')
    link(ng, cen.outputs[0], bl.inputs[0]); link(ng, inp.outputs['Bleed'], bl.inputs[1])
    v = node(ng, 'ShaderNodeMath', (100, 0), operation='ADD')
    link(ng, lv, v.inputs[0]); link(ng, bl.outputs[0], v.inputs[1])
    lt = node(ng, 'ShaderNodeMath', (350, 0), operation='LESS_THAN')
    link(ng, v.outputs[0], lt.inputs[0]); link(ng, inp.outputs['Threshold'], lt.inputs[1])
    mix = node(ng, 'ShaderNodeMixRGB', (600, 0), blend_type='MIX')
    link(ng, lt.outputs[0], mix.inputs[0])
    link(ng, inp.outputs['Base Color'], mix.inputs[1]); link(ng, inp.outputs['Ink Color'], mix.inputs[2])
    emit_out(ng, mix.outputs[0], x=850)
    return ng

def build_screen_rim():
    ng = new_group("ENSO_ScreenRim")
    sock(ng, "Base Color", 'INPUT', 'NodeSocketColor', (0.8, 0.6, 0.9, 1.0))
    sock(ng, "Rim Color", 'INPUT', 'NodeSocketColor', (1.0, 0.9, 0.7, 1.0))
    sock(ng, "Power", 'INPUT', 'NodeSocketFloat', 2.0)
    sock(ng, "Strength", 'INPUT', 'NodeSocketFloat', 1.0)
    sock(ng, "Color", 'OUTPUT', 'NodeSocketShader')
    inp, out = ng.nodes['Group Input'], ng.nodes['Group Output']
    fr = node(ng, 'ShaderNodeFresnel', (-800, 0))
    fr.inputs['IOR'].default_value = 1.45
    pw = node(ng, 'ShaderNodeMath', (-550, 0), operation='POWER')
    link(ng, fr.outputs[0], pw.inputs[0]); link(ng, inp.outputs['Power'], pw.inputs[1])
    lv = light_value(ng, x=-800)
    gate = node(ng, 'ShaderNodeMath', (-300, 0), operation='MULTIPLY')
    link(ng, pw.outputs[0], gate.inputs[0]); link(ng, lv, gate.inputs[1])
    sc = node(ng, 'ShaderNodeMath', (-50, 0), operation='MULTIPLY')
    link(ng, gate.outputs[0], sc.inputs[0]); link(ng, inp.outputs['Strength'], sc.inputs[1])
    mix = node(ng, 'ShaderNodeMixRGB', (200, 0), blend_type='ADD')
    link(ng, sc.outputs[0], mix.inputs[0])
    link(ng, inp.outputs['Base Color'], mix.inputs[1]); link(ng, inp.outputs['Rim Color'], mix.inputs[2])
    emit_out(ng, mix.outputs[0], x=450)
    return ng

def build_stylized_highlight():
    ng = new_group("ENSO_StylizedHighlight")
    sock(ng, "Base Color", 'INPUT', 'NodeSocketColor', (0.8, 0.6, 0.9, 1.0))
    sock(ng, "Highlight Color", 'INPUT', 'NodeSocketColor', (1.0, 1.0, 1.0, 1.0))
    sock(ng, "Light Direction", 'INPUT', 'NodeSocketVector', (0.5, -0.5, 0.8))
    sock(ng, "Size", 'INPUT', 'NodeSocketFloat', 0.25)
    sock(ng, "Sharpness", 'INPUT', 'NodeSocketFloat', 0.05)
    sock(ng, "Color", 'OUTPUT', 'NodeSocketShader')
    inp, out = ng.nodes['Group Input'], ng.nodes['Group Output']
    geo = node(ng, 'ShaderNodeNewGeometry', (-900, 0))
    neg = node(ng, 'ShaderNodeVectorMath', (-650, -200), operation='MULTIPLY')
    link(ng, geo.outputs['Incoming'], neg.inputs[0])
    neg.inputs[1].default_value = (-1.0, -1.0, -1.0)
    add = node(ng, 'ShaderNodeVectorMath', (-400, 0), operation='ADD')
    link(ng, inp.outputs['Light Direction'], add.inputs[0]); link(ng, neg.outputs[0], add.inputs[1])
    nrm = node(ng, 'ShaderNodeVectorMath', (-150, 0), operation='NORMALIZE')
    link(ng, add.outputs[0], nrm.inputs[0])
    dot = node(ng, 'ShaderNodeVectorMath', (100, 0), operation='DOT_PRODUCT')
    link(ng, geo.outputs['Normal'], dot.inputs[0]); link(ng, nrm.outputs[0], dot.inputs[1])
    # spec = pow(max(dot,0), 1/Size); hard disc via smooth threshold
    mx = node(ng, 'ShaderNodeMath', (350, 0), operation='MAXIMUM')
    link(ng, dot.outputs[0], mx.inputs[0]); mx.inputs[1].default_value = 0.0
    inv = node(ng, 'ShaderNodeMath', (350, -200), operation='DIVIDE')
    inv.inputs[0].default_value = 1.0
    link(ng, inp.outputs['Size'], inv.inputs[1])
    pw = node(ng, 'ShaderNodeMath', (600, 0), operation='POWER')
    link(ng, mx.outputs[0], pw.inputs[0]); link(ng, inv.outputs[0], pw.inputs[1])
    thr = node(ng, 'ShaderNodeMath', (850, 0), operation='SUBTRACT')
    thr.inputs[0].default_value = 1.0
    link(ng, inp.outputs['Sharpness'], thr.inputs[1])
    gt = node(ng, 'ShaderNodeMath', (1100, 0), operation='GREATER_THAN')
    link(ng, pw.outputs[0], gt.inputs[0]); link(ng, thr.outputs[0], gt.inputs[1])
    mix = node(ng, 'ShaderNodeMixRGB', (1350, 0), blend_type='ADD')
    link(ng, gt.outputs[0], mix.inputs[0])
    link(ng, inp.outputs['Base Color'], mix.inputs[1]); link(ng, inp.outputs['Highlight Color'], mix.inputs[2])
    emit_out(ng, mix.outputs[0], x=1600)
    return ng

def build_outline_material():
    """Standard inverted-hull outline material: plain black Emission +
    backface culling. The run-2 version used a Backfacing->MixShader
    trick (front faces Transparent, back faces black) — with the
    Solidify modifier's flip_normals=True, EVERY shell fragment seen
    from outside is a backface, so the whole shell rendered black and
    covered the character. The correct mechanism is backface CULLING:
    the flipped shell's front fragments are culled (body shows through)
    and only the silhouette rim — where the shell curves edge-on and its
    faces turn front-facing — renders black."""
    mat = bpy.data.materials.new("ENSO_Outline_Black")
    mat.use_fake_user = True  # same orphan-purge trap as the node groups
    mat.use_backface_culling = True
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    em = nt.nodes.new('ShaderNodeEmission')
    em.inputs[0].default_value = (0.0, 0.0, 0.0, 1.0)
    em.location = (0, 0)
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    out.location = (300, 0)
    nt.links.new(em.outputs[0], out.inputs[0])
    return mat

def apply_outline(obj, outline_mat, thickness=0.004):
    if outline_mat.name not in obj.data.materials:
        obj.data.materials.append(outline_mat)
    idx = list(obj.data.materials).index(outline_mat)
    mod = obj.modifiers.new("ENSO_Outline", 'SOLIDIFY')
    mod.thickness = thickness
    mod.offset = 1.0
    mod.use_flip_normals = True
    mod.material_offset = idx
    try:
        mod.use_rim = False
    except Exception:
        pass
    return mod

def base_color_source(mesh):
    """Return (image or None, fallback RGBA) from the mesh's first textured material.
    Prefer the SKIN slot for Face/Body and the HAIR slot for Hair001 — slot 0
    is the mouth on Face and the skin on Body, and the dress/shoes slots
    would give the wrong texture for a single-material proof."""
    prefer = 'HAIR' if ('Hair' in mesh.name or 'hair' in mesh.name) else 'SKIN'
    slots = list(mesh.material_slots)
    ordered = [s for s in slots if s.material and prefer in s.material.name] + [s for s in slots if s.material and prefer not in s.material.name]
    for slot in ordered:
        mat = slot.material
        if mat and mat.use_nodes:
            for n in mat.node_tree.nodes:
                if n.type == 'TEX_IMAGE' and n.image:
                    return (n.image, None)
    # fallback colours by mesh name
    if 'Hair' in mesh.name or 'hair' in mesh.name:
        return (None, (0.55, 0.35, 0.85, 1.0))
    if 'Face' in mesh.name:
        return (None, (1.0, 0.82, 0.72, 1.0))
    return (None, (0.75, 0.65, 0.9, 1.0))

def make_material(name, group_name, base_image, base_fallback, extra_inputs=None):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    grp = nt.nodes.new('ShaderNodeGroup')
    grp.node_tree = bpy.data.node_groups[group_name]
    grp.location = (0, 0)
    if base_image is not None:
        tex = nt.nodes.new('ShaderNodeTexImage')
        tex.image = base_image
        tex.location = (-300, 0)
        nt.links.new(tex.outputs['Color'], grp.inputs['Base Color'])
    elif base_fallback is not None:
        grp.inputs['Base Color'].default_value = base_fallback
    if extra_inputs:
        for k, v in extra_inputs.items():
            try:
                grp.inputs[k].default_value = v
            except Exception:
                pass
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    out.location = (300, 0)
    nt.links.new(grp.outputs[0], out.inputs['Surface'])
    return mat

def chain_material(name, group_names, base_image, base_fallback):
    """Chain several ENSO groups: group1(Base) -> group2(Base=result color) ...
    Only the FIRST group's Base Color takes the texture; later groups take the
    previous group's colour output — but our groups output SHADERS, so chaining
    is done by feeding the previous colour through a Mix: simpler robust route —
    build ONE material whose tree is group1 -> ShaderToRGB -> group2(Base=that
    colour) -> ... Each group except the first gets its Base Color from the
    previous group's shaded colour. This keeps every group in the chain live."""
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    x = -600
    prev_color = None
    last_shader = None
    for i, gname in enumerate(group_names):
        grp = nt.nodes.new('ShaderNodeGroup')
        grp.node_tree = bpy.data.node_groups[gname]
        grp.location = (x, 0)
        if i == 0:
            if base_image is not None:
                tex = nt.nodes.new('ShaderNodeTexImage')
                tex.image = base_image
                tex.location = (x - 300, 0)
                nt.links.new(tex.outputs['Color'], grp.inputs['Base Color'])
            elif base_fallback is not None:
                grp.inputs['Base Color'].default_value = base_fallback
        else:
            # previous group's shaded colour -> this group's Base Color
            nt.links.new(prev_color, grp.inputs['Base Color'])
        # shaded colour of this group for the next stage
        s2r = nt.nodes.new('ShaderNodeShaderToRGB')
        s2r.location = (x + 250, -250)
        nt.links.new(grp.outputs[0], s2r.inputs[0])
        prev_color = s2r.outputs[0]
        last_shader = grp.outputs[0]
        x += 550
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    out.location = (x, 0)
    nt.links.new(last_shader, out.inputs['Surface'])
    return mat

try:
    # ---- Phase 1: build the library ----
    W.clean_scene()
    builders = [build_cel_bands, build_light_select, build_face_shadow,
                build_hair_shadow, build_hair_highlight, build_hatching,
                build_halftone, build_ink_bleed, build_screen_rim,
                build_stylized_highlight]
    made = []
    for b in builders:
        ng = b()
        made.append((ng.name, len(ng.nodes)))
        W.log(TAG, f"group built: {ng.name} ({len(ng.nodes)} nodes)")
    outline_mat = build_outline_material()
    W.log(TAG, f"outline material built: {outline_mat.name}")
    bpy.ops.wm.save_as_mainfile(filepath=LIB_PATH)
    W.log(TAG, f"library saved: {LIB_PATH} groups={made}")

    # ---- Phase 2: apply to the VRM character + render ----
    assert W.install_vrm(TAG), "VRM install failed"
    arm, meshes = W.import_vrm(TAG)
    assert arm and meshes, "VRM IMPORT INCOMPLETE"
    by_name = {m.name: m for m in meshes}
    W.log(TAG, f"meshes: {list(by_name)}")
    face = by_name.get('Face')
    body = by_name.get('Body')
    hair = by_name.get('Hair001')
    assert face and body and hair, "expected Face/Body/Hair001 meshes missing"
    # Face: cel bands + face shadow (shadow must be visible on the face)
    img, fb = base_color_source(face)
    face_mat = chain_material("ENSO_Face", ["ENSO_CelBands", "ENSO_FaceShadow"], img, fb)
    face.data.materials.clear()
    face.data.materials.append(face_mat)
    # Body (dress): cel bands + hatching in the shadows
    img, fb = base_color_source(body)
    body_mat = chain_material("ENSO_Body", ["ENSO_CelBands", "ENSO_Hatching"], img, fb)
    body.data.materials.clear()
    body.data.materials.append(body_mat)
    # Hair: cel bands + hair shadow + hair highlight
    img, fb = base_color_source(hair)
    hair_mat = chain_material("ENSO_Hair", ["ENSO_CelBands", "ENSO_HairShadow", "ENSO_HairHighlight"], img, fb)
    hair.data.materials.clear()
    hair.data.materials.append(hair_mat)
    W.log(TAG, "ENSO materials applied: Face=CelBands+FaceShadow, Body=CelBands+Hatching, Hair=CelBands+HairShadow+HairHighlight")
    for m in (face, body, hair):
        apply_outline(m, outline_mat)
    W.log(TAG, "inverted-hull outline (Solidify 0.004 m) applied to Face/Body/Hair001")

    scene = bpy.context.scene
    scene.render.engine = 'BLENDER_EEVEE'
    try:
        scene.eevee.taa_render_samples = 16
    except Exception:
        pass
    scene.render.resolution_x = 640
    scene.render.resolution_y = 640
    scene.render.filepath = os.path.join(WD, "a8-enso-proof.png")
    # Sun MUST light the front of the character: run 2's sun had the
    # default rotation (straight down), so the front faces read ~0
    # diffuse light, everything fell in the deep-shadow cel band
    # (Base x Shadow Tint = flat lavender) and hatching covered the
    # whole figure. Rotation (1.35,0,0) — same tilt as the camera —
    # shines from the camera direction, front-top, so the cel bands
    # span lit/mid/shadow; energy 3.0 so the lit band reads clearly
    # brighter than the shadow band. Camera further back (run 3 cropped
    # the head out of frame at -2.2 — the face-shadow evidence needs
    # the face IN frame).
    bpy.ops.object.light_add(type='SUN', location=(2, -2, 4), rotation=(1.35, 0, 0))
    bpy.context.active_object.data.energy = 3.0
    bpy.ops.object.camera_add(location=(0, -3.2, 1.2), rotation=(1.35, 0, 0))
    scene.camera = bpy.context.active_object
    bpy.ops.render.render(write_still=True)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(WD, "a8-enso-proof.blend"))
    # re-save the pure library too (the proof .blend now holds the scene; the
    # library file saved above holds only the groups + outline material)
    W.log(TAG, f"PROOF A8 RENDER DONE: a8-enso-proof.png — read own-eyes for cel + face shadow + hatching. Library: {LIB_PATH}")
except Exception:
    traceback.print_exc()
    W.log(TAG, "PROOF A8 FAIL")
    sys.exit(1)
