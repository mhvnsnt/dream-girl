"""DREAM GIRL EP01 location sets (Blender-side). One builder per location.

Every builder: build(tod) -> list of camera names. Units = metres, floor z=0,
character eye height ~1.55 m (Tammy / cast settei scale). Camera presets are named
CAM_<cut>_<shot> and match the e-konte cut's angle + lens (see production/backgrounds/cuts.json).
Collections: SET (painted BG), BOOK (foreground overlay layer for multiplane), SKY (sky/clouds,
no ink), GLOW (emissive practicals). Anything placed in BOOK is rendered to its own RGBA layer.
"""
import bpy, math, os, random, bmesh
from mathutils import Vector
import anime_lib as A
from anime_lib import box, cyl, sphere, plane, torus, text, donor, toon, glow, image_mat, camera, TEX

def T(name):  # texture path
    return os.path.join(TEX, name)

def lit_plane(name, file, size, loc, rot, collection="SET", base=(0.92,0.9,0.92)):
    """Painted texture that receives the toon light ramp (posters, signs, decals)."""
    return plane(name, size, loc, toon(name, base, img=T(file), paint=0.05), rot=rot, collection=collection)

def tex_plane(name, file, size, loc, rot, collection="SET", strength=1.0, alpha=True, tint=(1,1,1)):
    return plane(name, size, loc, image_mat(name, T(file), alpha=alpha, strength=strength, tint=tint), rot=rot, collection=collection)

# ---------------------------------------------------------------- v002 set-dressing helpers (perspective-carrying detail)
def plank_floor(name, x0, y0, W, D, base, plank=0.14, along="y", seed=5, collection="SET"):
    """Board-by-board wood floor: the plank seams are the perspective lines a BG painter lays in first."""
    rk = random.Random(seed); n = int((W if along == "y" else D) / plank) + 1
    for i in range(n):
        v = rk.uniform(0.86, 1.10); c = tuple(min(1, base[k]*v*(1.0 + (0.03 if k == 0 else 0)*rk.uniform(-1, 1))) for k in range(3))
        m = toon(f"{name}_{i%6}", c, paint=0.08)
        if along == "y":
            box(f"{name}_{i}", (plank-0.006, D, 0.04), (x0 + plank*(i+0.5), y0 + D/2, -0.02), m)
        else:
            box(f"{name}_{i}", (W, plank-0.006, 0.04), (x0 + W/2, y0 + plank*(i+0.5), -0.02), m)
    box(f"{name}_GAP", (W, D, 0.02), (x0+W/2, y0+D/2, -0.035), toon("plank_gap", tuple(x*0.35 for x in base)))

def wall_x_with_window(name, x, D, H, y0, y1, z0, z1, mat, t=0.1):
    """Wall in the YZ plane at x with a real opening (so sun actually enters and lands on the floor)."""
    box(f"{name}_A", (t, y0, H), (x, y0/2, H/2), mat)
    box(f"{name}_B", (t, D-y1, H), (x, (y1+D)/2, H/2), mat)
    box(f"{name}_C", (t, y1-y0, z0), (x, (y0+y1)/2, z0/2), mat)
    box(f"{name}_D", (t, y1-y0, H-z1), (x, (y0+y1)/2, (z1+H)/2), mat)

def window_dressing(name, x, yc, zc, w, h, frame_mat, inward=1, curtain=(0.82,0.78,0.86), sill=True):
    fw = 0.05
    for k, (sy, sz, py, pz) in enumerate(((w+2*fw, fw, 0, h/2+fw/2), (w+2*fw, fw, 0, -h/2-fw/2), (fw, h, w/2+fw/2, 0), (fw, h, -w/2-fw/2, 0),
                                           (0.03, h, 0, 0), (w, 0.03, 0, 0))):
        box(f"{name}_F{k}", (0.12, sy, sz), (x, yc+py, zc+pz), frame_mat)
    if sill:
        box(f"{name}_SILL", (0.22, w+0.25, 0.04), (x+inward*0.06, yc, zc-h/2-0.07), frame_mat, bevel=0.01)
    cm = toon(f"{name}_curtain", curtain, paint=0.06)
    for side in (-1, 1):   # gathered curtains: a row of thin vertical folds
        for f in range(7):
            cyl(f"{name}_CUR{side}_{f}", 0.035, h+0.5, (x+inward*0.12, yc+side*(w/2+0.08+f*0.045), zc+0.1), cm, verts=8)
    cyl(f"{name}_ROD", 0.012, w+0.9, (x+inward*0.13, yc, zc+h/2+0.32), frame_mat, rot=(90,0,0))

def sun_dir(strength, direction, angle_deg=1.5):
    s_ = A.sun(strength=strength, angle_deg=angle_deg)
    s_.rotation_euler = Vector(direction).normalized().to_track_quat("-Z", "Y").to_euler()
    return s_

def catenary(name, p0, p1, sag, n, mat, r=0.008, bulbs=None, collection="SET"):
    """String/wire between two points with sag; optional glowing bulbs (string lights)."""
    pts = []
    for i in range(n+1):
        t = i/n
        p = Vector(p0).lerp(Vector(p1), t); p.z -= sag*4*t*(1-t)
        pts.append(p)
    cu = bpy.data.curves.new(name, "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = r; cu.bevel_resolution = 1
    sp = cu.splines.new("POLY"); sp.points.add(len(pts)-1)
    for i, p in enumerate(pts): sp.points[i].co = (*p, 1)
    ob = bpy.data.objects.new(name, cu); bpy.context.scene.collection.objects.link(ob)
    ob.data.materials.append(mat); A._link(ob, collection)
    if bulbs:
        bm, every, rad = bulbs
        for i, p in enumerate(pts[1:-1:every]):
            sphere(f"{name}_b{i}", rad, p - Vector((0,0,rad*1.2)), bm, collection=collection if collection != "SET" else "GLOW", seg=8)
    return ob

def wedge(name, w, d, h, loc, mat, rotz=0, collection="SET"):
    me = bpy.data.meshes.new(name); bm_ = bmesh.new()
    v = [bm_.verts.new(c) for c in [(-w/2,0,0),(w/2,0,0),(w/2,d,0),(-w/2,d,0),(-w/2,d,h),(w/2,d,h)]]
    for f in [(0,1,2,3),(3,2,5,4),(0,4,5,1),(0,3,4),(1,5,2)]:
        bm_.faces.new([v[i] for i in f])
    bm_.normal_update(); bm_.to_mesh(me); bm_.free()
    ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob)
    ob.location = loc; ob.rotation_euler = (0,0,math.radians(rotz))
    me.materials.append(mat); return A._link(ob, collection)

def anime_tree(name, loc, h=5.0, seed=0, leaf=(0.36,0.62,0.36), collection="SET"):
    rnd = random.Random(seed)
    trunk = toon("trunk", (0.45,0.33,0.28))
    cyl(f"{name}_trunk", 0.18, h*0.5, (loc[0], loc[1], h*0.25), trunk, r2=0.12, verts=10, collection=collection)
    lm = toon(f"leaf_{seed%3}", leaf, split=0.38)
    paint = A.STATE.get("style") == "paint"
    if paint:   # leaf clumps: many smooth lumpy masses (painted foliage reads as clumps of light, not facets)
        lm = toon(f"leaf_{seed%3}", leaf, paint=0.22, grad=0.3)
        tex = bpy.data.textures.get("leaf_clouds") or bpy.data.textures.new("leaf_clouds", "CLOUDS")
        tex.noise_scale = 0.35
    for i in range(16 if paint else 7):
        a = rnd.uniform(0, 2*math.pi); rr = rnd.uniform(0.2, 1.2)
        c = (loc[0]+math.cos(a)*rr, loc[1]+math.sin(a)*rr, h*0.62 + rnd.uniform(-0.5, 1.0))
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3 if paint else 2, radius=rnd.uniform(0.6, 1.1) if paint else rnd.uniform(0.9, 1.4), location=c)
        ob = bpy.context.active_object; ob.name = f"{name}_leaf{i}"
        ob.scale = (1, 1, rnd.uniform(0.75, 0.95))
        if paint:
            bpy.ops.object.shade_smooth()
            dm = ob.modifiers.new("lumps", "DISPLACE"); dm.texture = tex; dm.strength = 0.35; dm.texture_coords = "GLOBAL"
        A._finish(ob, lm, collection, 0)

def building(name, x0, y0, w, d, h, wall, rows, cols, win=(0.55,0.70,0.85), frame=(0.92,0.9,0.88), face="-y", collection="SET", seed=0, lit_windows=0.0, z0=1.2):
    """Facade block with inset windows on the camera-facing side. z0: bottom of the window band (above shopfronts)."""
    rnd = random.Random(seed)
    box(name, (w, d, h), (x0+w/2, y0+d/2, h/2), toon(f"wall_{name}", wall), collection=collection)
    box(f"{name}_cap", (w+0.2, d+0.2, 0.25), (x0+w/2, y0+d/2, h+0.12), toon("cap", tuple(c*0.8 for c in wall)), collection=collection)
    if A.STATE.get("style") == "paint": win = (0.34,0.44,0.56)   # glass reads darker than the wall in TV BGs
    wm = toon("glass", win, split=0.2, paint=0.22, grad=0.55); fm = toon("frame", frame); lw = glow("win_lit", (1.0,0.72,0.42), 1.1)
    yy = y0 - 0.02 if face == "-y" else y0 + d + 0.02
    for r in range(rows):
        for c in range(cols):
            cx = x0 + (c+0.5)*w/cols; cz = z0 + (r+0.5)*(h-z0-0.2)/rows if rows else 0
            if rows == 0: continue
            ww = w/cols*0.55; hh = (h-z0-0.2)/rows*0.55
            box(f"{name}_wf{r}_{c}", (ww+0.14, 0.06, hh+0.14), (cx, yy, cz), fm, collection=collection)
            m = lw if rnd.random() < lit_windows else wm
            box(f"{name}_w{r}_{c}", (ww, 0.08, hh), (cx, yy - (0.02 if face == "-y" else -0.02), cz), m, collection=collection)
            if A.STATE.get("style") == "paint":   # TV-BG window read: mullions, sill, curtain, not a blue slab
                sg = -1 if face == "-y" else 1; yf = yy + sg*0.07
                box(f"{name}_mv{r}_{c}", (0.05, 0.03, hh), (cx, yf, cz), fm, collection=collection)
                box(f"{name}_mh{r}_{c}", (ww, 0.03, 0.05), (cx, yf, cz + hh*0.12), fm, collection=collection)
                box(f"{name}_sill{r}_{c}", (ww+0.3, 0.22, 0.08), (cx, yy + sg*0.1, cz - hh/2 - 0.1), fm, collection=collection)
                if m is wm and rnd.random() < 0.55:
                    cc = rnd.choice(((0.95,0.92,0.84),(0.92,0.80,0.78),(0.82,0.86,0.92)))
                    cw = ww*rnd.uniform(0.25, 0.45); side = rnd.choice((-1, 1))
                    box(f"{name}_cur{r}_{c}", (cw, 0.02, hh*0.95), (cx + side*(ww-cw)/2, yy + sg*0.055, cz), toon("curtain", cc, paint=0.15), collection=collection)

def power_lines(x0, x1, y, h=8.5, n=3, collection="SET"):
    pm = toon("pole", (0.55,0.5,0.48)); wm = toon("wire", (0.12,0.1,0.15))
    xs = [x0 + i*(x1-x0)/(n-1) for i in range(n)]
    for i, x in enumerate(xs):
        cyl(f"POLE_{i}_{y}", 0.14, h, (x, y, h/2), pm, verts=10, collection=collection)
        box(f"POLE_{i}_{y}_arm", (0.08, 1.8, 0.1), (x, y, h-0.6), pm, collection=collection)
        cyl(f"POLE_{i}_{y}_tx", 0.22, 0.6, (x+0.3, y, h-1.4), pm, verts=10, collection=collection)
    for i in range(n-1):
        for k, off in enumerate((-0.8, 0.0, 0.8)):
            catenary(f"WIRE_{i}_{k}_{y}", (xs[i], y+off, h-0.6), (xs[i+1], y+off, h-0.6), 0.6, 16, wm, r=0.012, collection=collection)

