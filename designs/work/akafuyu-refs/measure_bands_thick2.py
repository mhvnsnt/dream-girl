import numpy as np
from PIL import Image
BASE = "/home/hatch/workspace/dream-girl-fresh/designs/media-generation-akafuyu-outfit-pinkhair-whitetop-thick-v1.webp"
BG = (255, 214, 232)
img = Image.open(BASE).convert("RGB")
a = np.asarray(img).astype(int)
dist = (abs(a[:,:,0]-BG[0])+abs(a[:,:,1]-BG[1])+abs(a[:,:,2]-BG[2]))
fig = dist > 45
R,G,B = a[:,:,0],a[:,:,1],a[:,:,2]
mx = np.maximum(np.maximum(R,G),B); mn = np.minimum(np.minimum(R,G),B)
lum = (R+G+B)//3
white = (R>210)&(G>200)&(B>190)&((mx-mn)<25)
black = (R<90)&(G<90)&(B<90)
grey = ((mx-mn)<28)&(lum>90)&(lum<210)
def runs_frac(mask2, x0, x1, ylo, yhi, thresh, minlen=10):
    fr = []
    for y in range(ylo,yhi):
        f = fig[y, x0:x1].sum()
        m = (mask2[y, x0:x1] & fig[y, x0:x1]).sum()
        fr.append(m/max(1,f))
    fr = np.array(fr)
    above = fr > thresh
    out=[]; i=0; n=len(above)
    while i<n:
        if above[i]:
            j=i
            while j+1<n and above[j+1]: j+=1
            if j-i>=minlen: out.append((ylo+i,ylo+j))
            i=j+1
        else: i+=1
    return out
FIGS = {"front":(57,374),"3-4":(420,638),"side":(709,931),"back":(995,1274)}
for name,(x0,x1) in FIGS.items():
    print(name,"white>0.25:",runs_frac(white,x0,x1,300,900,0.25))
    print(name,"black>0.35:",runs_frac(black,x0,x1,300,900,0.35))
    print(name,"grey>0.20:",runs_frac(grey,x0,x1,300,900,0.20))
