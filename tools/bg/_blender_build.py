# Blender-side entry: build a location set for a TOD, optionally save .blend and/or render cameras.
# blender -b --factory-startup --python-exit-code 1 -P tools/bg/_blender_build.py -- <loc> <tod> [--save f.blend] [--render CAM:out.png:WxH[:layer] ...]
import sys, os, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, anime_lib as A, sets
argv = sys.argv[sys.argv.index("--")+1:]
loc, tod = argv[0], argv[1]
save = None; renders = []; samples = 16; ortho_plan = None
i = 2
while i < len(argv):
    if argv[i] == "--save": save = argv[i+1]; i += 2
    elif argv[i] == "--render": renders.append(argv[i+1]); i += 2
    elif argv[i] == "--samples": samples = int(argv[i+1]); i += 2
    elif argv[i] == "--style": A.STATE["style"] = argv[i+1]; i += 2
    else: i += 1
A.STATE["tod"] = tod
INTERIOR = loc in ("tammy_room", "quezada_room", "record_shop")
if A.STATE["style"] == "paint" and not INTERIOR:
    _p = A.TOD[tod]; A.FOG["k"] = _p["haze_k"] / 45.0
    _p["fill"] = 0.20
    A.FOG["color"] = tuple(0.5*_p["sky_hor"][i] + 0.5*_p["haze"][i] for i in range(3))
sc = A.reset(); sc.eevee.taa_render_samples = samples
A.world_sky()
cams = sets.LOCATIONS[loc](tod)
if A.STATE["style"] == "paint" and INTERIOR and A.STATE.get("amb_node"):
    # interiors: the sky only fills through openings - a weak, slightly warm bounce instead of a blue dome
    an = A.STATE["amb_node"]; an.inputs["Strength"].default_value = 0.16
    for lk in list(an.inputs["Color"].links): sc.world.node_tree.links.remove(lk)   # no outdoor HDRI ground bounce indoors
    an.inputs["Color"].default_value = (0.85, 0.82, 0.92, 1)
if A.STATE["style"] == "cel":
    A.ink()
else:   # TV BGs carry no outlines (lines belong to the cels); keep a dummy lineset so layer code is uniform
    sc.render.use_freestyle = False
    _ls = vl0 = sc.view_layers[0].freestyle_settings.linesets
    if "INK" not in _ls: _ls.new("INK")
# lines off for anything flagged
for ob in bpy.data.objects:
    if ob.get("no_lines"):
        try: ob.lineart.usage = "EXCLUDE"
        except Exception: pass
sc["dg_location"] = loc; sc["dg_tod"] = tod
if save:
    os.makedirs(os.path.dirname(save), exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=save, compress=True)
vl = sc.view_layers[0]
def paint_compositor(on, w):
    """Blender's built-in anisotropic Kuwahara (compositor) = the NPR brushwork pass, in-render.
    Size follows plate pixel density so brush scale is identical on a 1920 frame window."""
    if not on:
        sc.compositing_node_group = None; return
    ng = bpy.data.node_groups.get("DG_PAINT_KUWAHARA")
    if ng is None:
        ng = bpy.data.node_groups.new("DG_PAINT_KUWAHARA", "CompositorNodeTree")
        ng.interface.new_socket("Image", in_out="OUTPUT", socket_type="NodeSocketColor")
        rl = ng.nodes.new("CompositorNodeRLayers"); kw = ng.nodes.new("CompositorNodeKuwahara"); kw.name = "KW"
        kw.inputs["Type"].default_value = "Anisotropic"; kw.inputs["Uniformity"].default_value = 4
        kw.inputs["Sharpness"].default_value = 0.55; kw.inputs["Eccentricity"].default_value = 1.0
        go = ng.nodes.new("NodeGroupOutput")
        ng.links.new(rl.outputs["Image"], kw.inputs["Image"]); ng.links.new(kw.outputs[0], go.inputs[0])
    ng.nodes["KW"].inputs["Size"].default_value = max(3, int(round(5 * w / 1920.0)))
    sc.compositing_node_group = ng
def set_layer(layer):
    """BG: SET+SKY+GLOW, BOOK excluded.  BOOK: only BOOK, everything else holdout, transparent film.
       FULL: everything (preview/layout)."""
    lc = {c.name: c for c in vl.layer_collection.children}
    for n in lc: lc[n].exclude = False; lc[n].holdout = False
    ls = vl.freestyle_settings.linesets["INK"]
    if layer == "BG":
        lc["BOOK"].exclude = True; sc.render.film_transparent = False; ls.collection = bpy.data.collections["SET"]
    elif layer == "BOOK":
        for n in ("SET", "SKY", "GLOW", "MARKERS"): lc[n].holdout = True
        sc.render.film_transparent = True; ls.collection = bpy.data.collections["BOOK"]
    else:
        sc.render.film_transparent = False; ls.collection = bpy.data.collections["SET"]
    lc["MARKERS"].exclude = layer != "PLAN"
for r in renders:
    cam, out, wh, *rest = r.split(":")
    layer = rest[0] if rest else "BG"
    w, h = map(int, wh.split("x"))
    camob = bpy.data.objects[cam]
    base_w = camob.data.sensor_width
    # Overscan law: a plate keeps the 1920x1080 frame's pixel density. Plate px / 1920 = sensor multiplier,
    # so a 2304x1296 plate covers 120% of the cut's field (room for T.U/T.B/drift), 3840x1080 is a 2x PAN paper,
    # 1920x2160 is a 2x tall PAN-up paper. The cut's own 1920x1080 frame is the centred window of the plate.
    if layer == "PLAN":
        camob.data.type = "ORTHO"; camob.data.ortho_scale = float(rest[1]) if len(rest) > 1 else 10
    camob.data.sensor_fit = "HORIZONTAL"; camob.data.sensor_width = base_w * (w / 1920.0)
    try:  # ink weight follows plate pixel density (same visual weight on 1080 frame)
        vl.freestyle_settings.linesets["INK"].linestyle.thickness = 1.5 * (w / 1920.0) if layer != "PLAN" else 2.0
    except Exception:
        pass
    sc.camera = camob
    sc.render.resolution_x, sc.render.resolution_y = w, h
    set_layer(layer)
    paint_compositor(A.STATE["style"] == "paint" and layer in ("BG", "FULL"), w)
    sc.render.image_settings.file_format = "PNG"
    sc.render.image_settings.color_mode = "RGBA" if layer == "BOOK" else "RGB"
    sc.render.filepath = out
    bpy.ops.render.render(write_still=True)
    camob.data.sensor_fit = "HORIZONTAL"; camob.data.sensor_width = base_w
    print("RENDERED", out)
cams_json = {c: dict(lens=bpy.data.objects[c].data.lens, loc=list(bpy.data.objects[c].location),
                     rot_deg=[math.degrees(a) for a in bpy.data.objects[c].rotation_euler],
                     target=list(bpy.data.objects[c].get("target", []))) for c in cams}
print("CAMS_JSON", json.dumps(cams_json))