# ---------------------------------------------------------------- V2 plush variety (owner order 2026-11-14: no store-shelf repeats)
# Each plush is a DISTINCT shape; same shelf footprint as v001 so the composition does not move.
def plush_varied(prefix, kind, x, y, z, mat, accent, collection="SET"):
    """One distinct plush at (x, y, z=base). Body centre ~z+0.0, head ~z+0.17. Returns nothing."""
    hot = toon("hotpink", (1.0, 0.45, 0.66))
    if kind == "bunny":  # long ears + bow
        sphere(f"{prefix}_body", 0.12, (x, y, z), mat, scale=(1, 0.9, 1.05), collection=collection)
        sphere(f"{prefix}_head", 0.10, (x, y - 0.02, z + 0.17), mat, collection=collection)
        for e in (-1, 1):
            sphere(f"{prefix}_ear{e}", 0.035, (x + e * 0.05, y - 0.02, z + 0.30), mat, scale=(1, 0.6, 1.8), collection=collection)
        sphere(f"{prefix}_bow", 0.03, (x + 0.06, y - 0.08, z + 0.25), hot, collection=collection)
    elif kind == "cat":  # cone ears + tail curl
        sphere(f"{prefix}_body", 0.12, (x, y, z), mat, scale=(1, 0.9, 1.0), collection=collection)
        sphere(f"{prefix}_head", 0.10, (x, y - 0.02, z + 0.16), mat, collection=collection)
        for e in (-1, 1):
            cyl(f"{prefix}_ear{e}", 0.035, 0.09, (x + e * 0.055, y - 0.02, z + 0.28), mat, r2=0.006, verts=8, collection=collection)
        sphere(f"{prefix}_tail", 0.04, (x + 0.13, y + 0.02, z + 0.05), mat, collection=collection)
    elif kind == "bear":  # round ears + snout
        sphere(f"{prefix}_body", 0.12, (x, y, z), mat, scale=(1, 0.95, 1.0), collection=collection)
        sphere(f"{prefix}_head", 0.10, (x, y - 0.02, z + 0.16), mat, collection=collection)
        for e in (-1, 1):
            sphere(f"{prefix}_ear{e}", 0.04, (x + e * 0.07, y - 0.02, z + 0.25), mat, collection=collection)
        sphere(f"{prefix}_snout", 0.045, (x, y - 0.11, z + 0.14), accent, collection=collection)
    elif kind == "star":  # 5-point flat star
        cyl(f"{prefix}_star", 0.13, 0.05, (x, y, z + 0.12), mat, rot=(90, 0, 0), verts=5, collection=collection)
        sphere(f"{prefix}_dot", 0.02, (x, y - 0.07, z + 0.12), accent, collection=collection)
    elif kind == "heart":  # two lobes + cone point
        for e in (-1, 1):
            sphere(f"{prefix}_lobe{e}", 0.07, (x + e * 0.055, y, z + 0.16), mat, collection=collection)
        cyl(f"{prefix}_point", 0.10, 0.14, (x, y, z + 0.06), mat, rot=(180, 0, 0), r2=0.01, verts=16, collection=collection)
    elif kind == "chibi":  # big head, tiny arms
        sphere(f"{prefix}_body", 0.09, (x, y, z), mat, scale=(1, 0.9, 1.0), collection=collection)
        sphere(f"{prefix}_head", 0.115, (x, y - 0.02, z + 0.18), mat, collection=collection)
        for e in (-1, 1):
            sphere(f"{prefix}_arm{e}", 0.03, (x + e * 0.10, y, z + 0.05), mat, collection=collection)
        sphere(f"{prefix}_hair", 0.12, (x, y - 0.01, z + 0.21), accent, scale=(1, 1, 0.55), collection=collection)
    elif kind == "moon":  # round moon + tiny star
        sphere(f"{prefix}_moon", 0.12, (x, y, z + 0.10), mat, scale=(1, 1, 1.05), collection=collection)
        cyl(f"{prefix}_star", 0.045, 0.02, (x + 0.10, y - 0.05, z + 0.16), accent, rot=(90, 0, 0), verts=5, collection=collection)
    elif kind == "mushroom":  # stem + cap + dots
        cyl(f"{prefix}_stem", 0.06, 0.12, (x, y, z + 0.02), accent, verts=12, collection=collection)
        sphere(f"{prefix}_cap", 0.12, (x, y, z + 0.13), mat, scale=(1, 1, 0.62), collection=collection)
        for dx, dz in ((-0.05, 0.18), (0.05, 0.19), (0.0, 0.16)):
            sphere(f"{prefix}_dot{int((dx+0.05)*100)}", 0.018, (x + dx, y - 0.09, z + dz), accent, collection=collection)
    elif kind == "frog":  # wide head + eye bumps
        sphere(f"{prefix}_body", 0.11, (x, y, z), mat, scale=(1.15, 0.9, 0.95), collection=collection)
        for e in (-1, 1):
            sphere(f"{prefix}_eye{e}", 0.045, (x + e * 0.06, y - 0.02, z + 0.20), mat, collection=collection)
            sphere(f"{prefix}_pupil{e}", 0.02, (x + e * 0.06, y - 0.06, z + 0.22), accent, collection=collection)
    elif kind == "chick":  # round body + beak + wings
        sphere(f"{prefix}_body", 0.115, (x, y, z + 0.05), mat, scale=(1, 0.95, 1.05), collection=collection)
        cyl(f"{prefix}_beak", 0.025, 0.05, (x, y - 0.12, z + 0.10), accent, rot=(90, 0, 0), r2=0.005, verts=8, collection=collection)
        for e in (-1, 1):
            sphere(f"{prefix}_wing{e}", 0.035, (x + e * 0.11, y, z + 0.05), mat, scale=(0.5, 1, 1.2), collection=collection)
    elif kind == "octopus":  # round head + tentacles
        sphere(f"{prefix}_head", 0.12, (x, y, z + 0.10), mat, scale=(1, 1, 0.95), collection=collection)
        for i, dx in enumerate((-0.09, -0.03, 0.03, 0.09)):
            sphere(f"{prefix}_tent{i}", 0.032, (x + dx, y, z - 0.02 - (0.015 if i % 2 else 0)), mat, scale=(0.8, 0.8, 1.6), collection=collection)
    else:  # "strawberry": red body + leaf top
        sphere(f"{prefix}_body", 0.11, (x, y, z + 0.05), mat, scale=(1, 1, 1.25), collection=collection)
        for dx in (-0.04, 0.0, 0.04):
            sphere(f"{prefix}_leaf{int((dx+0.04)*100)}", 0.03, (x + dx, y, z + 0.19), accent, scale=(1, 0.7, 0.4), collection=collection)

