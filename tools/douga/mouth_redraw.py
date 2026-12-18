#!/usr/bin/env python3
"""MOUTH REDRAW: her mouth goes from neutral to a soft smile as her eyes land on camera, drawn per frame.

Script of record (episodes/ep01/script-part1-v1.md, D-03): CUT 001R is silent; "the mouth stays in the
neutral -> soft-smile set". Script Scene 1: "A tiny smile."

Measured once on f1 (douga.json "mouth"): the mouth box and her two mouth corners. Per frame:
  1. her mouth is found by matching her own f1 mouth patch at scales 0.85-1.30 near where it was (the same
     tracker as the gaze redraw); a match under 0.6 stops the run;
  2. column by column across her mouth, her own column (lips, lip line and the skin just above and below,
     never reading past the bottom of the box, so her jaw line is never pulled in) is re-placed u(x) px higher, where u is 0 at the middle of her mouth, rises as the square of the distance to
     the full lift at each corner, and falls back to 0 a half mouth-width past the corner, so her corners turn
     up and nothing steps where the lift ends;
  3. the lift follows the smile curve: 0 until smile_start (her approved drawing exactly), eased to
     corner_lift px by smile_end, held to the end of the cut.
Nothing outside the mouth box changes; no AI touches her face (LIKENESS LAW).
Usage: mouth_redraw.py DOUGA_JSON   (reads mouth.source_dir, writes mouth.out_dir)"""
import json, os, sys, shutil
import cv2, numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gaze_redraw import grey_on, track_eye


def smile_amount(f, M):
    a, b = M['smile_start'], M['smile_end']
    if f <= a: return 0.0
    if f >= b: return 1.0
    t = (f - a) / (b - a); return t * t * (3 - 2 * t)


def lift_profile(x, cx, hw):
    r = np.abs(x - cx) / hw
    return np.where(r <= 1, r ** 2, np.clip((1.5 - r) / 0.5, 0, 1))


def main():
    cfgp = sys.argv[1]; C = json.load(open(cfgp)); here = os.path.dirname(os.path.abspath(cfgp)); M = C['mouth']
    pat = C.get('pattern', 'char_character_%04d.png')
    src = os.path.join(here, M['source_dir']); out = os.path.join(here, M['out_dir']); os.makedirs(out, exist_ok=True)
    rd = lambda f: cv2.imread(os.path.join(src, pat % f), cv2.IMREAD_UNCHANGED)
    ref = grey_on(rd(M.get('reference_frame', 1)))
    bx0, by0, bx1, by1 = M['box']; (lx, ly), (rx, ry) = M['corners']
    cx0 = (lx + rx) / 2.0; hw0 = (rx - lx) / 2.0
    sched = []
    for f in range(C['first'], C['last'] + 1):
        s = smile_amount(f, M)
        if s <= 0:
            shutil.copyfile(os.path.join(src, pat % f), os.path.join(out, pat % f))
            sched.append(f'f{f}: neutral (her approved drawing)'); continue
        im = rd(f); sc, X, Y, v = track_eye(ref, grey_on(im), M['box'])
        if v < 0.6: raise SystemExit(f'mouth f{f}: could not find her mouth (match {v:.2f})')
        # f1 coordinates -> this frame
        tx = lambda x: X + (x - bx0) * sc; ty = lambda y: Y + (y - by0) * sc
        cx, hw = tx(cx0), hw0 * sc
        x_a, x_b = int(np.floor(cx - 1.5 * hw)) - 1, int(np.ceil(cx + 1.5 * hw)) + 1
        y_a, y_b = int(round(ty(by0))), int(round(ty(by1)))
        res = im.astype(np.float32).copy(); col_idx = np.arange(im.shape[0], dtype=np.float32)
        lift = M['corner_lift'] * sc * s
        for x in range(x_a, x_b + 1):
            u = float(lift * lift_profile(np.array(x, dtype=np.float32), cx, hw))
            if u < 0.02: continue
            ys = np.arange(y_a, y_b + 1, dtype=np.float32)
            col = im[:, x, :].astype(np.float32)
            for c in range(4):
                res[y_a:y_b + 1, x, c] = np.interp(np.minimum(ys + u, y_b), col_idx, col[:, c])   # never reads below the box (her jaw line stays put)
        cv2.imwrite(os.path.join(out, pat % f), np.clip(np.round(res), 0, 255).astype(np.uint8))
        sched.append(f'f{f}: smile {s:.2f}, corners up {lift:.2f} px (match {v:.2f}, scale {sc:.2f})')
        print(sched[-1], flush=True)
    ev = os.path.join(here, 'evidence'); os.makedirs(ev, exist_ok=True)
    open(os.path.join(ev, 'mouth-schedule.txt'), 'w').write(
        'MOUTH REDRAW schedule (tools/douga/mouth_redraw.py): neutral to a soft smile as her eyes land on camera\n'
        + '\n'.join(sched) + '\n')


if __name__ == '__main__':
    main()
