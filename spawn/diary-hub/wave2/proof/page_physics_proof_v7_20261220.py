#!/usr/bin/env python3
"""Wave2 flipping video v7: same spring/curl/landing as v5, fix Mars 2026-12-20
15:51 CST defect — back of turned page is NOT contents again;
it is Tammy's own drawing (Tammy (royal-blue hair, brown skin, black sweater, bat choker; refs designs/cutout-tammy-v4b.png, cast-refs/tammy-fudo-*) holding hands with Terico (buzz cut, full beard, freckles, pink plaid; refs designs/cutout-terico.png, cast-refs/terico-vega-*)) + her note. For f>0.8 the
curl columns are remapped onto an interval that expands to the left
page and settles there; at f=1 the turned page rests on the left
(drawing back, edge + soft shadow) and STAYS.
No burn-in labels. Tammy page reads "I drew us together again."
"""
import json, math, subprocess
import numpy as np
from PIL import Image, ImageFilter, ImageDraw, ImageFont

K, C, BOOST, CRACKLE = 38.0, 11.0, 1.2, [0.18, 0.5, 0.82]
FPS, DUR, HOLD = 24, 3.0, 0.45
BOX = (760, 205, 1305, 855)          # right page
REST = (248, 228, 760, 852)          # left page where turned page rests

def simulate():
    dt = 1/240.0; t, v, time, rows, fired = 0.0, BOOST, 0.0, [], []
    while time < 2.0:
        v += (K*(1-t) - C*v)*dt; t += v*dt; time += dt
        f = min(1.0, max(0.0, t*t*(3-2*t)))
        while len(fired) < len(CRACKLE) and f >= CRACKLE[len(fired)]:
            fired.append({"f": CRACKLE[len(fired)], "time_s": round(time,3),
                          "gain": round(min(0.6, 0.16+0.11*abs(v)),3)})
        rows.append((time,t,v,f))
        if abs(1-t) < 0.001 and abs(v) < 0.02: break
    return rows, fired

def state_at(rows, time):
    if time <= 0: return 0.0, BOOST, 0.0
    for r in rows:
        if r[0] >= time: return r[1], r[2], r[3]
    return 1.0, 0.0, 1.0

def smooth(s): return s*s*(3-2*s)


