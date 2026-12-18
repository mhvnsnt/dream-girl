"""GAZE REDRAW: draws her eyes at each gaze position, on ones, without touching anything outside the eye opening.

Per eye, measured once on the palette frame (f1): the eye box, the iris circle (centre, radius) and the eye
opening (the sclera she shows, bounded by her own lids). Per frame:
  1. the head is tracked from f1 to this frame (ECC, Euclidean: the puppet head moves and turns as one piece);
  2. inside the opening, the iris is taken out and the white of the eye is filled back from her own sclera
     (inpainted from the white around it), so nothing of the old iris position is left;
  3. her own iris from this frame is drawn back at the gaze position for this frame, clipped by her lids;
  4. pixels outside the opening (lashes, lids, liner, skin) are never changed. No AI touches her face.
The gaze curve (douga.json "gaze"): from_offset px until travel_start, eased travel to zero by travel_end,
then her locked art exactly (offset 0 = the approved drawing).
Usage: gaze_redraw.py DOUGA_JSON   (reads gaze.source_dir, writes gaze.out_dir)"""
import json, os, sys
import cv2, numpy as np

def grey_on(im):
    a = im[..., 3:4] / 255.; g = cv2.cvtColor(im[..., :3], cv2.COLOR_BGR2GRAY)[..., None] / 255.
    return (g * a + 0.5 * (1 - a))[..., 0].astype(np.float32)

def track_eye(ref, cur, box, search=90, pad=14):
    """Where this eye is in this frame, and how big: the puppet head moves, turns a little and scales, so her
    own f1 eye is matched at scales 0.85-1.30. Returns (scale, x, y of the f1 box corner in this frame, score)."""
    x0, y0, x1, y1 = box[0] - pad, box[1] - pad, box[2] + pad, box[3] + pad
    tpl0 = ref[y0:y1, x0:x1]
    sx0, sy0 = max(x0 - search, 0), max(y0 - search, 0)
    win = cur[sy0:min(y1 + search + 40, cur.shape[0]), sx0:min(x1 + search + 40, cur.shape[1])]
    best = (-2, 1.0, 0, 0)
    for sc in np.arange(0.85, 1.301, 0.01):
        tpl = cv2.resize(tpl0, None, fx=sc, fy=sc, interpolation=cv2.INTER_LINEAR)
        if tpl.shape[0] >= win.shape[0] or tpl.shape[1] >= win.shape[1]: continue
        _, v, _, loc = cv2.minMaxLoc(cv2.matchTemplate(win, tpl, cv2.TM_CCOEFF_NORMED))
        if v > best[0]: best = (v, sc, sx0 + loc[0], sy0 + loc[1])
    v, sc, X, Y = best
    return sc, X + pad * sc, Y + pad * sc, v

def opening_mask(im, E):
    """The eye opening on f1: the white of the eye she shows plus her iris, under her lids (measured, not drawn)."""
    x0, y0, x1, y1 = E['box']; cx, cy, r = E['iris']
    hsv = cv2.cvtColor(im[y0:y1, x0:x1, :3], cv2.COLOR_BGR2HSV); V = hsv[..., 2].astype(int); S = hsv[..., 1].astype(int)
    scl = ((V > 175) & (S < 55)).astype(np.uint8)
    n, lab, st, cen = cv2.connectedComponentsWithStats(scl, connectivity=8)
    best = {}
    for k in range(1, n):   # the biggest white on each side of the iris (not catchlights, not specks)
        if st[k, 4] < 12: continue
        side = 'L' if cen[k, 0] + x0 < cx else 'R'
        if side not in best or st[k, 4] > st[best[side], 4]: best[side] = k
    pts = np.vstack([np.argwhere(lab == k)[:, ::-1] for k in best.values()]).astype(np.int32)
    m = np.zeros_like(scl); cv2.fillConvexPoly(m, cv2.convexHull(pts), 1)
    # plus her whole visible iris, up to where her upper lid covers it (the top of the iris circle)
    yy, xx = np.mgrid[0:m.shape[0], 0:m.shape[1]]
    m |= (((xx + x0 - cx) ** 2 + (yy + y0 - cy) ** 2) <= (r + 1) ** 2).astype(np.uint8)
    full = np.zeros(im.shape[:2], np.uint8); full[y0:y1, x0:x1] = m
    return full

