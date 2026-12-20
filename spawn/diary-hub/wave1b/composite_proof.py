"""Wave1b proof: shipped diary-hub states over the wave1 3D bedroom plate.

Backdrop sampled exactly as book.js instance 0 does:
  bedroom(vec2(.5) + at.xy * vec2(.05625, -.1))
for a 16:9 screen (at.x in [-8,8], at.y in [-5,5]) -> plate uv x in
[.05,.95], uv y in [0,1]. Diary foregrounds are polygon cutouts of the
shipped round-1 hub captures (figures/art unchanged, only backdrop
replaced), with book.js's soft diary shadow approximated by a blurred
dark offset polygon. This proves framing/light in the hub layout; the
live Spawn CDN upload of the plate is the named remaining step.
"""
from PIL import Image, ImageDraw, ImageFilter
W,H=1600,900
plate=Image.open("proof/wave1b_bedroom_plate_v1.jpg").convert("RGB")
pw,ph=plate.size
bg=plate.crop((int(pw*0.05),0,int(pw*0.95),ph)).resize((W,H),Image.LANCZOS)
STATES={
 "cover": ("../dream-girl-wave1-20261220/assets/cover_proof.jpg",
   [(478,168),(916,178),(926,758),(476,758)]),
 "contents": ("../dream-girl-wave1-20261220/assets/contents_proof.jpg",
   [(228,198),(1144,172),(1156,184),(1210,190),(1216,716),(1156,730),(1144,756),(222,772)]),
 "tammy": ("proof/tammy_round1.jpg",
   [(228,198),(1144,172),(1156,184),(1210,190),(1216,716),(1156,730),(1144,756),(222,772)]),
}
for name,(src,poly) in STATES.items():
    cap=Image.open(src).convert("RGB").resize((W,H),Image.LANCZOS)
    sx,sy=W/1440,H/813
    pts=[(x*sx,y*sy) for x,y in poly]
    mask=Image.new("L",(W,H),0); ImageDraw.Draw(mask).polygon(pts,fill=255)
    mask=mask.filter(ImageFilter.GaussianBlur(1.2))
    out=bg.copy()
    shadow=Image.new("L",(W,H),0)
    ImageDraw.Draw(shadow).polygon([(x+14,y+18) for x,y in pts],fill=120)
    shadow=shadow.filter(ImageFilter.GaussianBlur(18))
    dark=Image.new("RGB",(W,H),(38,16,24))
    out=Image.composite(dark,out,shadow)
    out.paste(cap,(0,0),mask)
    path=f"proof/wave1b_hub_{name}_v2.jpg"
    out.save(path,quality=92); print(path,out.size)
