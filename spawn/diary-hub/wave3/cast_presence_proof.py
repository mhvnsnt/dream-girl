"""Wave 3 cast-presence proof (2026-12-20).

Simulates the exact wave3 layer offsets wired in spawn-world/book.js +
diary.js: bedroom far layer uv offset px*.006/py*.004 (~ -10px at 1600w,
sign flipped for sampling), page layer static, supplied figure near layer
uv offset px*.02 (~32px across the page width, ~16px at proof scale) plus
its soft alpha shadow offset (+.012,-.014 uv). Figure = supplied
designs/cutout-tammy-v4b.png exactly as-is (clean alpha, no redraw/alter),
composited over the wave1b hub Tammy capture; the baked figure edge visible
at extreme offsets is a proof-only artifact (in-game the page texture under
the art layer carries no figure). Valerie still applies the exact shader
lavender sweep formula to the round-1 locked capture; silhouette unchanged.
"""
import math, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT=os.path.dirname(os.path.abspath(__file__))
W,H=1600,900
plate=Image.open(os.path.expanduser("~/workspace/dream-girl-wave1b-20261220/proof/wave1b_bedroom_plate_v1.jpg")).convert("RGB")
pw,ph=plate.size
bg_base=plate.crop((int(pw*0.05),0,int(pw*0.95),ph)).resize((W+24,H+16),Image.LANCZOS)
cap=Image.open(os.path.expanduser("~/workspace/dream-girl-wave1b-20261220/proof/tammy_round1.jpg")).convert("RGB").resize((W,H),Image.LANCZOS)
poly=[(228,198),(1144,172),(1156,184),(1210,190),(1216,716),(1156,730),(1144,756),(222,772)]
pts=[(x*W/1440,y*H/813) for x,y in poly]
mask=Image.new("L",(W,H),0); ImageDraw.Draw(mask).polygon(pts,fill=255)
mask=mask.filter(ImageFilter.GaussianBlur(1.2))

# clean left-page plate (proof only): remove baked figure so the supplied
# cutout layer is the only figure, as in-game where art is its own layer.
arr=np.asarray(cap).astype(np.float32)
yy,xx=np.mgrid[0:H,0:W]
circ=((xx-515)**2+(yy-545)**2)<235**2
dots=((xx%18<3)&(yy%18<3))
plate_col=np.where(circ[...,None],np.array([255,95,158.]),np.where(dots[...,None],np.array([255,170,200.]),np.array([255,214,228.])))
region=(xx>235)&(xx<715)&(yy>225)&(yy<850)&~((xx>625)&(yy<330))
arr=np.where(region[...,None],plate_col,arr)
cap=Image.fromarray(arr.astype(np.uint8))
fig=Image.open(os.path.join(ROOT,"assets/cutout-tammy-v4b.png")).convert("RGBA")
fh=648; fw=int(fig.width*fh/fig.height); fig=fig.resize((fw,fh),Image.LANCZOS)
FX,FY=252,205  # aligned over the baked figure in the capture

def frame(px,py,label=None):
    bg=bg_base.crop((12-int(px*10),8-int(py*6),12-int(px*10)+W,8-int(py*6)+H))
    out=bg.copy()
    shadow=Image.new("L",(W,H),0)
    ImageDraw.Draw(shadow).polygon([(x+14,y+18) for x,y in pts],fill=120)
    out=Image.composite(Image.new("RGB",(W,H),(38,16,24)),out,shadow.filter(ImageFilter.GaussianBlur(18)))
    out.paste(cap,(0,0),mask)
    ox,oy=int(px*16),int(-py*8)
    # soft alpha shadow of the figure on the page (shader: .35 darken, offset)
    sh=Image.new("RGBA",(W,H),(0,0,0,0))
    sil=Image.new("RGBA",fig.size,(30,10,20,255)); sil.putalpha(fig.getchannel("A").point(lambda a:int(a*0.35)))
    sh.alpha_composite(sil,(FX+ox+10,FY+oy+12))
    out.paste(Image.alpha_composite(out.convert("RGBA"),sh.filter(ImageFilter.GaussianBlur(6))).convert("RGB"),(0,0))
    layer=Image.new("RGBA",(W,H),(0,0,0,0)); layer.alpha_composite(fig,(FX+ox,FY+oy))
    out=Image.alpha_composite(out.convert("RGBA"),layer).convert("RGB")
    if label:
        d=ImageDraw.Draw(out); d.rectangle([16,H-44,560,H-12],fill=(20,10,16))
        d.text((26,H-36),label,fill=(255,230,240))
    return out

os.makedirs(os.path.join(ROOT,"proof"),exist_ok=True)
for name,px in [("left",-1.0),("center",0.0),("right",1.0)]:
    p=os.path.join(ROOT,f"proof/wave3_parallax_{name}_v3.jpg")
    frame(px,0.3*px,f"wave3 proof px={px:+.1f} bedroom -10px / page 0 / figure +16px").save(p,quality=92)
    print(p)
# video: px sweeps -1..1..-1 over 3s at 24fps, piped (no frame files)
proc=subprocess.Popen(["ffmpeg","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","24","-i","-",
 "-c:v","libx264","-pix_fmt","yuv420p","-crf","20",
 os.path.join(ROOT,"proof/wave3_cast_presence_v3.mp4")],stdin=subprocess.PIPE,stderr=subprocess.DEVNULL)
for i in range(72):
    px=math.sin(i/72*2*math.pi-math.pi/2); py=0.35*math.sin(i/72*2*math.pi)
    proc.stdin.write(frame(px,py).tobytes())
proc.stdin.close(); proc.wait(); assert proc.returncode==0
print("video done")
# Valerie locked sweep still: exact shader formula over left page
val=Image.open(os.path.join(ROOT,"assets/10-valerie-locked.jpg")).convert("RGB").resize((W,H),Image.LANCZOS)
arr=np.asarray(val).astype(np.float32)
yy,xx=np.mgrid[0:H,0:W]; u=xx/W; v=1-yy/H
# page-local approx: left page uv from screen region x .07-.48
pu=np.clip((u-0.07)/0.41,0,1); d=pu+v*0.35-0.55
sweep=np.exp(-d*d*36.0)[...,None]*np.array([0.10,0.07,0.14])*255
region=((u>0.07)&(u<0.48))[...,None]
out=np.clip(arr+sweep*region,0,255).astype(np.uint8)
p=os.path.join(ROOT,"proof/wave3_valerie_locked_sweep_v3.jpg")
Image.fromarray(out).save(p,quality=92); print(p)
