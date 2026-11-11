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
    else: i += 1
A.STATE["tod"] = tod
sc = A.reset(); sc.eevee.taa_render_samples = samples
A.world_sky()
cams = sets.LOCATIONS[loc](tod)
A.ink()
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
