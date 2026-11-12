"""Tammy v3 HAIR = the v1 hair SHAPE (owner: "V1 hair was shaped better ... I just wanted you to upgrade it"),
upgraded with spring-bone physics, body collision and wind.

SHAPE: the exact v1 recipe from tools/rig/build_tammy_rig.py (lines ~921-1015) - scalp cap, 13 bangs
swept to her left, 3+3 straight front locks over the bust, 17 straight back locks ear-to-ear down to
the hips, same tube sections / widths / tapers / control points. Only change to the geometry: the
layout rays hit the body + dress + chokers (v1 hit the body only), so locks rest ON the knit, never in it.

UPGRADE (on top of the shape, never replacing it):
  * every front/back lock gets a connected bone chain through its own centre line (rest = the v1 drape),
    the scalp part of each chain is rigid (rides the head), the rest is Wiggle 2 spring bones;
  * one collider = the skinned body proxy (TAMMY_collider_body; the dress is NOT a collider - open
    meshes made v2 explode), bone radius = lock half-thickness + dress allowance;
  * TAMMY_wind force field drives every simulated bone.
If physics breaks the silhouette, the physics settings are wrong, not the shape (stiffness is set so the
locks hold the v1 lines and sway around them).
"""
import math

import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
import bmesh

SEG = 0.07          # longer spring segments = smooth bends (short ones kinked on the bust)


def layout_bvh(objs):
    verts, polys = [], []
    for o in objs:
        bm = bmesh.new()
        bm.from_mesh(o.data)
        bm.transform(o.matrix_world)
        off = len(verts)
        verts += [v.co.copy() for v in bm.verts]
        polys += [tuple(v.index + off for v in f.verts) for f in bm.faces]
        bm.free()
    return BVHTree.FromPolygons(verts, polys)


def catmull(pts, n):
    pts = [np.array(p, float) for p in pts]
    P_ = [pts[0] + (pts[0] - pts[1])] + pts + [pts[-1] + (pts[-1] - pts[-2])]
    out = []
    segs = len(pts) - 1
    for i in range(segs):
        p0, p1, p2, p3 = P_[i], P_[i + 1], P_[i + 2], P_[i + 3]
        for t in np.linspace(0, 1, n, endpoint=(i == segs - 1)):
            t2, t3 = t * t, t * t * t
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2 + (-p0 + 3 * p1 - 3 * p2 + p3) * t3))
    return np.array(out)


def strand_mesh(path, w0, w1, HC, depth=0.38, axis_ref=None, seg=12, taper_pow=1.0, tip=True):
    """v1 tube: flattened elliptic section along a path; width tapers w0 -> w1. Returns verts, faces, ring t"""
    path = np.asarray(path)
    n = len(path)
    verts, faces, rt = [], [], []
    for i in range(n):
        t = i / (n - 1)
        T = path[min(i + 1, n - 1)] - path[max(i - 1, 0)]
        T /= np.linalg.norm(T) + 1e-9
        if axis_ref is not None:
            out_dir = path[i] - np.asarray(axis_ref)
        else:
            out_dir = path[i] - np.array([0.0, HC[1], path[i][2]])
        out_dir = out_dir - T * np.dot(out_dir, T)
        if np.linalg.norm(out_dir) < 1e-6:
            out_dir = np.array([0, -1.0, 0])
        out_dir /= np.linalg.norm(out_dir) + 1e-9
        S = np.cross(T, out_dir)
        S /= np.linalg.norm(S) + 1e-9
        w = w0 + (w1 - w0) * (t ** taper_pow)
        for k in range(seg):
            a = 2 * math.pi * k / seg
            verts.append(path[i] + S * math.cos(a) * w * 0.5 + out_dir * math.sin(a) * w * 0.5 * depth)
            rt.append(t)
    for i in range(n - 1):
        for k in range(seg):
            a, b = i * seg + k, i * seg + (k + 1) % seg
            faces.append((a, b, b + seg, a + seg))
    faces.append(tuple(range(seg))[::-1])
    if tip:
        verts.append(path[-1] + (path[-1] - path[-2]) * 0.6)
        rt.append(1.0)
        ti = len(verts) - 1
        base = (n - 1) * seg
        for k in range(seg):
            faces.append((base + k, base + (k + 1) % seg, ti))
    else:
        faces.append(tuple(range((n - 1) * seg, n * seg)))
    return verts, faces, rt


