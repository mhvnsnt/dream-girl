"""Blink check for CUT 001R: measures each blink frame against the open eye, so a wrong
blink is caught by numbers before anyone looks at it.
  visible%  : how much of the open eye (white + iris, not skin, not ink) still shows (closed must be ~0)
  lid_drop% : how far the top lash line has come down, 0 = open position, 100 = closed-lid line
Usage: check_blink.py FRAMES_DIR [first last]   (frames named comp_####.png)"""
import cv2, numpy as np, sys, os
from align import align
from lid import E, curve
D=sys.argv[1]; a,b=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)>3 else (70,92)
ld=lambda f: cv2.imread(os.path.join(D,f'comp_{f:04d}.png'))
ref=ld(72)
def eyeinfo(img):
    lum=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY).astype(float)
    sat=cv2.cvtColor(img,cv2.COLOR_BGR2HSV)[...,1].astype(float)
    res={}
    for n,e in E.items():
        x0,x1=e['x']; c0,c1=e['corners']; xs=np.arange(c0+4,c1-3)
        T=curve(e['T'],xs); U=curve(e['U'],xs); L=curve(e['L'],xs)
        vis=0; tops=[]
        for i,x in enumerate(xs):
            col=slice(int(T[i])+1,int(L[i])+1)
            l=lum[col,x]; s=sat[col,x]
            vis+=np.sum((l>60)&(s<55))          # white / grey iris, never skin (skin is saturated)
            dark=np.where(l<70)[0]
            if len(dark): tops.append(int(T[i])+1+dark[0])
        res[n]=(vis,np.median(tops) if tops else np.nan,np.median(T-3),np.median(L))
    return res
base=eyeinfo(ref)
rows=[]
print('frame  L_visible%  L_lid_drop%   R_visible%  R_lid_drop%')
for f in range(a,b+1):
    img=ld(f)
    if f!=72:
        _,W=align(ref,img); img=cv2.warpAffine(img,W,(ref.shape[1],ref.shape[0]),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP)
    r=eyeinfo(img); row=[]
    for n in ('L','R'):
        vis,top,t0,l=r[n]; v0,top0,_,_=base[n]
        vp=100*vis/max(v0,1); dp=100*(top-top0)/max(l-top0,1)
        row+= [vp,dp]
    rows.append((f,row))
    print(f'f{f:<4} {row[0]:9.1f} {row[1]:11.1f} {row[2]:12.1f} {row[3]:11.1f}')
fails=[]
for k,n in ((0,'left'),(2,'right')):
    seq=[(f,r[k],r[k+1]) for f,r in rows]
    for f,v,d in seq:
        if v<90 and d<10: fails.append(f'f{f} {n} eye: {v:.0f}% of the open eye still shows, but the top lash line has not come down ({d:.0f}%)')
        if d>=70 and v>3: fails.append(f'f{f} {n} eye: lid is down ({d:.0f}%) but {v:.0f}% of the eye still shows')
    ds=[d for _,_,d in seq]; m=ds.index(max(ds))
    if any(ds[i+1]<ds[i]-5 for i in range(m)) or any(ds[i+1]>ds[i]+5 for i in range(m,len(ds)-1)):
        fails.append(f'{n} eye: lid does not travel down then back up in order')
    if max(ds)<70: fails.append(f'{n} eye: lid never reaches the closed line (max {max(ds):.0f}%)')
print('\nBLINK CHECK:', 'PASS' if not fails else 'FAIL')
for x in fails[:12]: print(' -',x)
sys.exit(1 if fails else 0)
