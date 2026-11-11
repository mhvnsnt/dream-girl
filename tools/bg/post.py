"""撮影 (photography) post for BG plates - system python (numpy + PIL).

grade:   saturation + gentle S-curve, shadows pulled toward the TOD's chosen shadow hue
bloom:   threshold -> wide blur -> screen (CoMix-Wave-style light diffusion, kept subtle on BG)
grain:   fixed-seed paper grain (1-2%) so flat areas read as painted, not CG
modes:   colour (default) | manga_bw (B&W manga screentone, opening cuts 000A-000F)
         | defocus (CU plates with BG out of focus) | dark_pole (Ito/Ghoul darkness, 2D way)
"""
import os
import numpy as np
from PIL import Image, ImageFilter

def _blur(arr, r):
    im = Image.fromarray(np.clip(arr*255, 0, 255).astype(np.uint8))
    return np.asarray(im.filter(ImageFilter.GaussianBlur(r)), dtype=np.float32)/255.0

def grade(a, sat=1.18, contrast=0.10, shadow_tint=(0.42, 0.40, 0.72), tint_k=0.06):
    lum = (a[..., 0]*0.299 + a[..., 1]*0.587 + a[..., 2]*0.114)[..., None]
    a = lum + (a - lum)*sat
    a = a + contrast*(a - 0.5)*(1 - np.abs(2*a - 1))  # soft S
    w = np.clip(1 - lum*1.6, 0, 1)*tint_k
    a = a*(1 - w) + np.array(shadow_tint, np.float32)*w*a*2.0
    return np.clip(a, 0, 1)

def bloom(a, thr=0.86, radius=10, k=0.20):
    lum = a.max(axis=2, keepdims=True)
    hi = a*np.clip((lum - thr)/(1 - thr + 1e-4), 0, 1)
    b = _blur(hi, radius)*0.6 + _blur(hi, radius*3)*0.4
    return 1 - (1 - a)*(1 - np.clip(b*k*2, 0, 1))

def grain(a, amt=0.012, seed=7):
    rng = np.random.default_rng(seed)
    n = rng.normal(0, amt, a.shape[:2]).astype(np.float32)[..., None]
    return np.clip(a + n, 0, 1)

def manga_bw(a, scale=1.0):
    """B&W manga plate (opening 000A-000F): auto-levelled value -> 4 bands
    (white / light トーン / dense トーン / ベタ black) + Sobel ink on value AND hue edges,
    so pastel interiors still read as drawn manga, not a washed-out grey."""
    lum = a[..., 0]*0.299 + a[..., 1]*0.587 + a[..., 2]*0.114
    lo, hi = np.percentile(lum, 3), np.percentile(lum, 97)
    v = np.clip((lum - lo)/max(hi - lo, 1e-3), 0, 1)
    h, w = v.shape
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    def dots(period, frac):
        ang = np.deg2rad(45); p = period*scale
        u = (xx*np.cos(ang) + yy*np.sin(ang))/p; q = (-xx*np.sin(ang) + yy*np.cos(ang))/p
        d = np.sqrt((u - np.round(u))**2 + (q - np.round(q))**2)
        return d < frac
    out = np.ones_like(v)
    out[(v < 0.78) & dots(6.0, 0.24)] = 0.1          # light tone
    out[(v < 0.52) & dots(5.0, 0.36)] = 0.1          # dense tone
    out[v < 0.22] = 0.06                              # beta
    # ink: Sobel on value + chroma
    def sobel(ch):
        gx = np.zeros_like(ch); gy = np.zeros_like(ch)
        gx[1:-1, 1:-1] = (ch[1:-1, 2:] - ch[1:-1, :-2])*2 + ch[:-2, 2:] - ch[:-2, :-2] + ch[2:, 2:] - ch[2:, :-2]
        gy[1:-1, 1:-1] = (ch[2:, 1:-1] - ch[:-2, 1:-1])*2 + ch[2:, :-2] - ch[:-2, :-2] + ch[2:, 2:] - ch[:-2, 2:]
        return np.sqrt(gx*gx + gy*gy)
    e = sobel(v) + 0.6*(sobel(a[..., 0]) + sobel(a[..., 1]) + sobel(a[..., 2]))
    ink = e > np.percentile(e, 91)
    ink |= lum < (lo + 0.06)
    out[ink] = 0.0
    out = np.clip(out*0.96 + 0.03, 0, 1)
    return np.dstack([out, out, out])

def dark_pole(a):
    lum = (a[..., 0]*0.299 + a[..., 1]*0.587 + a[..., 2]*0.114)[..., None]
    crush = np.clip((lum - 0.06)/0.94, 0, 1)**1.25
    deep = np.array([0.05, 0.02, 0.07], np.float32)
    return np.clip(deep + (a - deep)*(crush/np.maximum(lum, 1e-3)), 0, 1)

