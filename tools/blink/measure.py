"""Find the eyes and their lid lines by themselves, from the cut's own open-eye and closed-eye
frames, so nobody has to measure them by hand.

How it finds them (the same way the CUT 001R v4 blink was placed):
 1. Eyes: line the closed frame up with the open frame, then look for the two places where the
    open frame shows eye (white or grey, unsaturated: never skin, which is saturated) and the
    closed frame doesn't. Two blobs at about the same height, side by side = the two eyes.
    Or pass --eyes to give rough boxes yourself.
 2. Lid lines, column by column across each eye, in the open frame:
      T  top edge of the upper lash band (where the lid has to start coming down from)
      U  bottom edge of that band (where the eye starts)
      L  the lower lash line (where the closed lid must land)
    Walk up from the middle of the eye through non-skin until skin starts (that is T), walk
    down until skin starts again (that is L); U is where the dark lash band above the eye ends.
    Each line is then fitted with a smooth curve and odd columns are thrown out, so one stray
    lash or highlight can't bend it.
 3. Corners: where the opening is at least a third of its tallest height.
 4. Plate (how the lid skin gets made): 'inpaint' when there's skin above the lashes to fill
    from, 'mirror' when hair sits right on top of the eye (inpainting would drag hair in).
 5. Keep boxes: small marks near the eye (piercings, tattoos, freckles) that don't change
    between open and closed, so the redraw never paints over them.
Writes the result into the cut's blink.json under "eyes" and "keep", and saves a zoomed picture
with the lines drawn on it so you can look before you trust it.

Usage: measure.py BLINK_JSON [--eyes x0,y0,x1,y1 x0,y0,x1,y1] [--sheet out.png] [--no-save | --print-only]"""
import argparse, os, sys
import cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from spec import load_spec, save_spec, frame_loader, curve

DARK = 90           # luma below this is ink / lash
def masks(img):
    lum = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.int32)
    sat = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)[..., 1].astype(np.int32)
    eye = (lum > 60) & (sat < 55)                  # eye white / grey iris, never skin
    skin = (lum > 95) & (lum < 235) & (sat >= 55)  # warm, saturated, mid-bright
    return lum, sat, eye, skin

