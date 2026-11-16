import numpy as np
from PIL import Image
BASE = "/home/hatch/workspace/dream-girl-fresh/designs/media-generation-akafuyu-outfit-pinkhair-whitetop-thick-v1.webp"
img = Image.open(BASE).convert("RGB")
a = np.asarray(img).astype(int)
R,G,B = a[:,:,0],a[:,:,1],a[:,:,2]
black = (R<90)&(G<90)&(B<90)
# In the skirt band y600-800, find x-runs where black density is high.
# Per-column black count in y600-800:
col = black[600:800, :].sum(axis=0)
# columns with >40 black px in that band are "skirt columns"
above = col > 40
runs=[]; i=0; n=len(above)
while i<n:
    if above[i]:
        j=i
        while j+1<n and above[j+1]: j+=1
        if j-i>=20: runs.append((i,j))
        i=j+1
    else: i+=1
print("skirt-band (y600-800) black column runs x:", runs)
# Same for the hair band y300-500: pink/red hair = R>180, G<120, B 50-160, R-G>80
hair = (R>180)&(G<120)&(B>50)&(B<160)&((R-G)>80)
colh = hair[300:500, :].sum(axis=0)
aboveh = colh > 30
runsh=[]; i=0
while i<n:
    if aboveh[i]:
        j=i
        while j+1<n and aboveh[j+1]: j+=1
        if j-i>=20: runsh.append((i,j))
        i=j+1
    else: i+=1
print("hair-band (y300-500) pink/red column runs x:", runsh)
# Boots band y1000-1200: black columns
colb = black[1000:1200, :].sum(axis=0)
aboveb = colb > 40
runsb=[]; i=0
while i<n:
    if aboveb[i]:
        j=i
        while j+1<n and aboveb[j+1]: j+=1
        if j-i>=15: runsb.append((i,j))
        i=j+1
    else: i+=1
print("boots-band (y1000-1200) black column runs x:", runsb)