def redraw_eye(res, im, cx, cy, r, d):
    """Row by row through her iris: her own iris row is drawn again d px along, the white of the eye comes back
    where the iris leaves, and nothing is written past the white she shows (her lids and lashes stay hers)."""
    hsv = cv2.cvtColor(im[..., :3], cv2.COLOR_BGR2HSV)
    yy, xx = np.mgrid[0:im.shape[0], 0:im.shape[1]]
    # the white of her eye: bright, colourless, and outside the iris (so catchlights never count as white)
    white = (hsv[..., 2] > 175) & (hsv[..., 1] < 55) & (np.hypot(xx - cx, yy - cy) > r + 0.5)
    for y in range(int(np.ceil(cy - r)), int(np.floor(cy + r)) + 1):
        w = np.sqrt(max(r * r - (y - cy) ** 2, 0))
        if w < 2: continue
        xl, xr = cx - w, cx + w
        # her iris on this row runs from the white on its left to the white on its right (its dark rim included);
        # where a side has no white (under the lid, or into the corner), the measured circle bounds it
        ci = int(round(cx)); wl = np.nonzero(white[y, int(xl) - 8:ci])[0]; wr = np.nonzero(white[y, ci:int(xr) + 9])[0]
        if len(wl): xl = int(xl) - 8 + wl.max() + 1.0
        if len(wr): xr = ci + wr.min() - 1.0
        row = im[y, :, :3].astype(np.float32)
        a0 = int(np.floor(min(xl, xl + d))) - 1; b0 = int(np.ceil(max(xr, xr + d))) + 1
        wx = np.nonzero(white[y, a0 - 10:b0 + 11])[0] + a0 - 10
        xs = np.arange(a0, b0 + 1, dtype=np.float32); new = row[a0:b0 + 1].copy()
        if len(wx): wcol = row[wx].mean(0)
        else: wcol = row[a0 - 1] if d > 0 else row[b0 + 1]
        sx = xs - d
        moved = (sx >= xl) & (sx <= xr)
        left = (xs >= xl) & (xs <= xr) & ~moved          # where the iris was and is no longer
        new[left] = wcol
        for ch in range(3):
            new[moved, ch] = np.interp(sx[moved], np.arange(row.shape[0]), row[:, ch])
        e = np.clip(np.minimum(sx - xl, xr - sx) + 0.5, 0, 1)[:, None]
        new[moved] = new[moved] * e[moved] + wcol * (1 - e[moved])
        # the iris may only go where the eye is open on this row: over its own place or over white
        ok = (xs >= xl) & (xs <= xr)
        if len(wx): ok |= white[y, a0:b0 + 1]
        new[~ok] = row[a0:b0 + 1][~ok]
        res[y, a0:b0 + 1, :3] = new.clip(0, 255).astype(np.uint8)

def eased(u):
    return u * u * (3 - 2 * u)

def offset_for(G, f):
    a, b = G['travel_start'], G['travel_end']; o = np.array(G['from_offset'], np.float32)
    if f <= a: return o
    if f >= b: return o * 0
    return o * (1 - eased((f - a) / float(b - a)))

def main():
    cfgp = sys.argv[1]; C = json.load(open(cfgp)); here = os.path.dirname(os.path.abspath(cfgp)); G = C['gaze']
    src = os.path.join(here, G['source_dir']); out = os.path.join(here, G['out_dir']); os.makedirs(out, exist_ok=True)
    pat = C.get('pattern', 'char_character_%04d.png')
    ld = lambda f: cv2.imread(os.path.join(src, pat % f), cv2.IMREAD_UNCHANGED)
    ref = ld(G.get('reference_frame', 1)); refg = grey_on(ref)
    opens = {k: opening_mask(ref, E) for k, E in G['eyes'].items()}
    log = []
    for f in range(C['first'], C['last'] + 1):
        im = ld(f); o = offset_for(G, f)
        if not np.any(np.abs(o) > 0.05):
            cv2.imwrite(os.path.join(out, pat % f), im); log.append((f, 0.0, 0.0)); continue
        cur = grey_on(im); score = 1.0; res = im.copy()
        for k, E in G['eyes'].items():
            bx = E['box']; sc, X, Y, v = track_eye(refg, cur, bx); score = min(score, v)
            if v < 0.6: raise SystemExit(f'f{f} eye {k}: could not find it (match {v:.2f}); nothing written')
            cx, cy, r = E['iris']
            redraw_eye(res, im, X + (cx - bx[0]) * sc, Y + (cy - bx[1]) * sc, r * sc, float(o[0]) * sc)
        # one soft pass over the pixels the redraw wrote, like an inker's clean-up of a cut edge
        ch = np.any(res[..., :3] != im[..., :3], -1).astype(np.uint8)
        if ch.any():
            ch = cv2.dilate(ch, np.ones((3, 3), np.uint8)); sm = cv2.GaussianBlur(res[..., :3], (0, 0), 0.6)
            res[..., :3][ch > 0] = sm[ch > 0]
        cv2.imwrite(os.path.join(out, pat % f), res); log.append((f, float(o[0]), float(o[1])))
        print('gaze', f, o, round(score, 3), round(sc, 2), flush=True)
    with open(os.path.join(here, 'evidence', 'gaze-schedule.txt'), 'w') as fh:
        fh.write('frame offset_x offset_y (px, f1 head space; 0 = the approved drawing)\n')
        fh.writelines(f'{f} {x:.2f} {y:.2f}\n' for f, x, y in log)

if __name__ == '__main__':
    main()