# ======================================================================= TAMMY'S ROOM
def tammy_room(tod):
    """INT. TAMMY'S ROOM (script Sc.1 / Sc.10; e-konte 000D, 000E, 001R, 212, 307).
    Real-room brief (CAST.md / script): pink Sanrio walls, poster wall floor-to-ceiling,
    plush mobiles, galaxy projector stars, string lights, flower/strawberry garlands,
    Hello Kitty flip phone, wigs on stands (blue / black / pink / red RARE), drawing tablet."""
    night = "night" in tod
    W, D, H = 5.2, 4.2, 2.7
    pink = toon("wall_pink", (0.94,0.72,0.80) if A.STATE.get("style") == "paint" else (1.0,0.80,0.86)); pink2 = toon("wall_pink2", (0.98,0.72,0.82))
    floor = toon("floor_wood", (0.86,0.70,0.66)); white = toon("white", (0.98,0.95,0.96))
    lilac = toon("lilac", (0.80,0.70,0.95)); hot = toon("hotpink", (1.0,0.45,0.66))
    box("FLOOR", (W, D, 0.1), (W/2, D/2, -0.05), floor)
    box("CEIL", (W, D, 0.1), (W/2, D/2, H+0.05), pink2)
    box("WALL_BACK", (W, 0.1, H), (W/2, D+0.05, H/2), pink)
    if A.STATE.get("style") == "paint":   # real opening so the sun lands in the room
        wall_x_with_window("WALL_L", -0.05, D, H, 0.92, 2.28, 0.97, 2.13, pink)
        box("WIN_OUT_SKY", (0.02, 4.0, 3.0), (-1.8, 1.6, 1.6), glow("winsky_out", A.TOD[tod]["sky_hor"], 1.4 if not night else 0.3))
        bpy.data.objects["WIN_OUT_SKY"].visible_shadow = False
        for i, (yy, zz, rr) in enumerate(((1.0, 2.2, 0.8), (2.1, 2.5, 0.7))):
            sphere(f"WIN_OUT_TREE_{i}", rr, (-2.6, yy, zz), toon("t_tree", (0.40,0.62,0.40), paint=0.2), scale=(1,1.2,0.85), seg=12)
    else:
        box("WALL_L", (0.1, D, H), (-0.05, D/2, H/2), pink)
    box("WALL_R", (0.1, D, H), (W+0.05, D/2, H/2), pink)
    # wainscot stripe + skirting (anime room detail)
    box("SKIRT_B", (W, 0.04, 0.12), (W/2, D-0.02, 0.06), white)
    box("RAIL_B", (W, 0.04, 0.05), (W/2, D-0.02, 0.95), white)
    box("SKIRT_L", (0.04, D, 0.12), (0.02, D/2, 0.06), white)
    box("SKIRT_R", (0.04, D, 0.12), (W-0.02, D/2, 0.06), white)
    # floor rug (round, lilac)
    cyl("RUG", 1.1, 0.02, (2.4, 2.0, 0.01), lilac, verts=40)
    cyl("RUG_IN", 0.8, 0.025, (2.4, 2.0, 0.012), toon("rug_in", (1.0,0.88,0.94)), verts=40)
    # ---- poster wall, floor to ceiling (V2, owner order 2026-11-14: ONE OF EACH, no duplicates)
    # APPROVED MIX (v003, owner order 2026-11-14 ~15:22 CT): 52 files poster_m00..m51 —
    # m00..m33 = ALL 34 AI posters (posters/ai-pack-v1, main) + m34..m51 = 18 APPROVED V4 motifs
    # (tools/poster-figure-v4, poster_v4_12..29; the 12 denied character posters are EXCLUDED).
    # 36 slots draw from the 52-file pool, fixed shuffle (own Random so the wall geometry does not move).
    # Manifest: _room-poster-mix-20261114/work/MIX-MANIFEST.md (source + wall flag + slot per file).
    rnd = random.Random(7); k = 0
    _pfiles = [f"poster_m{i:02d}.png" for i in range(52)]
    random.Random(7).shuffle(_pfiles)
    for row, z in enumerate((0.5, 1.12, 1.7, 2.22)):
        x = 0.25
        while x < W - 0.5:
            w = rnd.uniform(0.32, 0.5); h = w*1.4
            if 3.2 < x < 4.9 and z < 1.0:  # desk zone stays clear below
                x += w + 0.05; continue
            if k >= len(_pfiles):
                raise RuntimeError(f"poster wall overflow: slot {k} has no unique poster file (V2 rule: never repeat)")
            lit_plane(f"POSTER_{k}", _pfiles[k], (w, h), (x+w/2, D-0.005, z+rnd.uniform(-0.05,0.05)), (90, rnd.uniform(-3,3), 0))
            x += w + rnd.uniform(0.02, 0.10); k += 1
    # ---- window on left wall with curtains
    sky = A.TOD[tod]["sky_hor"]
    box("WIN_FRAME", (0.12, 1.5, 1.3), (0.02, 1.6, 1.55), white)
    if A.STATE.get("style") != "paint":
        box("WIN_GLASS", (0.13, 1.36, 1.16), (0.02, 1.6, 1.55), glow("winsky", sky, 1.6 if not night else 0.4))
    else:
        bpy.data.objects.remove(bpy.data.objects["WIN_FRAME"])
        window_dressing("T_WIN", 0.0, 1.6, 1.55, 1.36, 1.16, white, inward=1, curtain=(1.0,0.66,0.80))
    box("WIN_MULLION", (0.14, 0.05, 1.16), (0.02, 1.6, 1.55), white)
    for s in (-1, 1):
        box(f"CURTAIN_{s}", (0.08, 0.38, 1.9), (0.12, 1.6 + s*0.88, 1.6), toon("curtain", (1.0,0.66,0.80)), bevel=0.03)
    box("CURTAIN_ROD", (0.04, 2.4, 0.04), (0.14, 1.6, 2.55), white)
    # ---- bed (left, front) with pillows + plush
    box("BED_BASE", (1.4, 2.1, 0.38), (0.72, 0.95+0.1, 0.19), white, bevel=0.03)
    box("BED_MATTRESS", (1.36, 2.0, 0.2), (0.72, 1.05, 0.48), toon("sheet", (1.0,0.84,0.90)), bevel=0.06)
    box("BED_HEAD", (1.4, 0.08, 1.0), (0.72, 2.12, 0.6), toon("headboard", (1.0,0.70,0.82)), bevel=0.04)
    donor("throw_pillows_01", (0.72, 1.85, 0.56), rot=(0,0,180), height=0.35, tint=(1.0,0.75,0.86))
    # ---- plush shelf (back-left wall)
    shelf = toon("shelf", (1.0,0.93,0.95))
    for i, z in enumerate((1.0, 1.45, 1.9)):
        box(f"PSHELF_{i}", (1.3, 0.28, 0.04), (0.8, D-0.16, z), shelf, bevel=0.01)
    pal = [(1.0,1.0,1.0),(1.0,0.75,0.85),(0.25,0.22,0.3),(0.85,0.75,1.0),(1.0,0.92,0.7)]
    _kinds = ["bunny", "cat", "bear", "star", "heart", "chibi", "moon", "mushroom", "frog", "chick", "octopus", "strawberry"]
    _accents = {"bunny": hot, "cat": hot, "bear": white, "star": hot, "heart": hot, "chibi": toon("wig_blue", (0.12,0.25,0.95)),
                "moon": toon("star_y", (1.0,0.9,0.4)), "mushroom": white, "frog": toon("ink", (0.12,0.12,0.15)),
                "chick": toon("beak", (1.0,0.6,0.2)), "octopus": hot, "strawberry": toon("leaf", (0.35,0.75,0.35))}
    _cols = {"bunny": pal[1], "cat": pal[2], "bear": (0.75,0.55,0.4), "star": (1.0,0.9,0.4), "heart": (1.0,0.45,0.6),
             "chibi": pal[0], "moon": (1.0,0.95,0.75), "mushroom": (0.95,0.25,0.3), "frog": (0.5,0.85,0.45),
             "chick": (1.0,0.9,0.4), "octopus": pal[3], "strawberry": (0.9,0.2,0.3)}
    for i in range(12):
        z = (1.0, 1.45, 1.9)[i//4] + 0.15; x = 0.3 + (i%4)*0.32
        plush_varied(f"PLUSH_{i}", _kinds[i], x, D-0.18, z, toon(f"plush_{_kinds[i]}", _cols[_kinds[i]]), _accents[_kinds[i]])
    # ---- desk + tablet + flip phone + pink diary + pens (back-right)
    desk = toon("desk", (1.0,0.95,0.97))
    box("DESK_TOP", (1.5, 0.65, 0.05), (4.15, D-0.38, 0.76), desk, bevel=0.01)
    for sx in (-1, 1):
        box(f"DESK_LEG{sx}", (0.05, 0.6, 0.74), (4.15+sx*0.7, D-0.38, 0.37), desk)
    box("DESK_DRAWERS", (0.45, 0.6, 0.55), (4.65, D-0.38, 0.45), desk, bevel=0.01)
    box("TABLET", (0.48, 0.32, 0.015), (4.0, D-0.42, 0.79), toon("tablet_body", (0.15,0.14,0.2)), rot=(0,0,0))
    box("TABLET_SCREEN", (0.42, 0.26, 0.004), (4.0, D-0.42, 0.80), glow("tablet_glow", (0.9,0.92,1.0), 1.6 if night else 1.1), collection="GLOW")
    box("TABLET_STAND", (0.44, 0.04, 0.22), (4.0, D-0.22, 0.88), toon("tablet_body", (0.15,0.14,0.2)), rot=(-20,0,0))
    box("FLIP_PHONE", (0.06, 0.11, 0.025), (4.55, D-0.5, 0.79), toon("hk_phone", (1.0,0.55,0.72)), rot=(0,0,15), bevel=0.008)
    sphere("PHONE_CHARM", 0.025, (4.6, D-0.58, 0.8), white)
    box("DIARY", (0.22, 0.3, 0.04), (3.55, D-0.45, 0.80), toon("diary", (1.0,0.62,0.78)), rot=(0,0,-8), bevel=0.006)
    box("DIARY_PAGES", (0.2, 0.28, 0.036), (3.56, D-0.45, 0.80), white, rot=(0,0,-8))
    cyl("PEN_CUP", 0.04, 0.11, (4.75, D-0.25, 0.84), toon("cup", (0.7,0.85,1.0)), verts=16)
    for i in range(5):
        cyl(f"PEN_{i}", 0.006, 0.15, (4.75+math.cos(i)*0.02, D-0.25+math.sin(i)*0.02, 0.92), toon(f"pen{i%3}", [(1,0.4,0.6),(0.4,0.6,1),(0.2,0.2,0.2)][i%3]), rot=(math.cos(i)*8, math.sin(i)*8, 0), verts=6)
    donor("desk_lamp_arm_01", (4.85, D-0.15, 0.78), rot=(0,0,200), height=0.5, tint=(1.0,0.8,0.9))
    # chair pushed back, empty (parasocial image, 000D P-009)
    ch = toon("chair", (0.95,0.62,0.78))
    box("CHAIR_SEAT", (0.45, 0.45, 0.06), (3.9, D-1.25, 0.47), ch, rot=(0,0,12), bevel=0.02)
    box("CHAIR_BACK", (0.45, 0.06, 0.5), (3.86, D-1.47, 0.75), ch, rot=(-8,0,12), bevel=0.02)
    cyl("CHAIR_POST", 0.03, 0.42, (3.9, D-1.25, 0.23), toon("chrome", (0.75,0.75,0.82)), verts=10)
    # ---- wigs on stands along right wall (blue / black / pink / red RARE)
    for i, c in enumerate([(0.12,0.25,0.95),(0.08,0.07,0.1),(1.0,0.55,0.75),(0.9,0.12,0.18)]):
        y = 0.7 + i*0.55
        box(f"WIG_TABLE_{i}", (0.4, 0.4, 0.9), (W-0.25, y, 0.45), white, bevel=0.02) if i == 0 else None
        cyl(f"WIG_STAND_{i}", 0.02, 0.5, (W-0.3, y, 1.15), toon("chrome", (0.75,0.75,0.82)), verts=8)
        sphere(f"WIG_HEAD_{i}", 0.1, (W-0.3, y, 1.45), toon("mannequin", (0.95,0.9,0.88)), scale=(0.85,0.85,1.1))
        hm = toon(f"wig{i}", c, split=0.4)
        sphere(f"WIG_HAIR_{i}", 0.118, (W-0.27, y, 1.49), hm, scale=(1.0,1.02,1.0))
        sphere(f"WIG_FALL_{i}", 0.11, (W-0.24, y, 1.30), hm, scale=(0.55,1.0,1.9))
    box("WIG_DRESSER", (0.5, 2.3, 0.9), (W-0.27, 1.5, 0.45), white, bevel=0.02)
    # ---- galaxy projector on nightstand
    box("NIGHTSTAND", (0.4, 0.4, 0.5), (1.65, 2.2, 0.25), white, bevel=0.02)
    sphere("GALAXY_PROJ", 0.1, (1.65, 2.2, 0.6), toon("proj", (0.55,0.45,0.9)), scale=(1,1,0.8))
    # ceiling stars (projector) - stronger at night
    rs = random.Random(11); sm = glow("projstar", (1.0,0.75,0.95) if not night else (0.85,0.8,1.0), 2.0 if night else 0.6)
    for i in range(160 if night else 70):
        sphere(f"PSTAR_{i}", rs.uniform(0.008, 0.02), (rs.uniform(0.2, W-0.2), rs.uniform(0.2, D-0.1), H-0.002), sm, collection="GLOW", seg=6)
    # ---- string lights + flower/strawberry garland along back wall top
    bulb = glow("bulb", (1.0,0.88,0.6), 4.0 if night else 1.8)
    catenary("STRING_LIGHTS_B", (0.1, D-0.06, 2.45), (W-0.1, D-0.06, 2.45), 0.25, 40, toon("wire_w", (0.95,0.9,0.92)), bulbs=(bulb, 2, 0.022))
    catenary("STRING_LIGHTS_L", (0.06, 0.4, 2.5), (0.06, D-0.1, 2.5), 0.2, 30, toon("wire_w", (0.95,0.9,0.92)), bulbs=(bulb, 2, 0.022))
    fl = [toon("flower_w",(1,1,1)), toon("flower_p",(1,0.6,0.78)), toon("berry",(0.95,0.2,0.3)), toon("leafg",(0.5,0.8,0.5))]
    _star_y = toon("gar_star", (1.0,0.9,0.4))
    for i in range(34):
        t = i/33; x = 0.2 + t*(W-0.4); z = 2.25 - 0.18*4*t*(1-t)
        _k = i % 6
        if _k == 0:   # white flower, flattened
            sphere(f"GARLAND_{i}", 0.05, (x, D-0.1, z), fl[0], scale=(1, 0.6, 0.7))
        elif _k == 1:  # red berry
            sphere(f"GARLAND_{i}", 0.035, (x, D-0.1, z), fl[2], scale=(1, 0.7, 1))
        elif _k == 2:  # green leaf, flat
            sphere(f"GARLAND_{i}", 0.045, (x, D-0.1, z), fl[3], scale=(1, 0.35, 1.5))
        elif _k == 3:  # pink flower
            sphere(f"GARLAND_{i}", 0.045, (x, D-0.1, z), fl[1], scale=(1, 0.6, 0.7))
        elif _k == 4:  # strawberry: red body + green top
            sphere(f"GARLAND_{i}", 0.04, (x, D-0.1, z), fl[2], scale=(1, 0.7, 1.2))
            sphere(f"GARLAND_{i}_top", 0.018, (x, D-0.13, z + 0.045), fl[3])
        else:  # tiny yellow star
            cyl(f"GARLAND_{i}", 0.04, 0.02, (x, D-0.1, z), _star_y, rot=(90, 0, 0), verts=5)
    # ---- plush mobiles hanging from ceiling (two) — V2: each hanger a different mini shape
    for j, (mx, my) in enumerate(((1.6, 1.4), (3.2, 2.6))):
        torus(f"MOBILE_RING_{j}", 0.25, 0.008, (mx, my, 2.2), white)
        cyl(f"MOBILE_STR_{j}", 0.004, 0.5, (mx, my, 2.45), white, verts=4)
        for q in range(4):
            a = q*math.pi/2 + j
            px, py = mx + math.cos(a)*0.25, my + math.sin(a)*0.25
            cyl(f"MOBILE_S{j}{q}", 0.003, 0.18, (px, py, 2.11), white, verts=4)
            _mm = toon(f"plush{q%5}", pal[q%5])
            if q == 0:   # mini star
                cyl(f"MOBILE_P{j}{q}", 0.05, 0.02, (px, py, 1.98), toon("mob_star", (1.0,0.9,0.4)), rot=(90, 0, 0), verts=5)
            elif q == 1:  # mini moon
                sphere(f"MOBILE_P{j}{q}", 0.05, (px, py, 1.98), toon("mob_moon", (1.0,0.95,0.75)))
            elif q == 2:  # mini heart: two lobes
                sphere(f"MOBILE_P{j}{q}_a", 0.03, (px - 0.025, py, 2.0), _mm)
                sphere(f"MOBILE_P{j}{q}_b", 0.03, (px + 0.025, py, 2.0), _mm)
                sphere(f"MOBILE_P{j}{q}_c", 0.035, (px, py, 1.95), _mm)
            else:  # mini bunny: body + long ears
                sphere(f"MOBILE_P{j}{q}", 0.05, (px, py, 1.96), _mm)
                for e in (-1, 1):
                    sphere(f"MOBILE_E{j}{q}{e}", 0.016, (px + e*0.025, py, 2.05), _mm, scale=(1, 0.6, 1.8))
    # ---- BOOK (foreground overlay, multiplane near layer, sits between CAM_001R and Tammy's mark at y~2.4):
    #      hanging flower garland across the top of frame + ribbon + near plush shelf frame-left (e-konte 2.1 BG-2)
    for i in range(22):
        t = i/21; x = 1.45 + t*2.3; z = 1.68 - 0.16*4*t*(1-t)
        _k = i % 6
        if _k == 0:
            sphere(f"BOOK_GARLAND_{i}", 0.04, (x, 1.45, z), fl[0], scale=(1, 0.7, 0.7), collection="BOOK")
        elif _k == 1:
            sphere(f"BOOK_GARLAND_{i}", 0.028, (x, 1.45, z), fl[2], scale=(1, 0.7, 1), collection="BOOK")
        elif _k == 2:
            sphere(f"BOOK_GARLAND_{i}", 0.035, (x, 1.45, z), fl[3], scale=(1, 0.35, 1.5), collection="BOOK")
        elif _k == 3:
            sphere(f"BOOK_GARLAND_{i}", 0.035, (x, 1.45, z), fl[1], scale=(1, 0.7, 0.7), collection="BOOK")
        elif _k == 4:
            sphere(f"BOOK_GARLAND_{i}", 0.032, (x, 1.45, z), fl[2], scale=(1, 0.7, 1.2), collection="BOOK")
            sphere(f"BOOK_GARLAND_{i}_top", 0.014, (x, 1.43, z + 0.035), fl[3], collection="BOOK")
        else:
            cyl(f"BOOK_GARLAND_{i}", 0.032, 0.016, (x, 1.45, z), _star_y, rot=(90, 0, 0), verts=5, collection="BOOK")
    catenary("BOOK_GARLAND_STR", (1.45, 1.45, 1.70), (3.75, 1.45, 1.70), 0.16, 20, toon("leafg",(0.5,0.8,0.5)), r=0.006, collection="BOOK")
    catenary("BOOK_RIBBON", (1.7, 1.4, 1.75), (1.95, 1.4, 1.2), 0.04, 10, toon("ribbon", (1.0,0.5,0.72)), r=0.012, collection="BOOK")
    box("BOOK_NEAR_SHELF", (0.6, 0.25, 0.03), (1.75, 1.35, 0.86), shelf, collection="BOOK", bevel=0.005)
    # BOOK plushies, V2: two DIFFERENT minis (cat + star), not the same toy twice
    _bm = toon("plush0", pal[0]); _bm2 = toon("plush3", pal[3])
    sphere("BOOK_PLUSH_0_b", 0.07, (1.6, 1.35, 0.95), _bm, collection="BOOK")
    sphere("BOOK_PLUSH_0_h", 0.06, (1.6, 1.35, 1.06), _bm, collection="BOOK")
    for e in (-1, 1):
        cyl(f"BOOK_PLUSH_0_e{e}", 0.02, 0.05, (1.6 + e*0.035, 1.35, 1.13), _bm, r2=0.004, verts=8, collection="BOOK")
    cyl("BOOK_PLUSH_1_star", 0.075, 0.025, (1.8, 1.35, 1.0), _bm2, rot=(90, 0, 0), verts=5, collection="BOOK")
    # ---- lighting
    if night:
        A.point("DESK_GLOW", (4.0, D-0.6, 1.1), 60, (0.75,0.8,1.0), 0.3)
        A.point("PROJ_GLOW", (1.65, 2.2, 1.0), 120, (0.6,0.45,1.0), 0.5)
        A.point("STRING_FILL", (2.6, D-0.6, 2.3), 140, (1.0,0.75,0.6), 1.0)
        A.point("FILL_ROOM", (2.6, 1.0, 2.3), 60, (0.5,0.45,0.9), 1.0)
    elif A.STATE.get("style") == "paint":
        s = sun_dir(4.0, (0.85, 0.50, -0.45), 1.2); s.data.color = (1.0, 0.82, 0.62)   # warm morning sun through the left window
        A.point("CEIL_FILL", (2.6, 2.0, 2.5), 45, (1.0,0.90,0.95), 1.5, kind="AREA")
        A.point("FRONT_FILL", (2.6, -0.5, 1.6), 35, (0.92,0.90,1.0), 1.0)
        A.light_shaft("T_SHAFT", [(0.0, 0.95, 1.0), (0.0, 2.25, 1.0), (0.0, 2.25, 2.1), (0.0, 0.95, 2.1)], (0.85, 0.50, -0.45), 3.0,
                      color=(1.0, 0.85, 0.65), strength=0.04)
    else:
        s = A.sun(strength=5.0, angle_deg=3)
        s.rotation_euler = (math.radians(62), 0, math.radians(-75))  # through the left window
        A.point("CEIL_FILL", (2.6, 2.0, 2.5), 260, (1.0,0.92,0.94), 1.5, kind="AREA")
        A.point("FRONT_FILL", (2.6, -0.5, 1.6), 260, (1.0,0.9,0.95), 1.0)
    # front wall (behind camera) - only blocks light; hidden from camera rays
    fw = box("WALL_FRONT", (W, 0.1, H), (W/2, -0.6, H/2), pink)
    fw.visible_camera = False
    # ---- cameras (e-konte)
    A.camera("CAM_000D_PAN_WIDE", (2.6, 0.2, 2.25), (2.6, D, 1.0), lens=24)                 # wide, high angle, lateral pan (plate 2x wide)
    A.camera("CAM_000E_DESK_BACK", (3.7, D-2.2, 1.55), (4.05, D-0.3, 0.95), lens=40)        # MS from behind at desk, slight high
    A.camera("CAM_001R_MS", (2.5, 0.55, 1.2), (2.7, D, 1.15), lens=32)                      # MS eye-level straight-on, 120% overscan
    A.camera("CAM_SC10_NIGHT_DESK", (2.2, 1.0, 1.4), (4.1, D-0.4, 0.9), lens=30)
    A.camera("CAM_PLAN_TOP", (W/2, D/2, 12), (W/2, D/2+0.001, 0), lens=50)
    return ["CAM_000D_PAN_WIDE", "CAM_000E_DESK_BACK", "CAM_001R_MS", "CAM_SC10_NIGHT_DESK"]


# ======================================================================= QUEZADA'S ROOM
def quezada_room(tod):
    """INT. QUEZADA'S ROOM, morning (e-konte CUT 101). Layout adopted from the CUT 101 deposit
    (production/backgrounds/ep01/quezada-room-morning, PR #8): window on the LEFT wall throwing morning sun
    across the floor, typographic/occult posters + candle shelf on the back wall, chains on a hook,
    tall dark-framed mirror back-right, bed + crossbody pouch = BOOK. Gothic, but a lit morning room."""
    W, D, H = 4.6, 4.0, 2.6
    wall = toon("q_wall", (0.44,0.47,0.62), paint=0.12); trim = toon("q_trim", (0.22,0.19,0.24))
    ceil = toon("q_ceil", (0.80,0.78,0.84)); sheet = toon("q_sheet", (0.13,0.12,0.15), paint=0.16)
    plank_floor("Q_FLOOR", 0, -1.0, W, D+1.0, (0.56,0.40,0.30), along="y")
    box("CEIL", (W, D+1, 0.1), (W/2, (D-1)/2, H+0.05), ceil)
    box("WALL_BACK", (W, 0.1, H), (W/2, D+0.05, H/2), wall)
    wall_x_with_window("WALL_L", -0.05, D, H, 0.7, 2.1, 0.9, 2.15, wall)
    box("WALL_L_FRONT", (0.1, 1.0, H), (-0.05, -0.5, H/2), wall)
    box("WALL_R", (0.1, D+1, H), (W+0.05, (D-1)/2, H/2), wall)
    window_dressing("Q_WIN", 0.0, 1.4, 1.525, 1.4, 1.25, trim, inward=1, curtain=(0.30,0.22,0.36))
    box("Q_WIN_SKY", (0.02, 3.0, 2.4), (-1.6, 1.4, 1.5), glow("q_winsky", A.TOD[tod]["sky_hor"], 1.6))  # bright sky beyond, sun passes
    # outside the window: neighbour's wall + roof edge + a tree mass, so the opening isn't a white hole
    box("Q_OUT_HOUSE", (0.3, 3.0, 3.0), (-3.2, 2.2, 0.8), toon("q_out_house", (0.86,0.78,0.70)))
    box("Q_OUT_ROOF", (1.2, 3.2, 0.12), (-2.9, 2.2, 2.35), toon("q_out_roof", (0.30,0.28,0.40)), rot=(0, 18, 0))
    for i, (yy, zz, rr) in enumerate(((0.6, 2.6, 0.7), (1.1, 2.9, 0.6), (0.3, 3.0, 0.5))):
        sphere(f"Q_OUT_TREE_{i}", rr, (-2.4, yy, zz), toon("q_tree", (0.36,0.56,0.34), paint=0.2), scale=(1, 1.2, 0.85), seg=12)
    sky_card = bpy.data.objects["Q_WIN_SKY"]; sky_card.visible_shadow = False
    try: sky_card.hide_probe_volume = True
    except Exception: pass
    for wall_name, y, xs in (("SKIRT_B", D-0.012, None),):
        box(wall_name, (W, 0.025, 0.12), (W/2, y, 0.06), trim)
    box("SKIRT_R", (0.025, D+1, 0.12), (W-0.012, (D-1)/2, 0.06), trim)
    box("CROWN_B", (W, 0.04, 0.06), (W/2, D-0.02, H-0.03), trim)
    # door + switch on the right wall (perspective + scale cues)
    box("DOOR_R", (0.04, 0.85, 2.05), (W-0.02, 0.7, 1.025), toon("q_door", (0.34,0.28,0.34)), bevel=0.01)
    for k, (sy, sz, py, pz) in enumerate(((0.06, 2.1, -0.455, 1.05), (0.06, 2.1, 0.455, 1.05), (0.97, 0.06, 0, 2.1))):
        box(f"DOOR_CASE_{k}", (0.05, sy, sz), (W-0.03, 0.7+py, pz), trim)
    sphere("DOOR_KNOB", 0.03, (W-0.06, 0.38, 1.0), toon("brass", (0.8,0.65,0.35)))
    box("SWITCH", (0.02, 0.07, 0.11), (W-0.015, 1.25, 1.25), toon("plastic", (0.9,0.88,0.86)))
    # mirror back-right: tall dark frame, painted glass (reflection/Stand are cels in the cut)
    MX = 3.45
    box("MIRROR_FRAME", (1.0, 0.08, 2.05), (MX, D-0.06, 1.1), toon("mframe", (0.10,0.08,0.12)), bevel=0.02)
    box("MIRROR_GLASS", (0.86, 0.02, 1.9), (MX, D-0.105, 1.1), toon("mglass", (0.46,0.52,0.64), paint=0.05))
    for i, (x, w) in enumerate(((MX-0.25, 0.03), (MX-0.17, 0.012), (MX+0.22, 0.018))):
        box(f"MIRROR_STREAK_{i}", (w, 0.01, 1.4), (x, D-0.12, 1.2), glow("streak", (0.70,0.74,0.84), 0.30), rot=(0,22,0), collection="GLOW")
    # posters (typographic / occult, no faces) + candle shelf - the deposit's wall arrangement
    for k, (x, z, w, f) in enumerate(((0.85, 1.75, 0.55, 3), (1.5, 1.8, 0.48, 9), (2.1, 1.72, 0.42, 5), (1.05, 1.05, 0.5, 11), (1.75, 1.05, 0.5, 2))):
        lit_plane(f"Q_POSTER_{k}", f"poster_{f}.png", (w, w*1.35), (x, D-0.005, z), (90, 0, 0))
    box("Q_SHELF", (1.6, 0.16, 0.03), (1.45, D-0.08, 0.68), trim)
    wax = toon("wax", (0.92,0.86,0.76)); flame = glow("flame", (1.0,0.7,0.35), 4.0)
    for i, x in enumerate((0.8, 0.95, 1.9, 2.1)):
        cyl(f"CANDLE_{i}", 0.022, 0.12 + 0.03*(i%2), (x, D-0.09, 0.76 + 0.015*(i%2)), wax, verts=12)
    # chains on a hook between posters and mirror
    box("HOOK", (0.04, 0.08, 0.04), (2.62, D-0.05, 1.95), toon("chrome", (0.80,0.80,0.86)))
    cm = toon("chain", (0.80,0.80,0.86))
    for j in range(3):
        for i in range(14 - 3*j):
            torus(f"CHAIN_{j}_{i}", 0.018, 0.005, (2.6 + j*0.05, D-0.09, 1.92 - i*0.03 - j*0.05), cm, rot=(0, 90*(i%2), 0))
    # dresser right of the mirror's left edge? keep it on the right wall so the mirror stays clear
    box("DRESSER", (0.45, 1.0, 0.8), (W-0.25, 2.3, 0.4), toon("dresser", (0.24,0.20,0.26)), bevel=0.02)
    for d_ in range(3):
        box(f"DRAWER_{d_}", (0.02, 0.9, 0.2), (W-0.48, 2.3, 0.15 + d_*0.24), toon("drawer", (0.30,0.25,0.32)), bevel=0.01)
    donor("boombox", (W-0.25, 2.3, 0.8), rot=(0,0,90), height=0.22)
    # rug catches the sun patch
    box("RUG", (1.6, 1.1, 0.012), (2.0, 2.2, 0.006), toon("rug", (0.42,0.20,0.26), paint=0.14))
    # bed (camera-near) -> BOOK, with crossbody pouch
    box("BOOK_BED", (1.9, 1.2, 0.55), (0.95, 1.45, 0.275), sheet, bevel=0.05, collection="BOOK")
    box("BOOK_BED_FRAME", (1.95, 1.25, 0.2), (0.95, 1.45, 0.1), trim, collection="BOOK")
    box("BOOK_DUVET", (1.5, 1.24, 0.06), (1.15, 1.45, 0.57), toon("q_duvet", (0.22,0.20,0.30), paint=0.18), bevel=0.03, collection="BOOK")
    box("BOOK_PILLOW", (0.5, 0.35, 0.12), (0.35, 1.45, 0.6), toon("pillow", (0.70,0.66,0.76)), bevel=0.05, collection="BOOK")
    box("BOOK_POUCH", (0.28, 0.1, 0.18), (1.25, 1.6, 0.64), toon("pouch", (0.1,0.1,0.12)), rot=(0,0,20), bevel=0.02, collection="BOOK")
    catenary("BOOK_POUCH_STRAP", (1.1, 1.55, 0.68), (1.4, 1.7, 0.66), 0.1, 10, toon("strap", (0.2,0.18,0.22)), r=0.01, collection="BOOK")
    night = "night" in tod
    _s = sun_dir(0.6 if night else 5.0, (0.80, 0.62, -0.30), 1.0)
    if not night: _s.data.color = (1.0, 0.66, 0.40)   # warm morning sun against a cool room = the colour script's key contrast
    A.point("Q_BOUNCE", (1.8, 2.0, 0.4), 40 if not night else 10, (1.0,0.85,0.75), 1.5, kind="AREA")
    A.point("Q_FILL", (2.3, 0.2, 2.4), 70, (0.80,0.80,1.0), 1.5, kind="AREA")
    if A.STATE.get("style") == "paint":
        if not night:
            A.light_shaft("Q_SHAFT", [(0.0, 0.75, 1.0), (0.0, 2.05, 1.0), (0.0, 2.05, 2.1), (0.0, 0.75, 2.1)], (0.80, 0.62, -0.30), 3.6,
                          color=(1.0, 0.80, 0.55), strength=0.028)
    # lived-in clutter: nightstand + lamp, book stacks, sneakers, hoodie on the floor
    nst = toon("q_nst", (0.26,0.21,0.26))
    box("NIGHTSTAND", (0.4, 0.38, 0.5), (0.25, 2.35, 0.25), nst, bevel=0.015)
    donor("desk_lamp_arm_01", (0.25, 2.4, 0.5), rot=(0,0,-60), height=0.42)
    rk = random.Random(9)
    for st, (bx, by) in enumerate(((2.95, D-0.35), (0.28, 2.42))):
        z = 0.5 if st == 1 else 0.0
        for i in range(5 - 2*st):
            hh = rk.uniform(0.025, 0.045)
            box(f"BOOKS_{st}_{i}", (rk.uniform(0.17, 0.24), rk.uniform(0.22, 0.28), hh), (bx, by, z + hh/2), toon(f"bk{i%4}", [(0.55,0.15,0.2),(0.15,0.2,0.35),(0.85,0.8,0.7),(0.2,0.2,0.22)][i%4]), rot=(0,0,rk.uniform(-15,15)))
            z += hh
    for i, (x, y, r) in enumerate(((2.75, 1.3, 30), (2.95, 1.2, 10))):
        box(f"SNEAKER_{i}", (0.28, 0.1, 0.09), (x, y, 0.045), toon("sneaker", (0.86,0.86,0.88)), rot=(0,0,r), bevel=0.03)
    for i in range(4):
        sphere(f"HOODIE_{i}", 0.18, (3.3 + 0.12*i, 1.6 + 0.05*(i%2), 0.03), toon("hoodie", (0.12,0.11,0.14), paint=0.2), scale=(1.3, 1.0, 0.25), seg=12)
    fw = box("WALL_FRONT", (W, 0.1, H), (W/2, -1.05, H/2), wall); fw.visible_camera = False
    A.camera("CAM_101_MS_MIRROR", (2.9, -0.7, 1.25), (2.2, D, 1.2), lens=22)  # MS eye-level, push-in on mirror; bed FG
    A.camera("CAM_PLAN_TOP", (W/2, D/2, 12), (W/2, D/2+0.001, 0), lens=50)
    return ["CAM_101_MS_MIRROR"]

# ======================================================================= QUICKIE MART (lot + showcase)
def quickie_mart(tod):
    """EXT. QUICKIE MART (script Sc.2 morning; Sc.7/8 lot behind = showcase at night).
    Strip-mall lot, hand-painted QUICKIE MART sign, a little ramp by the curb, power lines."""
    night = tod in ("night", "dark_pole", "evening")
    asphalt = toon("asphalt", (0.50,0.50,0.58)); curb = toon("curb", (0.82,0.8,0.78)); white = toon("paint", (0.96,0.96,0.94))
    box("LOT", (60, 50, 0.1), (0, 10, -0.05), asphalt)
    for i in range(9):
        box(f"LOT_PATCH_{i}", (2.5 + i%3, 1.5 + i%2, 0.01), (-14 + i*3.6, 4 + (i*7)%9, 0.004), toon("asphalt_patch", (0.44,0.44,0.52)))
    box("SIDEWALK", (40, 3.0, 0.15), (0, 17.5, 0.075), curb)
    for i in range(-6, 7):
        box(f"STALL_{i}", (0.12, 5.0, 0.012), (i*2.8, 13.2, 0.006), white)
    # strip mall
    building("MALL", -18, 19, 36, 8, 4.6, (0.96,0.88,0.80), 0, 0)
    box("MALL_FASCIA", (36, 0.3, 1.0), (0, 18.85, 4.0), toon("fascia", (0.95,0.55,0.62)))
    glass = toon("shopglass", (0.55,0.75,0.9), split=0.2); frame = toon("sframe", (0.3,0.3,0.36))
    for i in range(6):
        x0 = -16 + i*6
        box(f"SHOP_{i}_FRAME", (5.0, 0.12, 2.8), (x0+2.5, 18.95, 1.6), frame)
        box(f"SHOP_{i}_GLASS", (4.7, 0.14, 2.5), (x0+2.5, 18.94, 1.6), glow("shop_lit", (1.0,0.9,0.7), 1.5) if night and i in (2,3) else glass)
        for k in range(3):
            box(f"SHOP_{i}_HL{k}", (0.12, 0.02, 2.2), (x0+0.8+k*0.5, 18.86, 1.65), glow("glass_hl", (0.95,0.98,1.0), 1.2), rot=(0,25,0), collection="GLOW")
    # QUICKIE MART is shops 2-3; sign board
    tex_plane("SIGN_QUICKIE", "sign_quickie.png", (9.0, 1.85), (0.0, 18.68, 4.0), (90, 0, 0), alpha=False, strength=1.0 if not night else 1.6)
    box("AWNING", (11, 1.2, 0.08), (0, 18.3, 3.2), toon("awning", (0.95,0.35,0.45)), rot=(15,0,0))
    donor("rollershutter_door", (-14.5, 18.9, 0), height=2.9)
    donor("rollershutter_door", (14.5, 18.9, 0), height=2.9)
    donor("CashRegister_01", (1.5, 19.6, 1.0), height=0.3)
    donor("metal_trash_can", (6.5, 17.2, 0.15), height=0.95)
    donor("utility_box_01", (-9, 17.6, 0.15), height=1.3, rot=(0,0,180))
    donor("security_light", (8, 18.9, 3.6), height=0.4)
    # little ramp by the curb (Montray's lesson)
    wedge("CURB_RAMP", 2.2, 1.6, 0.45, (3.5, 14.2, 0), toon("ramp", (0.75,0.62,0.5)), rotz=0)
    box("CURB", (40, 0.3, 0.18), (0, 15.85, 0.09), curb)
    # roof clutter + backdrop
    for i, x in enumerate((-12, -3, 9)):
        donor("exterior_aircon_unit", (x, 23, 4.6), height=0.9)
    for i in range(7):
        h = 8 + (i*37 % 9)
        box(f"BACK_BLD_{i}", (7, 6, h), (-24 + i*8, 36, h/2), toon(f"far_bld{i%3}", [(0.78,0.80,0.92),(0.86,0.82,0.92),(0.74,0.78,0.88)][i%3], paint=0.04))
    power_lines(-26, 26, 15.5, h=8.0, n=4)
    anime_tree("TREE_A", (-21, 17, 0), h=6.5, seed=1); anime_tree("TREE_B", (21, 17.5, 0), h=6, seed=2)
    A.cloud_cards((0, 10, 0), 120, 9, (30, 55), (40, 70), seed=4, facing=(0, -10, 0))
    if night:
        # showcase (Sc.7/8): string lights over the lot + plywood stage/ramp + practicals
        bulb = glow("bulb", (1.0,0.85,0.55), 5.0)
        for j in range(4):
            catenary(f"SHOW_LIGHTS_{j}", (-12 + j*2, 18.6, 3.6), (12 - j*2, 6, 3.0), 0.8, 40, toon("wire", (0.1,0.1,0.12)), bulbs=(bulb, 2, 0.06))
        box("SHOW_STAGE", (6, 3, 0.5), (0, 9, 0.25), toon("plywood", (0.82,0.68,0.5)), bevel=0.02)
        wedge("SHOW_RAMP", 3, 2.5, 1.2, (-6, 7.5, 0), toon("plywood", (0.82,0.68,0.5)), rotz=0)
        A.point("LOT_LIGHT", (8, 18, 3.6), 3000, (1.0,0.85,0.6), 0.5)
        A.point("STAGE_LIGHT", (0, 4, 4), 1500, (1.0,0.6,0.8), 0.5)
        A.sun(strength=0.8); A.star_field((0, 10, 0), n=250, r=110)
    else:
        A.sun(strength=5.0)
    A.camera("CAM_SC02_EST_WIDE", (-2, -4, 1.6), (0.5, 18.5, 2.6), lens=24)       # establishing, eye-level wide
    A.camera("CAM_SC02_LOT_MS", (6.5, 8.5, 1.3), (2.5, 16, 0.8), lens=35)         # lot / curb-ramp lesson MS
    A.camera("CAM_SC08_SHOWCASE", (-4, -2, 2.4), (0, 10, 1.2), lens=28)          # Part 2 showcase (night variant)
    A.camera("CAM_PLAN_TOP", (0, 10, 80), (0, 10.001, 0), lens=50)
    return ["CAM_SC02_EST_WIDE", "CAM_SC02_LOT_MS", "CAM_SC08_SHOWCASE"]

# ======================================================================= SKATE PARK / BOWL
def _bowl(name, R=5.5, depth=2.2, deck=16.0, mat=None):
    """Concrete bowl by revolving a transition profile (flat bottom -> radius -> vertical -> deck)."""
    prof = [(0.0, -depth)]
    flat = R - 2.6
    prof.append((flat, -depth))
    for i in range(1, 13):
        a = i/12*math.pi/2
        prof.append((flat + 2.6*math.sin(a), -depth + 2.6*(1-math.cos(a))*(depth/2.6)))
    prof += [(R, 0.0), (R+0.25, 0.0), (deck, 0.0)]
    return _revolve(name, prof, mat)

def _revolve(name, prof, mat, segs=192):
    bm_ = bmesh.new(); rings = []
    for k in range(segs):
        th = k/segs*2*math.pi
        rings.append([bm_.verts.new((r*math.cos(th), r*math.sin(th), z)) for r, z in prof])
    for k in range(segs):
        a, b = rings[k], rings[(k+1) % segs]
        for i in range(len(prof)-1):
            bm_.faces.new((a[i], b[i], b[i+1], a[i+1]))
    me = bpy.data.meshes.new(name); bm_.normal_update(); bm_.to_mesh(me); bm_.free()
    ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob)
    me.materials.append(mat); A._link(ob, "SET")
    for p in me.polygons: p.use_smooth = True
    return ob

