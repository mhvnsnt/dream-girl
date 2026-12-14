"""Blink check: measures every blink frame against the open eye, so a wrong blink is caught by
numbers before anyone has to look at it or measure it.

Per frame, per eye (frames lined up to the open frame first, so a camera move never reads as a lid):
  visible%   how much of the open eye (white + grey iris: unsaturated, never skin) still shows
             between the top lash line and the closed-lid line. Closed must be ~0.
  lid_drop%  how far the top lash line has come down: 0 = where it sits open, 100 = the
             closed-lid line.
It FAILS when:
  - the eye changes but the top lash line hasn't moved (the CUT 001R v3 mistake: the eye
    "closed" underneath lashes that never came down, so the top of the eye still showed);
  - any of the eye still shows while the lid is down;
  - the lid doesn't travel down and then back up in order;
  - the lid never reaches the closed-lid line.
Usage: check.py BLINK_JSON [--dirs DIR [DIR ...]] [--range FIRST LAST]
       (dirs default to the spec's "current_dirs"; exit 1 on FAIL)"""
import argparse, os, sys
import cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from spec import load_spec, frame_loader, curve
from align import align

def eyeinfo(img, eyes):
    lum = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(float)
    sat = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)[..., 1].astype(float)
    res = {}
    for n, e in eyes.items():
        c0, c1 = e['corners']; xs = np.arange(c0 + 4, c1 - 3)
        T = curve(e['T'], xs); L = curve(e['L'], xs)
        vis = 0; tops = []
        for i, x in enumerate(xs):
            col = slice(int(T[i]) + 1, int(L[i]) + 1)
            l = lum[col, x]; s = sat[col, x]
            vis += np.sum((l > 60) & (s < 55))
            dark = np.where(l < 70)[0]
            if len(dark):
                tops.append(int(T[i]) + 1 + dark[0])
        res[n] = (vis, np.median(tops) if tops else np.nan, np.median(L))
    return res

def run(s, dirs, first, last, out=print):
    eyes = s['eyes']; load = frame_loader(s, dirs)
    of = s['open_frame']; ref = load(of); base = eyeinfo(ref, eyes)
    names = list(eyes)
    out('frame ' + ''.join(f'  {n}_visible%  {n}_lid_drop%' for n in names))
    rows = []
    for f in range(first, last + 1):
        img = load(f)
        if f != of:
            W = align(ref, img, eyes)
            img = cv2.warpAffine(img, W, (ref.shape[1], ref.shape[0]), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP)
        r = eyeinfo(img, eyes); row = []
        for n in names:
            vis, top, l = r[n]; v0, top0, _ = base[n]
            row += [100 * vis / max(v0, 1), 100 * (top - top0) / max(l - top0, 1)]
        rows.append((f, row))
        out(f'f{f:<5}' + ''.join(f'{row[2*k]:12.1f} {row[2*k+1]:12.1f}' for k in range(len(names))))
    fails = []
    for k, n in enumerate(names):
        seq = [(f, r[2 * k], r[2 * k + 1]) for f, r in rows]
        for f, v, d in seq:
            if v < 90 and d < 10:
                fails.append(f'f{f} eye {n}: {v:.0f}% of the open eye still shows, but the top lash line has not come down ({d:.0f}%)')
            if d >= 70 and v > 3:
                fails.append(f'f{f} eye {n}: lid is down ({d:.0f}%) but {v:.0f}% of the eye still shows')
        ds = [d for _, _, d in seq]; m = ds.index(max(ds))
        if any(ds[i + 1] < ds[i] - 5 for i in range(m)) or any(ds[i + 1] > ds[i] + 5 for i in range(m, len(ds) - 1)):
            fails.append(f'eye {n}: lid does not travel down then back up in order')
        if max(ds) < 70:
            fails.append(f'eye {n}: lid never reaches the closed line (max {max(ds):.0f}%)')
    out('\nBLINK CHECK: ' + ('PASS' if not fails else 'FAIL'))
    for x in fails[:12]:
        out(' - ' + x)
    return not fails

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('spec'); ap.add_argument('--dirs', nargs='+'); ap.add_argument('--range', nargs=2, type=int)
    a = ap.parse_args()
    s = load_spec(a.spec)
    first, last = a.range or s['check_range']
    ok = run(s, a.dirs or s['current_dirs'], first, last)
    sys.exit(0 if ok else 1)

if __name__ == '__main__':
    main()
