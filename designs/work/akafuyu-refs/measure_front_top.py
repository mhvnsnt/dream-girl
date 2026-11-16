import numpy as np
from PIL import Image
BASE = "/home/hatch/workspace/dream-girl-fresh/designs/media-generation-akafuyu-outfit-pinkhair-whitetop-thick-v1.webp"
img = Image.open(BASE).convert("RGB")
a = np.asarray(img).astype(int)
R,G,B = a[:,:,0],a[:,:,1],a[:,:,2]
hair = (R>180)&(G<120)&(B>50)&(B<160)&((R-G)>80)
black = (R<90)&(G<90)&(B<90)
# front x-range 52-379, y250-400: first row with >10 hair px, and black-text rows
for y in range(250,400):
    h = hair[y,52:379].sum()
    b = black[y,52:379].sum()
    if y%5==0 or (h>10 and y<340):
        print("y",y,"hair px",int(h),"black px",int(b))
