"""Real drawings per second: counts the frames where a character's drawing actually changes,
not frames where the same picture slides, zooms or drifts.

For each pair of neighbouring frames and each region in the cut's drawings.json (face, body,
hands...), the later frame is lined up to the earlier one inside that region (OpenCV ECC affine:
this removes a camera push, a pan, or a whole piece sliding/turning as one), and what still differs
is counted. If enough of a region is still different after lining up, the drawing changed there:
a new drawing. A crop-slide, a zoom or a rigid piece moving alone counts as nothing.

Note: for a puppet cut, give "exposures" (the frame map) in drawings.json: that count is
authoritative. The pixel counter alone counts pieces that move or turn on their own (a head
plane turning on a body plane) as changes, so it is only an upper bound.
Also: lining up by region can't tell a fully redrawn in-between from a piece that bends or warps
in a non-rigid way; the agent still looks at the flagged frames (contact sheet) before calling
them drawings. The count is an upper bound on real drawings, never inflated by camera moves.

Usage: drawing_rate.py DRAWINGS_JSON [--sheet]    exit 1 if a cut marked "deliverable" is below target
drawings.json keys: frame_pattern, frame_dirs (searched in order), first, last, fps, regions
{name: [x0,y0,x1,y1]}, target_dps, target_reason, status ("in production" | "deliverable")"""
import json, os, sys
import cv2, numpy as np

CHANGE_FRACTION = 0.0025   # 0.25% of a region still different after lining up = a new drawing
PIXEL_DIFF = 30            # out of 255

def load_spec(p):
    s = json.load(open(p)); s['_dir'] = os.path.dirname(os.path.abspath(p)); return s

def loader(s):
    dirs = [os.path.join(s['_dir'], d) for d in s['frame_dirs']]; pat = s.get('frame_pattern', 'comp_%04d.png')
    def ld(f):
        for d in dirs:
            p = os.path.join(d, pat % f)
            if os.path.exists(p):
                return cv2.cvtColor(cv2.imread(p), cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
        raise FileNotFoundError(f'frame {f}')
    return ld

def residual(a, b, box):
    x0, y0, x1, y1 = box; A = a[y0:y1, x0:x1]; B = b[y0:y1, x0:x1]
    W = np.eye(2, 3, dtype=np.float32)
    try:
        _, W = cv2.findTransformECC(A, B, W, cv2.MOTION_AFFINE, (3, 100, 1e-5), None, 5)
    except cv2.error:
        pass
    al = cv2.warpAffine(B, W, (A.shape[1], A.shape[0]), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP)
    d = np.abs(al - A)[8:-8, 8:-8] * 255
    return int((d > PIXEL_DIFF).sum()), d.size

def measure(s, out=print):
    ld = loader(s); a, b = s['first'], s['last']; fps = s.get('fps', 24)
    prev = ld(a); changes = [a]; rows = []
    for f in range(a + 1, b + 1):
        cur = ld(f); hit = []
        for name, box in s['regions'].items():
            n, size = residual(prev, cur, box)
            if n > CHANGE_FRACTION * size:
                hit.append(f'{name} {100 * n / size:.2f}%')
        if hit:
            changes.append(f)
        rows.append((f, hit)); prev = cur
    n = len(changes); secs = (b - a + 1) / fps; dps = n / secs
    holds = [changes[i + 1] - changes[i] for i in range(len(changes) - 1)] + [b + 1 - changes[-1]]
    out(f'frames {a}-{b} at {fps} fps ({secs:.2f} s)')
    out(f'new drawings: {n}  ->  {dps:.2f} real drawings per second (target {s["target_dps"]})')
    out(f'longest hold: {max(holds)} frames; hold lengths: ' + ', '.join(f'{k}x{v}' for k, v in sorted({h: holds.count(h) for h in holds}.items())))
    out('frames with a new drawing: ' + ' '.join(map(str, changes)))
    missing = max(0, int(np.ceil(s['target_dps'] * secs)) - n)
    out(f'drawings missing to reach the target: {missing}')
    return dps, missing, changes

def measure_exposures(s, out=print):
    """Authoritative count from the cut's own frame map: "exposures" lists, per layer, the frame
    where each drawing starts. A layer only counts a new drawing when its art itself changes
    (a different drawing), never when the same art moves, turns or scales."""
    a, b = s['first'], s['last']; fps = s.get('fps', 24); secs = (b - a + 1) / fps
    starts = set()
    for layer, seq in s['exposures'].items():
        last = None
        for e in sorted(seq, key=lambda e: e['frame']):
            if e['drawing'] != last:
                starts.add(e['frame']); last = e['drawing']
    changes = sorted(starts); n = len(changes); dps = n / secs
    unique = sorted({e['drawing'] for seq in s['exposures'].values() for e in seq})
    holds = [changes[i + 1] - changes[i] for i in range(n - 1)] + [b + 1 - changes[-1]]
    out(f'frames {a}-{b} at {fps} fps ({secs:.2f} s), counted from the frame map (authoritative)')
    out(f'frames where a drawing changes: {n}  ->  {dps:.2f} real drawings per second (target {s["target_dps"]})')
    out(f'distinct drawings in the cut: {len(unique)}: ' + ', '.join(unique))
    out(f'longest hold: {max(holds)} frames')
    out('frames with a new drawing: ' + ' '.join(map(str, changes)))
    missing = max(0, int(np.ceil(s['target_dps'] * secs)) - n)
    out(f'drawings missing to reach the target: {missing}')
    if 'regions' in s:
        import io
        buf = io.StringIO(); pdps, _, _ = measure(s, out=lambda t: buf.write(t + '\n'))
        out(f'(pixel counter, upper bound only: {pdps:.2f}/s. It also counts pieces that move or turn on their own, '
            'so it is never reported as the drawing count for a puppet cut.)')
    return dps, missing, changes

def count(s, out=print):
    return measure_exposures(s, out) if 'exposures' in s else measure(s, out)

def main():
    p = sys.argv[1]; s = load_spec(p)
    dps, missing, changes = count(s)
    ok = dps >= s['target_dps'] - 1e-6
    status = s.get('status', 'in production')
    print(f"DRAWING RATE: {'MEETS TARGET' if ok else 'BELOW TARGET'} ({status})")
    sys.exit(1 if (status == 'deliverable' and not ok) else 0)

if __name__ == '__main__':
    main()
