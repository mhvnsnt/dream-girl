"""Sheet-driven fit for the Tammy v2 rig (runs inside Blender; numpy only).

The owner settei (rig/parts/tammy/{FR,SD,BK}) and the owner rig kit head (KIT head_front_bare)
DRIVE the 3D shape:
  * world <-> sheet mapping: one staging scale S (figure hair-top -> sole = FIG_H metres),
    FR: x = (X - cx_fr) * S ; SD (seen from -X, faces screen-right): y = y_ref - (X - X_ref) * S ;
    BK: x = -(X - cx_bk) * S ; all views z = (SOLE_Y - Y) * S.
  * body warp (MPFB mesh + bones, rest pose), blended per vertex by bone-group weights:
      arms / legs : limb-axis warp - joints go to the cut-part pivots, cross-section extents per
                    t-bin go to the cut part's extents (minus a clothing allowance);
      torso       : z landmark map (ankle, knee, hip, shoulder, chin) + per-row x extents (FR)
      everything  : per-row depth map from the SD silhouette (front edge + depth ratio).
  * head        : MPFB head re-shaped so its front silhouette is the owner kit head (hoops
                  removed) at settei size and its profile is the settei side face.
"""
import json
import os

import bpy
import numpy as np

FIG_H = 1.65                 # staging: hair top -> boot sole (NOT canon; V4 height is blank)
SOLE_Y, TOP_Y = 726.0, 108.0
S = FIG_H / (SOLE_Y - TOP_Y)
# landmarks measured on the settei (sheet px, Y) + pivots in the parts manifest
SHEET_Z = {"ankle": 700.0, "knee": 565.0, "hip": 440.0, "shoulder": 250.0, "chin": 208.0, "crown": 123.0}
KIT_CROWN, KIT_CHIN, KIT_W = 22.0, 268.0, 250.0


def zY(Y):
    return (SOLE_Y - np.asarray(Y, float)) * S


def load_rgba(path):
    im = bpy.data.images.load(path, check_existing=False)
    w, h = im.size
    a = np.array(im.pixels[:], dtype=np.float32).reshape(h, w, 4)[::-1]
    bpy.data.images.remove(im)
    return a


def is_blue(a):
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    return (b > r + 0.10) & (b > 0.27) & (b > g + 0.04)


class Sheet:
    def __init__(self, repo, char="tammy"):
        self.dir = os.path.join(repo, "rig", "parts", char)
        self.v = {}
        for view in ("FR", "TQ", "SD", "BK"):
            man = json.load(open(os.path.join(self.dir, view, "parts.json")))
            a = load_rgba(os.path.join(self.dir, view, man["full"]["file"]))
            bb = man["full"]["bbox_sheet_px"]
            self.v[view] = dict(man=man, rgba=a, alpha=a[..., 3] > 0.5, blue=is_blue(a) & (a[..., 3] > 0.5), x0=bb[0], y0=bb[1])
        fr = self.v["FR"]
        # symmetric axis of the figure: torso rows centroid (hands are not symmetric in the drawing)
        self.cx = {}
        for view in ("FR", "BK"):
            d = self.v[view]
            rows = d["alpha"][int(300 - d["y0"]):int(480 - d["y0"])]
            xs = np.nonzero(rows)[1]
            self.cx[view] = float(xs.mean()) + d["x0"]
        sd = self.v["SD"]
        h = sd["alpha"].shape[0]
        band = sd["alpha"][int(h * 0.80):int(h * 0.90)]
        self.sd_ankle_X = float(np.nonzero(band)[1].mean()) + sd["x0"]
        self.parts = {p["name"]: p for p in fr["man"]["parts"]}
        self.part_masks = {}
        for p in fr["man"]["parts"]:
            pa = load_rgba(os.path.join(self.dir, "FR", p["file"]))
            self.part_masks[p["name"]] = (pa[..., 3] > 0.5, p["bbox_sheet_px"][0], p["bbox_sheet_px"][1])

    # ---- pixel sets in world coords
    def fr_xz(self, mask, x0, y0):
        ys, xs = np.nonzero(mask)
        return np.stack([(xs + x0 + 0.5 - self.cx["FR"]) * S, zY(ys + y0 + 0.5)], 1)

    def part_xz(self, names):
        out = [self.fr_xz(*self.part_masks[n]) for n in names if n in self.part_masks]
        return np.concatenate(out) if out else np.zeros((0, 2))

    def pivot_xz(self, name):
        X, Y = self.parts[name]["pivot_sheet_px"]
        return np.array([(X - self.cx["FR"]) * S, float(zY(Y))])

    def rows(self, view, mask_key="alpha", exclude_blue=False):
        """per sheet row: (z, xmin, xmax) of the mask in view-local px"""
        d = self.v[view]
        m = d[mask_key].copy()
        if exclude_blue:
            m &= ~d["blue"]
        return m, d["x0"], d["y0"]


