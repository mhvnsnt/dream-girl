#!/usr/bin/env python3
"""Poster color-keys extraction — AI Poster Pack V1 (V4 level).
Method (stated honestly in the deliverables):
  - Tool survey (web, 2026-11-14): Adobe Color (harmony-aware, proprietary,
    web-only), ColorThief v2.6.0 (MMCQ median-cut, JS gold standard),
    Vibrant.js / node-vibrant v4.0.2 (semantic swatches), scikit-learn KMeans
    + Pillow (standard Python batch workflow), ImageMagick -colors
    (median-cut CLI), extcolors (Python color counting).
  - Wired in here (all free, local, deterministic): our own numpy KMeans
    (Lloyd's algorithm, k-means++ init, fixed seed 42) — the same algorithm
    as the scikit-learn workflow, built in original code so there is no
    install risk on this VM — plus Pillow median-cut quantize as a
    cross-check for the distinct-color counts.
  - Clustering: K=12 per poster, downsampled to 150x213 (LANCZOS) for the
    cluster fit; spatial stats (centroid, bbox, border-touch) computed on
    that same grid. Full-res (600x850) used for the distinct-color counts.
  - Distinct colors: Pillow quantize to 256 colors (MEDIANCUT) on the full
    image; count colors covering >= 0.1% of pixels. Raw unique count also
    recorded.
  - Roles are heuristic (documented in COLOR-KEYS.md) and spot-checked
    own-eyes; per-poster overrides live in ROLE_OVERRIDES below.
"""
import json, math, os, colorsys
from collections import Counter
import numpy as np
from PIL import Image

PACK_DIR = os.path.expanduser("~/workspace/dream-girl/production/backgrounds/textures/posters-v2")
WORK = os.path.expanduser("~/workspace/_poster-color-keys-20261114/work")
K = 12
SEED = 42
DS = (150, 213)  # downsample for clustering (w,h)

# show/subject from PACK-V2.md manifest (verified against the pack)
META = {
 "v2_akane.png": ("Psycho-Pass", "Akane Tsunemori"),
 "v2_asta.png": ("Black Clover", "Asta"),
 "v2_bakugo.png": ("My Hero Academia", "Bakugo"),
 "v2_deku.png": ("My Hero Academia", "Deku"),
 "v2_ghoul-mask.png": ("Tokyo Ghoul", "Ghoul mask silhouette"),
 "v2_goku.png": ("Dragon Ball Z", "Goku"),
 "v2_hello-kitty.png": ("Sanrio", "Hello Kitty"),
 "v2_hiei.png": ("Yu Yu Hakusho", "Hiei"),
 "v2_ichigo.png": ("Bleach", "Ichigo Kurosaki"),
 "v2_joseph.png": ("JoJo's Bizarre Adventure", "Joseph Joestar"),
 "v2_jotaro.png": ("JoJo's Bizarre Adventure", "Jotaro Kujo"),
 "v2_kakashi.png": ("Naruto", "Kakashi Hatake"),
 "v2_kaneki.png": ("Tokyo Ghoul", "Ken Kaneki"),
 "v2_kurama.png": ("Yu Yu Hakusho", "Kurama"),
 "v2_logo-v2.png": ("Dream Girl", "Logo — pink bunny mark"),
 "v2_logo-v3.png": ("Dream Girl", "Logo — B&W bunny mark"),
 "v2_logo-v4.png": ("Dream Girl", "Logo — gold emblem"),
 "v2_luna.png": ("Sailor Moon", "Luna"),
 "v2_my-melody.png": ("Sanrio", "My Melody"),
 "v2_naruto.png": ("Naruto", "Naruto Uzumaki"),
 "v2_piccolo.png": ("Dragon Ball Z", "Piccolo"),
 "v2_quickie-v2.png": ("Dream Girl", "Quickie Mart storefront (dusk)"),
 "v2_quickie-v3.png": ("Dream Girl", "Quickie Mart sign tower (sunset)"),
 "v2_rukia.png": ("Bleach", "Rukia Kuchiki"),
 "v2_sailor-mars.png": ("Sailor Moon", "Sailor Mars"),
 "v2_sailor-moon.png": ("Sailor Moon", "Sailor Moon"),
 "v2_sasuke.png": ("Naruto", "Sasuke Uchiha"),
 "v2_spiral.png": ("Junji Ito / Uzumaki", "Spiral"),
 "v2_tammy-diary.png": ("Dream Girl", "Tammy — diary / desk"),
 "v2_tammy-poster.png": ("Dream Girl", "Tammy — room / tablet"),
 "v2_tomie.png": ("Junji Ito", "Tomie"),
 "v2_vegeta.png": ("Dragon Ball Z", "Vegeta"),
 "v2_yuno.png": ("Black Clover", "Yuno"),
 "v2_yusuke.png": ("Yu Yu Hakusho", "Yusuke Urameshi"),
}