def resample(path, seg):
    path = np.asarray(path, float)
    d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1))])
    n = max(2, int(round(d[-1] / seg)) + 1)
    t = np.linspace(0, d[-1], n)
    return np.stack([np.interp(t, d, path[:, k]) for k in range(3)], 1), d[-1]


def build_hair(arm, body, layout_objs, HC, HCc, HR, FACE, L, face_front_y, log=print):
    """L: z_chin, z_brow, z_sh, z_bust, z_waist, z_hip, sh_x"""
    bvh = layout_bvh(layout_objs)
    Z_CHIN, z_brow, Z_SH, Z_BUST, Z_WAIST, Z_HIP, SH_X = (L[k] for k in ("z_chin", "z_brow", "z_sh", "z_bust", "z_waist", "z_hip", "sh_x"))

    def surf_y(x, z, front=True, default=None):
        o = Vector((x, -2.0 if front else 2.0, z))
        d = Vector((0, 1.0 if front else -1.0, 0))
        hit = bvh.ray_cast(o, d, 4.0)
        return hit[0].y if hit[0] is not None else default

    def scalp(theta, phi, k=1.0):
        return HCc + np.array([math.sin(theta) * math.cos(phi) * HR[0], -math.cos(theta) * math.cos(phi) * HR[1], math.sin(phi) * HR[2]]) * k

    locks = []          # dict(kind, path, mesh args)
    # ---- bangs (v1): 13 locks across the forehead, swept slightly to her left, tips at the brows/eyes
    for i, th in enumerate(np.linspace(-1.15, 1.15, 13)):
        edge = abs(th) / 1.15
        root = scalp(th * 0.55, math.radians(62), 1.05)
        mid = scalp(th * 0.85, math.radians(30), 1.13)
        tip_z = z_brow - 0.012 - 0.02 * (1 - edge) * (0.6 + 0.4 * math.sin(i * 1.7) ** 2) + 0.045 * edge ** 2
        tip = scalp(th, math.asin(max(-0.9, min(0.9, (tip_z - HCc[2]) / (HR[2] * 1.1)))), 1.12)
        tip[0] += 0.012
        tip[2] += 0.007          # v3: tips 7 mm higher than v1 so the larger V4 eyes read under the fringe
        if abs(th) < 0.9:
            tip[1] = min(tip[1], face_front_y - 0.006)
        locks.append(dict(kind="bang", path=catmull([root, mid, tip], 7), w0=0.034 - 0.006 * edge, w1=0.004, depth=0.45, axis_ref=HCc, tp=1.0))
    # ---- side locks (v1): in front of the shoulders, down to the bust
    for side in (-1, 1):
        for j, (th, xo, zend, w) in enumerate(((1.30, 0.0, Z_BUST - 0.02, 0.05), (1.55, 0.03, Z_BUST + 0.03, 0.055), (1.78, 0.05, Z_BUST - 0.06, 0.05))):
            root = scalp(side * th * 0.8, math.radians(55), 1.05)
            p1 = scalp(side * th, math.radians(0), 1.16)
            x2 = side * (FACE["hw"] / 2 + 0.035 + xo * 0.4)
            p2 = np.array([x2, (surf_y(x2, Z_CHIN - 0.04, True, HC[1]) or HC[1]) - 0.03, Z_CHIN - 0.03])
            x3 = side * (SH_X * 0.75 + xo)
            y3 = surf_y(x3, Z_SH - 0.03, True, None)
            p3 = np.array([x3, (y3 if y3 is not None else HC[1] - 0.05) - 0.035, Z_SH - 0.03])
            x4 = side * (SH_X * 0.85 + xo)
            y4 = surf_y(x4, zend, True, None)
            p4 = np.array([x4, (y4 if y4 is not None else HC[1] - 0.12) - 0.03, zend])
            locks.append(dict(kind="front", path=catmull([root, p1, p2, p3, p4], 8), w0=w * 0.7, w1=0.008, depth=0.42, axis_ref=None, tp=2.0))
    # ---- back drape (v1): 17 locks ear to ear around the back, straight down to the hips
    z_end_back = Z_HIP - 0.06
    for i, th in enumerate(np.linspace(math.radians(100), math.radians(260), 17)):
        # K11 (Kumo split strands): the v1 ends all shared one height (z_end_back) and the
        # 0.07 m tubes overlapped their ~0.044 m spacing, so the 17 locks fused into a flat
        # curtain with a dead-straight bottom edge. Stagger the ends (longest at the centre
        # back, +/-18 mm alternation so no two neighbours share an end), fan the locks
        # slightly apart as they descend, and narrow the tubes so they read as separate strands.
        z_end_i = z_end_back + 0.045 * math.cos((i - 8) / 8.0 * math.pi / 2) + (0.018 if i % 2 else -0.018)
        fan_i = 1.0 + 0.04 * math.sin(i * 2.1)
        root = scalp(th, math.radians(45), 1.04)
        p1 = scalp(th, math.radians(-5), 1.14)
        sx = math.sin(th)
        pts = [root, p1]
        # v1 control heights + spreads; v3 hangs the sheet from the most protruding point below the
        # shoulder blades (shoulder blades -> butt: never dips into the waist and through the dress)
        ctrl = ((Z_CHIN - 0.04, 0.85), (Z_SH, 1.0), (Z_BUST, 1.05), (Z_WAIST, 1.08), (z_end_i, 1.10))
        zs = [c[0] for c in ctrl]
        sp = [c[1] for c in ctrl]
        y_prev = None
        for zz in np.linspace(Z_CHIN - 0.04, z_end_i, 14):
            spread = float(np.interp(-zz, [-z for z in zs], sp))
            x = sx * SH_X * 1.25 * spread * fan_i
            yb = None
            for dx in (0.0, -0.012, 0.012):
                q = surf_y(x * 0.9 + dx, zz, False, None)
                if q is not None:
                    yb = q if yb is None else max(yb, q)
            if yb is None:
                yb = HC[1] + 0.06
            y = max(yb + 0.03, HC[1] + 0.02)
            if y_prev is not None and zz < Z_SH:
                y = max(y, y_prev - 0.006)          # eases toward the body by <= 6 mm per step (hangs, doesn't hug)
            y_prev = y
            pts.append(np.array([x, y, zz]))
        locks.append(dict(kind="back", path=catmull(pts, 3), w0=0.05, w1=0.016, depth=0.32, axis_ref=None, tp=3.0))
    # ---- v3 clearance pass: every simulated lock's centre line ends >= (half thickness + 9 mm) outside the
    #      body / dress / chokers below the jaw, so the springs never START inside the collider (that start
    #      state is what made side locks explode). Nearest-point push, smoothed, 4 passes: shape kept.
    def push_out(p, r):
        hit = bvh.find_nearest(Vector(p), 0.3)
        if hit[0] is None:
            return p
        q, n = np.array(hit[0]), np.array(hit[1])
        d = float((p - q) @ n)
        return p + n * (r - d) if d < r else p
    for lk in locks:
        if lk["kind"] == "bang":
            continue
        P = np.array(lk["path"], float)
        r = lk["w0"] * lk["depth"] * 0.5 + 0.009
        below = P[:, 2] < Z_CHIN - 0.01
        for _ in range(4):
            Q = P.copy()
            for i in np.where(below)[0]:
                Q[i] = push_out(P[i], r)
            Q[1:-1] = np.where(below[1:-1, None], 0.25 * Q[:-2] + 0.5 * Q[1:-1] + 0.25 * Q[2:], Q[1:-1])
            P = Q
        for i in np.where(below)[0]:
            P[i] = push_out(P[i], r)
        lk["path"] = P
    # K11 (second pass): alternate the back locks' depth by +/-4 mm below the chin, so
    # adjacent tubes sit at different depths and read as separate strands instead of one
    # fused sheet. The clearance pass leaves every lock >=14 mm outside the body, so a
    # 4 mm shift never dips a lock into the collider (Wiggle bones carry +6 mm radius).
    for _bi, _lk in enumerate([lk for lk in locks if lk["kind"] == "back"]):
        _P = np.array(_lk["path"], float)
        _m = _P[:, 2] < Z_CHIN - 0.01
        _P[_m, 1] += 0.004 if _bi % 2 else -0.004
        _lk["path"] = _P
    # ---- chain bones through each simulated lock's centre line (rest pose = the v1 drape)
    for o in bpy.context.view_layer.objects:
        o.select_set(o == arm)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode="EDIT")
    E = arm.data.edit_bones
    info = []
    for li, lk in enumerate(locks):
        if lk["kind"] == "bang":
            continue
        pts, total = resample(lk["path"], SEG)
        names, par, rigid = [], E["head"], 0
        for j in range(len(pts) - 1):
            b = E.new("HAIR_%s_%02d_%02d" % (lk["kind"], li, j))
            b.head, b.tail = Vector(pts[j]), Vector(pts[j + 1])
            b.parent = par
            b.use_connect = j > 0
            b.use_deform = True
            names.append(b.name)
            par = b
            if pts[j + 1][2] > Z_CHIN - 0.005:          # still on the head: rides the skull rigidly
                rigid = j + 1
        lk["bones"], lk["total"] = names, total
        lk["bone_s"] = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))])
        info.append(dict(bones=names, rigid=max(1, rigid), kind=lk["kind"], gravity=0.55 if lk["kind"] == "front" else 1.0,
                         radius=round(lk["w0"] * lk["depth"] * 0.5 + 0.003, 4)))
    bpy.ops.object.mode_set(mode="OBJECT")
    # ---- meshes (exact v1 sections) + weights along each lock's arc length
    verts, faces, wts, tag, strand = [], [], [], [], []
    _bi = 0
    for lk in locks:
        vv, ff, rt = strand_mesh(lk["path"], lk["w0"], lk["w1"], HC, depth=lk["depth"], axis_ref=lk["axis_ref"], taper_pow=lk["tp"])
        off = len(verts)
        verts += [tuple(v) for v in vv]
        faces += [tuple(i + off for i in f) for f in ff]
        tg = {"bang": 2.0, "front": 3.0, "back": 4.0}[lk["kind"]]
        tag += [tg] * len(vv)
        if lk["kind"] == "back":
            # K16: per-strand tonal step (0.86-1.0, deterministic hash per back lock) so
            # adjacent tubes read as separate strands under the flat toon shading.
            _sh = 0.86 + 0.14 * ((math.sin(_bi * 12.9898) * 43758.5453) % 1.0)
            strand += [_sh] * len(vv)
            _bi += 1
        else:
            strand += [1.0] * len(vv)
        if lk["kind"] == "bang":
            wts += [[("head", 1.0)]] * len(vv)
            continue
        P = np.asarray(lk["path"])
        sp = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))])
        bs, nb = lk["bone_s"], len(lk["bones"])
        for t in rt:
            s = t * sp[-1]
            x = np.interp(s, bs, np.arange(len(bs))) - 0.5      # bone index space, blend at the joints
            j0 = int(np.clip(math.floor(x), 0, nb - 1))
            j1 = min(nb - 1, j0 + 1)
            f_ = float(np.clip(x - j0, 0, 1)) if x >= 0 else 0.0
            wts.append([(lk["bones"][j0], 1 - f_), (lk["bones"][j1], f_)] if j1 != j0 else [(lk["bones"][j0], 1.0)])
    # ---- scalp cap (v1): real scalp offset outward above a hairline (brow at the front, nape behind)
    bmc = bmesh.new()
    bmc.from_mesh(body.data)
    dl = bmc.verts.layers.deform.active
    gi = body.vertex_groups["head"].index

    def hairline(p):
        th = math.atan2(p[0] - HCc[0], -(p[1] - HCc[1]))
        fw = (1 + math.cos(th)) / 2
        return (z_brow + 0.010) * fw + (Z_CHIN - 0.012) * (1 - fw)
    kill = [v for v in bmc.verts if not (v[dl].get(gi, 0) > 0.85 and v.co.z > hairline(v.co))]
    bmesh.ops.delete(bmc, geom=kill, context="VERTS")
    bmc.normal_update()
    for v in bmc.verts:
        rel = max(0.0, (v.co.z - FACE["z_eye"]) / (FACE["z_crown"] - FACE["z_eye"]))
        v.co = v.co + v.normal * (0.006 + 0.010 * rel)
    for _ in range(3):
        bmesh.ops.smooth_vert(bmc, verts=bmc.verts, factor=0.5, use_axis_x=True, use_axis_y=True, use_axis_z=True)
    bmc.verts.ensure_lookup_table()
    off = len(verts)
    verts += [tuple(v.co) for v in bmc.verts]
    faces += [tuple(v.index + off for v in f.verts) for f in bmc.faces]
    wts += [[("head", 1.0)]] * len(bmc.verts)
    tag += [1.0] * len(bmc.verts)
    strand += [1.0] * len(bmc.verts)
    bmc.free()
    me = bpy.data.meshes.new("TAMMY_hair")
    me.from_pydata(verts, [], faces)
    me.update()
    me.validate()
    for p in me.polygons:
        p.use_smooth = True
    HAIR = bpy.data.objects.new("TAMMY_hair", me)
    groups = {}
    for i, wl in enumerate(wts):
        for n_, w in wl:
            if w > 0:
                g = groups.get(n_) or HAIR.vertex_groups.new(name=n_)
                groups[n_] = g
                g.add([i], float(w), "REPLACE")
    ta = me.attributes.new("hair_tag", "FLOAT", "POINT")
    ta.data.foreach_set("value", np.array(tag, np.float32))
    sa = me.attributes.new("hair_strand", "FLOAT", "POINT")
    sa.data.foreach_set("value", np.array(strand, np.float32))
    nsim = sum(len(c["bones"]) - c["rigid"] for c in info)
    log("hair v3 (v1 shape): %d verts; 13 bangs + 6 front + 17 back locks; %d chains, %d sim bones" % (len(verts), len(info), nsim))
    return HAIR, info, np.array(tag), locks