def make_back(w,h):
    S=4; W,H=w*S,h*S
    im=Image.new('RGB',(W,H),(255,248,236)); d=ImageDraw.Draw(im,'RGBA')
    ink=(46,36,44)
    def P(pts): return [(x*S,y*S) for x,y in pts]
    def poly(pts,fill,ow=3): d.polygon(P(pts),fill=fill); d.line(P(pts+[pts[0]]),fill=ink,width=ow*S,joint='curve')
    def ell(box,fill,ow=3): d.ellipse([box[0]*S,box[1]*S,box[2]*S,box[3]*S],fill=fill,outline=ink,width=ow*S)
    def line(pts,fill=ink,wd=3): d.line(P(pts),fill=fill,width=wd*S,joint='curve')
    def curve(p0,p1,p2,n=24):
        return [((1-t)**2*p0[0]+2*(1-t)*t*p1[0]+t*t*p2[0],(1-t)**2*p0[1]+2*(1-t)*t*p1[1]+t*t*p2[1]) for t in [i/n for i in range(n+1)]]
    for y in range(64,h,42): line([(0,y),(w,y)],(238,196,205),2)
    line([(w-46,0),(w-46,h)],(240,150,175),3)
    # moon stars heart
    ell([52,44,124,116],(255,224,130)); ell([84,36,148,108],(255,248,236),0)
    def star(cx,cy,r,col=(240,190,60)):
        pts=[]
        for i in range(10):
            a=-math.pi/2+i*math.pi/5; rr=r if i%2==0 else r*.45
            pts.append((cx+rr*math.cos(a),cy+rr*math.sin(a)))
        poly(pts,col,2)
    def heart(cx,cy,r,col=(232,84,140)):
        ell([cx-r,cy-r*.75,cx,cy+r*.35],col,0); ell([cx,cy-r*.75,cx+r,cy+r*.35],col,0)
        d.polygon(P([(cx-r*.92,cy),(cx+r*.92,cy),(cx,cy+r*1.15)]),fill=col)
    for x,y,r in [(185,72,14),(268,52,10),(350,84,15),(438,60,11),(150,142,9),(405,150,9),(472,132,12)]: star(x,y,r)
    heart(272,142,24)
    # ground
    for i in range(4):
        pts=[(x,500+i*7+5*math.sin(x/36+i)) for x in range(50,498,12)]
        line(pts,(120,170,140),3)
    # ---- TERICO (right, taller/bigger): tan-brown skin, buzz, full beard, pink plaid
    skinT=(176,118,82); skinTsh=(150,96,64)
    # legs jeans + pink sneakers
    poly([(322,420),(352,420),(350,498),(326,498)],(196,198,208))
    poly([(358,420),(390,420),(396,498),(366,498)],(186,188,200))
    ell([318,492,356,510],(244,170,198)); ell([362,492,402,510],(244,170,198))
    line([(322,502),(352,502)],(255,255,255),3); line([(366,502),(398,502)],(255,255,255),3)
    # torso plaid shirt open over black tee, big build
    poly([(312,300),(398,300),(406,432),(306,432)],(244,183,205))
    poly([(340,302),(372,302),(374,432),(338,432)],(38,34,40))  # tee
    for x in range(316,404,18): line([(x,304),(x-2,430)],(120,70,95),2)
    for y in range(322,430,20): line([(308,y),(404,y)],(120,70,95),2)
    line([(340,302),(338,432)],ink,3); line([(372,302),(374,432)],ink,3)
    ell([332,352,340,360],(255,255,255),1); ell([332,392,340,400],(255,255,255),1)
    # left arm (viewer right) sleeve + hand
    poly([(394,306),(420,330),(414,404),(392,398)],(244,183,205))
    for y in range(336,398,18): line([(398,y),(417,y+4)],(120,70,95),2)
    ell([398,396,420,424],skinT)
    # right arm reaching to hold Tammy hand
    poly([(316,308),(292,340),(268,392),(288,402),(310,356),(326,330)],(244,183,205))
    # neck/head
    poly([(342,272),(370,272),(370,306),(342,306)],skinTsh)
    ell([318,196,394,282],skinT)                       # face
    ell([314,228,328,254],skinT); ell([384,228,398,254],skinT)  # ears
    # buzz cut
    d.pieslice([316*S,190*S,396*S,262*S],180,360,fill=(34,28,30))
    line(curve((318,228),(356,206),(394,228)),ink,3)
    # full beard around jaw
    beard=curve((320,238),(326,292),(356,296))+curve((356,296),(388,292),(392,238))+curve((392,238),(380,268),(356,270))+curve((356,270),(332,268),(320,238))
    poly(beard,(34,28,30),2)
    # face: brows, eyes, nose, big good smile, freckles
    line(curve((330,232),(340,227),(350,232)),ink,4); line(curve((362,232),(372,227),(382,232)),ink,4)
    ell([336,238,344,247],ink,0); ell([368,238,376,247],ink,0)
    line(curve((356,240),(352,254),(358,256)),(120,76,50),3)
    d.pieslice([338*S,252*S,374*S,282*S],10,170,fill=(255,255,255),outline=ink,width=3*S)
    import random; random.seed(3)
    for _ in range(14):
        x=random.uniform(328,384); y=random.uniform(248,262)
        if abs(x-356)>10: ell([x,y,x+2.4,y+2.4],(120,76,50),0)
    # ---- TAMMY (left): deep brown skin, long royal-blue hair, bangs, black sweater dress
    skin=(146,88,58); skinsh=(122,70,44); hair=(38,72,196); hairhi=(96,140,240)
    # back hair mass flowing past waist
    poly(curve((150,196),(118,300),(126,438))+curve((126,438),(150,452),(168,430))+[(176,340)]+curve((196,430),(214,452),(232,436))+curve((232,436),(238,300),(210,196))+curve((210,196),(180,178),(150,196)),hair)
    for x in (140,156,204,220):
        line(curve((x,230),(x-6,330),(x+2,424)),hairhi,3)
    # legs + shoes
    poly([(158,424),(180,424),(178,496),(160,496)],skin)
    poly([(186,424),(208,424),(212,496),(192,496)],skin)
    ell([152,490,186,508],(40,34,42)); ell([188,490,222,508],(40,34,42))
    heart(169,492,6,(244,164,194)); heart(205,492,6,(244,164,194))
    # sweater dress off-shoulder, curvy, cable knit lines
    poly(curve((146,312),(138,380),(148,438))+[(222,438)]+curve((232,380),(224,312),(206,300))+curve((206,300),(185,316),(164,300))+curve((164,300),(150,302),(146,312)),(36,32,40))
    for x in range(158,218,14): line(curve((x,322),(x-4,380),(x,432)),(92,84,100),2)
    line(curve((146,318),(185,334),(224,318)),(92,84,100),3)
    # arms: left down with long sleeve, right reaching to Terico
    poly([(148,314),(128,352),(124,410),(146,414),(156,360)],(36,32,40))
    ell([124,408,146,434],skin)
    poly([(220,314),(244,344),(266,390),(250,402),(228,360)],(36,32,40))
    # joined hands center
    ell([254,386,282,412],skin); ell([262,390,288,414],skinT)
    line(curve((264,398),(272,406),(282,400)),ink,2)
    # neck/shoulders skin above sweater
    poly([(168,272),(198,272),(210,308),(156,308)],skin)
    # face
    ell([142,196,224,288],skin)
    ell([138,232,152,258],skin); ell([214,232,228,258],skin)
    ell([138,178,228,240],hair)  # rounded hair cap
    # bangs + front hair strands
    poly([(140,232),(142,196),(160,180),(206,180),(224,196),(226,232),(210,214),(196,230),(183,212),(170,230),(156,214)],hair)
    poly(curve((146,214),(140,300),(148,392))+[(164,392)]+curve((158,300),(160,240),(162,216)),hair)
    poly(curve((220,214),(228,300),(220,392))+[(204,392)]+curve((210,300),(208,240),(206,216)),hair)
    line(curve((158,196),(185,186),(212,196)),hairhi,3)
    heart(222,206,10)
    # brows/lashes/eyes (big anime), nose, lips smile, blush, cross tattoo, gems
    line(curve((154,234),(164,229),(176,234)),ink,4); line(curve((192,234),(202,229),(214,234)),ink,4)
    ell([156,240,176,258],(255,255,255)); ell([192,240,212,258],(255,255,255))
    ell([162,242,174,256],(60,36,30),0); ell([198,242,210,256],(60,36,30),0)
    ell([166,244,170,248],(255,255,255),0); ell([202,244,206,248],(255,255,255),0)
    for x0 in (156,160,212,208): line([(x0,242),(x0-4 if x0<180 else x0+4,236)],ink,3)
    line(curve((184,252),(180,262),(186,264)),skinsh,3)
    d.pieslice([170*S,262*S,198*S,284*S],15,165,fill=(196,84,110),outline=ink,width=3*S)
    ell([148,260,168,272],(226,130,140),0); ell([200,260,220,272],(226,130,140),0)
    line([(152,258),(152,270)],ink,3); line([(147,263),(157,263)],ink,3)  # cross tattoo
    star(216,258,5,(255,224,130))
    # bat choker
    line(curve((164,292),(184,300),(204,292)),ink,5)
    poly([(176,298),(184,292),(192,298),(198,292),(196,306),(184,302),(172,306),(170,292)],(36,32,40),2)
    heart(184,306,6)
    # bunny at feet (her motif, matches page bunny)
    bx,by=452,486
    ell([bx-18,by-62,bx-3,by-16],(255,255,255)); ell([bx+5,by-62,bx+20,by-16],(255,255,255))
    ell([bx-13,by-54,bx-7,by-24],(244,164,194),0); ell([bx+10,by-54,bx+16,by-24],(244,164,194),0)
    ell([bx-26,by-28,bx+26,by+22],(255,255,255))
    ell([bx-12,by-10,bx-5,by-3],ink,0); ell([bx+7,by-10,bx+14,by-3],ink,0)
    heart(bx+1,by+2,5,(232,84,140))
    heart(84,214,13,(244,164,194)); heart(468,232,14,(244,164,194))
    note="I gave you the good smile this time."
    try: font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",22*S)
    except: font=ImageFont.load_default()
    tw=sum(d.textlength(c,font=font) for c in note); x=(W-tw)/2-20*S; y=548*S
    for i,c in enumerate(note):
        d.text((x,y+((i*37)%5-2)*S),c,font=font,fill=(70,52,66)); x+=d.textlength(c,font=font)
    star(52,600,11); heart(478,596,12)
    return im.resize((w,h),Image.LANCZOS)