def rough_align(ref, img):
    g1 = cv2.cvtColor(ref, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
    g2 = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
    W = np.eye(2, 3, dtype=np.float32)
    try:
        _, W = cv2.findTransformECC(g1, g2, W, cv2.MOTION_AFFINE,
                                    (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 100, 1e-5), None, 5)
    except cv2.error:
        pass
    return cv2.warpAffine(img, W, (ref.shape[1], ref.shape[0]), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP,
                          borderMode=cv2.BORDER_REPLICATE)

def find_eyes(o, c):
    _, _, eye_o, _ = masks(o)
    d = np.abs(o.astype(np.int32) - c.astype(np.int32)).max(2)
    B = 40
    d[:B] = 0; d[-B:] = 0; d[:, :B] = 0; d[:, -B:] = 0
    m = cv2.morphologyEx((d > 25).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    cands = []
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if a < 150 or w < 15 or h < 10 or w > 400 or h > 300 or w < 0.6 * h:
            continue
        score = int(eye_o[lab == i].sum())     # eye pixels that went away when she closed
        if score > 0.08 * a:
            cands.append((score, (x, y, x + w, y + h)))
    best, pair = -1, None
    for i in range(len(cands)):
        for j in range(i + 1, len(cands)):
            (s1, a), (s2, b) = cands[i], cands[j]
            ha, hb = a[3] - a[1], b[3] - b[1]
            wa, wb = a[2] - a[0], b[2] - b[0]
            dy = abs((a[1] + a[3]) - (b[1] + b[3])) / 2
            dx = abs((a[0] + a[2]) - (b[0] + b[2])) / 2
            if dy < 1.2 * max(ha, hb) and 0.8 * max(wa, wb) < dx < 6 * max(wa, wb) and s1 + s2 > best:
                best, pair = s1 + s2, (a, b)
    if pair is None:
        sys.exit('measure: could not find two eyes by themselves; pass --eyes x0,y0,x1,y1 x0,y0,x1,y1')
    a, b = sorted(pair, key=lambda r: r[0])
    return {'L': list(map(int, a)), 'R': list(map(int, b))}   # L = left of frame

def robust_fit(xs, ys, deg=2, side=0):
    """Smooth curve through the points, throwing out odd ones. side=-1 keeps the upper envelope
    (points below the curve are what's thrown out: an iris under the top lid), side=+1 the lower."""
    xs, ys = np.asarray(xs, float), np.asarray(ys, float)
    keep = np.ones(len(xs), bool)
    for _ in range(6):
        if keep.sum() < deg + 2:
            break
        p = np.polyfit(xs[keep], ys[keep], deg)
        r = ys - np.polyval(p, xs)
        thr = max(2.0, 2.5 * np.median(np.abs(r[keep])))
        if side < 0:
            keep = r <= thr * 0.6
        elif side > 0:
            keep = r >= -thr * 0.6
        else:
            keep = np.abs(r) <= thr
    return np.polyfit(xs[keep], ys[keep], deg), keep

def walk_dark(lum, x, y, step, limit):
    """from row y, walk while the column stays dark (ink/lash), allowing 2-row gaps"""
    last = y; gap = 0
    while (y - limit) * step < 0 and 0 <= y < lum.shape[0]:
        if lum[y, x] < DARK:
            last = y; gap = 0
        else:
            gap += 1
            if gap > 2:
                break
        y += step
    return last

def measure_eye(o, box):
    lum, sat, eye, skin = masks(o)
    x0, y0, x1, y1 = box
    pad = (y1 - y0) // 2
    ya = max(0, y0 - pad)
    # the eye = the big blobs of eye pixels in the box; small bright specks (a piercing's
    # highlight, a glint on a tattoo) are left out
    sub = eye[ya:y1 + pad, x0:x1 + 1].astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(sub)
    if n < 2:
        return None
    big = st[1:, 4].max()
    good = np.isin(lab, [i for i in range(1, n) if st[i, 4] >= 0.15 * big])
    top, bot = {}, {}
    for j, x in enumerate(range(x0, x1 + 1)):
        r = np.where(good[:, j])[0]
        if len(r) >= 2:
            top[x] = ya + int(r.min()); bot[x] = ya + int(r.max())
    if len(top) < 6:
        return None
    wx = np.array(sorted(top))
    w = int(wx.max() - wx.min())
    c0, c1 = int(wx.min()) - max(2, w // 12), int(wx.max()) + max(2, w // 12)   # eye corners
    # top/bottom of the eye: a dark iris hides the white under the lid in the middle columns, so
    # take the highest white within a quarter-eye window (the white beside the iris), then fit
    k = max(3, len(wx) // 4)
    tv = np.array([top[x] for x in wx]); bv = np.array([bot[x] for x in wx])
    tenv = np.array([tv[max(0, i - k):i + k + 1].min() for i in range(len(wx))])
    benv = np.array([bv[max(0, i - k):i + k + 1].max() for i in range(len(wx))])
    pU, _ = robust_fit(wx, tenv, 2)
    pB, _ = robust_fit(wx, benv, 2)
    h = float(np.median(np.polyval(pB, wx) - np.polyval(pU, wx)))
    Ts, Ls = [], []
    for x in wx:
        u = int(round(np.polyval(pU, x))); b = int(round(np.polyval(pB, x)))
        Ts.append(walk_dark(lum, x, u - 1, -1, int(u - 0.9 * h)))   # up through the upper lash band
        Ls.append(walk_dark(lum, x, b + 1, +1, int(b + 0.5 * h)))   # down through the lower lash line
    # the upper lash band is about the same thickness all the way across; measure it only where
    # skin sits right above it (hair above the eye would make the band look taller than it is)
    th = []
    for x, t in zip(wx, Ts):
        if skin[max(0, t - 5):max(1, t - 1), x].mean() > 0.5:
            u = np.polyval(pU, x); th.append(u - t)
    band = float(np.median(th)) if len(th) >= 3 else float(np.median(np.polyval(pU, wx) - np.array(Ts)))
    pT = pU.copy(); pT[-1] -= band; kT = np.array([len(th) / len(wx)])
    pL, kL = robust_fit(wx, Ls, 2)
    ex0, ex1 = c0 - int(0.12 * w), c1 + int(0.08 * w)   # lash band runs a little past the corners
    gx = np.arange(ex0, ex1 + 1)
    U = np.polyval(pU, gx) - 1
    T = np.minimum(np.polyval(pT, gx), U - 3)
    L = np.maximum(np.polyval(pL, gx), U + 3)
    step = max(4, (ex1 - ex0) // 10)
    pts = lambda Y: [[int(x), int(round(float(Y[i])))] for i, x in enumerate(gx) if (x - ex0) % step == 0 or x == ex1]
    above = [skin[max(0, int(T[i]) - 6):max(1, int(T[i]) - 1), x].mean() for i, x in enumerate(gx)]
    plate = 'inpaint' if np.mean(above) > 0.6 else 'mirror'
    return dict(box=[int(v) for v in box], x=[int(ex0), int(ex1)], corners=[c0, c1], plate=plate,
                thin=0.2 if plate == 'inpaint' else 0.5,
                T=pts(T), U=pts(U), L=pts(L),
                fit_kept={'T': round(float(kT.mean()), 2), 'L': round(float(kL.mean()), 2)})

def find_keep(o, c, eyes):
    lum, sat, eye, skin = masks(o)
    d = np.abs(o.astype(np.int32) - c.astype(np.int32)).max(2)
    keep = []
    for e in eyes.values():
        x0, x1 = e['x']; xs = np.arange(x0, x1 + 1)
        T, L = curve(e['T'], xs), curve(e['L'], xs)
        y0, y1 = max(0, int(T.min()) - 8), int(L.max()) + 22
        if y1 <= y0:
            continue
        mark = (~skin[y0:y1, x0 - 16:x1 + 17]).astype(np.uint8)
        n, lab, st, _ = cv2.connectedComponentsWithStats(mark)
        for i in range(1, n):
            x, y, w, h, a = st[i]
            X, Y = x + x0 - 16, y + y0
            if a < 8 or w > 30 or h > 30:
                continue
            reg = lab == i
            if d[y0:y1, x0 - 16:x1 + 17][reg].mean() > 25:
                continue       # it changes when she blinks: it's part of the eye, not a mark
            cx = X + w / 2
            if x0 <= cx <= x1 and np.interp(cx, xs, T) - 2 <= Y + h / 2 <= np.interp(cx, xs, L) + 2:
                continue       # inside the eye opening
            keep.append([int(X - 2), int(Y - 2), int(X + w + 2), int(Y + h + 2)])
    return keep

def sheet(o, eyes, keep, out):
    v = o.copy()
    for e in eyes.values():
        xs = np.arange(e['x'][0], e['x'][1] + 1)
        for k, col in (('T', (0, 0, 255)), ('U', (0, 200, 255)), ('L', (255, 0, 0))):
            ys = curve(e[k], xs)
            for x, y in zip(xs, ys):
                v[int(round(y)), x] = col
        for cx in e['corners']:
            cv2.line(v, (cx, int(curve(e['T'], [cx])[0])), (cx, int(curve(e['L'], [cx])[0])), (0, 255, 0), 1)
    for a0, b0, a1, b1 in keep:
        cv2.rectangle(v, (a0, b0), (a1, b1), (255, 0, 255), 1)
    xs = [q for e in eyes.values() for q in e['box'][0::2]]; ys = [q for e in eyes.values() for q in e['box'][1::2]]
    x0, x1, y0, y1 = min(xs) - 30, max(xs) + 30, min(ys) - 40, max(ys) + 40
    crop = v[max(0, y0):y1, max(0, x0):x1]
    cv2.imwrite(out, cv2.resize(crop, None, fx=5, fy=5, interpolation=cv2.INTER_NEAREST))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('spec'); ap.add_argument('--eyes', nargs=2); ap.add_argument('--sheet')
    ap.add_argument('--print-only', action='store_true', help='print what it found, change nothing')
    ap.add_argument('--no-save', action='store_true', help='draw the sheet but leave blink.json as it is')
    a = ap.parse_args()
    s = load_spec(a.spec)
    load = frame_loader(s, s['source_dirs'])
    o = load(s['open_frame']); c = rough_align(o, load(s['closed_frame']))
    boxes = ({'L': [int(v) for v in a.eyes[0].split(',')], 'R': [int(v) for v in a.eyes[1].split(',')]}
             if a.eyes else find_eyes(o, c))
    from align import to_ref
    c, _ = to_ref(o, load(s['closed_frame']), {k: {'box': b} for k, b in boxes.items()})
    eyes = {}
    for k, b in boxes.items():
        r = measure_eye(o, b)
        if r is None:
            sys.exit(f'measure: no eye found inside box {b}')
        eyes[k] = r
    keep = find_keep(o, c, eyes)
    if a.print_only:
        import json; print(json.dumps({'eyes': eyes, 'keep': keep}, indent=1)); return
    if not a.no_save:
        s['eyes'] = eyes; s['keep'] = keep; s['measured_by'] = 'tools/blink/measure.py'
        save_spec(s)
    out = a.sheet or os.path.join(s['_dir'], 'evidence', 'blink-measure.png')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    sheet(o, eyes, keep, out)
    for k, e in eyes.items():
        look = ' LOOK AT THE SHEET: few clean columns (hair or a turned eye)' if min(e['fit_kept'].values()) < 0.5 else ''
        print(f"eye {k}: box {e['box']} x {e['x']} corners {e['corners']} plate {e['plate']} fit_kept {e['fit_kept']}{look}")
    print(f'keep marks: {len(keep)}; sheet: {out}')

if __name__ == '__main__':
    main()
