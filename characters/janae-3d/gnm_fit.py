#!/usr/bin/env python3
"""GNM Head v3 fit for JANAE (Dream Girl) — parametric face fit, v0.

Method (measurement-driven, owner MODEL-TWEAKING PRINCIPLES):
  1. Build a TARGET shape by applying a smooth analytic deformation to the
     GNM template, encoding her face spec of record (aw0qP v6, owner-approved
     2026-11-10): narrower HEART shape (cheekbones widest), SHORT soft jaw,
     small ROUNDED chin, full cheeks.
  2. Solve a ridge regression for the GNM identity parameters (253 dims)
     whose generated mesh best matches the target on skin vertices.
  3. Report achieved face measurements vs targets; refuse to export if the
     fit misses a gated measurement by more than the tolerance.

GNM weights are NEVER used without the WH #1684 hard gate (size + SHA-256).
Weights source: https://huggingface.co/google/gnm-v3/resolve/main/v3_0/gnm_head.npz
(Apache-2.0, code and weights). Wire-up pattern ported from western-heart's
wh_gnm_wireup.py (WH PR #1684).

Usage:
  python3 gnm_fit.py --weights ~/.cache/wh-gnm/v3_0/gnm_head.npz \
      --params-out janae_gnm_params.json --obj-out janae_gnm_head.obj
"""
import argparse
import hashlib
import json
import os

import numpy as np

EXPECTED_SIZE = 53328601
EXPECTED_SHA256 = "61d78bbfb4ad8e0b38495804a4caef3214d3df00f8c3f68761e63b41ce3747eb"

# --- her face spec, as deformation targets (GNM frame: x=LR, y=up, z=fwd, metres)
# Template landmarks (measured on gnm_head.npz v3.0, 2026-11-11):
#   chin bottom y=0.182, nose base y=0.251, eyes y=0.303, crown y=0.407
#   zygomatic |x|max=0.068, parotid |x|max=0.071, forehead |x|max=0.072
SPEC = {
    "jaw_taper_at_chin": 0.66,      # jaw width at chin level, x cheekbone width
    "jaw_taper_at_parotid": 0.82,   # jaw width at jaw-angle height
    "lower_face_compress": 0.76,    # nose-base->chin length multiplier (SHORT jaw)
    "cheekbone_push": 1.07,         # cheekbones out (widest point of the face)
    "cheek_plump_z": 0.004,         # cheeks forward, metres
    "temple_scale": 0.93,           # temples in, so cheekbones read widest
    "chin_lift": 0.004,             # round the chin point up slightly
    "ridge_lambda": 0.004,
    "param_clamp": 4.0,
}


def verify_weights(path):
    size = os.path.getsize(path)
    if size != EXPECTED_SIZE:
        raise RuntimeError(f"weights size mismatch: {size} != {EXPECTED_SIZE}")
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    if h.hexdigest() != EXPECTED_SHA256:
        raise RuntimeError(f"weights SHA-256 mismatch: {h.hexdigest()}")
    print("weights gate PASS (size + sha256)")


def smoothstep(a, b, x):
    t = np.clip((x - a) / (b - a), 0.0, 1.0)
    return t * t * (3 - 2 * t)


def build_target(template, groups, gnames, spec):
    """Analytic deformation of the template encoding the face spec."""
    v = template.copy()
    x, y, z = v[:, 0], v[:, 1], v[:, 2]
    YN = 0.251  # nose base
    YC = 0.182  # chin bottom

    # 1) jaw taper: x-scale grows from chin factor to 1.0 at nose base
    taper = spec["jaw_taper_at_chin"] + (1.0 - spec["jaw_taper_at_chin"]) * smoothstep(YC, YN, y)
    w = 1.0 - smoothstep(0.265, 0.30, y)  # only below the cheekbones
    x_new = x * (1.0 - w * (1.0 - taper))
    # parotid-height extra taper around y~0.238
    par = np.exp(-((y - 0.238) ** 2) / (2 * 0.018 ** 2))
    x_new = x_new * (1.0 - par * (1.0 - spec["jaw_taper_at_parotid"]))
    v[:, 0] = x_new

    # 2) shorten the lower face: compress y below nose base
    comp = spec["lower_face_compress"]
    below = y < YN
    y_new = y.copy()
    y_new[below] = YN - (YN - y[below]) * comp
    # blend a small band above the nose base so nothing tears
    band = (y >= YN) & (y < YN + 0.02)
    y_new[band] = y[band] - (1.0 - comp) * 0.003 * (1 - (y[band] - YN) / 0.02)
    v[:, 1] = y_new

    # 3) cheekbones out + cheeks plump (gaussian falloff around region centroids)
    def region(name):
        return groups[gnames.index(name)] > 0.5
    for side in ("left", "right"):
        m = region(f"{side}_zygomatic_region")
        c = template[m].mean(0)
        d2 = ((template - c) ** 2).sum(1)
        g = np.exp(-d2 / (2 * 0.028 ** 2))
        v[:, 0] += np.sign(x) * np.abs(x) * (spec["cheekbone_push"] - 1.0) * g
        v[:, 2] += 0.0025 * g
        m = region(f"{side}_cheek_region")
        c = template[m].mean(0)
        d2 = ((template - c) ** 2).sum(1)
        g = np.exp(-d2 / (2 * 0.030 ** 2))
        v[:, 2] += spec["cheek_plump_z"] * g
        v[:, 0] += np.sign(x) * 0.0015 * g

    # 4) temples in slightly (y above 0.32, forehead region band)
    tw = smoothstep(0.315, 0.345, y)
    v[:, 0] *= (1.0 - tw * (1.0 - spec["temple_scale"]))

    # 5) round the chin: lift the bottom-centre of the chin region
    m = region("chin_region")
    c = template[m].mean(0)
    d2 = ((template - c) ** 2).sum(1)
    g = np.exp(-d2 / (2 * 0.016 ** 2))
    low = smoothstep(0.205, 0.185, y)
    v[:, 1] += spec["chin_lift"] * g * low
    return v