def extents_by_bin(t, s, bins):
    idx = np.digitize(t, bins) - 1
    lo = np.full(len(bins) - 1, np.nan)
    hi = np.full(len(bins) - 1, np.nan)
    for i in range(len(bins) - 1):
        m = idx == i
        if m.sum() >= 3:
            lo[i], hi[i] = np.percentile(s[m], 1), np.percentile(s[m], 99)
    return lo, hi


def smooth_fill(a, k=5):
    a = a.copy()
    good = ~np.isnan(a)
    if good.sum() == 0:
        return a
    x = np.arange(len(a))
    a[~good] = np.interp(x[~good], x[good], a[good])
    ker = np.ones(k) / k
    pad = np.pad(a, (k // 2, k // 2), mode="edge")
    return np.convolve(pad, ker, mode="valid")


def range_map(s, rlo, rhi, slo, shi, valid):
    """map s from [rlo,rhi] to [slo,shi] per element; invalid -> keep centre offset & scale of neighbours"""
    c_r, h_r = (rlo + rhi) / 2, np.maximum((rhi - rlo) / 2, 1e-3)
    c_s, h_s = (slo + shi) / 2, np.maximum((shi - slo) / 2, 1e-3)
    k = np.clip(h_s / h_r, 0.55, 1.9)
    return c_s + (s - c_r) * k


class AxisMap:
    """limb warp in the front (x,z) plane: rig polyline joints -> sheet pivots, extents per t-bin"""

    def __init__(self, rig_pts, sheet_pts, rig_xz, sheet_xz, allowance_fn, step=0.012):
        self.r0, self.s0 = np.array(rig_pts[0]), np.array(sheet_pts[0])
        ur = np.array(rig_pts[-2]) - self.r0          # axis = first joint -> last real joint (wrist / ankle)
        us = np.array(sheet_pts[-2]) - self.s0
        self.ur, self.us = ur / np.linalg.norm(ur), us / np.linalg.norm(us)
        self.nr, self.ns = np.array([-self.ur[1], self.ur[0]]), np.array([-self.us[1], self.us[0]])
        self.tr_j = np.array([(np.array(p) - self.r0) @ self.ur for p in rig_pts])
        self.ts_j = np.array([(np.array(p) - self.s0) @ self.us for p in sheet_pts])
        tr = (rig_xz - self.r0) @ self.ur
        sr = (rig_xz - self.r0) @ self.nr
        ts = (sheet_xz - self.s0) @ self.us
        ss = (sheet_xz - self.s0) @ self.ns
        self.bins = np.arange(min(self.ts_j[0], 0) - 0.06, self.ts_j[-1] + 0.04, step)
        rlo, rhi = extents_by_bin(self.tmap(tr), sr, self.bins)
        slo, shi = extents_by_bin(ts, ss, self.bins)
        tc = (self.bins[:-1] + self.bins[1:]) / 2
        a = np.array([allowance_fn(t, self.ts_j) for t in tc])
        slo, shi = slo + a, shi - a
        valid = ~(np.isnan(rlo) | np.isnan(slo))
        for arr in (rlo, rhi, slo, shi):
            arr[~valid] = np.nan
        self.tc = tc
        self.rlo, self.rhi, self.slo, self.shi = (smooth_fill(x) for x in (rlo, rhi, slo, shi))
        self.valid_frac = float(valid.mean())

    def tmap(self, t):
        tr, ts = self.tr_j, self.ts_j
        out = np.interp(t, tr, ts)
        lo, hi = t < tr[0], t > tr[-1]
        out[lo] = ts[0] + (t[lo] - tr[0]) * (ts[1] - ts[0]) / max(tr[1] - tr[0], 1e-6)
        out[hi] = ts[-1] + (t[hi] - tr[-1]) * (ts[-1] - ts[-2]) / max(tr[-1] - tr[-2], 1e-6)
        return out

    def __call__(self, xz):
        t = (xz - self.r0) @ self.ur
        s = (xz - self.r0) @ self.nr
        t2 = self.tmap(t)
        rlo = np.interp(t2, self.tc, self.rlo)
        rhi = np.interp(t2, self.tc, self.rhi)
        slo = np.interp(t2, self.tc, self.slo)
        shi = np.interp(t2, self.tc, self.shi)
        s2 = range_map(s, rlo, rhi, slo, shi, None)
        return self.s0 + t2[:, None] * self.us + s2[:, None] * self.ns


def row_extents(zs_world, pts_x, pts_z, zbins):
    return extents_by_bin(pts_z, pts_x, zbins)


# ====================================================================== body + head fit
GROUPS = {
    "armL": ("upperarm", "lowerarm", "wrist", "finger", "metacarpal"),
    "legL": ("upperleg", "lowerleg", "foot", "toe"),
}


def vgroup_matrix(o):
    n = len(o.data.vertices)
    names = [g.name for g in o.vertex_groups]
    W = np.zeros((n, len(names)), np.float32)
    for v in o.data.vertices:
        for g in v.groups:
            W[v.index, g.group] = g.weight
    return names, W


def group_of_bone(name):
    side = name[-2:] if name[-2:] in (".L", ".R") else ""
    for g, pre in GROUPS.items():
        if name.startswith(pre) and side:
            return g[:-1] + side[1]
    if name == "head":
        return "head"
    return "torso"


def kit_halfwidths(repo):
    a = load_rgba(os.path.join(repo, "episodes/ep01/cut001r-tammy-puppet/pieces-v2/kit/head_front_bare.png"))
    al = a[..., 3] > 0.5
    mx, mn = a[..., :3].max(-1), a[..., :3].min(-1)
    grey = ((mx - mn) < 0.10) & (mx > 0.35)          # silver hoops / studs
    m = al & ~grey
    H, W = m.shape
    hw = np.full(H, np.nan)
    cx = 125
    for y in range(H):
        row = m[y]
        if not row[cx - 2:cx + 3].any():
            continue
        l = cx
        gap = 0
        while l > 0 and gap <= 2:
            l -= 1
            gap = 0 if row[l] else gap + 1
        r = cx
        gap = 0
        while r < W - 1 and gap <= 2:
            r += 1
            gap = 0 if row[r] else gap + 1
        hw[y] = (r - l - 6) / 2.0
    return hw


def fit_body(body, arm, repo, W_HEAD, log=print):
    sh = Sheet(repo)
    me = body.data
    V = np.empty(len(me.vertices) * 3)
    me.vertices.foreach_get("co", V)
    V = V.reshape(-1, 3)
    names, Wm = vgroup_matrix(body)
    gw = {g: np.zeros(len(V)) for g in ("torso", "armL", "armR", "legL", "legR", "head")}
    bone_names = set(b.name for b in arm.data.bones)
    for j, n in enumerate(names):
        if n not in bone_names:
            continue
        gw[group_of_bone(n)] += Wm[:, j]
    tot = sum(gw.values())
    tot[tot < 1e-6] = 1.0
    for g in gw:
        gw[g] = gw[g] / tot
    log("fit: group weight max", {g: round(float(w.max()), 2) for g, w in gw.items()}, "n>0.7", {g: int((w > 0.7).sum()) for g, w in gw.items()})
    B = arm.data.bones
    bh = lambda n: np.array(B[n].head_local)   # noqa: E731
    # ---- rig landmarks
    hm = W_HEAD > 0.98
    front_c = hm & (np.abs(V[:, 0]) < 0.012) & (V[:, 1] < V[hm, 1].mean())
    rig_chin = float(V[front_c, 2].min())
    rig_crown = float(V[hm, 2].max())
    rig_z = [float(V[:, 2].min()), float(bh("foot.L")[2]), float(bh("lowerleg01.L")[2]), float(bh("upperleg01.L")[2]),
             float(bh("upperarm01.L")[2]), rig_chin]
    sh_z = [0.0, float(zY(SHEET_Z["ankle"])), float(zY(SHEET_Z["knee"])), float(zY(SHEET_Z["hip"])),
            float(zY(SHEET_Z["shoulder"])), float(zY(SHEET_Z["chin"]))]
    zmap = lambda z: np.interp(z, rig_z, sh_z, left=None, right=None) + np.where(z > rig_z[-1], z - rig_z[-1], 0) * 0  # noqa: E731

    def zmap_full(z):
        out = np.interp(z, rig_z, sh_z)
        hi = z > rig_z[-1]
        out[hi] = sh_z[-1] + (z[hi] - rig_z[-1]) * (sh_z[-1] - sh_z[-2]) / (rig_z[-1] - rig_z[-2])
        return out
    log("fit: z landmarks rig", np.round(rig_z, 3), "-> sheet", np.round(sh_z, 3))
    Z_HEM_S = float(zY(486))
    Z_TOPD_S = float(zY(SHEET_Z["shoulder"])) - 0.075
    # ---- torso + legs x map (FR): ONE smooth per-row scale of the whole non-arm silhouette.
    # (v2.1: the per-part torso/leg maps tore the hips into "wings" where MPFB's torso/thigh
    #  weights split differently from the sheet's cut parts, and bulged the knees.)
    body_parts = ["torso", "pelvis", "neck", "thigh_L", "thigh_R", "shin_L", "shin_R"]
    bxz = sh.part_xz(body_parts)
    zb = np.arange(0.0, 1.9, 0.01)
    zc = (zb[:-1] + zb[1:]) / 2
    nb_ = (gw["armL"] + gw["armR"] + gw["head"]) < 0.2
    rlo, rhi = extents_by_bin(zmap_full(V[nb_, 2]), V[nb_, 0], zb)
    slo, shi = extents_by_bin(bxz[:, 1], bxz[:, 0], zb)
    allow = np.where((zc > Z_HEM_S) & (zc < Z_TOPD_S), 0.013, 0.0)
    slo, shi = slo + allow, shi - allow
    boots_z = float(zY(635))
    valid = ~(np.isnan(rlo) | np.isnan(slo)) & (zc > boots_z) & (zc < float(zY(SHEET_Z["chin"])))
    sL = np.where(valid, shi / np.maximum(rhi, 0.01), np.nan)
    sR = np.where(valid, slo / np.minimum(rlo, -0.01), np.nan)
    sL, sR = (np.clip(smooth_fill(a_, 9), 0.8, 1.3) for a_ in (sL, sR))
    for _ in range(6):                                   # very smooth in z: no ridges at landmarks
        sL[1:-1] = (sL[:-2] + 2 * sL[1:-1] + sL[2:]) / 4
        sR[1:-1] = (sR[:-2] + 2 * sR[1:-1] + sR[2:]) / 4
    sym = (sL + sR) / 2                                  # the body is symmetric; the drawing's hands are not

    def torso_map(P):
        z2 = zmap_full(P[:, 2])
        x2 = P[:, 0] * np.interp(z2, zc, sym)
        return np.stack([x2, z2], 1)
    log("fit: body rows valid %.2f, x scale range %.2f-%.2f" % (valid.mean(), float(sym.min()), float(sym.max())))
    # ---- limb maps
    maps = {}
    for side, sg in (("L", 1), ("R", -1)):
        am = gw["arm" + side] > 0.7
        axz = V[am][:, [0, 2]]
        r_pts = [bh("upperarm01." + side)[[0, 2]], bh("lowerarm01." + side)[[0, 2]], bh("wrist." + side)[[0, 2]]]
        u = (r_pts[2] - r_pts[0]) / np.linalg.norm(r_pts[2] - r_pts[0])
        r_pts.append(axz[np.argmax((axz - r_pts[0]) @ u)])
        s_pts = [sh.pivot_xz("upperarm_" + side), sh.pivot_xz("lowerarm_" + side), sh.pivot_xz("hand_" + side)]
        hxz = sh.part_xz(["hand_" + side])
        us = (s_pts[2] - s_pts[0]) / np.linalg.norm(s_pts[2] - s_pts[0])
        s_pts.append(hxz[np.argmax((hxz - s_pts[0]) @ us)])
        sxz = sh.part_xz(["upperarm_" + side, "lowerarm_" + side, "hand_" + side])
        maps["arm" + side] = AxisMap(r_pts, s_pts, axz, sxz, lambda t, tj: 0.009 if t < tj[2] - 0.01 else 0.0)
        lm = gw["leg" + side] > 0.7
        lxz = V[lm][:, [0, 2]]
        r_pts = [bh("upperleg01." + side)[[0, 2]], bh("lowerleg01." + side)[[0, 2]], bh("foot." + side)[[0, 2]]]
        r_pts.append(np.array([r_pts[2][0], 0.0]))
        thp, shp = sh.pivot_xz("thigh_" + side), sh.pivot_xz("shin_" + side)
        s_pts = [thp, shp, np.array([shp[0], float(zY(SHEET_Z["ankle"]))]), np.array([shp[0], 0.0])]
        sxz = sh.part_xz(["thigh_" + side, "shin_" + side])
        keep = (sxz[:, 1] < zY(492)) & (sxz[:, 1] > zY(630))
        maps["leg" + side] = AxisMap(r_pts, s_pts, lxz, sxz[keep], lambda t, tj: 0.0)
        log("fit: arm%s valid %.2f leg%s valid %.2f" % (side, maps["arm" + side].valid_frac, side, maps["leg" + side].valid_frac))
    # ---- head map (kit front silhouette at settei size + settei side profile)
    khw = kit_halfwidths(repo)
    kk = (SHEET_Z["chin"] - SHEET_Z["crown"]) / (KIT_CHIN - KIT_CROWN)       # sheet px per kit px
    kys = np.arange(len(khw))
    k_ok = ~np.isnan(khw)
    k_z = zY(SHEET_Z["chin"] - (KIT_CHIN - kys) * kk)
    k_hw = khw * kk * S
    k_z, k_hw = k_z[k_ok][::-1], k_hw[k_ok][::-1]                           # increasing z
    s_chin, s_crown = float(zY(SHEET_Z["chin"])), float(zY(SHEET_Z["crown"]))
    hz = lambda z: s_chin + (z - rig_chin) * (s_crown - s_chin) / (rig_crown - rig_chin)   # noqa: E731
    hb_ = np.arange(rig_chin - 0.06, rig_crown + 0.01, 0.006)
    hcm = W_HEAD > 0.9
    hlo, hhi = extents_by_bin(V[hcm, 2], V[hcm, 0], hb_)
    hfr, _ = extents_by_bin(V[hcm, 2], V[hcm, 1], hb_)
    hlo, hhi, hfr = smooth_fill(hlo, 3), smooth_fill(hhi, 3), smooth_fill(hfr, 3)
    hbc = (hb_[:-1] + hb_[1:]) / 2
    # side profile: front edge of the settei side view (skin; hair where no skin)
    sd = sh.v["SD"]
    y_ref = float(bh("foot.L")[1])
    prof_z, prof_y = [], []
    for row in range(sd["alpha"].shape[0]):
        Y = row + sd["y0"]
        if Y < SHEET_Z["crown"] - 4 or Y > SHEET_Z["chin"] + 12:
            continue
        skin = sd["alpha"][row] & ~sd["blue"][row]
        xs = np.nonzero(skin)[0] if skin.any() else np.nonzero(sd["alpha"][row])[0]
        if not len(xs):
            continue
        prof_z.append(float(zY(Y + 0.5)))
        prof_y.append(y_ref - (xs.max() + sd["x0"] - sh.sd_ankle_X) * S + (0.0 if skin.any() else 0.004))
    prof_z, prof_y = np.array(prof_z[::-1]), smooth_fill(np.array(prof_y[::-1]), 3)
    k_h = (s_crown - s_chin) / (rig_crown - rig_chin)

    def head_map(P):
        z2 = hz(P[:, 2])
        lo, hi, fr = (np.interp(P[:, 2], hbc, a_) for a_ in (hlo, hhi, hfr))
        c_r, h_r = (lo + hi) / 2, np.maximum((hi - lo) / 2, 0.004)
        h_t = np.interp(z2, k_z, k_hw)
        x2 = (P[:, 0] - c_r) * np.clip(h_t / h_r, 0.4, 2.5)
        y2 = np.interp(z2, prof_z, prof_y) + (P[:, 1] - fr) * k_h
        return np.stack([x2, y2, z2], 1)
    log("fit: head rig %.3f-%.3f -> sheet %.3f-%.3f (k %.3f)" % (rig_chin, rig_crown, s_chin, s_crown, k_h))

    # ---- SD depth map (torso + legs rows, non-hair)
    sd_rows_z, f_s, b_s, b_ok = [], [], [], []
    for row in range(sd["alpha"].shape[0]):
        Y = row + sd["y0"]
        if Y < SHEET_Z["chin"] + 8:
            continue
        m = sd["alpha"][row] & ~sd["blue"][row]
        xs = np.nonzero(m)[0]
        if len(xs) < 3:
            continue
        sd_rows_z.append(float(zY(Y + 0.5)))
        f_s.append(y_ref - (xs.max() + sd["x0"] - sh.sd_ankle_X) * S)
        b_s.append(y_ref - (xs.min() + sd["x0"] - sh.sd_ankle_X) * S)
        lb = xs.min()
        b_ok.append(not sd["blue"][row, max(0, lb - 4):lb].any())
    sd_rows_z = np.array(sd_rows_z[::-1])
    f_s, b_s, b_ok = np.array(f_s[::-1]), np.array(b_s[::-1]), np.array(b_ok[::-1])
    zb2 = np.arange(0.0, float(zY(SHEET_Z["chin"])), 0.01)
    zc2 = (zb2[:-1] + zb2[1:]) / 2
    fs_b = np.interp(zc2, sd_rows_z, f_s)
    bs_b = np.interp(zc2, sd_rows_z, b_s)
    bok_b = np.interp(zc2, sd_rows_z, b_ok.astype(float)) > 0.5
    allow2 = np.where((zc2 > Z_HEM_S) & (zc2 < Z_TOPD_S), 0.013, 0.0)
    boots = zc2 < zY(635)
    fs_b, bs_b = fs_b + allow2, bs_b - allow2

    # ---- apply: xz blend, then depth
    P = V.copy()
    out_xz = (gw["torso"] + gw["legL"] + gw["legR"])[:, None] * torso_map(P)
    for g in ("armL", "armR"):
        out_xz += gw[g][:, None] * maps[g](P[:, [0, 2]])
    hm3 = head_map(P)
    out_xz += gw["head"][:, None] * hm3[:, [0, 2]]
    newV = P.copy()
    newV[:, 0], newV[:, 2] = out_xz[:, 0], out_xz[:, 1]
    tl = (gw["armL"] + gw["armR"] + gw["head"]) < 0.2
    rf, rb = extents_by_bin(newV[tl, 2], newV[tl, 1], zb2)
    valid = ~np.isnan(rf) & ~boots
    rf_f, rb_f = smooth_fill(np.where(valid, rf, np.nan)), smooth_fill(np.where(valid, rb, np.nan))
    k = np.where(bok_b & valid, (bs_b - fs_b) / np.maximum(rb_f - rf_f, 0.02), np.nan)
    k = smooth_fill(np.clip(k, 0.85, 1.3), 9)
    off_f = smooth_fill(np.where(valid, fs_b - rf_f, np.nan), 5)

    def depth_map(y, z):
        rf_ = np.interp(z, zc2, rf_f)
        return rf_ + np.interp(z, zc2, off_f) + (y - rf_) * np.interp(z, zc2, k)
    y_t = depth_map(newV[:, 1], newV[:, 2])
    newV[:, 1] = gw["head"] * hm3[:, 1] + (1 - gw["head"]) * y_t
    me.vertices.foreach_set("co", newV.ravel())
    me.update()
    log("fit: depth rows valid %.2f, back-known %.2f, k median %.2f" % (valid.mean(), (bok_b & valid).mean(), float(np.median(k))))

    # ---- bones
    bpy.context.view_layer.objects.active = arm
    for o in bpy.context.view_layer.objects:
        o.select_set(o == arm)
    bpy.ops.object.mode_set(mode="EDIT")

    def map_pt(p, g, end):
        p = np.array(p, float)[None]
        if g == "head" and end == "tail":
            q = head_map(p)[0]
            return q
        if g in ("torso", "head", "legL", "legR"):
            xz = torso_map(p)[0]
        else:
            xz = maps[g](p[:, [0, 2]])[0]
        y = depth_map(np.array([p[0, 1]]), np.array([xz[1]]))[0]
        return np.array([xz[0], y, xz[1]])
    for eb in arm.data.edit_bones:
        g = group_of_bone(eb.name)
        h, t = map_pt(eb.head, g, "head"), map_pt(eb.tail, g, "tail")
        eb.head, eb.tail = tuple(h), tuple(t)
    bpy.ops.object.mode_set(mode="OBJECT")
    return dict(rig_z=rig_z, sheet_z=sh_z, head_k=k_h, cx_fr=sh.cx["FR"], sd_ankle_X=sh.sd_ankle_X, y_ref=y_ref)
