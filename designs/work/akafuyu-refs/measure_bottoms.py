import numpy as np
from PIL import Image
BASE = "/home/hatch/workspace/dream-girl-fresh/designs/media-generation-akafuyu-outfit-pinkhair-whitetop-thick-v1.webp"
BG = (255, 214, 232)
img = Image.open(BASE).convert("RGB")
a = np.asarray(img).astype(int)
dist = (abs(a[:,:,0]-BG[0])+abs(a[:,:,1]-BG[1])+abs(a[:,:,2]-BG[2]))
fig = dist > 45
R,G,B = a[:,:,0],a[:,:,1],a[:,:,2]
black = (R<90)&(G<90)&(B<90)
FIGS = {"front":(57,374),"3-4":(420,638),"side":(709,931),"back":(995,1274)}
for name,(x0,x1) in FIGS.items():
    # figure rows y1000-1250
    rows = fig[1000:1250, x0:x1].sum(axis=1)
    nz = np.where(rows>5)[0]
    print(name,"figure rows y1000-1250: first",1000+nz[0],"last",1000+nz[-1])
    # gaps >10px in that span
    gaps=[(1000+i,1000+j) for i,j in zip(nz[:-1],nz[1:]) if j-i>10]
    print("  gaps>10px:",gaps)
    # black rows (boots + label) y1000-1250
    brows = (black[1000:1250, x0:x1] & fig[1000:1250, x0:x1]).sum(axis=1)
    bnz = np.where(brows>5)[0]
    print("  black rows: first",1000+bnz[0],"last",1000+bnz[-1])
    bgaps=[(1000+i,1000+j) for i,j in zip(bnz[:-1],bnz[1:]) if j-i>10]
    print("  black gaps>10px:",bgaps)
    # hair top: figure rows y250-400
    rows2 = fig[250:400, x0:x1].sum(axis=1)
    nz2 = np.where(rows2>5)[0]
    print("  hair-top rows y250-400: first",250+nz2[0] if len(nz2) else None)
