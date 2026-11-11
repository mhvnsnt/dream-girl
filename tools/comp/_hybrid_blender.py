# Blender-side: 2.5D HYBRID SHOT TEMPLATE.
#   painted BG plate camera-projected onto the set's layout geometry (camera map, Suzume / ufotable 3D美術 method)
# + BOOK plate projected onto the BOOK geometry (true parallax for the foreground layer)
# + 3D toon character (rig link, or a STAND-IN until rig/tammy-3d-anime lands) lit by the SAME sun/tints
# + contact shadow + inverted-hull outline, all seen through ONE shot camera that matches the plate camera's lens.
import sys, os, json, math
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools", "bg"))
import bpy, anime_lib as A, sets
from mathutils import Vector

argv = sys.argv[sys.argv.index("--")+1:]
cfg = json.loads(argv[0])
P = cfg["plate"]; tod = P["tod"]; loc = P["location"]
A.STATE["tod"] = tod; A.STATE["style"] = cfg.get("style", "paint")   # geometry must match the plate's build style
sc = A.reset(); A.world_sky()
cams = sets.LOCATIONS[loc](tod)
proj = bpy.data.objects[P["camera"]]
pw, ph = P["size"]
base_sensor = proj.data.sensor_width
proj.data.sensor_fit = "HORIZONTAL"; proj.data.sensor_width = base_sensor * pw / 1920.0   # same overscan law as the plate render
proj.name = "PROJECTOR_" + P["camera"]

def proj_mat(name, img_path, use_alpha):
    """Emission = plate pixel at the projector's perspective-divided coordinate (per-pixel camera map;
    no UV Project subdivision artefacts). Points behind the projector get alpha 0."""
    m = bpy.data.materials.new(name)
    try: m.use_nodes = True
    except Exception: pass
    nt = m.node_tree; N = nt.nodes; L = nt.links
    for n in list(N): N.remove(n)
    out = N.new("ShaderNodeOutputMaterial")
    tc = N.new("ShaderNodeTexCoord"); tc.object = proj
    sep = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Object"], sep.inputs[0])
    negz = N.new("ShaderNodeMath"); negz.operation = "MULTIPLY"; negz.inputs[1].default_value = -1.0
    L.new(sep.outputs["Z"], negz.inputs[0])
    k = proj.data.lens / proj.data.sensor_width            # focal / sensor (horizontal fit)
    def uv(axis_out, scale):
        d = N.new("ShaderNodeMath"); d.operation = "DIVIDE"; L.new(axis_out, d.inputs[0]); L.new(negz.outputs[0], d.inputs[1])
        m_ = N.new("ShaderNodeMath"); m_.operation = "MULTIPLY_ADD"; L.new(d.outputs[0], m_.inputs[0])
        m_.inputs[1].default_value = scale; m_.inputs[2].default_value = 0.5
        return m_
    u = uv(sep.outputs["X"], k); v = uv(sep.outputs["Y"], k * pw / ph)
    comb = N.new("ShaderNodeCombineXYZ"); L.new(u.outputs[0], comb.inputs[0]); L.new(v.outputs[0], comb.inputs[1])
    tex = N.new("ShaderNodeTexImage"); tex.image = bpy.data.images.load(img_path, check_existing=True)
    tex.extension = "EXTEND"; tex.interpolation = "Cubic"
    L.new(comb.outputs[0], tex.inputs["Vector"])
    em = N.new("ShaderNodeEmission"); L.new(tex.outputs["Color"], em.inputs["Color"])
    front = N.new("ShaderNodeMath"); front.operation = "GREATER_THAN"; front.inputs[1].default_value = 0.0
    L.new(negz.outputs[0], front.inputs[0])
    a = front
    if use_alpha:
        a = N.new("ShaderNodeMath"); a.operation = "MULTIPLY"
        L.new(front.outputs[0], a.inputs[0]); L.new(tex.outputs["Alpha"], a.inputs[1])
    tr = N.new("ShaderNodeBsdfTransparent"); mix = N.new("ShaderNodeMixShader")
    L.new(a.outputs[0], mix.inputs[0]); L.new(tr.outputs[0], mix.inputs[1]); L.new(em.outputs[0], mix.inputs[2])
    L.new(mix.outputs[0], out.inputs["Surface"])
    try: m.surface_render_method = "BLENDED" if use_alpha else "DITHERED"
    except Exception: pass
    return m