def kuwahara(a, r):
    """Box Kuwahara (4-quadrant) - flattens texture into brush-like patches while keeping edges: the
    'painted poster-colour' surface of a hand BG instead of CG gradients."""
    from scipy.ndimage import uniform_filter
    k = int(max(2, r)) + 1
    lum = a @ np.array([0.299, 0.587, 0.114], np.float32)
    best_v = None; out = np.empty_like(a)
    for oy in (-(k//2), (k-1)//2):
        for ox in (-(k//2), (k-1)//2):
            m = uniform_filter(lum, k, origin=(oy, ox)); m2 = uniform_filter(lum*lum, k, origin=(oy, ox))
            v = m2 - m*m
            mc = np.stack([uniform_filter(a[..., c], k, origin=(oy, ox)) for c in range(3)], -1)
            if best_v is None:
                best_v = v; out[:] = mc
            else:
                sel = v < best_v; best_v = np.where(sel, v, best_v); out[sel] = mc[sel]
    return out

def expose(a, tod):
    tgt = {"night": 0.80, "interior_night": 0.85, "dark_pole": None, "evening": 0.88, "golden": 0.88}.get(tod, 0.97)
    if tgt is None: return a
    lum = a @ np.array([0.299, 0.587, 0.114], np.float32)
    p = float(np.percentile(lum, 98.0))
    g = float(np.clip(tgt / max(p, 1e-3), 0.7, 1.12 if tod in ("golden", "evening") else 1.6))
    return np.clip(a * g, 0, 1.2)

def painterly(a, scale):
    a = kuwahara(a, 3*scale)
    a = kuwahara(a, 2*scale)
    soft = _blur(a, 1.2*scale)
    return np.clip(a + 0.6*(a - soft), 0, 1)   # re-crisp the patch edges like a flat brush

SHADOW_HUE = {"golden": (0.55, 0.30, 0.60), "evening": (0.40, 0.25, 0.60), "night": (0.15, 0.15, 0.40),
              "dark_pole": (0.20, 0.05, 0.12), "interior_night": (0.30, 0.18, 0.55)}

def grade_paint(a, tod):
    """v002 colour grade (pointwise -> bakeable into DG_<tod>.cube)."""
    sh = SHADOW_HUE.get(tod, (0.42, 0.40, 0.72))
    return grade(a, shadow_tint=sh, sat=(1.22 if tod not in ("night", "dark_pole") else 1.08) * 1.12, contrast=0.16)

def process(src, dst, mode="colour", tod="day", bloom_k=0.20, style="paint"):
    im = Image.open(src); has_a = im.mode == "RGBA"
    alpha = np.asarray(im.split()[3], np.float32)/255.0 if has_a else None
    a = np.asarray(im.convert("RGB"), np.float32)/255.0
    sh = {"golden": (0.55, 0.30, 0.60), "evening": (0.40, 0.25, 0.60), "night": (0.15, 0.15, 0.40),
          "dark_pole": (0.20, 0.05, 0.12), "interior_night": (0.30, 0.18, 0.55)}.get(tod, (0.42, 0.40, 0.72))
    scale = a.shape[1]/1920.0
    if mode == "manga_bw":
        a = manga_bw(a, scale=max(scale, 0.5))
    else:
        if style == "paint":
            if not has_a: a = expose(a, tod)
            # brushwork is done in-render by Blender's anisotropic Kuwahara compositor node (_blender_build.paint_compositor);
            # BOOK layers (RGBA) skip it there, so they get the scipy box-Kuwahara here for a matching surface
            if has_a: a = painterly(np.clip(a, 0, 1), max(scale, 0.5))
        if style == "paint":
            import lut as _lut
            p = _lut.dg_path(tod)
            a = _lut.apply(np.clip(a, 0, 1), p) if os.path.exists(p) else grade_paint(a, tod)   # DG LUT = grade + base LUT
        else:
            a = grade(a, shadow_tint=sh, sat=1.22 if tod not in ("night", "dark_pole") else 1.08)
        if mode == "dark_pole" or tod == "dark_pole":
            a = dark_pole(a)
        if not has_a:
            a = bloom(a, radius=10*scale, k=bloom_k if tod not in ("night", "interior_night", "dark_pole") else bloom_k*1.6)
        if mode == "defocus":
            a = _blur(a, 7*scale)
        a = grain(a, 0.010)
    out = np.clip(a*255 + 0.5, 0, 255).astype(np.uint8)
    if has_a:
        Image.fromarray(np.dstack([out, (alpha*255).astype(np.uint8)]), "RGBA").save(dst, optimize=True)
    else:
        Image.fromarray(out, "RGB").save(dst, optimize=True)
