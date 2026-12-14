"""Re-draw CUT 001R's blink (f73-f88) so the upper lid and lash line come down from above.
Lid positions on twos: f73-74 0.35, f75-76 0.70, f77-84 closed, f85-86 0.70, f87-88 0.35."""
import cv2, numpy as np, os, sys
from lid import E, curve, draw, build
from common import to_ref
from align import load
OUT=sys.argv[1]; os.makedirs(OUT,exist_ok=True)
SCHED={**{f:0.35 for f in (73,74,87,88)},**{f:0.70 for f in (75,76,85,86)},**{f:1.0 for f in range(77,85)}}
o,c,plate=build()
H,Wd=o.shape[:2]
box=np.zeros((H,Wd),np.float32)
for e in E.values():
    x0,x1=e['x']; xs=np.arange(x0,x1+1); T=curve(e['T'],xs); L=curve(e['L'],xs)
    for i,x in enumerate(xs): box[int(T[i])-4:int(L[i])+14,x]=1
box=cv2.GaussianBlur(box,(0,0),1.5)
cache={}
for f,t in sorted(SCHED.items()):
    if t not in cache: cache[t]=draw(t,o,plate)
    d=cache[t]
    img=load(f); _,W=to_ref(f)
    dw=cv2.warpAffine(d,W,(Wd,H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE)
    mw=cv2.warpAffine(box,W,(Wd,H),flags=cv2.INTER_LINEAR)[...,None]
    new=np.clip(img*(1-mw)+dw*mw,0,255).astype(np.uint8)
    cv2.imwrite(os.path.join(OUT,f'comp_{f:04d}.png'),new)
    print(f,t,flush=True)
