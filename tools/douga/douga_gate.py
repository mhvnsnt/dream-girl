"""DOUGA GATE: proves every claimed new drawing with pixels, then writes DIFF-REPORT.md and the contact sheet.

A cut's drawings.json lists, under "douga", the drawn layer folder and, per drawn layer, the region it
lives in and the frames where it claims a new drawing. For every claimed frame the drawn layer is lined
up to the frame before inside that region (OpenCV ECC affine, which takes out any slide, turn or zoom
of the whole piece) and what is still different is measured. A claimed drawing whose leftover change is
below the floor FAILS: it is a moved or held picture, not a new drawing (REAL DRAWINGS law).
It also FAILS if the douga tool calls anything on the law_scan list, or if the claimed frames do not
match the "exposures" frame map the drawing-rate count uses.

Usage: douga_gate.py DRAWINGS_JSON [--sheet]    exit 1 on any failure
       douga_gate.py DRAWINGS_JSON --against layers/character   self-test: the old puppet frames must FAIL"""
import json, os, sys, re
import cv2, numpy as np
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
FLOOR = 0.004     # 0.4% of the region still different after lining up, at >30/255
PIX = 30

def frames_of(spec):
    out = []
    for part in str(spec).split(','):
        a, _, b = part.partition('-'); out += list(range(int(a), int(b or a) + 1))
    return out

def residual(A, B):
    W = np.eye(2, 3, dtype=np.float32)
    try:
        _, W = cv2.findTransformECC(A, B, W, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 100, 1e-5), None, 5)
    except cv2.error:
        pass
    al = cv2.warpAffine(B, W, (A.shape[1], A.shape[0]), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP)
    d = np.abs(al - A)[6:-6, 6:-6] * 255
    return float((d > PIX).mean())

