"""Tammy v2 HAIR: anime clump meshes on bone chains, physics by Wiggle 2 (vendored, GPL-3).

  * LAYOUT (this file): every clump is laid ON the body by ray casts against the body + dress
    (it hangs from the most protruding surface downward, never through it); that drape is the
    chain bones' REST pose, so the rig drapes correctly even with physics off.
  * PHYSICS (third_party/blender-wiggle-2, pinned commit, Dream Girl Blender-5 patch): spring
    bones with stiffness toward the rest drape, damping, gravity, MESH COLLIDERS (skinned
    low-poly proxies of the body + dress in collection TAMMY_HAIR_COLLIDERS: head, neck,
    shoulders, chest, back, arms) and a real Blender WIND force field (TAMMY_wind).
    tools/rig/v2/bake_hair.py steps the frames and keys the result (bake the sim).
  * MESH: flat lens-section clumps with pointed tips + 2 tapered tip strands each (anime
    "split tips"), angel-ring highlight cards on the crown, rigid V4 side-swept bangs, scalp cap.
Technique sources: docs/research/tammy-3d-anime-v2-research.md.
"""
import math

import bmesh
import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

SEG = 0.035


def collider_bvh(objs):
    verts, polys = [], []
    for o in objs:
        bm = bmesh.new()
        bm.from_mesh(o.data)
        bm.transform(o.matrix_world)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        off = len(verts)
        verts += [v.co.copy() for v in bm.verts]
        polys += [tuple(v.index + off for v in f.verts) for f in bm.faces]
        bm.free()
    return BVHTree.FromPolygons(verts, polys)


def push_out(p, r, bvh):
    hit = bvh.find_nearest(Vector(p), 0.3)
    if hit[0] is None:
        return np.asarray(p, float)
    q, n = np.array(hit[0]), np.array(hit[1])
    d = float((p - q) @ n)
    return p + n * (r - d) if d < r else np.asarray(p, float)


def resample(path, seg):
    path = np.asarray(path, float)
    d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1))])
    n = max(2, int(round(d[-1] / seg)) + 1)
    t = np.linspace(0, d[-1], n)
    return np.stack([np.interp(t, d, path[:, k]) for k in range(3)], 1)


def ribbon(pts, w0, w1, depth, bvh, seg=10, sub=3, taper_pow=1.0, flat=True):
    """lens-section ribbon along pts (Catmull-subdivided), laid flat on the nearest body surface"""
    pts = np.asarray(pts, float)
    # catmull subdivision for a smooth clump
    Pp = np.concatenate([[2 * pts[0] - pts[1]], pts, [2 * pts[-1] - pts[-2]]])
    C = []
    for i in range(len(pts) - 1):
        p0, p1, p2, p3 = Pp[i], Pp[i + 1], Pp[i + 2], Pp[i + 3]
        for t in np.linspace(0, 1, sub, endpoint=False):
            t2, t3 = t * t, t * t * t
            C.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2 + (-p0 + 3 * p1 - 3 * p2 + p3) * t3))
    C.append(pts[-1])
    C = np.array(C)
    n = len(C)
    verts, faces, ring_t = [], [], []
    prevS = None
    for i in range(n):
        T = C[min(i + 1, n - 1)] - C[max(i - 1, 0)]
        T /= np.linalg.norm(T) + 1e-9
        hit = bvh.find_nearest(Vector(C[i]), 0.3) if flat else (None,)
        if hit[0] is not None:
            nrm = np.array(hit[1])
        else:
            nrm = np.array([0, 1.0, 0])
        out = nrm - T * (nrm @ T)
        out /= np.linalg.norm(out) + 1e-9
        S = np.cross(T, out)
        S /= np.linalg.norm(S) + 1e-9
        if prevS is not None and S @ prevS < 0:
            S, out = -S, -out
        prevS = S
        t = i / (n - 1)
        w = w0 + (w1 - w0) * (t ** taper_pow)
        for k in range(seg):
            a = 2 * math.pi * k / seg
            verts.append(C[i] + S * math.cos(a) * w * 0.5 + out * math.sin(a) * w * 0.5 * depth)
            ring_t.append(t)
    for i in range(n - 1):
        for k in range(seg):
            a, b = i * seg + k, i * seg + (k + 1) % seg
            faces.append((a, b, b + seg, a + seg))
    faces.append(tuple(range(seg))[::-1])
    verts.append(C[-1] + (C[-1] - C[-2]) * 0.5)
    ring_t.append(1.0)
    ti = len(verts) - 1
    base = (n - 1) * seg
    for k in range(seg):
        faces.append((base + k, base + (k + 1) % seg, ti))
    return verts, faces, ring_t