# Common-name lookup (nearest by RGB distance; labelled "closest common name").
NAME_TABLE = [
 ("black", (0,0,0)), ("white", (255,255,255)), ("gray", (128,128,128)),
 ("silver", (192,192,192)), ("red", (255,0,0)), ("crimson", (220,20,60)),
 ("dark red", (139,0,0)), ("orange", (255,165,0)), ("coral", (255,127,80)),
 ("gold", (255,215,0)), ("yellow", (255,255,0)), ("khaki", (240,230,140)),
 ("lime", (0,255,0)), ("green", (0,128,0)), ("dark green", (0,100,0)),
 ("teal", (0,128,128)), ("turquoise", (64,224,208)), ("cyan", (0,255,255)),
 ("sky blue", (135,206,235)), ("blue", (0,0,255)), ("royal blue", (65,105,225)),
 ("navy", (0,0,128)), ("midnight blue", (25,25,112)),
 ("purple", (128,0,128)), ("violet", (238,130,238)), ("magenta", (255,0,255)),
 ("hot pink", (255,105,180)), ("deep pink", (255,20,147)), ("pink", (255,192,203)),
 ("light pink", (255,182,193)), ("peach", (255,218,185)), ("cream", (255,253,208)),
 ("brown", (165,42,42)), ("tan", (210,180,140)), ("beige", (245,245,220)),
 ("lavender", (230,230,250)), ("maroon", (128,0,0)), ("olive", (128,128,0)),
 ("indigo", (75,0,130)), ("salmon", (250,128,114)), ("fuchsia", (255,0,255)),
]

def nearest_name(rgb):
    best, bd = "—", 1e9
    for name, ref in NAME_TABLE:
        d = sum((a-b)**2 for a, b in zip(rgb, ref))
        if d < bd: bd, best = d, name
    return best

def rgb2hex(rgb):
    return "#%02X%02X%02X" % tuple(int(round(v)) for v in rgb)

def kmeans(X, k, seed=SEED, iters=100):
    rng = np.random.RandomState(seed)
    n = len(X)
    centers = [X[rng.randint(n)].astype(np.float64)]
    for _ in range(1, k):
        C = np.array(centers)
        d2 = ((X[:, None, :] - C[None, :, :]) ** 2).sum(-1).min(1)
        tot = d2.sum()
        probs = d2 / tot if tot > 0 else np.full(n, 1.0 / n)
        centers.append(X[rng.choice(n, p=probs)].astype(np.float64))
    C = np.array(centers)
    for _ in range(iters):
        dist = ((X[:, None, :] - C[None, :, :]) ** 2).sum(-1)
        lab = dist.argmin(1)
        newC = C.copy()
        for j in range(k):
            m = lab == j
            if m.any():
                newC[j] = X[m].mean(0)
        if np.allclose(newC, C, atol=0.5):
            C = newC
            break
        C = newC
    dist = ((X[:, None, :] - C[None, :, :]) ** 2).sum(-1)
    return C, dist.argmin(1)

def region_label(cx, cy):
    v = "top" if cy < 33.3 else ("middle" if cy < 66.7 else "bottom")
    h = "left" if cx < 33.3 else ("center" if cx < 66.7 else "right")
    return f"{v}-{h}"

def role_for(cov, border_share, sat, val, cx, cy):
    if cov >= 8 and border_share >= 0.5:
        return "background — dominant"
    if border_share >= 0.3:
        return "background"
    if cov >= 3 and 20 <= cx <= 80 and 15 <= cy <= 85:
        return "character — main"
    if sat >= 0.55 and cov < 8:
        return "accent / effects"
    if val < 0.28:
        return "shading — dark"
    if sat < 0.12 and val > 0.85:
        return "highlight — light"
    return "character — detail / shading"

# Per-poster role overrides after own-eyes spot checks (key = file, value =
# {palette_index_after_sort: role}). Filled in after first run inspection.
# hello-kitty: the 41% pale pink is the backdrop FIELD; the deeper pink
# (#FB93BC) is the outer frame — the heuristic caught the frame, not the field.
ROLE_OVERRIDES = {
    "v2_hello-kitty.png": {0: "background — field (pastel pink backdrop)"},
}