def setup_wiggle(arm, info, collider_coll, wind_obj, stiff_root=2600.0, stiff_tip=380.0):
    """Wiggle 2 spring settings: rigid on the scalp, stiff at the chin, softer to the tips; holds the v1 lines."""
    for o in bpy.context.view_layer.objects:
        o.select_set(o == arm)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode="POSE")
    bpy.ops.pose.select_all(action="DESELECT")
    bpy.context.scene.wiggle_enable = True
    bpy.context.scene.wiggle.iterations = 4
    arm.wiggle_enable = True
    for ch in info:
        n, r0 = len(ch["bones"]), ch["rigid"]
        for j, name in enumerate(ch["bones"]):
            pb = arm.pose.bones[name]
            if j < r0:
                pb.wiggle_tail = False
                continue
            t = (j - r0) / max(1, n - r0 - 1)
            pb.wiggle_tail = True
            pb.wiggle_mass = 1.0
            pb.wiggle_stiff = stiff_root * (1 - t) ** 2 + stiff_tip * t
            pb.wiggle_damp = 10.0
            pb.wiggle_gravity = ch.get("gravity", 1.0)
            pb.wiggle_stretch = 0.0
            pb.wiggle_collider_type = "Collection"
            pb.wiggle_collider_collection = collider_coll
            pb.wiggle_radius = ch["radius"] + 0.006
            pb.wiggle_friction = 0.5
            pb.wiggle_bounce = 0.0
            if wind_obj is not None:
                pb.wiggle_wind_ob = wind_obj
                pb.wiggle_wind = 1.0
    bpy.ops.object.mode_set(mode="OBJECT")