def chain_to_bones(arm, name, pts, parent_name):
    """edit-mode: connected bone chain through pts"""
    E = arm.data.edit_bones
    names = []
    par = E[parent_name]
    for j in range(len(pts) - 1):
        b = E.new("%s_%02d" % (name, j))
        b.head, b.tail = Vector(pts[j]), Vector(pts[j + 1])
        b.parent = par
        b.use_connect = j > 0
        b.use_deform = True
        names.append(b.name)
        par = b
    return names




def scalp_pt(HCc, HR, th, ph, k=1.0):
    """theta 0 = front (-Y), + toward her left (+X); phi = elevation"""
    return HCc + np.array([math.sin(th) * math.cos(ph) * HR[0], -math.cos(th) * math.cos(ph) * HR[1], math.sin(ph) * HR[2]]) * k


def build_hair(arm, body, layout_objs, HCc, HR, L, sheet, log=print):
    """L: landmarks (z_eye, z_chin, z_crown, z_brow, z_sh, z_bust, z_waist, z_hip, face_hw, cy)."""
    bvh = collider_bvh(layout_objs)
    cy = L["cy"]

    def surf_r(ab, z):
        o = Vector((math.sin(ab), -math.cos(ab), 0.0))
        org = Vector((0.0, cy, z)) + o * 0.8
        hit = bvh.ray_cast(org, -o, 0.8)
        return None if hit[0] is None else 0.8 - hit[3]

    def drape(start_pts, ab, z_end, r_off, slack=0.006):
        """continue a clump from its last head point straight down along body angle ab, resting on
        the outermost surface (hair hangs from the most protruding point, eases in by <= slack/step)"""
        pts = [np.array(p, float) for p in start_pts]
        o = np.array([math.sin(ab), -math.cos(ab), 0.0])
        last = pts[-1]
        rr = float((last - np.array([0, cy, last[2]])) @ o)
        lat = last - np.array([0, cy, last[2]]) - o * rr          # sideways offset kept from the head
        z = last[2]
        while z - SEG > z_end:
            z -= SEG
            sr = surf_r(ab, z)
            want = (sr + r_off) if sr is not None else rr
            rr = max(want, rr - slack)
            lat = lat * 0.9
            p = np.array([0, cy, z]) + o * rr + lat
            pts.append(push_out(p, r_off, bvh))
        return resample(np.array(pts), SEG)

    S_ = sheet.v
    SF_S = 1.65 / (726.0 - 108.0)
    bkd = S_["BK"]
    rows = {r: np.nonzero(bkd["blue"][r])[0] for r in range(bkd["blue"].shape[0])}

    def bk_bottom_z(x):
        X = -x / SF_S + sheet.cx["BK"] - bkd["x0"]
        best = None
        for r, xs in rows.items():
            if len(xs) and np.any(np.abs(xs - X) < 3):
                best = r if best is None else max(best, r)
        return None if best is None else (726.0 - (best + bkd["y0"])) * SF_S

    clumps = []
    # ---- back mass (settei BK: one sleek straight sheet to the lower back): 2 overlapping layers
    for layer, (n_, w_, r_off, ph) in enumerate(((10, 0.068, 0.016, 0.50), (9, 0.062, 0.008, 0.20))):
        for i, th in enumerate(np.linspace(math.radians(126), math.radians(234), n_)):
            th = th + (0.0 if layer == 0 else math.radians(6))
            ab = math.pi + (th - math.pi) * 0.80
            head_pts = [scalp_pt(HCc, HR, th, ph, 1.0), scalp_pt(HCc, HR, th, 0.0, 1.07), scalp_pt(HCc, HR, th, -0.45, 1.08)]
            zb = bk_bottom_z(head_pts[-1][0])
            z_end = (zb if zb is not None else L["z_waist"] - 0.04) - 0.01 * layer + 0.012 * math.sin(i * 2.4)
            pts = drape(head_pts, ab, z_end, r_off)
            clumps.append(dict(kind="back", pts=pts, w=w_, depth=0.26, r=r_off))
    # ---- front locks (V4/settei: straight locks in front of both shoulders, over the chest)
    for side, specs in ((1, ((1.30, 0.52, L["z_bust"] - 0.10), (1.55, 0.78, L["z_bust"] - 0.05))),
                        (-1, ((1.30, 0.52, L["z_bust"] - 0.06), (1.55, 0.78, L["z_bust"] - 0.02)))):
        for th, ab, ze in specs:
            th, ab = th * side, ab * side
            head_pts = [scalp_pt(HCc, HR, th, 0.55, 1.0), scalp_pt(HCc, HR, th, 0.05, 1.10), scalp_pt(HCc, HR, th * 0.97, -0.40, 1.12)]
            pts = drape(head_pts, ab, ze, 0.012, slack=0.010)
            clumps.append(dict(kind="front", pts=pts, w=0.052, depth=0.30, r=0.012))
    # ---- bangs (V4): side part on her right; fringe swept across the forehead to her left temple
    z_eye, z_brow = L["z_eye"], L["z_brow"]
    for th0, th1, ztip, w_ in ((-0.30, 0.55, z_brow - 0.004, 0.050), (-0.18, 0.80, z_eye + 0.004, 0.054),
                               (-0.05, 1.02, z_eye - 0.016, 0.050), (0.10, 1.20, z_eye - 0.035, 0.046),
                               (-0.42, -0.85, z_eye - 0.030, 0.046), (-0.55, -1.05, z_eye - 0.055, 0.042)):
        root = scalp_pt(HCc, HR, th0, math.radians(68), 1.02)
        mid = scalp_pt(HCc, HR, (th0 + th1) / 2, math.radians(38), 1.13)
        phi_t = math.asin(max(-0.9, min(0.9, (ztip - HCc[2]) / (HR[2] * 1.12))))
        tip = scalp_pt(HCc, HR, th1, phi_t, 1.14)
        bp = resample(np.array([root, mid, tip]), 0.02)
        bp = np.array([bp[0]] + [push_out(q, w_ * 0.2 + 0.004, bvh) for q in bp[1:]])
        clumps.append(dict(kind="bang", pts=bp, w=w_, depth=0.30, r=0.0))
    nsim = sum(c["kind"] != "bang" for c in clumps)
    log("hair layout: %d clumps (%d on spring chains, %d rigid bangs), laid on the body by ray casts" % (len(clumps), nsim, len(clumps) - nsim))
    # ---- chain bones (rest = drape)
    for o in bpy.context.view_layer.objects:
        o.select_set(o == arm)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode="EDIT")
    info = []
    for i, c in enumerate(clumps):
        if c["kind"] != "bang":
            pb_ = list(c["pts"][::2])
            if len(c["pts"]) % 2 == 0:
                pb_.append(c["pts"][-1])
            c["bones"] = chain_to_bones(arm, "HAIR_%s_%02d" % (c["kind"], i), np.array(pb_), "head")
            info.append(dict(bones=c["bones"], radius=round(c["w"] * c["depth"] * 0.5 + 0.003, 4)))
    bpy.ops.object.mode_set(mode="OBJECT")
    # ---- meshes
    verts, faces, wts, tag = [], [], [], []

    def add_rib(vv, ff, rt, c, tg, t_scale=1.0):
        off = len(verts)
        verts.extend(tuple(v) for v in vv)
        faces.extend(tuple(i + off for i in f) for f in ff)
        if c["kind"] != "bang":
            nb = len(c["bones"])
            for t in rt:
                x = min(1.0, t * t_scale) * nb - 0.5
                j0 = int(np.clip(math.floor(x), 0, nb - 1))
                j1 = min(nb - 1, j0 + 1)
                f_ = float(np.clip(x - j0, 0, 1))
                wts.append([(c["bones"][j0], 1 - f_), (c["bones"][j1], f_)] if j1 != j0 else [(c["bones"][j0], 1.0)])
        else:
            wts.extend([[("head", 1.0)]] * len(vv))
        tag.extend([tg] * len(vv))
    for c in clumps:
        tg = {"bang": 2.0, "front": 3.0, "back": 4.0}[c["kind"]]
        vv, ff, rt = ribbon(c["pts"], c["w"], c["w"] * 0.05, c["depth"], bvh, taper_pow=3.0 if c["kind"] != "bang" else 1.6)
        add_rib(vv, ff, rt, c, tg)
        if c["kind"] == "bang":
            continue
        # two tapered tip strands per clump (split anime tips)
        P = np.asarray(c["pts"], float)
        n = len(P)
        k0 = int(n * 0.5)
        for sgn, ext in ((-1, 0.035), (1, 0.020)):
            sub = []
            for j in range(k0, n):
                T = P[min(j + 1, n - 1)] - P[max(j - 1, 0)]
                T /= np.linalg.norm(T) + 1e-9
                hit = bvh.find_nearest(Vector(P[j]), 0.3)
                nrm = np.array(hit[1]) if hit[0] is not None else np.array([0, 1.0, 0])
                lat = np.cross(T, nrm)
                lat /= np.linalg.norm(lat) + 1e-9
                sub.append(P[j] + lat * sgn * c["w"] * 0.30 + nrm * 0.002)
            d = sub[-1] - sub[-2]
            sub.append(sub[-1] + d / (np.linalg.norm(d) + 1e-9) * ext)
            vv, ff, rt = ribbon(np.array(sub), c["w"] * 0.34, 0.0005, 0.35, bvh, seg=6, sub=2, taper_pow=1.6)
            off_t = k0 / (n - 1)
            rt2 = [off_t + t * (1 - off_t) for t in rt]
            add_rib(vv, ff, rt2, c, tg)
    # ---- scalp cap
    bmc = bmesh.new()
    bmc.from_mesh(body.data)
    dl = bmc.verts.layers.deform.active
    gi = body.vertex_groups["head"].index

    def hairline(p):
        f = (1 + math.cos(math.atan2(p[0] - HCc[0], -(p[1] - HCc[1])))) / 2
        return (L["z_brow"] + 0.012) * f + (L["z_chin"] + 0.01) * (1 - f)
    kill = [v for v in bmc.verts if not (v[dl].get(gi, 0) > 0.85 and v.co.z > hairline(v.co))]
    bmesh.ops.delete(bmc, geom=kill, context="VERTS")
    bmc.normal_update()
    for v in bmc.verts:
        rel = max(0.0, (v.co.z - L["z_eye"]) / (L["z_crown"] - L["z_eye"]))
        v.co = v.co + v.normal * (0.007 + 0.012 * rel)
    for _ in range(3):
        bmesh.ops.smooth_vert(bmc, verts=bmc.verts, factor=0.5, use_axis_x=True, use_axis_y=True, use_axis_z=True)
    bmc.verts.ensure_lookup_table()
    off = len(verts)
    verts.extend(tuple(v.co) for v in bmc.verts)
    faces.extend(tuple(v.index + off for v in f.verts) for f in bmc.faces)
    wts.extend([[("head", 1.0)]] * len(bmc.verts))
    tag.extend([1.0] * len(bmc.verts))
    bmc.free()
    # ---- angel-ring highlight cards (UTS "Angel Ring" idea, as geometry): zig-zag strip over the crown
    NT = 56
    ths = np.linspace(-2.7, 2.7, NT)
    hv = []
    for j, th in enumerate(ths):
        up = scalp_pt(HCc, HR, th, 0.66, 1.17)
        dn = scalp_pt(HCc, HR, th, 0.54 - (0.07 if j % 2 else 0.0), 1.175)
        hv += [up, dn]
    off = len(verts)
    verts.extend(tuple(v) for v in hv)
    for j in range(NT - 1):
        a0 = off + 2 * j
        faces.append((a0, a0 + 2, a0 + 3, a0 + 1))
    wts.extend([[("head", 1.0)]] * len(hv))
    tag.extend([5.0] * len(hv))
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
    log("hair mesh: %d verts, %d faces (clumps + split tip strands + cap + angel-ring cards)" % (len(verts), len(faces)))
    return HAIR, info, np.array(tag), clumps