def columns(page, back, f):
    """Return list of (raw_x, column_rgb) using v4 curl mapping."""
    pw = BOX[2]-BOX[0]
    h = math.sin(f*math.pi)
    radius = h*2.6*(1.35+(0.78-1.35)*h)
    ang = math.pi*f - radius*0.5
    src = np.asarray(page).astype(np.float32)
    bsrc = np.asarray(back).astype(np.float32)
    cols = []
    for xi in range(pw):
        u = xi/pw; theta = ang + radius*u
        x = 0.8*(math.sin(theta)-math.sin(ang))/radius if radius > 0.001 else u*0.8
        sx = BOX[0] + x/0.8*pw
        shade = (1-0.5*abs(math.sin(theta))) + 0.14*math.exp(-abs(theta-math.pi/2)*2.4)
        if theta > math.pi/2:
            col = bsrc[:, pw-1-xi]*shade*0.92   # back of sheet: her drawing
        else:
            col = src[:, xi]*shade
        cols.append((sx, np.clip(col,0,255)))
    return cols

def render(base, under, page, back, f):
    img = base.copy(); img.paste(under, BOX[:2])
    if f <= 0.001:
        img.paste(page, BOX[:2]); return img
    out = np.asarray(img).astype(np.float32)
    if f >= 0.999:
        # turned page RESTS on left page and stays: contents back
        # continuity: landing columns read as contents page; rest matches
        # that exactly (no mirror pop), tabs cropped out of the sheet
        back = back.resize((REST[2]-REST[0], REST[3]-REST[1]), Image.LANCZOS)
        back = Image.fromarray(np.clip(np.asarray(back).astype(np.float32)*0.97,0,255).astype(np.uint8))
        # soft shadow under resting page (offset down-left)
        sh = Image.new('L', img.size, 0)
        from PIL import ImageDraw
        ImageDraw.Draw(sh).rectangle([REST[0]-6, REST[1]+8, REST[2]-2, REST[3]+8], fill=55)
        sh = sh.filter(ImageFilter.GaussianBlur(6))
        out = out*(1-np.asarray(sh).astype(np.float32)[...,None]/255.0)
        img = Image.fromarray(out.astype(np.uint8)); img.paste(back, REST[:2])
        d = ImageDraw.Draw(img)
        d.line([(REST[0],REST[1]),(REST[0],REST[3])], fill=(214,178,190), width=3)  # page edge
        d.line([(REST[0],REST[3]),(REST[2],REST[3])], fill=(214,178,190), width=2)
        return img
    cols = columns(page, back, f)
    xs = [c[0] for c in cols]; raw_lo, raw_hi = min(xs), max(xs)
    # landing remap: blend interval to REST as f goes 0.8 -> 1.0
    s = smooth(min(1.0, max(0.0, (f-0.8)/0.2))) if f > 0.8 else 0.0
    lo = (1-s)*raw_lo + s*REST[0]
    hi = (1-s)*raw_hi + s*REST[2]
    top = (1-s)*BOX[1] + s*REST[1]; bot = (1-s)*BOX[3] + s*REST[3]
    # shadow cast on left page grows as page lands
    if s > 0:
        sh = Image.new('L', img.size, 0)
        from PIL import ImageDraw
        ImageDraw.Draw(sh).rectangle([lo-6, top+8, hi-2, bot+8], fill=int(55*s))
        sh = sh.filter(ImageFilter.GaussianBlur(6))
        out = out*(1-np.asarray(sh).astype(np.float32)[...,None]/255.0)
    ph = BOX[3]-BOX[1]
    for sx, col in cols:
        tx = lo + (sx-raw_lo)/max(1.0,(raw_hi-raw_lo))*(hi-lo)
        ix = int(round(tx))
        if ix < 0 or ix >= 1600: continue
        # vertical settle: resample column between top..bot
        ys = np.linspace(0, ph-1, int(round(bot-top))).astype(int)
        out[int(round(top)):int(round(top))+len(ys), ix] = col[ys]
    return Image.fromarray(np.clip(out,0,255).astype(np.uint8))