def skate_park(tod):
    """EXT. SKATE PARK / BOWL (script Sc.3; e-konte CUT 102, 108). Concrete bowl, coping, ramps,
    graffiti wall, fence, trees, light poles - #universityofskate."""
    conc = toon("concrete", (0.64,0.64,0.72), split=0.36); cope = toon("coping", (0.62,0.64,0.72))
    _bowl("BOWL", mat=conc)
    torus("COPING", 5.55, 0.06, (0, 0, 0.02), cope, segs=192)
    # deck wear: expansion joints, cracks, grind/wheel marks, leaves (what a high-angle insert actually sees)
    rk = random.Random(21); crack = toon("crack", (0.22,0.20,0.26)); mark = toon("wheelmark", (0.46,0.44,0.50)); leafm = toon("leaf_f", (0.85,0.6,0.3))
    for i in range(16):
        a = i/16*2*math.pi
        plane(f"JOINT_{i}", (0.025, 10.2), (math.cos(a)*11.0, math.sin(a)*11.0, 0.002), crack, rot=(0,0,math.degrees(a)), lines=False)
    for i in range(60):
        a = rk.uniform(0, 2*math.pi); r = rk.uniform(5.9, 12)
        plane(f"CRACK_{i}", (rk.uniform(0.15, 0.6), 0.008), (math.cos(a)*r, math.sin(a)*r, 0.003), crack, rot=(0,0,rk.uniform(0,180)), lines=False)
    for i in range(40):
        a = rk.uniform(0, 2*math.pi); r = rk.uniform(5.8, 9)
        plane(f"WHEEL_{i}", (rk.uniform(0.3, 0.9), 0.035), (math.cos(a)*r, math.sin(a)*r, 0.0025), mark, rot=(0,0,math.degrees(a)+90+rk.uniform(-20,20)), lines=False)
    for i in range(30):
        a = rk.uniform(0, 2*math.pi); r = rk.uniform(5.8, 14)
        sphere(f"LEAF_{i}", 0.05, (math.cos(a)*r, math.sin(a)*r, 0.01), leafm, scale=(1.4,0.8,0.1), seg=8)
    paint = A.STATE.get("style") == "paint"
    _revolve("GROUND", [(16.0, 0.0), (90.0, 0.0)], toon("grass", (0.46,0.62,0.38) if paint else (0.42,0.68,0.36), paint=0.22 if paint else 0.10))
    if paint:   # far treeline + low rooftops so the horizon is never an empty CG grass plane
        rt = random.Random(33); tl = [toon(f"treeline{k}", c, paint=0.25) for k, c in enumerate(((0.30,0.48,0.34),(0.36,0.54,0.36),(0.28,0.42,0.36)))]
        for i in range(110):
            a = i/110*2*math.pi + rt.uniform(-0.02, 0.02); r = rt.uniform(31, 37); sz = rt.uniform(1.5, 2.8)
            sphere(f"TREELINE_{i}", sz, (math.cos(a)*r, math.sin(a)*r, sz*0.9), tl[i%3], scale=(1.0,1.0,1.15), seg=12)
        for i in range(24):
            a = i/24*2*math.pi + 0.13; r = 40
            x, y = math.cos(a)*r, math.sin(a)*r
            box(f"FARHOUSE_{i}", (6, 6, 4.5), (x, y, 2.25), toon(f"farhouse{i%3}", [(0.86,0.80,0.74),(0.78,0.78,0.84),(0.90,0.84,0.72)][i%3], paint=0.08), rot=(0,0,math.degrees(a)))
            box(f"FARROOF_{i}", (6.4, 6.4, 0.6), (x, y, 4.8), toon(f"farroof{i%2}", [(0.55,0.36,0.34),(0.36,0.42,0.52)][i%2], paint=0.08), rot=(0,0,math.degrees(a)))
    for i, (x, y, r) in enumerate(((-10, 8, 25), (9, -9, -30))):
        wedge(f"QUARTER_{i}", 4, 2.2, 1.4, (x, y, 0), conc, rotz=r)
    box("FUNBOX", (3, 2, 0.5), (11, 6, 0.25), conc, bevel=0.03)
    box("RAIL", (3.2, 0.06, 0.06), (11, 6, 0.85), toon("rail", (0.9,0.85,0.3)))
    for x in (9.6, 12.4): cyl(f"RAIL_POST{x}", 0.03, 0.4, (x, 6, 0.6), toon("rail", (0.9,0.85,0.3)), verts=8)
    # graffiti wall
    box("GRAFF_WALL", (14, 0.4, 3.2), (0, 14, 1.6), toon("gwall", (0.86,0.84,0.86)))
    for i in range(4):
        lit_plane(f"GRAFF_{i}", f"graffiti_{i}.png", (3.2, 1.15), (-5.2 + i*3.5, 13.79, 1.3 + (i%2)*0.6), (90, 0, 0), base=(1,1,1))
    # fence (procedural chainlink stand-in: posts + rails + mesh panel)
    fm = toon("fence", (0.62,0.66,0.72))
    for i in range(13):
        cyl(f"FENCE_P{i}", 0.04, 2.2, (-18 + i*3, -14, 1.1), fm, verts=8)
    box("FENCE_RAIL", (36, 0.05, 0.05), (0, -14, 2.18), fm)
    # trees, benches, light poles, distant city
    for i, (x, y) in enumerate(((-15, 10), (-19, 2), (16, 12), (19, -2), (-14, -10), (6, 17), (-6, 18))):
        anime_tree(f"TREE_{i}", (x, y, 0), h=5.5 + (i%3), seed=i)
    for i, (x, y, r) in enumerate(((-8, -9, 30), (7, 10, 200))):
        box(f"BENCH_{i}", (1.8, 0.45, 0.06), (x, y, 0.45), toon("bench", (0.66,0.45,0.35)), rot=(0,0,r))
        box(f"BENCH_{i}_legs", (1.6, 0.4, 0.42), (x, y, 0.21), toon("bench_leg", (0.3,0.3,0.34)), rot=(0,0,r))
    for i, (x, y) in enumerate(((-12, 12), (12, -12), (13, 13))):
        cyl(f"LIGHTPOLE_{i}", 0.09, 7, (x, y, 3.5), toon("pole", (0.55,0.5,0.48)), verts=10)
        box(f"LIGHTHEAD_{i}", (0.8, 0.3, 0.18), (x, y, 7), toon("pole", (0.55,0.5,0.48)))
    for i in range(10):
        h = 10 + (i*53 % 22)
        box(f"CITY_{i}", (8, 8, h), (-45 + i*10, 60, h/2), toon(f"far_bld{i%3}", [(0.78,0.74,0.72),(0.70,0.72,0.80),(0.84,0.80,0.70)][i%3], paint=0.06, facade=((0.36,0.46,0.62), 1.6, 1.4)))
    A.sun(strength=5.0)
    A.cloud_cards((0, 0, 0), 140, 10, (35, 65), (45, 80), seed=6)
    A.camera("CAM_102A_PAN_WIDE", (-3, -12, 1.5), (0, 2, 1.0), lens=28)            # wide, tracks right (pan plate)
    A.camera("CAM_102B_LOW_TILT", (0.6, 1.8, -1.75), (0, -5.6, 2.2), lens=24)         # low angle at bowl lip, tilt (tall plate)
    A.camera("CAM_108_HIGH_DOWN", (-4.4, -7.4, 2.5), (-3.5, -4.9, 0.0), lens=30)     # high angle down at sketchbook on deck
    A.camera("CAM_SC03_BOWL_WIDE", (-8, -9, 2.2), (0, 0, -0.8), lens=24)
    A.camera("CAM_PLAN_TOP", (0, 0, 80), (0, 0.001, 0), lens=50)
    return ["CAM_102A_PAN_WIDE", "CAM_102B_LOW_TILT", "CAM_108_HIGH_DOWN", "CAM_SC03_BOWL_WIDE"]

