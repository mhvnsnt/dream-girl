#!/usr/bin/env python3
"""BREATH REDRAW — her shoulders and the top of her sweater rise and fall with her breath, drawn per frame.

Usage: python3 tools/douga/breath_redraw.py <cut>/douga.json   (reads its "breath" block)

What it draws (method: docs/production/DOUGA-METHOD.md, "The breath redraw"):
  For every column across her shoulders and across the top fold of her sweater, the contour there (her own ink
  line and the few painted pixels inside it) is re-placed d pixels higher, column by column, with sub-pixel
  sampling, so the shoulder line and the sweater fold sit at the breath height of that frame. Everything inside
  her body stays her held painting; nothing above her neck is touched (LIKENESS LAW), and her hair is never
  touched. d follows the same 48-frame breath curve as the hair redraw, so hair and body breathe together.
  The run of columns tapers to zero at each end, so no step appears where a contour meets her hair or arm.

Everything is found on each frame's pixels: the edges are where her body (not hair) meets hair or the room
(shoulders) and where the dark sweater meets her skin (fold). Nothing is measured by hand.
"""
import json, os, sys
import numpy as np, cv2

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from douga_redraw import hair_mask


def breath_d(f, amp, period=48.0):
    """Same phase as the hair redraw's breath lift (t = f - 1): 0..amp pixels."""
    return amp * 0.5 * (1.0 + np.sin(2 * np.pi * (f - 1) / period))


def find_edges(im, box):
    """Per column x: (shoulder_y, fold_y) or None. Shoulder: first body pixel whose 4 pixels above are not body
    (hair or room) and which has her skin just inside. Fold: first dark sweater pixel with skin just above."""
    x0, y0, x1, y1 = box
    a = im[..., 3]; hair = hair_mask(im) > 0
    body = (a > 128) & ~hair
    hsv = cv2.cvtColor(im[..., :3], cv2.COLOR_BGR2HSV_FULL).astype(int)
    H, S, V = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    skin = (H < 30) & (S > 60) & (V > 55) & body
    dark = (V < 70) & body
    sh, fo = {}, {}
    for x in range(x0, x1):
        for y in range(y0 + 4, y1 - 8):
            if body[y, x] and not body[y - 4:y, x].any() and skin[y:y + 8, x].any():
                sh[x] = y; break
        for y in range(y0 + 6, y1 - 4):
            if dark[y:y + 14, x].sum() >= 12 and skin[y - 6:y, x].sum() >= 3:
                fo[x] = y; break
    return clean(clean(sh), 25, 4), clean(clean(fo), 25, 4)


def clean(e, k=7, tol=3):
    """Drop columns whose edge jumps away from its neighbours' median (a stray dark knit or highlight)."""
    xs = sorted(e); keep = {}
    for i, x in enumerate(xs):
        nb = [e[xs[j]] for j in range(max(0, i - k), min(len(xs), i + k + 1)) if abs(xs[j] - x) <= k]
        if abs(e[x] - np.median(nb)) <= tol: keep[x] = e[x]
    return keep


def runs(cols, min_len):
    """Contiguous runs of columns (gaps of 2 allowed) at least min_len long."""
    xs = sorted(cols); out = []; cur = []
    for x in xs:
        if cur and x - cur[-1] > 3:
            if len(cur) >= min_len: out.append(cur)
            cur = []
        cur.append(x)
    if len(cur) >= min_len: out.append(cur)
    return out


def raise_column(dst, src, x, y_edge, d, depth):
    """Re-place the contour band of column x d pixels higher: new(y) = old(y + d) for y from just above the
    new edge down to `depth` pixels inside. Sub-pixel by linear sampling of her own column."""
    if d <= 0.02: return
    ya = int(np.floor(y_edge - d)) - 1; yb = y_edge + depth
    ys = np.arange(ya, yb + 1, dtype=np.float32)
    col = src[:, x, :].astype(np.float32)
    idx = np.arange(col.shape[0], dtype=np.float32)
    for c in range(4):
        dst[ya:yb + 1, x, c] = np.interp(ys + d, idx, col[:, c])


def main():
    cfgp = sys.argv[1]; C = json.load(open(cfgp)); here = os.path.dirname(os.path.abspath(cfgp)); B = C['breath']
    pat = C.get('pattern', 'char_character_%04d.png')
    src_dir = os.path.join(here, B['source_dir']); out_dir = os.path.join(here, B['out_dir']); os.makedirs(out_dir, exist_ok=True)
    box = B['body_box']; taper = B.get('taper', 12); min_len = B.get('min_run', 12)
    sched = []
    for f in range(C['first'], C['last'] + 1):
        im = cv2.imread(os.path.join(src_dir, pat % f), cv2.IMREAD_UNCHANGED)
        out = im.astype(np.float32).copy()
        sh, fo = find_edges(im, box)
        ds = breath_d(f, B['shoulder_amp']); df = breath_d(f, B['fold_amp'])
        n = 0
        for edges, d, depth in ((sh, ds, B.get('shoulder_depth', 7)), (fo, df, B.get('fold_depth', 5))):
            for run in runs(edges, min_len):
                L = len(run)
                for i, x in enumerate(run):
                    w = min(1.0, (i + 1) / taper, (L - i) / taper)
                    raise_column(out, im, x, edges[x], d * w, depth); n += 1
        out = np.clip(np.round(out), 0, 255).astype(np.uint8)
        cv2.imwrite(os.path.join(out_dir, pat % f), out)
        sched.append(f'f{f}: shoulders up {ds:.2f} px, sweater fold up {df:.2f} px, {n} columns redrawn')
        print(sched[-1], flush=True)
    ev = os.path.join(here, 'evidence'); os.makedirs(ev, exist_ok=True)
    open(os.path.join(ev, 'breath-schedule.txt'), 'w').write(
        'BREATH REDRAW schedule (tools/douga/breath_redraw.py): her shoulder line and sweater fold re-placed per frame\n'
        + '\n'.join(sched) + '\n')


if __name__ == '__main__':
    main()