def main():
    p = sys.argv[1]; s = json.load(open(p)); here = os.path.dirname(os.path.abspath(p)); D = s['douga']
    pat = D.get('pattern', 'char_character_%04d.png'); ddir = os.path.join(here, D['layer_dir'])
    if '--against' in sys.argv:   # self-test: point the gate at the old puppet frames; it must FAIL
        ddir = os.path.join(here, sys.argv[sys.argv.index('--against') + 1])
    def ld(f):
        im = cv2.imread(os.path.join(ddir, pat % f), cv2.IMREAD_UNCHANGED)
        a = im[..., 3:4] / 255.; g = cv2.cvtColor(im[..., :3], cv2.COLOR_BGR2GRAY)[..., None] / 255.
        return (g * a + 0.5 * (1 - a))[..., 0].astype(np.float32)   # flat grey behind, so the silhouette counts
    errs = []; rows = []; claimed = set(); gaze_line = None
    for layer, L in D['layers'].items():
        x0, y0, x1, y1 = L['region']; fr = frames_of(L['frames']); claimed |= set(fr)
        for f in fr:
            r = residual(ld(f - 1)[y0:y1, x0:x1], ld(f)[y0:y1, x0:x1])
            ok = r >= FLOOR; rows.append((f - 1, f, layer, r, L['change'], ok))
            if not ok: errs.append(f'{layer} f{f}: only {100*r:.2f}% changed after lining up (floor {100*FLOOR:.1f}%)')
    exp = set()
    for layer in D['layers']:
        for e in s['exposures'].get(layer, []): exp.add(e['frame'])
    missing = sorted(claimed - exp)
    if missing: errs.append(f'frames claimed by the douga but absent from the exposures frame map: {missing[:10]}')
    tool = os.path.join(ROOT, D.get('tool', 'tools/douga/douga_redraw.py'))
    if '--against' not in sys.argv:   # HEAD GUARD (Dec 18 2026): her head is the locked painted art, never re-filled
        cfg = json.load(open(os.path.join(here, D['config'])))
        ky = cfg.get('keep_above_y'); fe = cfg.get('keep_feather', 0)
        if ky is None: errs.append('douga config has no keep_above_y: the redraw may re-fill her head')
        else:
            src = os.path.join(here, cfg['source_dir']); top = int(ky - fe)
            for f in range(cfg['first'], cfg['last'] + 1):
                a = cv2.imread(os.path.join(src, pat % f), cv2.IMREAD_UNCHANGED)[:top]
                b = cv2.imread(os.path.join(ddir, pat % f), cv2.IMREAD_UNCHANGED)[:top]
                vis = lambda im: im[..., :3].astype(int) * im[..., 3:4].astype(int) // 255   # what shows (colour under clear pixels doesn't)
                n = int(((np.abs(vis(a) - vis(b)).max(-1) > 2) | (np.abs(a[..., 3].astype(int) - b[..., 3].astype(int)) > 2)).sum())
                if n: errs.append(f'head guard f{f}: {n} px above y={top} differ from her locked painted head')
    if 'gaze' in D and '--against' not in sys.argv:   # GAZE: her eyes drawn at each gaze, nothing else touched
        cfg = json.load(open(os.path.join(here, D['config']))); G = cfg['gaze']
        gsrc = os.path.join(here, G['source_dir']); gout = os.path.join(here, G['out_dir'])
        rd = lambda d, f: cv2.imread(os.path.join(d, pat % f), cv2.IMREAD_UNCHANGED)
        drawn = 0
        for f in range(cfg['first'], cfg['last'] + 1):
            a, b = rd(gsrc, f), rd(gout, f); diff = np.any(a != b, -1)
            ys, xs = np.nonzero(diff)
            if f >= G['travel_end'] and diff.any(): errs.append(f'gaze f{f}: should be her approved drawing exactly, but {diff.sum()} px differ')
            if f < G['travel_start'] and not diff.any(): errs.append(f'gaze f{f}: eyes were not drawn at the side gaze')
            if diff.any():
                drawn += 1
                x0, y0, x1, y1 = D['gaze']['face_box']
                if xs.min() < x0 or xs.max() > x1 or ys.min() < y0 or ys.max() > y1:
                    errs.append(f'gaze f{f}: pixels changed outside her eyes ({xs.min()},{ys.min()})-({xs.max()},{ys.max()})')
        gaze_line = (f"Gaze: {drawn} frames have her eyes drawn at a gaze position (toward the tablet until f{G['travel_start']}, "
                     f"travelling to camera until f{G['travel_end']}); from f{G['travel_end']} her approved drawing exactly; "
                     f"no pixel changed outside her eyes.")
        ddir = gout   # the layer the composite uses
    breath_line = None
    if 'breath' in D and '--against' not in sys.argv:   # BREATH: shoulders and sweater fold redrawn, nothing else
        cfg = json.load(open(os.path.join(here, D['config']))); Bc = cfg['breath']
        bsrc = os.path.join(here, Bc['source_dir']); bout = os.path.join(here, Bc['out_dir'])
        sys.path.insert(0, os.path.dirname(tool)); from breath_redraw import breath_d
        x0, y0, x1, y1 = Bc['body_box']; drawn = 0
        for f in range(cfg['first'], cfg['last'] + 1):
            a = cv2.imread(os.path.join(bsrc, pat % f), cv2.IMREAD_UNCHANGED); b = cv2.imread(os.path.join(bout, pat % f), cv2.IMREAD_UNCHANGED)
            diff = np.abs(a.astype(int) - b.astype(int)).max(-1) > 2; ys, xs = np.nonzero(diff)
            if breath_d(f, Bc['fold_amp']) > 0.3 and diff.sum() < 200:
                errs.append(f'breath f{f}: shoulders and sweater fold were not redrawn ({diff.sum()} px changed)')
            if diff.any():
                drawn += 1
                if xs.min() < x0 or xs.max() >= x1 or ys.min() < y0 or ys.max() >= y1:
                    errs.append(f'breath f{f}: pixels changed outside her shoulders and sweater fold ({xs.min()},{ys.min()})-({xs.max()},{ys.max()})')
        breath_line = (f"Breath: {drawn} frames have her shoulder line and sweater fold redrawn at the breath height "
                       f"(up to {Bc['shoulder_amp']} px, 48-frame curve shared with the hair); nothing changed above y={y0} "
                       f"or outside her body box.")
        ddir = bout   # the layer the composite uses
    mouth_line = None
    if 'mouth' in D and '--against' not in sys.argv:   # MOUTH: neutral until the smile starts, a drawn smile after
        cfg = json.load(open(os.path.join(here, D['config']))); Mc = cfg['mouth']
        msrc = os.path.join(here, Mc['source_dir']); mout = os.path.join(here, Mc['out_dir'])
        x0, y0, x1, y1 = D['gaze']['face_box'] if 'gaze' in D else D['mouth']['face_box']; drawn = 0
        for f in range(cfg['first'], cfg['last'] + 1):
            a = cv2.imread(os.path.join(msrc, pat % f), cv2.IMREAD_UNCHANGED); b = cv2.imread(os.path.join(mout, pat % f), cv2.IMREAD_UNCHANGED)
            diff = np.abs(a.astype(int) - b.astype(int)).max(-1) > 2; ys, xs = np.nonzero(diff)
            if f <= Mc['smile_start'] and diff.any(): errs.append(f'mouth f{f}: should be her approved mouth exactly, but {diff.sum()} px differ')
            if f >= Mc['smile_end'] and diff.sum() < 50: errs.append(f'mouth f{f}: the smile was not drawn')
            if diff.any():
                drawn += 1
                if xs.min() < x0 or xs.max() >= x1 or ys.min() < y0 or ys.max() >= y1:
                    errs.append(f'mouth f{f}: pixels changed outside her face ({xs.min()},{ys.min()})-({xs.max()},{ys.max()})')
        mouth_line = (f"Mouth: her approved mouth through f{Mc['smile_start']}; a soft smile drawn on {drawn} frames, corners up to "
                      f"{Mc['corner_lift']} px by f{Mc['smile_end']} and held; nothing changed outside her face.")
        ddir = mout   # the layer the composite uses
    sys.path.insert(0, os.path.join(ROOT, 'tools/standards')); import law_scan   # one banned list, kept in law_scan
    if law_scan.scan([tool]):
        errs.append('the douga tool mentions a banned interpolator')
    rep = [f"# DIFF-REPORT — {s['cut']} (douga)", '',
           f"Written by `tools/douga/douga_gate.py`. Each row is a pair of consecutive drawings: the share of the "
           f"drawn region still different after lining the later drawing up to the earlier one (affine: slides, turns and "
           f"zooms of the whole piece are taken out first). Floor for a real new drawing: {100*FLOOR:.1f}%.", '',
           '| pair | layer | still different after lining up | named change | verdict |', '|---|---|---|---|---|']
    rep += [f'| f{a}→f{b} | {l} | {100*r:.2f}% | {c} | {"PASS" if ok else "FAIL"} |' for a, b, l, r, c, ok in rows]
    rep += ['', f"Result: {'PASS' if not errs else 'FAIL'} — {sum(r[5] for r in rows)}/{len(rows)} claimed drawings proven."]
    if gaze_line: rep += ['', gaze_line]
    if breath_line: rep += ['', breath_line]
    if mouth_line: rep += ['', mouth_line]
    rep += [f'- {e}' for e in errs]
    if '--against' not in sys.argv:
        open(os.path.join(here, 'DIFF-REPORT.md'), 'w').write('\n'.join(rep) + '\n')
    if '--sheet' in sys.argv:
        tiles = []
        for layer, L in D['layers'].items():
            x0, y0, x1, y1 = L.get('sheet_crop', L['region'])
            for f in [frames_of(L['frames'])[0] - 1] + frames_of(L['frames']):
                im = cv2.imread(os.path.join(ddir, pat % f), cv2.IMREAD_UNCHANGED)[y0:y1, x0:x1].astype(float)
                a = im[..., 3:4] / 255.; t = (im[..., :3] * a + np.array([205, 190, 235]) * (1 - a)).astype(np.uint8)
                t = cv2.resize(t, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA)
                cv2.putText(t, f'f{f}', (4, 16), 0, 0.5, (0, 0, 0), 1, cv2.LINE_AA); tiles.append(t)
        cols = 12; h, w = tiles[0].shape[:2]
        while len(tiles) % cols: tiles.append(np.full_like(tiles[0], 255))
        sheet = np.vstack([np.hstack(tiles[i:i + cols]) for i in range(0, len(tiles), cols)])
        cv2.imwrite(os.path.join(here, 'contact-sheet-douga.jpg'), sheet, [cv2.IMWRITE_JPEG_QUALITY, 85])
    if '--against' not in sys.argv and D.get('self_test_against'):   # the old puppet frames must still FAIL
        import subprocess
        st = subprocess.run([sys.executable, os.path.abspath(__file__), p, '--against', D['self_test_against']],
                            capture_output=True, text=True)
        if st.returncode == 0: errs.append(f"self-test: the gate passed the old frames in {D['self_test_against']} (it must fail them)")
        else: print(f"self-test: old frames in {D['self_test_against']} fail as they should")
    print(f"DOUGA GATE: {'PASS' if not errs else 'FAIL'} ({len(rows)} claimed drawings, {len(errs)} problems)")
    for e in errs: print('  ' + e)
    sys.exit(1 if errs else 0)

if __name__ == '__main__':
    main()