# ======================================================================= ALLEY / ROOFTOP
def alley_rooftop(tod):
    """EXT. ALLEY / ROOFTOP (script Sc.4 alley + Sc.9 rooftop; e-konte CUT 107 rooftop golden hour).
    Alley: two brick walls, fire escapes, AC units, pipes, dumpster, bags, wires. Rooftop on the
    east block: parapet, water tank, vents, door shed, skyline."""
    brick = toon("brick", (0.70,0.50,0.48)); brick2 = toon("brick2", (0.62,0.56,0.60))
    ground = toon("alley_ground", (0.48,0.48,0.54))
    box("ALLEY_FLOOR", (5, 60, 0.1), (0, 10, -0.05), ground)
    box("WEST_BLOCK", (12, 40, 13), (-8.5, 10, 6.5), brick)
    box("EAST_BLOCK", (12, 40, 15), (8.5, 10, 7.5), brick2)
    win = toon("dark_win", (0.25,0.28,0.38), split=0.2); fr = toon("winfr", (0.86,0.84,0.82))
    for side, x, h in ((-1, -2.48, 13), (1, 2.48, 15)):
        for fl_ in range(3, int(h)-1, 3):
            for k in range(8):
                y = -6 + k*4.2
                box(f"AW_{side}_{fl_}_{k}_f", (0.06, 1.1, 1.5), (x, y, fl_), fr)
                box(f"AW_{side}_{fl_}_{k}", (0.08, 0.9, 1.3), (x - side*0.01, y, fl_), win)
    for i, y in enumerate((-2, 10)):
        donor("modular_fire_escape", (-2.3, y, 3), rot=(0,0,-90), height=8)
    for i, (y, z) in enumerate(((0, 4.5), (6, 7.5), (14, 4.5), (-4, 10.5))):
        donor("exterior_aircon_unit", (2.1, y, z), rot=(0,0,90), height=0.8)
    pm = toon("pipe", (0.55,0.58,0.62))
    for i, y in enumerate((-5, 3, 12)):
        cyl(f"PIPE_{i}", 0.07, 14, (2.38, y, 7), pm, verts=10)
    box("DUMPSTER", (1.0, 2.0, 1.25), (-1.8, 4, 0.62), toon("dumpster", (0.25,0.45,0.38)), bevel=0.03)
    box("DUMPSTER_LID", (1.05, 2.05, 0.08), (-1.8, 4, 1.3), toon("dumpster_l", (0.18,0.32,0.28)), rot=(0,-6,0))
    for i, (x, y) in enumerate(((-1.6, 5.6), (-1.9, 6.3), (1.8, 9))):
        donor("trashbag", (x, y, 0), height=0.6, rot=(0,0,i*70))
    donor("cardboard_box_01", (1.9, 1.5, 0), height=0.5)
    donor("plastic_crate_01", (1.8, 2.3, 0), height=0.35)
    donor("street_lamp_01", (-2.2, -8, 0), height=4.2)
    wm = toon("wire", (0.08,0.06,0.1))
    for i, y in enumerate((-3, 2, 8, 16)):
        catenary(f"ALLEY_WIRE_{i}", (-2.5, y, 11 - i), (2.5, y + 1.5, 12 - i), 0.5, 14, wm, r=0.012)
    # rooftop on EAST block (top z = 15)
    R = 15.0
    for (sx, sy, cx, cy) in ((12, 0.3, 8.5, -9.85), (0.3, 40, 2.65, 10), (0.3, 40, 14.35, 10)):
        box(f"PARAPET_{cx}_{cy}", (sx, sy, 0.9), (cx, cy, R+0.45), toon("parapet", (0.78,0.72,0.72)))
    box("ROOF_FLOOR", (11.7, 39.7, 0.05), (8.5, 10, R+0.02), toon("roof", (0.58,0.58,0.64)))
    cyl("WATER_TANK", 1.4, 2.6, (11, 4, R+2.6), toon("tank", (0.62,0.5,0.42)), verts=24)
    cyl("WATER_TANK_ROOF", 1.5, 0.9, (11, 4, R+4.35), toon("tank_r", (0.4,0.34,0.32)), r2=0.1, verts=24)
    for k in range(4):
        a = k*math.pi/2 + 0.6
        cyl(f"TANK_LEG{k}", 0.08, 1.3, (11+math.cos(a)*1.1, 4+math.sin(a)*1.1, R+0.65), toon("leg", (0.3,0.28,0.3)), verts=6)
    box("DOOR_SHED", (2.4, 2.6, 2.6), (6, 10, R+1.3), toon("shed", (0.72,0.68,0.70)))
    box("SHED_DOOR", (0.9, 0.06, 2.0), (6, 8.68, R+1.0), toon("shed_door", (0.35,0.42,0.52)))
    for i, (x, y) in enumerate(((5, 1), (9, 13), (12, 18))):
        donor("exterior_aircon_unit", (x, y, R), height=1.0, rot=(0,0,i*90))
    cyl("ANTENNA", 0.03, 4, (13, -6, R+2), toon("antenna", (0.4,0.4,0.45)), verts=6)
    # skyline beyond (west/north)
    for i in range(14):
        h = 12 + (i*41 % 30)
        a = -math.pi*0.15 + i*0.09
        x, y = 8 + math.cos(a+math.pi/2)*90, 10 + math.sin(a+math.pi/2)*90
        box(f"SKYLINE_{i}", (10, 10, h), (x - 40 + i*6, y, h/2), toon(f"far_bld{i%3}", [(0.70,0.68,0.80),(0.78,0.72,0.70),(0.66,0.68,0.78)][i%3], paint=0.06, facade=((0.34,0.42,0.58), 1.8, 1.5)))
    A.sun(strength=5.5)
    if tod == "dark_pole":   # drowned darks, but the alley must still read: one sodium security lamp + a cold far bounce
        donor("security_light", (1.55, -6.0, 3.6), rot=(0,0,90), height=0.35)
        A.point("ALLEY_SODIUM", (1.1, -6.0, 3.4), 700, (1.0,0.62,0.35), 0.25)
        A.point("ALLEY_FAR", (0.0, 7.0, 4.5), 900, (0.55,0.50,1.0), 0.6)
        A.light_shaft("ALLEY_LAMP_SHAFT", [(1.0,-6.25,3.35), (1.0,-5.75,3.35), (1.3,-5.75,3.35), (1.3,-6.25,3.35)], (-0.15, 0.0, -1.0), 3.3,
                      color=(1.0, 0.70, 0.45), strength=0.05)
    A.cloud_cards((8, 10, 0), 160, 10, (40, 80), (50, 90), seed=8, facing=(8, -10, 0))
    # BOOK: parapet corner close to the 107 camera (foreground overlay)
    donor("exterior_aircon_unit", (4.4, -6.2, R), rot=(0,0,30), height=1.1, collection="BOOK")
    cyl("BOOK_VENT_PIPE", 0.12, 2.4, (4.9, -5.2, R+1.2), toon("pipe", (0.55,0.58,0.62)), verts=12, collection="BOOK")
    A.camera("CAM_107_ROOF_LOW", (6.5, -8.6, R+0.45), (8.8, 6, R+5.5), lens=22)        # wide->MS low angle, he reads tall
    A.camera("CAM_SC04_ALLEY_MOUTH", (0.4, -14, 1.5), (0, 10, 3.0), lens=24)            # alley mouth, eye-level, dark pole
    A.camera("CAM_SC09_ROOF_WIDE", (13.2, -8, R+1.6), (4, 22, R+2.5), lens=24)
    A.camera("CAM_PLAN_TOP", (4, 10, 120), (4, 10.001, 0), lens=50)
    return ["CAM_107_ROOF_LOW", "CAM_SC04_ALLEY_MOUTH", "CAM_SC09_ROOF_WIDE"]