def analyze(fname):
    path = os.path.join(PACK_DIR, fname)
    img = Image.open(path).convert("RGB")
    w, h = img.size
    small = img.resize(DS, Image.LANCZOS)
    X = np.asarray(small, dtype=np.float64).reshape(-1, 3)
    C, lab = kmeans(X, K)
    n = len(X)
    counts = Counter(lab.tolist())
    grid = lab.reshape(DS[1], DS[0])
    ys, xs = np.mgrid[0:DS[1], 0:DS[0]]
    border_mask = (ys == 0) | (ys == DS[1]-1) | (xs == 0) | (xs == DS[0]-1)
    palette = []
    for j in range(K):
        m = grid == j
        cov = counts[j] / n * 100
        rgb = tuple(float(v) for v in C[j])
        r, g, b = [v/255.0 for v in rgb]
        hsv = colorsys.rgb_to_hsv(r, g, b)
        hsl = colorsys.rgb_to_hls(r, g, b)
        cy = float(ys[m].mean()) / (DS[1]-1) * 100 if m.any() else 0.0
        cx = float(xs[m].mean()) / (DS[0]-1) * 100 if m.any() else 0.0
        y0, y1 = float(ys[m].min())/(DS[1]-1)*100, float(ys[m].max())/(DS[1]-1)*100
        x0, x1 = float(xs[m].min())/(DS[0]-1)*100, float(xs[m].max())/(DS[0]-1)*100
        border = float(m[border_mask].sum()) / max(1, int(m.sum()))
        border_share = float(m[border_mask].sum()) / max(1, int(border_mask.sum()))
        sat, val = hsv[1], hsv[2]
        palette.append({
            "hex": rgb2hex(rgb),
            "rgb": [int(round(v)) for v in rgb],
            "hsv": [round(hsv[0]*360, 1), round(hsv[1]*100, 1), round(hsv[2]*100, 1)],
            "hsl": [round(hsl[0]*360, 1), round(hsl[1]*100, 1), round(hsl[2]*100, 1)],
            "name": nearest_name([int(round(v)) for v in rgb]),
            "coverage_pct": round(cov, 2),
            "region": region_label(cx, cy),
            "role": role_for(cov, border_share, sat, val, cx, cy),
            "centroid_xy_pct": [round(cx, 1), round(cy, 1)],
            "bbox_xy_pct": [round(x0, 1), round(y0, 1), round(x1, 1), round(y1, 1)],
            "border_touch": round(border, 3),
            "border_share": round(border_share, 3),
        })
    palette.sort(key=lambda p: -p["coverage_pct"])
    # overrides
    for idx, role in ROLE_OVERRIDES.get(fname, {}).items():
        if idx < len(palette):
            palette[idx]["role"] = role
    # fallback: a poster with no background role gets its most
    # border-touching cluster labelled as the (busy) scene background.
    if not any("background" in p["role"] for p in palette):
        j = max(range(len(palette)), key=lambda i: palette[i]["border_share"])
        palette[j]["role"] = "background — scene (busy)"
    # distinct-color counts on full-res
    q = img.quantize(colors=256, method=Image.MEDIANCUT)
    hist = q.histogram()
    total = w * h
    distinct_01 = sum(1 for c in hist if c / total * 100 >= 0.1)
    raw = img.getcolors(maxcolors=1000000)
    unique_raw = len(raw) if raw else -1
    # direct background sample: median of the dominant background cluster's
    # pixels (top 25% rows) — used to cross-check the Sailor Moon pink.
    extra = {}
    if fname == "v2_sailor-moon.png":
        # pure-background patches, picked own-eyes from the poster:
        # four corners + left/right mid-edges, all hot pink background.
        patches = {
            "top-left corner (x 2-8%, y 2-8%)": (0.02, 0.02, 0.08, 0.08),
            "top-right corner (x 92-98%, y 2-8%)": (0.92, 0.02, 0.98, 0.08),
            "bottom-left corner (x 2-8%, y 92-98%)": (0.02, 0.92, 0.08, 0.98),
            "bottom-right corner (x 92-98%, y 92-98%)": (0.92, 0.92, 0.98, 0.98),
            "left mid-edge (x 1-4%, y 48-52%)": (0.01, 0.48, 0.04, 0.52),
            "right mid-edge (x 96-99%, y 48-52%)": (0.96, 0.48, 0.99, 0.52),
        }
        arr = np.asarray(img, dtype=np.float64)
        samples = {}
        allpx = []
        for label, (x0, y0, x1, y1) in patches.items():
            px = arr[int(y0*h):int(y1*h), int(x0*w):int(x1*w)].reshape(-1, 3)
            med = np.median(px, axis=0)
            samples[label] = {"median_rgb": [int(round(v)) for v in med],
                              "median_hex": rgb2hex(med)}
            allpx.append(px)
        allpx = np.concatenate(allpx)
        med = np.median(allpx, axis=0)
        samples["ALL PATCHES COMBINED"] = {"median_rgb": [int(round(v)) for v in med],
                                           "median_hex": rgb2hex(med)}
        extra["direct_background_samples"] = samples
    return {
        "file": fname,
        "show": META[fname][0],
        "subject": META[fname][1],
        "size": [w, h],
        "distinct_colors_01pct": distinct_01,
        "unique_raw_colors": unique_raw,
        "palette": palette,
        **extra,
    }