bg_m = proj_mat("PROJ_BG", os.path.join(ROOT, P["bg"]), False)
book_m = proj_mat("PROJ_BOOK", os.path.join(ROOT, P["book"]), True) if P.get("book") else None
# projection proxy = the set's own layout geometry (3DLO). SKY gets a far backdrop card inside the frustum.
for ob in list(bpy.data.objects):   # 撮影 light layers / volumes are already baked into the plate: drop their geometry
    if "SHAFT" in ob.name or ob.name.startswith("ROOM_AIR"): bpy.data.objects.remove(ob)
for ob in list(bpy.data.objects):
    if ob.type not in ("MESH", "CURVE", "FONT"): continue
    cname = ob.users_collection[0].name if ob.users_collection else ""
    if cname == "BOOK":
        if book_m is None: bpy.data.objects.remove(ob); continue
        ob.data.materials.clear(); ob.data.materials.append(book_m)
    elif cname == "SKY":
        bpy.data.objects.remove(ob)
    else:
        if ob.type == "MESH" or ob.type == "CURVE" or ob.type == "FONT":
            ob.data.materials.clear(); ob.data.materials.append(bg_m)
for ob in list(bpy.data.objects):  # remove interior blocker walls hidden from camera (they'd catch projection)
    if not ob.visible_camera: bpy.data.objects.remove(ob)
far = 400.0
fw = far * (proj.data.sensor_width / proj.data.lens) * 1.4
bpy.ops.mesh.primitive_plane_add(size=1); card = bpy.context.active_object; card.name = "SKY_PROJECTION_CARD"
card.scale = (fw, fw * ph / pw * 1.6, 1); card.parent = proj; card.location = (0, 0, -far)
card.data.materials.append(bg_m)
sc.world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.0 if "Background" in sc.world.node_tree.nodes else 0
sc.render.use_freestyle = False   # ink is already painted into the plates; character gets its own hull line

# ---------------- shot camera (same lens as the plate camera; the 1920x1080 window of the plate)
cam = bpy.data.objects.new("SHOT_CAM", proj.data.copy()); sc.collection.objects.link(cam)
cam.data.sensor_width = base_sensor; cam.matrix_world = proj.matrix_world.copy()
sc.camera = cam
fr = cfg["frames"]; sc.frame_start, sc.frame_end = 1, fr
M = proj.matrix_world.to_3x3()
right, up, fwd = M @ Vector((1,0,0)), M @ Vector((0,1,0)), M @ Vector((0,0,-1))
mv = cfg["move"]
start = proj.matrix_world.translation.copy()
end = start + fwd * mv["dolly"] + right * mv["truck"] + up * mv["pedestal"]
cam.location = start; cam.keyframe_insert("location", frame=1)
cam.location = end; cam.keyframe_insert("location", frame=fr)
try:
    for fc in cam.animation_data.action.fcurves:
        for kp in fc.keyframe_points: kp.interpolation = "SINE"
except Exception:
    pass

# ---------------- character: rig link or STAND-IN (characters are cel-shaded even when the BG is the painted v002 look)
A.STATE["style"] = "cel"
mark = Vector(cfg["mark"]); face = math.atan2(*(Vector((start.x - mark.x, start.y - mark.y)).yx)) if False else math.atan2(start.y - mark.y, start.x - mark.x)
char_objs = []
rig = cfg.get("rig")
if rig and os.path.exists(rig):
    with bpy.data.libraries.load(rig, link=True) as (src, dst):
        dst.collections = [c for c in src.collections if c.startswith(cfg.get("rig_collection", "DG_TAMMY"))][:1]
    for c in dst.collections:
        inst = bpy.data.objects.new("CHAR_RIG_LINK", None); inst.instance_type = "COLLECTION"; inst.instance_collection = c
        inst.location = mark; sc.collection.objects.link(inst); char_objs.append(inst)
    status = f"RIG LINKED: {rig}"
