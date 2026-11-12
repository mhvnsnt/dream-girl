# Prepare Quezada v4 textures from the OFFICIAL sheet (no generated art).
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import numpy as np, os
SHEET='/workspace/dream-girl-p5/designs/media-generation-quezada-character-sheet-v1-0-2cb9ada8-eafd-4ffe-928b-39df2d2a9249.webp'
OUT='/workspace/cut101v4/tex'; os.makedirs(OUT,exist_ok=True)
im=Image.open(SHEET).convert('RGB')
def depink(img):
    a=np.asarray(img).astype(np.int32)
    r,g,b=a[...,0],a[...,1],a[...,2]
    pink=(r>170)&(r-g>28)&(b>140)
    a[pink]=255
    return Image.fromarray(a.astype(np.uint8))
# --- face (head study front), upscaled x4 with LANCZOS
face=im.crop((1404,44,1872,500))     # 468x456
face=depink(face)
S=4
fw,fh=face.size
big=face.resize((fw*S,fh*S),Image.LANCZOS)
big.save(OUT+'/face_open.png')
# eye boxes in crop coords
EYES=[(148,176,207,207),(260,176,323,208)]
STRANDS=[(163,183),(262,283)]  # dread columns crossing the eyes, keep those pixels
def eye_state(img, mode):
    o=img.copy(); d=ImageDraw.Draw(o)
    orig=img.copy()
    for (x0,y0,x1,y1) in EYES:
        X0,Y0,X1,Y1=[v*S for v in (x0,y0,x1,y1)]
        if mode=='closed':
            d.rectangle((X0,Y0,X1,Y1),fill=(250,248,246))
            ym=Y0+int((Y1-Y0)*0.55)
            # lid crease line: shallow downward arc, tapered
            d.arc((X0,ym-14*S//4*2,X1,ym+10*S//4*2),start=20,end=160,fill=(20,20,22),width=3*S//2+2)
            for k in range(6):
                lx=X0+int((X1-X0)*(0.25+0.1*k)); ly=ym+int(5*S/4*2)
                d.line((lx,ly,lx-4+k*2,ly+10),fill=(25,25,28),width=3)
        elif mode=='half':
            yh=Y0+int((Y1-Y0)*0.42)
            d.rectangle((X0,Y0,X1,yh),fill=(250,248,246))
            d.line((X0+4,yh+6,(X0+X1)//2,yh,X1-4,yh+6),fill=(18,18,20),width=3*S//2+3,joint='curve')
        for (sx0,sx1) in STRANDS:
            box=(sx0*S,Y0-8,sx1*S,Y1+8)
            if box[0]<X1 and box[2]>X0:
                o.paste(orig.crop(box),box[:2])
    return o
eye_state(big,'closed').save(OUT+'/face_closed.png')
eye_state(big,'half').save(OUT+'/face_half.png')
# mask: face oval + neck
m=Image.new('L',big.size,0); d=ImageDraw.Draw(m)
d.ellipse((150*S,110*S,318*S,360*S),fill=255)     # face
d.rectangle((168*S,300*S,300*S,456*S),fill=255)   # neck
m=m.filter(ImageFilter.GaussianBlur(6*S))
m.save(OUT+'/face_mask.png')
# --- shirt graphic (sheet coords)
g=im.crop((585,285,790,565)); g=g.resize((g.width*4,g.height*4),Image.LANCZOS)
gm=Image.new('L',g.size,0); ImageDraw.Draw(gm).rectangle((40,40,g.width-40,g.height-40),fill=255)
gm=gm.filter(ImageFilter.GaussianBlur(30))
g.putalpha(gm); g.save(OUT+'/shirt_graphic.png')
# --- forearm tattoo strips (as darkness on skin), right = raised arm, left = hanging arm
def tat(box,name):
    t=depink(im.crop(box)).convert('L')
    t=t.resize((t.width*4,t.height*4),Image.LANCZOS)
    t.save(OUT+'/'+name)
tat((432,195,470,300),'tattoo_forearm_R.png')
tat((806,455,850,600),'tattoo_forearm_L.png')
# neck band from head study (neck region)
nb=face.crop((175,330,295,440)); nb=nb.resize((nb.width*4,nb.height*4),Image.LANCZOS); nb.save(OUT+'/neck_band.png')
print('ok')
