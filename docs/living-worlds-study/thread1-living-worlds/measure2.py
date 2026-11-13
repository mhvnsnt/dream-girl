import cv2, numpy as np
path="/home/hatch/workspace/_crazy-rari-study-20261113/fb-crazy-rari-h264.mp4"
cap=cv2.VideoCapture(path)
# 1) mean brightness per frame t63-67 (muzzle flash hunt) + t93-97 (holo glow)
# 2) ROI diff around bullet hole in t5-10: hole approx x 0.52-0.65, y 0.10-0.38 of 1280x720 in the t6 shot
frames={}
idx=0
while True:
    ok,fr=cap.read()
    if not ok: break
    t=idx/24.0
    if 63.0<=t<=67.5 or 93.0<=t<=97.4 or 5.0<=t<=10.0:
        g=cv2.cvtColor(fr,cv2.COLOR_BGR2GRAY)
        frames[idx]=(float(g.mean()), g)
    idx+=1
cap.release()
print("--- brightness t63-67.5 (flash hunt), per-frame mean gray ---")
prev=None
for i in sorted(frames):
    t=i/24.0
    if 63.0<=t<=67.5:
        m,_=frames[i]
        print(f"t={t:.2f} bright={m:.1f}")
print("--- brightness t93-97.4 (holo hold) ---")
for i in sorted(frames):
    t=i/24.0
    if 93.0<=t<=97.4:
        m,_=frames[i]
        print(f"t={t:.2f} bright={m:.1f}")
print("--- bullet-hole ROI mean-abs-diff per 0.5s, t5-10 (ROI x 0.52-0.65, y 0.10-0.38) ---")
prev=None
for i in sorted(frames):
    t=i/24.0
    if 5.0<=t<=10.0:
        _,g=frames[i]
        roi=g[int(720*0.10):int(720*0.38), int(1280*0.52):int(1280*0.65)]
        if prev is not None:
            d=np.abs(roi.astype(np.float32)-prev.astype(np.float32)).mean()
            print(f"t={t:.2f} roi_diff={d:.2f}")
        prev=roi