else:
    status = "STAND-IN (rig/tammy-3d-anime not landed)"
    skin = A.toon("SI_skin", (0.62,0.42,0.32), split=0.45, edge=0.01)     # warm brown lock (Tammy skin) - stand-in value
    hair = A.toon("SI_hair", (0.10,0.22,0.92), split=0.45, edge=0.01)     # royal blue
    top = A.toon("SI_knit", (0.10,0.09,0.12), split=0.45, edge=0.01)      # black knit
    boots = A.toon("SI_boots", (0.06,0.05,0.07), split=0.45, edge=0.01)
    def add(o, m):
        o.data.materials.clear(); o.data.materials.append(m); bpy.ops.object.shade_smooth(); char_objs.append(o); return o
    h = 1.6
    bpy.ops.mesh.primitive_cylinder_add(radius=0.07, depth=0.8, location=(mark.x-0.09, mark.y, 0.4)); add(bpy.context.active_object, boots)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.07, depth=0.8, location=(mark.x+0.09, mark.y, 0.4)); add(bpy.context.active_object, boots)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.22, location=(mark.x, mark.y, 1.05)); o = add(bpy.context.active_object, top); o.scale = (1.0, 0.7, 1.45)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.05, location=(mark.x, mark.y, 1.4)); add(bpy.context.active_object, skin).scale = (1,1,1.6)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.12, location=(mark.x, mark.y, 1.52)); add(bpy.context.active_object, skin).scale = (0.9,0.95,1.1)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.135, location=(mark.x, mark.y+0.02, 1.56)); add(bpy.context.active_object, hair).scale = (1.0,1.0,1.08)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.12, location=(mark.x, mark.y+0.06, 1.32)); add(bpy.context.active_object, hair).scale = (1.05,0.6,1.8)
    root = bpy.data.objects.new("CHAR_STANDIN_ROOT", None); sc.collection.objects.link(root); root.location = mark
    for o in char_objs:
        o.parent = root; o.location = o.location - mark
    # inverted-hull outline (Guilty Gear Xrd method): solidify, flipped normals, back-face line colour
    line = bpy.data.materials.new("SI_hull_line")
    try: line.use_nodes = True
    except Exception: pass
    for n in list(line.node_tree.nodes): line.node_tree.nodes.remove(n)
    lo = line.node_tree.nodes.new("ShaderNodeOutputMaterial"); le = line.node_tree.nodes.new("ShaderNodeEmission")
    le.inputs["Color"].default_value = (*A.TOD[tod]["line"], 1); line.node_tree.links.new(le.outputs[0], lo.inputs["Surface"])
    line.use_backface_culling = True
    for o in char_objs:
        o.data.materials.append(line)
        s_ = o.modifiers.new("hull", "SOLIDIFY"); s_.thickness = -0.008; s_.use_flip_normals = True; s_.material_offset = 1
    # idle sway so the stand-in is not a still (breath + weight shift on twos)
    for f in range(1, fr+1, 2):
        root.rotation_euler = (0, math.radians(1.2*math.sin(f/fr*2*math.pi)), face + math.radians(90) + math.radians(18*min(1, f/fr*2)))  # front (-Y) to camera + small head-turn-like yaw
        root.location = mark + Vector((0.015*math.sin(f/fr*2*math.pi), 0, 0.006*math.sin(f/12*math.pi)))
        root.keyframe_insert("rotation_euler", frame=f); root.keyframe_insert("location", frame=f)
    try:
        for fc in root.animation_data.action.fcurves:
            for kp in fc.keyframe_points: kp.interpolation = "CONSTANT"   # held on twos
    except Exception:
        pass
    txt = bpy.data.curves.new("SI_LABEL", "FONT"); txt.body = "STAND-IN  (rig/tammy-3d-anime pending)"; txt.size = 0.06; txt.align_x = "CENTER"
    tl = bpy.data.objects.new("SI_LABEL", txt); sc.collection.objects.link(tl)
    txt.materials.append(A.glow("label", (1, 1, 0.2), 1.0)); txt.align_x = "LEFT"; txt.size = 0.0055
    tl.parent = cam; tl.location = (-0.105 * (36/cam.data.lens) * (cam.data.lens/36), -0.052, -0.2); tl.rotation_euler = (0, 0, 0)