def main():
    rows, fired = simulate()
    print(json.dumps({"settle_s": round(rows[-1][0],3), "crackle": fired}))
    base = Image.open("/home/hatch/workspace/dream-girl-wave1b-20261220/proof/wave1b_hub_contents_v2.jpg").convert("RGB")
    f80 = Image.open("/tmp/dg7/f80v4.jpg").convert("RGB")
    page, under = base.crop(BOX), f80.crop(BOX)  # under = Tammy page, Mars line fixed
    back = make_back(page.width, page.height)
    back.save("/tmp/dg7/out/wave2_back_page_cast_drawing_v7_20261220.jpg", quality=94)
    stills = {}
    proc = subprocess.Popen(["ffmpeg","-y","-f","rawvideo","-pix_fmt","rgb24",
        "-s","1600x900","-r",str(FPS),"-i","-","-c:v","libx264",
        "-pix_fmt","yuv420p","-crf","20",
        "/tmp/dg7/out/wave2_page_physics_v7_together_back_cast_drawing_clean_20261220.mp4"],
        stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for i in range(int(FPS*DUR)):
        time = i/FPS - HOLD
        t, v, f = state_at(rows, time)
        img = render(base, under, page, back, f)
        proc.stdin.write(np.asarray(img).tobytes())
        for target in (0.3,0.55,0.8,0.92,1.0):
            if target not in stills and f >= target:
                stills[target] = f"/tmp/dg7/out/wave2_flip_f{int(target*100)}_v7_clean_20261220.jpg"
                img.save(stills[target], quality=92)
    proc.stdin.close(); proc.wait(); assert proc.returncode == 0
    print("stills", stills)

if __name__ == "__main__":
    main()