def load_wiggle(repo):
    import importlib.util
    import os
    import sys
    if "wiggle_2" in sys.modules and hasattr(bpy.types.PoseBone, "wiggle_tail"):
        return sys.modules["wiggle_2"]
    path = os.path.join(repo, "third_party", "blender-wiggle-2", "wiggle_2.py")
    spec = importlib.util.spec_from_file_location("wiggle_2", path)
    W = importlib.util.module_from_spec(spec)
    sys.modules["wiggle_2"] = W
    spec.loader.exec_module(W)
    W.register()
    return W


def setup_wiggle(arm, info, collider_coll, wind_obj):
    """Wiggle 2 spring settings on every hair chain bone (stiffer at the root)."""
    for o in bpy.context.view_layer.objects:
        o.select_set(o == arm)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode="POSE")
    bpy.ops.pose.select_all(action="DESELECT")     # Wiggle copies edits to selected bones: keep none selected
    bpy.context.scene.wiggle_enable = True
    bpy.context.scene.wiggle.iterations = 4
    arm.wiggle_enable = True
    for ch in info:
        n = len(ch["bones"])
        for j, name in enumerate(ch["bones"]):
            pb = arm.pose.bones[name]
            if j < 2:                      # scalp segments ride the head rigidly (no sim, no collision)
                pb.wiggle_tail = False
                continue
            t = (j - 2) / max(1, n - 3)
            pb.wiggle_tail = True
            pb.wiggle_mass = 1.0
            # stiff near the scalp (follows the head, VRM-style), soft at the tips so gravity +
            # the body collider keep the ends lying on the back/shoulders instead of swinging as rods
            pb.wiggle_stiff = 1600.0 * (1 - t) ** 2 + 90.0 * t
            pb.wiggle_damp = 5.0
            pb.wiggle_gravity = 1.0
            pb.wiggle_stretch = 0.0
            pb.wiggle_collider_type = "Collection"
            pb.wiggle_collider_collection = collider_coll
            pb.wiggle_radius = ch["radius"] + 0.006   # + dress thickness: the body proxy is the only collider
            pb.wiggle_friction = 0.5
            pb.wiggle_bounce = 0.0
            if wind_obj is not None:
                pb.wiggle_wind_ob = wind_obj
                pb.wiggle_wind = 1.0
    bpy.ops.object.mode_set(mode="OBJECT")