# contact shadow (drawn anime 影 under the feet, TOD shadow hue, multiply-like via alpha)
cs = bpy.data.materials.new("CONTACT_SHADOW")
try: cs.use_nodes = True
except Exception: pass
nt = cs.node_tree
for n in list(nt.nodes): nt.nodes.remove(n)
o_ = nt.nodes.new("ShaderNodeOutputMaterial"); gr = nt.nodes.new("ShaderNodeTexGradient"); gr.gradient_type = "SPHERICAL"
tc_ = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (2.0, 2.0, 2.0)
nt.links.new(tc_.outputs["Object"], mp.inputs["Vector"]); nt.links.new(mp.outputs[0], gr.inputs["Vector"])
rmp = nt.nodes.new("ShaderNodeValToRGB"); rmp.color_ramp.elements[0].position = 0.0; rmp.color_ramp.elements[1].position = 0.35
rmp.color_ramp.elements[0].color = (0,0,0,1); rmp.color_ramp.elements[1].color = (0.55,0.55,0.55,1)
nt.links.new(gr.outputs["Fac"], rmp.inputs[0])
em_ = nt.nodes.new("ShaderNodeEmission"); em_.inputs["Color"].default_value = (*[c*0.35 for c in A.TOD[tod]["shadow"]], 1)
tr_ = nt.nodes.new("ShaderNodeBsdfTransparent"); mx_ = nt.nodes.new("ShaderNodeMixShader")
nt.links.new(rmp.outputs["Color"], mx_.inputs[0]); nt.links.new(tr_.outputs[0], mx_.inputs[1]); nt.links.new(em_.outputs[0], mx_.inputs[2])
nt.links.new(mx_.outputs[0], o_.inputs["Surface"])
try: cs.surface_render_method = "BLENDED"
except Exception: pass
bpy.ops.mesh.primitive_plane_add(size=1, location=(mark.x, mark.y, 0.004)); sh = bpy.context.active_object; sh.name = "CONTACT_SHADOW"
sh.scale = (0.55, 0.38, 1); sh.data.materials.append(cs)

sc.render.resolution_x, sc.render.resolution_y = cfg["res"]
sc.render.film_transparent = False
sc.eevee.taa_render_samples = 8
sc.render.image_settings.file_format = "PNG"
sc.render.filepath = cfg["frames_dir"] + "/f_"
sc["dg_hybrid_status"] = status
if cfg.get("save"):
    bpy.ops.wm.save_as_mainfile(filepath=cfg["save"], compress=True, relative_remap=True)
if cfg.get("render", True):
    bpy.ops.render.render(animation=True)
    # character matte pass (finish-gate measurers need per-frame character masks): character only, transparent film
    keep = set(char_objs) | {o for o in bpy.data.objects if o.parent and o.parent.name == "CHAR_STANDIN_ROOT"}
    for o in bpy.data.objects:
        if o.type in ("MESH", "CURVE", "FONT", "EMPTY") and o not in keep and o.name != "CHAR_STANDIN_ROOT":
            o.hide_render = True
    sc.render.film_transparent = True; sc.render.image_settings.color_mode = "RGBA"
    sc.eevee.taa_render_samples = 1
    sc.render.filepath = cfg["frames_dir"] + "/m_"
    bpy.ops.render.render(animation=True)
print("HYBRID_STATUS", status)
