import numpy as np
from PIL import Image
BASE = "/home/hatch/workspace/dream-girl-fresh/designs/media-generation-akafuyu-outfit-pinkhair-whitetop-thick-v1.webp"
BG = (255, 214, 232)
img = Image.open(BASE).convert("RGB")
a = np.asarray(img).astype(int)
dist = (abs(a[:,:,0]-BG[0])+abs(a[:,:,1]-BG[1])+abs(a[:,:,2]-BG[2]))
fig = dist > 45
# Column figure counts in y300-1200 (turnaround figures only; panels are x>1360)
col = fig[300:1200, 0:1360].sum(axis=0)
above = col > 10
runs=[]; i=0; n=len(above)
while i<n:
    if above[i]:
        j=i
        while j+1<n and above[j+1]: j+=1
        if j-i>=30: runs.append((i,j))
        i=j+1
    else: i+=1
print("figure column runs x (y300-1200, x<1360):", runs)
# For each run, find the top (first row with >5 fig px in that x-range) and bottom
for (x0,x1) in runs:
    sub = fig[150:1250, x0:x1+1]
    rows = sub.sum(axis=1)
    nz = np.where(rows>5)[0]
    print("run x",x0,x1,"top y",150+nz[0],"bottom y",150+nz[-1],"gaps>25px:",
          [(150+i,150+j) for i,j in zip(nz[:-1],nz[1:]) if j-i>25][:5])