# ======================================================================= TOWN STREET (Ozzie's block / Boochie's corner)
def town_street(tod):
    """EXT. TOWN STREET / CORNER (script Sc.5a Ozzie's doorway + street; Sc.6 phone call;
    e-konte CUT 104/109 Boochie's corner, 105/111 Ozzie's poster wall, 112 phone in the street)."""
    night = tod in ("night", "dark_pole", "evening")
    road = toon("road", (0.44,0.44,0.52)); walk = toon("walk", (0.72,0.70,0.72)); white = toon("paint", (0.96,0.96,0.94))
    box("ROAD", (120, 10, 0.1), (0, 0, -0.05), road)
    box("WALK_N", (120, 3.5, 0.16), (0, 6.75, 0.08), walk); box("WALK_S", (120, 3.5, 0.16), (0, -6.75, 0.08), walk)
    for i in range(-12, 13):
        box(f"LANE_{i}", (2.2, 0.15, 0.012), (i*5, 0, 0.006), white)
    box("CROSSWALK_BASE", (0.1, 0.1, 0.01), (0, 0, -1), white)
    for k in range(7):
        box(f"ZEBRA_{k}", (0.5, 8.0, 0.012), (14 + k*0.9, 0, 0.007), white)
    cols = [(0.92,0.80,0.70),(0.78,0.82,0.92),(0.95,0.86,0.86),(0.86,0.92,0.82),(0.88,0.80,0.90)]
    lw = {"night": 0.45, "evening": 0.3, "dark_pole": 0.12}.get(tod, 0.0)
    for i in range(6):
        z0 = 3.5 if A.STATE.get("style") == "paint" else 1.2
        building(f"NB_{i}", -30 + i*9.5, 8.5, 9.2, 8, 7 + (i%3)*2.5, cols[i%5], 2 + (i%2), 3, seed=i, lit_windows=lw, z0=z0)
        building(f"SB_{i}", -30 + i*9.5, -16.5, 9.2, 8, 7 + ((i+1)%3)*2.5, cols[(i+2)%5], 2, 3, face="+y", seed=10+i, lit_windows=lw, z0=z0)
    if A.STATE.get("style") == "paint":   # ground-floor shopfronts + awnings (street life, not blank walls)
        aw = [(0.85,0.30,0.30),(0.25,0.50,0.62),(0.90,0.72,0.30),(0.40,0.58,0.40)]
        for i in range(6):
            for side, y0f, sg in (("N", 8.5, -1), ("S", -8.5, 1)):
                if side == "N" and i in (2, 3): continue
                cx = -30 + i*9.5 + 4.6
                box(f"SHOP_{side}{i}", (6.4, 0.06, 2.1), (cx, y0f + sg*0.03, 1.25), toon("shopglass", (0.22,0.26,0.32), split=0.2, paint=0.2, grad=0.5))
                box(f"SHOP_{side}{i}_fr", (6.7, 0.04, 2.35), (cx, y0f + sg*0.01, 1.2), toon("frame", (0.92,0.9,0.88)))
                box(f"AWN_{side}{i}", (6.9, 1.0, 0.08), (cx, y0f + sg*0.5, 2.55), toon(f"awn{(i+len(side))%4}", aw[(i+len(side))%4], paint=0.2))
                bpy.data.objects[f"AWN_{side}{i}"].rotation_euler[0] = math.radians(-14*sg)
                box(f"SIGN_{side}{i}", (3.2, 0.08, 0.5), (cx, y0f + sg*0.05, 3.0), toon(f"sign{i%3}", ((0.96,0.94,0.88),(0.2,0.25,0.35),(0.95,0.85,0.6))[i%3]))
    # Ozzie's doorway + stoop (NB_2 front)
    st = toon("stoop", (0.72,0.66,0.64))
    for k in range(3):
        box(f"STOOP_{k}", (2.2, 0.35, 0.18), (-9.5 + 4.6, 8.3 - k*0.35, 0.09 + k*0.18 - 0.0), st)
    box("OZZIE_DOOR", (1.2, 0.08, 2.2), (-4.9, 8.47, 1.65), toon("door", (0.42,0.25,0.3)))
    box("OZZIE_DOOR_FR", (1.45, 0.06, 2.4), (-4.9, 8.49, 1.7), toon("doorframe", (0.95,0.92,0.9)))
    # poster wall (Ozzie wall; #BEAUWAY) on NB_3 ground floor
    box("POSTER_WALL", (6, 0.12, 2.6), (0.5, 8.42, 1.4), toon("pwall", (0.86,0.84,0.82)))
    lit_plane("POSTER_BEAUWAY", "poster_beauway.png", (1.0, 1.43), (0.0, 8.35, 1.5), (90, 0, 0), base=(1,1,1))
    for k, (x, z) in enumerate(((-1.6, 1.6), (-0.9, 1.1), (1.1, 1.7), (1.9, 1.2), (2.7, 1.6))):
        lit_plane(f"STREET_POSTER_{k}", f"poster_{(k*5)%12}.png", (0.6, 0.84), (x, 8.355, z), (90, (k%3-1)*3, 0))
    # Boochie's corner: street lamp, hydrant stand-in, utility box, trash can
    donor("street_lamp_01", (8, 5.4, 0.16), height=4.4)
    donor("street_lamp_01", (-14, 5.4, 0.16), height=4.4)
    donor("street_lamp_01", (6, -5.4, 0.16), height=4.4, rot=(0,0,180))
    donor("utility_box_01", (10.5, 7.8, 0.16), height=1.3, rot=(0,0,180))
    donor("metal_trash_can", (4.2, 5.6, 0.16), height=0.95)
    cyl("HYDRANT", 0.16, 0.7, (11.8, 5.5, 0.5), toon("hydrant", (0.9,0.25,0.25)), verts=12)
    sphere("HYDRANT_CAP", 0.17, (11.8, 5.5, 0.85), toon("hydrant", (0.9,0.25,0.25)), scale=(1,1,0.6))
    power_lines(-30, 30, 5.6, h=8.5, n=4)
    anime_tree("ST_TREE_A", (-20, 6.2, 0), h=5, seed=3); anime_tree("ST_TREE_B", (16, -6.2, 0), h=5.5, seed=4)
    A.cloud_cards((0, 0, 0), 140, 9, (35, 60), (40, 75), seed=12)
    if night:
        for i, (x, y) in enumerate(((8, 4.6), (-14, 4.6), (6, -4.6))):
            sphere(f"LAMP_GLOW_{i}", 0.22, (x, y, 4.2), glow("lampglow", (1.0,0.82,0.55), 6), collection="GLOW")
            A.point(f"LAMP_{i}", (x, y, 4.0), 900 if tod != "dark_pole" else 1500, (1.0,0.8,0.55), 0.3)
        A.sun(strength=0.6 if tod != "evening" else 2.5)
        if tod == "night": A.star_field((0, 0, 0), n=200, r=110)
    else:
        A.sun(strength=5.0)
    # BOOK: lamp-post + parked-car-shaped mass near camera for 104 / 109
    box("BOOK_CAR_FG", (4.2, 1.8, 1.0), (4.6, 4.3, 0.7), toon("car", (0.85,0.86,0.9)), bevel=0.25, collection="BOOK")
    box("BOOK_CAR_TOP", (2.2, 1.6, 0.6), (4.8, 4.3, 1.45), toon("car", (0.85,0.86,0.9)), bevel=0.2, collection="BOOK")
    A.camera("CAM_104_MS_DUTCH", (7.0, 0.2, 1.45), (9.8, 8.5, 1.6), lens=32, roll=5)        # MS, slight dutch 5deg, corner
    A.camera("CAM_105_MS_WALL", (-1.2, 4.2, 1.5), (0.4, 8.4, 1.45), lens=30)              # MS eye-level, drift right (wide plate)
    A.camera("CAM_109_LOW_LAMP", (6.6, 2.4, 0.6), (8.6, 6.8, 3.4), lens=26)               # MS low angle under the streetlight
    A.camera("CAM_111_MS_POSTER", (1.6, 4.6, 1.5), (0.0, 8.4, 1.5), lens=35)              # MS eye-level, push-in on double-take
    A.camera("CAM_112_PHONE_TILT", (-3, 2.0, 1.35), (-3.5, 9, 2.2), lens=50)              # CU phone, BG street defocused; tilt up
    A.camera("CAM_SC05A_DOORWAY", (-3.2, 2.6, 1.2), (-4.9, 8.4, 1.6), lens=28)            # Ozzie's doorway (script Sc.5a)
    A.camera("CAM_PLAN_TOP", (0, 0, 90), (0, 0.001, 0), lens=50)
    return ["CAM_104_MS_DUTCH", "CAM_105_MS_WALL", "CAM_109_LOW_LAMP", "CAM_111_MS_POSTER", "CAM_112_PHONE_TILT", "CAM_SC05A_DOORWAY"]

