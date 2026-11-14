# Eye-state swaps drawn from the official head-study's OWN lid strokes:
# the upper-lid stroke is lifted and re-laid lower (half / closed), the eyeball
# area is repainted with that eye's own lid-skin tone; dread strands crossing
# the eyes are restored from the original so they stay in front.
import numpy as np, cv2
from PIL import Image
T='/workspace/cut101v4/tex'; S=4
src=np.asarray(Image.open(T+'/face_open.png').convert('RGB')).astype(np.float32)
EYES=[dict(x0=146,x1=200,lid=(182,190),fill_to=200,strands=[(140,147),(167,177),(196,204)],skin=(176,182)),
      dict(x0=259,x1=323,lid=(183,190),fill_to=200,strands=[(269,280),(300,311),(319,328)],skin=(176,182))]
def soft(mask,r=3):
    return cv2.GaussianBlur(mask.astype(np.float32),(0,0),r)[...,None]
def make(shift,extra_sag):
    out=src.copy()
    for e in EYES:
        X0,X1=e['x0']*S,e['x1']*S
        L0,L1=e['lid'][0]*S,e['lid'][1]*S
        F1=e['fill_to']*S if shift>6 else (e['lid'][1]+shift+1)*S
        # skin per column from lid skin band
        sk=src[e['skin'][0]*S:e['skin'][1]*S,X0:X1]
        lum=sk.reshape(-1,3).mean(1); base=sk.reshape(-1,3)[lum>=np.percentile(lum,80)].mean(0)
        m=np.zeros(src.shape[:2],np.uint8)
        cv2.ellipse(m,((X0+X1)//2,(L0+F1)//2),((X1-X0)//2,(F1-L0)//2+S),0,0,360,1,-1)
        m=soft(m.astype(np.float32),3)
        ys=np.arange(src.shape[0])[:,None,None]
        grad=np.clip((ys-L0)/max(1,(F1-L0)),0,1)
        fillimg=base[None,None,:]*(0.86+0.14*grad)*np.ones_like(out)
        out=out*(1-m)+fillimg*m
        # lid stroke: original band, alpha = darkness, pasted lower with sag
        band=src[L0:L1,X0:X1]
        a=np.clip((90-band.mean(2))/60,0,1)[...,None]
        w=X1-X0
        for i in range(w):
            t=i/(w-1); dy=int((shift+extra_sag*np.sin(np.pi*t))*S)
            ys=slice(L0+dy,L1+dy)
            out[ys,X0+i]=out[ys,X0+i]*(1-a[:,i])+band[:,i]*a[:,i]
        # strands back in front
        for (s0,s1) in e['strands']:
            sm=np.zeros(src.shape[:2],np.float32); sm[(e['lid'][0]-4)*S:(e['fill_to']+4)*S,s0*S:s1*S]=1
            sm=soft(sm,1.5); out=out*(1-sm)+src*sm
    return Image.fromarray(out.clip(0,255).astype(np.uint8))
make(4,0.5).save(T+'/face_half.png')
make(8,2.0).save(T+'/face_closed.png')
c=Image.new('RGB',(780,660))
for i,n in enumerate(['open','half','closed']):
    c.paste(Image.open(T+f'/face_{n}.png').convert('RGB').crop((140*S,160*S,335*S,215*S)).resize((780,220)),(0,i*220))
c.save('/workspace/cut101v4/look/eyestates_e.jpg')
