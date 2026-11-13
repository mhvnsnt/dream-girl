"""Thread 2 measurement: Crazy Rari motion curves / weight / camera, from real frames.
Reads prior study diffs.npy + fb-crazy-rari-h264.mp4 (OpenCV-decodable).
Outputs per-second stats for chosen windows and phase-correlation camera shift.
"""
import cv2, numpy as np, json, sys
VID = "/home/hatch/workspace/_crazy-rari-study-20261113/fb-crazy-rari-h264.mp4"
diffs = np.load("/home/hatch/workspace/_crazy-rari-study-20261113/frames/diffs.npy")
print("diffs len", len(diffs), "fps 24")
# per-second mean diff + changed-frame count proxy (diff>1.0 counts as a changed frame)
for t0, t1, label in [
    (0, 4, "opening fridge POV"),
    (2, 4, "gun barrel entry"),
    (7, 13, "bullet hole + duck reveal"),
    (19, 26, "standoff wide"),
    (40, 48, "overhead floor fight"),
    (48, 55, "grapple t48.5"),
    (55, 62, "fight cont."),
    (62, 66, "duck scream + muzzle flash t62.5-65"),
    (66, 84, "fight tail"),
    (84, 90, "aftermath feathers floor"),
    (90, 94, "Rari leans over duck t90"),
    (94, 97, "bounty phone + eyes CU"),
]:
    seg = diffs[int(t0*24):int(t1*24)]
    changed = int((seg > 1.0).sum())
    print(f"{label}: t{t0}-{t1}s mean_diff={seg.mean():.2f} median={np.median(seg):.2f} "
          f"max={seg.max():.2f} changed_frames={changed}/{len(seg)} "
          f"eff_dps={changed/((t1-t0)):.1f} frozen={(seg<0.1).sum()}")

cap = cv2.VideoCapture(VID)
assert cap.isOpened()
W = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)); H = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
print("video", W, H, cap.get(cv2.CAP_PROP_FPS))

def frame_at(t):
    cap.set(cv2.CAP_PROP_POS_FRAMES, int(t*24))
    ok, f = cap.read()
    assert ok, t
    return cv2.cvtColor(cv2.resize(f, (320, 180)), cv2.COLOR_BGR2GRAY).astype(np.float32)

def phase_shift(a, b):
    # returns (dx, dy) shift of b relative to a in 320x180 px, via phase correlation
    s, _ = cv2.phaseCorrelate(a, b)
    return s  # (x, y)

# Camera-motion probe: sample frame pairs 0.5s apart inside each window, report median |shift|
for t0, t1, label in [(0,4,"opening"),(19,26,"standoff"),(40,48,"overhead fight"),
                      (48,55,"grapple"),(62,66,"scream/flash"),(84,90,"aftermath"),
                      (90,94,"lean-over"),(94,97,"eyes CU")]:
    shifts = []
    t = t0
    while t + 0.5 <= t1:
        try:
            a, b = frame_at(t), frame_at(t+0.5)
            dx, dy = phase_shift(a, b)
            # wrap-around correction for phaseCorrelate
            if dx > 160: dx -= 320
            if dy > 90: dy -= 180
            shifts.append((dx, dy))
        except Exception as e:
            print("  shift fail", label, t, e)
        t += 1.0
    if shifts:
        arr = np.array(shifts)
        mag = np.hypot(arr[:,0], arr[:,1])
        print(f"CAM {label}: n={len(shifts)} median_shift={np.median(mag):.2f}px/0.5s "
              f"(320x180 scale) max={mag.max():.2f} shifts={np.round(arr,1).tolist()}")

# Fine-grained: frame-by-frame diff around the duck scream (t62.5) and muzzle flash (t65)
# and around the grapple (t48.5) — print diff per frame to find anticipation/peak/settle shape
for tc, label in [(62.5, "duck scream"), (65.0, "muzzle flash"), (48.5, "grapple"),
                  (2.0, "gun barrel entry"), (90.0, "lean over duck")]:
    i0 = int((tc-1.0)*24); i1 = int((tc+1.5)*24)
    seg = diffs[i0:i1]
    print(f"\nFINE {label} t={tc}s frames {i0}-{i1} (frame#, diff):")
    print(" ".join(f"{i0+k}:{v:.1f}" for k, v in enumerate(seg)))
cap.release()
