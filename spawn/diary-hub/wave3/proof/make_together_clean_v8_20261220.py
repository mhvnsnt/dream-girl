"""Fixed wave3 cast-presence video: same parallax motion as v3 proof,
Tammy page reads Mars's line 'I drew us together again.' (only change).
Page layer taken from fixed proof v6; figure = supplied cutout unchanged."""
import math, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
W,H=1600,900
plate=Image.open(os.path.expanduser("~/workspace/dream-girl-wave1b-20261220/proof/wave1b_bedroom_plate_v1.jpg")).convert("RGB")
pw,ph=plate.size
bg_base=plate.crop((int(pw*0.05),0,int(pw*0.95),ph)).resize((W+24,H+16),Image.LANCZOS)
cap=Image.open("/tmp/dg-writing/proof/wave3_tammy_together_v6_20261220.jpg").convert("RGB").resize((W,H),Image.LANCZOS)
poly=[(228,198),(1144,172),(1156,184),(1210,190),(1216,716),(1156,730),(1144,756),(222,772)]
pts=[(x*W/1440,y*H/813) for x,y in poly]
mask=Image.new("L",(W,H),0); ImageDraw.Draw(mask).polygon(pts,fill=255)
mask=mask.filter(ImageFilter.GaussianBlur(1.2))
arr=np.asarray(cap).astype(np.float32)
yy,xx=np.mgrid[0:H,0:W]
circ=((xx-515)**2+(yy-545)**2)<235**2
dots=((xx%18<3)&(yy%18<3))
plate_col=np.where(circ[...,None],np.array([255,95,158.]),np.where(dots[...,None],np.array([255,170,200.]),np.array([255,214,228.])))
region=(xx>235)&(xx<715)&(yy>225)&(yy<850)&~((xx>625)&(yy<330))
arr=np.where(region[...,None],plate_col,arr)
cap=Image.fromarray(arr.astype(np.uint8))
fig=Image.open(os.path.expanduser("~/workspace/dream-girl-wave3-20261220/assets/cutout-tammy-v4b.png")).convert("RGBA")
fh=648; fw=int(fig.width*fh/fig.height); fig=fig.resize((fw,fh),Image.LANCZOS)
FX,FY=252,205
def frame(px,py):
    bg=bg_base.crop((12-int(px*10),8-int(py*6),12-int(px*10)+W,8-int(py*6)+H))
    out=bg.copy()
    shadow=Image.new("L",(W,H),0)
    ImageDraw.Draw(shadow).polygon([(x+14,y+18) for x,y in pts],fill=120)
    out=Image.composite(Image.new("RGB",(W,H),(38,16,24)),out,shadow.filter(ImageFilter.GaussianBlur(18)))
    out.paste(cap,(0,0),mask)
    ox,oy=int(px*16),int(-py*8)
    sh=Image.new("RGBA",(W,H),(0,0,0,0))
    sil=Image.new("RGBA",fig.size,(30,10,20,255)); sil.putalpha(fig.getchannel("A").point(lambda a:int(a*0.35)))
    sh.alpha_composite(sil,(FX+ox+10,FY+oy+12))
    out=Image.alpha_composite(out.convert("RGBA"),sh.filter(ImageFilter.GaussianBlur(6))).convert("RGB")
    layer=Image.new("RGBA",(W,H),(0,0,0,0)); layer.alpha_composite(fig,(FX+ox,FY+oy))
    return Image.alpha_composite(out.convert("RGBA"),layer).convert("RGB")
out_path="/tmp/dg-video/proof/wave3_tammy_together_video_v8_clean_20261220.mp4"
proc=subprocess.Popen(["ffmpeg","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","24","-i","-",
 "-c:v","libx264","-pix_fmt","yuv420p","-crf","18","-movflags","+faststart",out_path],
 stdin=subprocess.PIPE,stderr=subprocess.DEVNULL)
for i in range(96):  # 4s: sweep -1..1..-1, same motion as v3
    px=math.sin(i/96*2*math.pi-math.pi/2); py=0.35*math.sin(i/96*2*math.pi)
    proc.stdin.write(frame(px,py).tobytes())
proc.stdin.close(); proc.wait(); assert proc.returncode==0
for name,px,py in [("left",-1.0,-0.3),("center",0.0,0.0),("right",1.0,0.3)]:
    frame(px,py).save(f"/tmp/dg-video/proof/check8_{name}_v8.jpg",quality=92)
frame(0,0).crop((760,480,1300,700)).resize((1080,440),Image.LANCZOS).save("/tmp/dg-video/proof/check8_line_zoom_v8.jpg",quality=94)
print(out_path, os.path.getsize(out_path))
frame(0,0).save("/tmp/dg-video/proof/wave3_tammy_together_v8_clean_20261220.jpg",quality=94)
frame(0,0).crop((0,780,640,900)).resize((1280,240),Image.LANCZOS).save("/tmp/dg-video/proof/check8_bottomleft_zoom.jpg",quality=94)
print("still",os.path.getsize("/tmp/dg-video/proof/wave3_tammy_together_v8_clean_20261220.jpg"))