def measure(verts, groups, gnames):
    def region(name):
        return groups[gnames.index(name)] > 0.5
    zy = np.abs(verts[region("left_zygomatic_region")][:, 0]).max()
    zy = max(zy, np.abs(verts[region("right_zygomatic_region")][:, 0]).max())
    skin_m = region("skin")
    band = skin_m & (verts[:, 1] > 0.200) & (verts[:, 1] < 0.238)
    pa = np.abs(verts[band][:, 0]).max()
    chin_y = verts[region("chin_region")][:, 1].min()
    crown_y = verts[:, 1].max()
    nose_base_y = 0.251
    return {
        "cheekbone_halfwidth": float(zy),
        "jaw_halfwidth": float(pa),
        "jaw_over_cheekbone": float(pa / zy),
        "chin_y": float(chin_y),
        "lower_face_len": float(nose_base_y - chin_y),
        "face_height": float(crown_y - chin_y),
        "lower_over_face": float((nose_base_y - chin_y) / (crown_y - chin_y)),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--weights", default=os.path.expanduser("~/.cache/wh-gnm/v3_0/gnm_head.npz"))
    ap.add_argument("--params-out", required=True)
    ap.add_argument("--obj-out", required=True)
    args = ap.parse_args()

    verify_weights(args.weights)
    d = np.load(args.weights, allow_pickle=False)
    template = np.asarray(d["template_vertex_positions"], dtype=np.float64)
    basis = np.asarray(d["vertex_identity_basis"], dtype=np.float64)  # (253, V, 3)
    tris = np.asarray(d["triangles"], dtype=np.int64)
    groups = np.asarray(d["vertex_groups"])
    gnames = [str(n) for n in d["vertex_group_names"]]
    uvs = np.asarray(d["triangle_uvs"]) if "triangle_uvs" in d.files else None

    print("template measurements:", json.dumps(measure(template, groups, gnames), indent=1))
    target = build_target(template, groups, gnames, SPEC)
    print("target measurements:  ", json.dumps(measure(target, groups, gnames), indent=1))

    skin = groups[gnames.index("skin")] > 0.5
    A = basis[:, skin, :].transpose(1, 2, 0).reshape(-1, basis.shape[0])  # (3*S, 253)
    b = (target[skin] - template[skin]).reshape(-1)
    lam = SPEC["ridge_lambda"] * np.trace(A.T @ A) / A.shape[1]
    p = np.linalg.solve(A.T @ A + lam * np.eye(A.shape[1]), A.T @ b)
    p = np.clip(p, -SPEC["param_clamp"], SPEC["param_clamp"])
    fitted = template + np.einsum("i,ivj->vj", p, basis)
    fm = measure(fitted, groups, gnames)
    print("fitted measurements:  ", json.dumps(fm, indent=1))
    resid = np.linalg.norm((fitted - target)[skin], axis=1)
    print(f"fit residual on skin: mean {resid.mean()*1000:.2f} mm, p95 {np.percentile(resid,95)*1000:.2f} mm")
    print(f"identity params: ||p||={np.linalg.norm(p):.2f}, max|p|={np.abs(p).max():.2f}, nonzero(>0.05)={int((np.abs(p)>0.05).sum())}")

    gates = {
        "jaw_over_cheekbone<=0.88": fm["jaw_over_cheekbone"] <= 0.88,
        "lower_over_face<=0.285": fm["lower_over_face"] <= 0.285,
    }
    print("GATES:", gates)
    if not all(gates.values()):
        raise SystemExit("FIT GATE FAILED — not exporting")

    names = [str(n) for n in d["identity_names"]]
    with open(args.params_out, "w") as f:
        json.dump({
            "model": "google/gnm-v3 head v3.0",
            "weights_sha256": EXPECTED_SHA256,
            "character": "Janae Vanenburg II (Dream Girl)",
            "spec": SPEC,
            "measurements_fitted": fm,
            "identity_names": names,
            "identity_params": [round(float(v), 5) for v in p],
            "expression_params": [0.0] * int(np.asarray(d["expression_basis"]).shape[0]),
        }, f, indent=1)
    with open(args.obj_out, "w") as f:
        f.write("# GNM head fitted for Janae — Dream Girl (generated by gnm_fit.py)\n")
        for v in fitted:
            f.write(f"v {v[0]:.6f} {v[1]:.6f} {v[2]:.6f}\n")
        if uvs is not None:
            for uv in uvs.reshape(-1, 2):
                f.write(f"vt {uv[0]:.6f} {uv[1]:.6f}\n")
            for i, t in enumerate(tris):
                f.write(f"f {t[0]+1}/{3*i+1} {t[1]+1}/{3*i+2} {t[2]+1}/{3*i+3}\n")
        else:
            for t in tris:
                f.write(f"f {t[0]+1} {t[1]+1} {t[2]+1}\n")
    print("exported", args.params_out, "and", args.obj_out)


if __name__ == "__main__":
    main()