# ======================================================================= TERICO'S RECORD SHOP
def record_shop(tod):
    """INT. RECORD SHOP / HOSTING CORNER (e-konte CUT 103 day; CUT 110 evening, corner becomes a small stage)."""
    W, D, H = 8, 6, 3.2
    evening = tod in ("evening", "night")
    wall = toon("rs_wall", (0.90,0.78,0.62)); floor = toon("rs_floor", (0.62,0.44,0.34)); wood = toon("rs_wood", (0.55,0.36,0.26))
    box("FLOOR", (W, D, 0.1), (W/2, D/2, -0.05), floor); box("CEIL", (W, D, 0.1), (W/2, D/2, H+0.05), toon("rs_ceil", (0.84,0.8,0.74)))
    box("WALL_BACK", (W, 0.1, H), (W/2, D+0.05, H/2), wall)
    box("WALL_L", (0.1, D, H), (-0.05, D/2, H/2), wall); box("WALL_R", (0.1, D, H), (W+0.05, D/2, H/2), wall)
    # record shelves: back wall, 4 tiers of spines (Ito density lives here)
    rnd = random.Random(5)
    spine_cols = [(0.9,0.3,0.35),(0.25,0.35,0.7),(0.95,0.8,0.3),(0.2,0.2,0.22),(0.9,0.9,0.85),(0.4,0.7,0.5),(0.8,0.5,0.8),(0.95,0.55,0.3)]
    sm = [toon(f"spine{i}", c, paint=0.04) for i, c in enumerate(spine_cols)]
    for t, z in enumerate((0.35, 0.95, 1.55, 2.15)):
        box(f"SHELF_{t}", (5.6, 0.4, 0.04), (3.0, D-0.22, z-0.02), wood)
        x = 0.25
        while x < 5.7:
            w = rnd.uniform(0.012, 0.03)
            box(f"SPINE_{t}_{int(x*1000)}", (w, 0.32, 0.31), (x, D-0.22, z+0.155), sm[rnd.randrange(8)])
            x += w + 0.002
    for xs in (0.2, 5.8):
        box(f"SHELF_SIDE_{xs}", (0.05, 0.42, 2.4), (xs, D-0.22, 1.2), wood)
    # crates of records on low tables (browsing bins)
    for i, x in enumerate((1.6, 3.2)):
        box(f"BIN_TABLE_{i}", (1.3, 0.8, 0.7), (x, 3.0, 0.35), wood, bevel=0.02)
        for k in range(14):
            box(f"BIN_{i}_LP{k}", (0.32, 0.01, 0.32), (x - 0.28 + (k//7)*0.6, 2.75 + (k%7)*0.07, 0.86), sm[(k*3+i)%8], rot=(-12,0,0))
    # counter + register + lamp
    box("COUNTER", (2.2, 0.7, 1.0), (6.6, 2.4, 0.5), wood, bevel=0.02)
    box("COUNTER_TOP", (2.3, 0.8, 0.05), (6.6, 2.4, 1.02), toon("rs_top", (0.3,0.2,0.18)))
    donor("CashRegister_01", (6.9, 2.5, 1.05), height=0.3, rot=(0,0,180))
    donor("desk_lamp_arm_01", (6.0, 2.6, 1.05), height=0.5, rot=(0,0,160))
    # turntable
    box("TURNTABLE", (0.45, 0.35, 0.1), (7.3, 2.3, 1.1), toon("tt", (0.15,0.14,0.16)))
    cyl("PLATTER", 0.15, 0.02, (7.25, 2.3, 1.16), toon("vinyl", (0.06,0.06,0.08)), verts=32)
    # hosting corner (front-right) -> stage at evening
    box("STAGE", (2.4, 2.0, 0.25 if evening else 0.02), (6.6, 4.6, 0.12 if evening else 0.01), toon("stage", (0.42,0.24,0.26)))
    for sx in (5.6, 7.6):
        box(f"SPEAKER_{sx}", (0.45, 0.4, 0.9), (sx, 5.4, 0.7 if evening else 0.45), toon("speaker", (0.12,0.11,0.13)), bevel=0.02)
        cyl(f"SPEAKER_CONE_{sx}", 0.13, 0.02, (sx, 5.19, 0.75 if evening else 0.5), toon("cone", (0.3,0.3,0.32)), rot=(90,0,0), verts=20)
    if evening:
        cyl("MIC_STAND", 0.012, 1.5, (6.6, 4.3, 1.0), toon("chrome", (0.75,0.75,0.82)), verts=8)
        sphere("MIC", 0.04, (6.6, 4.25, 1.78), toon("mic", (0.2,0.2,0.22)), scale=(1,1,1.4))
        bulb = glow("bulb", (1.0,0.85,0.55), 5.0)
        catenary("STAGE_LIGHTS", (5.3, 5.8, 2.9), (7.9, 3.6, 2.9), 0.3, 20, toon("wire", (0.1,0.1,0.12)), bulbs=(bulb, 2, 0.03))
    # posters + storefront window (left wall)
    for k, (y, z) in enumerate(((1.2, 2.2), (2.0, 2.3), (4.6, 2.2))):
        lit_plane(f"RS_POSTER_{k}", f"poster_{(k*4+1)%12}.png", (0.5, 0.7), (0.005, y, z), (90, 0, -90))
    box("SHOP_WINDOW", (0.12, 3.0, 1.8), (0.0, 2.6, 1.3), glow("rs_win", A.TOD["evening" if evening else "day"]["sky_hor"], 1.3 if not evening else 0.6))
    if evening:
        A.point("STAGE_SPOT", (6.6, 3.0, 3.0), 400, (1.0,0.75,0.55), 0.3)
        A.point("ROOM_WARM", (3.0, 2.0, 2.8), 200, (1.0,0.7,0.5), 1.0)
        A.point("BACK_FILL", (4.0, 5.0, 2.8), 120, (0.7,0.5,0.9), 1.0)
    else:
        A.point("CEIL_FILL", (4.0, 3.0, 3.0), 500, (1.0,0.95,0.88), 2.0, kind="AREA")
        A.point("LAMP_WARM", (6.0, 2.6, 1.5), 60, (1.0,0.8,0.5), 0.2)
        s_ = A.sun(strength=4); s_.rotation_euler = (math.radians(60), 0, math.radians(-90))
    # BOOK: near browsing crate frame-left for 103/110 drift
    box("BOOK_CRATE", (0.6, 0.45, 0.45), (2.7, 0.8, 1.05), toon("crate", (0.75,0.55,0.35)), bevel=0.01, collection="BOOK")
    for k in range(8):
        box(f"BOOK_LP{k}", (0.32, 0.01, 0.32), (2.7, 0.66 + k*0.04, 1.33), sm[k%8], rot=(-15,0,0), collection="BOOK")
    box("BOOK_CRATE_STAND", (0.5, 0.4, 0.82), (2.7, 0.8, 0.41), wood, collection="BOOK")
    fw = box("WALL_FRONT", (W, 0.1, H), (W/2, -0.6, H/2), wall); fw.visible_camera = False
    A.camera("CAM_103_MS_DRIFT", (3.4, -0.1, 1.5), (4.6, D, 1.3), lens=30)            # MS eye-level, drift left (wide plate)
    A.camera("CAM_110_STAGE_DRIFT", (4.2, 0.6, 1.4), (6.6, 5.2, 1.3), lens=28)        # MS eye-level, drift right
    A.camera("CAM_PLAN_TOP", (W/2, D/2, 14), (W/2, D/2+0.001, 0), lens=50)
    return ["CAM_103_MS_DRIFT", "CAM_110_STAGE_DRIFT"]

LOCATIONS = {
    "tammy_room": tammy_room, "quezada_room": quezada_room, "quickie_mart": quickie_mart,
    "skate_park": skate_park, "alley_rooftop": alley_rooftop, "town_street": town_street,
    "record_shop": record_shop,
}