def main():
    files = sorted(META.keys())
    posters = {}
    for f in files:
        posters[f] = analyze(f)
        top = posters[f]["palette"][0]
        print(f"{f}: distinct(>=0.1%)={posters[f]['distinct_colors_01pct']} "
              f"raw={posters[f]['unique_raw_colors']} top={top['hex']} "
              f"{top['coverage_pct']}% {top['role']}")
    # Universe palette: weighted KMeans K=24 over all 408 palette colors.
    pts, wts = [], []
    for f in files:
        for p in posters[f]["palette"]:
            pts.append(p["rgb"])
            wts.append(p["coverage_pct"])
    X = np.array(pts, dtype=np.float64)
    W = np.array(wts, dtype=np.float64)
    rng = np.random.RandomState(SEED)
    # weighted k-means++ init
    centers = [X[rng.choice(len(X), p=W/W.sum())]]
    for _ in range(1, 24):
        C = np.array(centers)
        d2 = ((X[:, None, :] - C[None, :, :]) ** 2).sum(-1).min(1)
        tot = (d2 * W).sum()
        probs = d2 * W / tot if tot > 0 else np.full(len(X), 1/len(X))
        centers.append(X[rng.choice(len(X), p=probs)])
    C = np.array(centers, dtype=np.float64)
    for _ in range(100):
        dist = ((X[:, None, :] - C[None, :, :]) ** 2).sum(-1)
        lab = dist.argmin(1)
        newC = C.copy()
        for j in range(24):
            m = lab == j
            if m.any():
                newC[j] = (X[m] * W[m, None]).sum(0) / W[m].sum()
        if np.allclose(newC, C, atol=0.5):
            C = newC
            break
        C = newC
    dist = ((X[:, None, :] - C[None, :, :]) ** 2).sum(-1)
    lab = dist.argmin(1)
    universe = []
    for j in range(24):
        m = lab == j
        cov = float(W[m].sum())
        rgb = [int(round(v)) for v in C[j]]
        # posters that contributed a palette color assigned to this cluster
        # (tracked by point index -> poster file, in the same order points
        # were pooled). A distance test would wrongly report 0 posters for
        # centers that are weighted averages of several colors.
        plist = []
        idx = 0
        for f in files:
            for _ in posters[f]["palette"]:
                if m[idx]:
                    plist.append(f)
                idx += 1
        universe.append({
            "hex": rgb2hex(rgb), "rgb": rgb,
            "name": nearest_name(rgb),
            "coverage_total_pct": round(cov, 2),
            "posters": sorted(set(plist)),
            "poster_count": len(set(plist)),
        })
    universe.sort(key=lambda u: -u["coverage_total_pct"])
    total_distinct = sum(p["distinct_colors_01pct"] for p in posters.values())
    out = {
        "method": {
            "tool_survey": "Adobe Color (harmony-aware, proprietary, web-only); ColorThief v2.6.0 (MMCQ median-cut, JS); Vibrant.js/node-vibrant v4.0.2 (semantic swatches); scikit-learn KMeans + Pillow (standard Python batch workflow); ImageMagick -colors (median-cut CLI); extcolors (Python counting). Wired in: own numpy KMeans (Lloyd, k-means++ init, seed 42) — same algorithm as the sklearn workflow, original code, no install risk — plus Pillow MEDIANCUT quantize as the distinct-count cross-check.",
            "k": K, "seed": SEED, "cluster_grid": f"{DS[0]}x{DS[1]} LANCZOS",
            "distinct_count_rule": "Pillow quantize to 256 colors (MEDIANCUT) on full 600x850; count colors covering >= 0.1% of pixels. unique_raw_colors = PIL getcolors count (capped at 1,000,000).",
            "role_rule": "Heuristic from coverage + border-touch + saturation/value + centroid; see COLOR-KEYS.md. Roles are a working label, not a claim about the artist's intent.",
        },
        "pack": "AI Poster Pack V1 (V4 level)",
        "poster_count": len(files),
        "total_distinct_colors_01pct_sum": total_distinct,
        "posters": posters,
        "universe_palette": universe,
    }
    with open(os.path.join(WORK, "color-keys.json"), "w") as fh:
        json.dump(out, fh, indent=2)
    print("WROTE", os.path.join(WORK, "color-keys.json"))
    print("TOTAL distinct (>=0.1%) summed across posters:", total_distinct)
    print("UNIVERSE TOP 5:", [(u["hex"], u["coverage_total_pct"]) for u in universe[:5]])

if __name__ == "__main__":
    main()
