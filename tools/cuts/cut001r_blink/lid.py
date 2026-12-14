"""CUT 001R blink redraw: the upper lid + lash line travels down from its open position
to the closed-lid curve and covers the whole eye. Frame-72 (open) space; only Tammy's own
approved pixels are used: the open eye's lash band (f72) and her lid/cheek skin (f80, filled
across the eye opening by OpenCV inpainting from the surrounding skin)."""
import cv2, numpy as np
from common import to_ref
E = {
 'L': dict(x=(850,931), corners=(862,926), thin=0.2,
   T=[(850,104),(860,100),(870,97),(880,94),(890,93),(900,93),(910,95),(920,98),(931,104)],
   U=[(850,118),(860,115),(870,113),(880,111),(890,110),(900,110),(910,111),(920,114),(931,120)],
   L=[(850,128),(858,132),(865,139),(875,143),(890,145),(900,144),(910,141),(918,137),(926,131),(931,128)]),
 'R': dict(x=(970,1019), corners=(977,1015), thin=0.5,
   T=[(970,134),(976,127),(980,122),(990,117),(1000,116),(1010,117),(1019,122)],
   U=[(970,141),(976,137),(980,133),(990,128),(1000,127),(1010,127),(1019,131)],
   L=[(970,140),(976,141),(980,144),(985,146),(990,147),(1000,148),(1010,147),(1019,143)]),
}
# face marks that sit near the eye and must never be painted over (ref space, x0,y0,x1,y1)
KEEP=[(848,122,859,133),(855,137,868,149),(866,148,881,166)]
def curve(pts, xs):
    p=np.array(pts,float); return np.interp(xs,p[:,0],p[:,1])
def smooth01(v): v=np.clip(v,0,1); return v*v*(3-2*v)
def taper(e,xs):
    x0,x1=e['x']; c0,c1=e['corners']
    return smooth01((xs-x0)/max(c0-x0,1))*smooth01((x1-xs)/max(x1-c1,1))

def skin_plate(closed):
    """lid skin covering the eye opening, from f80's own skin."""
    plate=closed.astype(np.float32).copy()
    lum=cv2.cvtColor(closed,cv2.COLOR_BGR2GRAY).astype(np.float32)
    hsv=cv2.cvtColor(closed,cv2.COLOR_BGR2HSV).astype(np.float32)
    skinlike=(lum>95)&(lum<175)&(hsv[...,1]>60)
    # LEFT eye: skin all around -> inpaint, treating dark lash/hair pixels just above as part of the hole
    e=E['L']; x0,x1=e['x']; xs=np.arange(x0,x1+1)
    T=curve(e['T'],xs); L=curve(e['L'],xs)
    M=np.zeros(closed.shape[:2],np.uint8)
    for i,x in enumerate(xs): M[int(T[i])-3:int(L[i])+12,x]=255
    near=cv2.dilate(M,np.ones((15,15),np.uint8))
    M[(near>0)&(~skinlike)]=255
    M=cv2.dilate(M,np.ones((3,3),np.uint8))
    inp=cv2.inpaint(closed,M,9,cv2.INPAINT_TELEA).astype(np.float32)
    plate[:,x0-8:x1+9]=inp[:,x0-8:x1+9]
    # RIGHT eye: hair all round the top, so inpainting pulls hair in. Use f80's own lid skin:
    # mirror its clean lid rows up over the old lash band, and inpaint only the old thin
    # closed line (lid skin above it, cheek below it).
    e=E['R']; x0,x1=e['x']; xs=np.arange(x0-2,x1+3)
    T=curve(e['T'],xs); L=curve(e['L'],xs)
    M2=np.zeros(closed.shape[:2],np.uint8)
    for i,x in enumerate(xs): M2[int(L[i])-3:int(L[i])+11,x]=255
    inp2=cv2.inpaint(closed,M2,5,cv2.INPAINT_TELEA).astype(np.float32)
    fill=np.zeros(closed.shape[:2],np.uint8)
    for i,x in enumerate(xs):
        t0=int(T[i])-3; l=int(L[i])
        ct=t0
        for y in range(t0,l-5):
            if not skinlike[y,x]: ct=y+1
        ct=min(ct+1,l-6)
        for y in range(t0,ct):
            yy=min(ct+(ct-y),l-5)
            plate[y,x]=closed[yy,x]
        plate[l-3:l+11,x]=inp2[l-3:l+11,x]
        fill[t0:ct+2,x]=1
    bl=cv2.GaussianBlur(plate,(0,0),sigmaX=1.2,sigmaY=1.2)
    plate[fill>0]=bl[fill>0]
    return plate, M

def draw(t, open_, plate, sharp=True):
    out=open_.astype(np.float32).copy()
    H,W=open_.shape[:2]
    ys=np.arange(H,dtype=np.float32)
    for e in E.values():
        x0,x1=e['x']; xs=np.arange(x0,x1+1)
        T=curve(e['T'],xs); U=curve(e['U'],xs); L=curve(e['L'],xs); k=taper(e,xs)
        mapx=np.zeros((H,len(xs)),np.float32); mapy=np.full((H,len(xs)),-10,np.float32)
        for i,x in enumerate(xs):
            h=U[i]-T[i]; hn=h*(1-e['thin']*t*k[i])
            B=U[i]+t*(L[i]-U[i])*k[i]; top=B-hn
            rel=ys-top; inb=(rel>=0)&(rel<hn)
            mapx[:,i]=x; mapy[inb,i]=(T[i]+rel*(h/hn))[inb]
            y_a=int(np.floor(T[i])); y_b=int(np.ceil(B))
            if t>=1: y_b=int(np.ceil(L[i]))+12   # closed: the whole eye box is lid/cheek skin
            # lid skin from the old lash position down to the new lash line
            # (closed: also the whole eye opening and the old thin closed line)
            out[y_a:y_b,x]=plate[y_a:y_b,x]
        band=cv2.remap(open_,mapx,mapy,cv2.INTER_CUBIC if sharp else cv2.INTER_LINEAR,
                       borderMode=cv2.BORDER_CONSTANT,borderValue=(255,255,255)).astype(np.float32)
        bl=cv2.cvtColor(np.clip(band,0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY).astype(np.float32)
        a=np.clip((140-bl)/60,0,1); a[mapy<-5]=0; a=a[...,None]
        out[:,x0:x1+1]=out[:,x0:x1+1]*(1-a)+band*a
    R=(np.abs(out-open_.astype(np.float32)).max(2)>0.5).astype(np.float32)
    A=np.maximum(cv2.GaussianBlur(R,(0,0),1.3),R*0)  # soft edge on the replaced area
    A=np.where(cv2.erode(R,np.ones((3,3),np.uint8))>0,1.0,A)[...,None]
    out=open_.astype(np.float32)*(1-A)+out*A
    for (a0,b0,a1,b1) in KEEP:
        out[b0:b1,a0:a1]=open_[b0:b1,a0:a1]
    return np.clip(out,0,255).astype(np.uint8)

def changed_mask(t, open_, plate):
    d=draw(t,open_,plate)
    m=(np.abs(d.astype(np.int16)-open_.astype(np.int16)).max(2)>0).astype(np.uint8)
    m=cv2.dilate(m,np.ones((5,5),np.uint8))
    return d, m

def build():
    o,_=to_ref(72); c,_=to_ref(80)
    plate,_=skin_plate(c)
    return o,c,plate
