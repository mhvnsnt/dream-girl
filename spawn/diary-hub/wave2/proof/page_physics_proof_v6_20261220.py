#!/usr/bin/env python3
"""Wave2 flipping video v6: same spring/curl/landing as v5, fix Mars 2026-12-20
15:51 CST defect — back of turned page is NOT contents again;
it is Tammy's own drawing (two figures under stars) + her note. For f>0.8 the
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
    """Original diary doodle for back of contents page, in Tammy's hand.
    Two figures holding hands under stars/moon; note follows writing rule."""
    S=3; W,H=w*S,h*S
    im=Image.new('RGB',(W,H),(255,248,236)); d=ImageDraw.Draw(im,'RGBA')
    ink=(52,42,48); pink=(232,84,140); softpink=(244,164,194); gold=(240,190,60); lav=(150,130,220)
    for y in range(70*S,H,42*S): d.line([(0,y),(W,y)],fill=(238,196,205),width=2*S)
    d.line([(W-46*S,0),(W-46*S,H)],fill=(240,150,175),width=3*S)  # margin at spine (right)
    import random; random.seed(7)
    def star(cx,cy,r,col=gold):
        pts=[]
        for i in range(10):
            a=-math.pi/2+i*math.pi/5; rr=r if i%2==0 else r*0.45
            pts.append((cx+rr*math.cos(a),cy+rr*math.sin(a)))
        d.polygon(pts,fill=col,outline=ink,width=2*S)
    def heart(cx,cy,r,col=pink):
        d.ellipse([cx-r,cy-r*0.75,cx,cy+r*0.35],fill=col)
        d.ellipse([cx,cy-r*0.75,cx+r,cy+r*0.35],fill=col)
        d.polygon([(cx-r*0.92,cy),(cx+r*0.92,cy),(cx,cy+r*1.15)],fill=col)
    # moon + stars
    d.ellipse([58*S,52*S,132*S,126*S],fill=(255,224,130),outline=ink,width=3*S)
    d.ellipse([88*S,44*S,150*S,118*S],fill=(255,248,236))
    for (x,y,r) in [(190,80,15),(270,58,11),(355,92,16),(440,66,12),(150,150,10),(405,160,10),(480,140,13)]:
        star(x*S,y*S,r*S)
    heart(272*S,150*S,26*S)
    # ground scribble
    for i in range(5):
        y=(492+i*7)*S; pts=[(x*S,(492+i*7+6*math.sin(x/38+i))*S) for x in range(55,500,14)]
        d.line(pts,fill=(120,170,140),width=3*S)
    def figure(cx, dress, hair, long_hair):
        cy=300*S
        # legs/shoes
        d.line([(cx-16*S,452*S),(cx-20*S,496*S)],fill=ink,width=6*S)
        d.line([(cx+16*S,452*S),(cx+22*S,496*S)],fill=ink,width=6*S)
        d.ellipse([cx-34*S,490*S,cx-4*S,506*S],fill=ink); d.ellipse([cx+8*S,490*S,cx+38*S,506*S],fill=ink)
        # body/dress
        d.polygon([(cx-30*S,348*S),(cx+30*S,348*S),(cx+52*S,458*S),(cx-52*S,458*S)],fill=dress,outline=ink,width=4*S)
        # head
        d.ellipse([cx-46*S,cy-58*S,cx+46*S,cy+58*S],fill=(255,226,204),outline=ink,width=4*S)
        # hair
        if long_hair:
            d.pieslice([cx-52*S,cy-66*S,cx+52*S,cy+70*S],180,360,fill=hair,outline=ink,width=3*S)
            d.rectangle([cx-52*S,cy-10*S,cx-34*S,cy+92*S],fill=hair,outline=ink,width=3*S)
            d.rectangle([cx+34*S,cy-10*S,cx+52*S,cy+92*S],fill=hair,outline=ink,width=3*S)
            heart(cx+38*S,cy-52*S,13*S)
        else:
            d.pieslice([cx-50*S,cy-64*S,cx+50*S,cy+52*S],180,360,fill=hair,outline=ink,width=3*S)
        # face: closed happy eyes, smile, blush
        d.arc([cx-30*S,cy-8*S,cx-8*S,cy+14*S],200,340,fill=ink,width=4*S)
        d.arc([cx+8*S,cy-8*S,cx+30*S,cy+14*S],200,340,fill=ink,width=4*S)
        d.arc([cx-14*S,cy+12*S,cx+14*S,cy+38*S],15,165,fill=ink,width=4*S)
        d.ellipse([cx-42*S,cy+16*S,cx-20*S,cy+30*S],fill=(248,170,190))
        d.ellipse([cx+20*S,cy+16*S,cx+42*S,cy+30*S],fill=(248,170,190))
    figure(190*S,(248,150,190),(90,58,48),True)
    figure(355*S,(150,190,235),(48,40,44),False)
    # arms holding hands in middle
    d.line([(222*S,372*S),(272*S,408*S)],fill=ink,width=7*S)
    d.line([(323*S,372*S),(272*S,408*S)],fill=ink,width=7*S)
    d.ellipse([260*S,396*S,284*S,420*S],fill=(255,226,204),outline=ink,width=3*S)
    d.line([(158*S,372*S),(118*S,420*S)],fill=ink,width=7*S)
    d.line([(387*S,372*S),(428*S,414*S)],fill=ink,width=7*S)
    # little bunny at their feet
    bx,by=452*S,478*S
    d.ellipse([bx-16*S,by-58*S,bx-2*S,by-14*S],fill=(255,255,255),outline=ink,width=3*S)
    d.ellipse([bx+4*S,by-58*S,bx+18*S,by-14*S],fill=(255,255,255),outline=ink,width=3*S)
    d.ellipse([bx-24*S,by-26*S,bx+24*S,by+22*S],fill=(255,255,255),outline=ink,width=3*S)
    d.ellipse([bx-10*S,by-8*S,bx-4*S,by-2*S],fill=ink); d.ellipse([bx+6*S,by-8*S,bx+12*S,by-2*S],fill=ink)
    heart(90*S,210*S,14*S,softpink); heart(468*S,230*S,15*S,softpink)
    # her note, jittered letters for hand feel
    note="I gave you the good smile this time."
    try: font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf",26*S)
    except: font=ImageFont.load_default()
    tw=sum(d.textlength(c,font=font) for c in note); x=(W-tw)/2-14*S; y=548*S
    for i,c in enumerate(note):
        d.text((x,y+((i*37)%5-2)*S),c,font=font,fill=(70,52,66))
        x+=d.textlength(c,font=font)
    star(52*S,600*S,11*S); heart(478*S,596*S,12*S)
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
    f80 = Image.open("/tmp/dg-v5/wave2_flip_f80_v4_clean_20261220.jpg").convert("RGB")
    page, under = base.crop(BOX), f80.crop(BOX)  # under = Tammy page, Mars line fixed
    back = make_back(page.width, page.height)
    back.save("/tmp/dg-v6/wave2_back_page_drawing_v6_20261220.jpg", quality=94)
    stills = {}
    proc = subprocess.Popen(["ffmpeg","-y","-f","rawvideo","-pix_fmt","rgb24",
        "-s","1600x900","-r",str(FPS),"-i","-","-c:v","libx264",
        "-pix_fmt","yuv420p","-crf","20",
        "/tmp/dg-v6/wave2_page_physics_v6_together_back_drawing_clean_20261220.mp4"],
        stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for i in range(int(FPS*DUR)):
        time = i/FPS - HOLD
        t, v, f = state_at(rows, time)
        img = render(base, under, page, back, f)
        proc.stdin.write(np.asarray(img).tobytes())
        for target in (0.3,0.55,0.8,0.92,1.0):
            if target not in stills and f >= target:
                stills[target] = f"/tmp/dg-v6/wave2_flip_f{int(target*100)}_v6_clean_20261220.jpg"
                img.save(stills[target], quality=92)
    proc.stdin.close(); proc.wait(); assert proc.returncode == 0
    print("stills", stills)

if __name__ == "__main__":
    main()
