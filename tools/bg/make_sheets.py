#!/usr/bin/env python3
"""Location design sheets (美術設定 + 美術ボード + color script) for every EP01 location.

  python3 tools/bg/make_sheets.py [location ...]      # default: all
  python3 tools/bg/make_sheets.py --color-script      # episode Part 1 colour script from the plate previews

Per location -> production/backgrounds/locations/<loc>/
  <loc>_plan.png          top-down orthographic floor plan, ink lines, every camera preset marked with
                          its position, look direction and field of view (layout reference)
  <loc>_tod_<tod>.jpg     time-of-day board render from the hero camera (美術ボード / 色変えボード)
  <loc>_DESIGN_SHEET.jpg  sheet: plan + TOD boards + palette chips + camera table
"""
import json, math, os, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bgcommon import ROOT, blender_bin
from build_set import LOC_TODS
from PIL import Image, ImageDraw, ImageFont
LOCD = os.path.join(ROOT, "production/backgrounds/locations")
PLAN = {"tammy_room": 6.2, "quezada_room": 5.4, "quickie_mart": 64, "skate_park": 48, "alley_rooftop": 52,
        "town_street": 80, "record_shop": 9.5}
HERO = {"tammy_room": "CAM_000D_PAN_WIDE", "quezada_room": "CAM_101_MS_MIRROR", "quickie_mart": "CAM_SC02_EST_WIDE",
        "skate_park": "CAM_SC03_BOWL_WIDE", "alley_rooftop": "CAM_SC09_ROOF_WIDE", "town_street": "CAM_SC05A_DOORWAY",
        "record_shop": "CAM_103_MS_DRIFT"}
TITLE = {"tammy_room": "INT. TAMMY'S ROOM", "quezada_room": "INT. QUEZADA'S ROOM", "quickie_mart": "EXT. QUICKIE MART + LOT (SHOWCASE)",
         "skate_park": "EXT. SKATE PARK / BOWL", "alley_rooftop": "EXT. ALLEY / ROOFTOP", "town_street": "EXT. TOWN STREET (OZZIE'S BLOCK / BOOCHIE'S CORNER)",
         "record_shop": "INT. RECORD SHOP (TERICO'S HOSTING CORNER)"}

def F(sz, bold=True):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p, sz) if os.path.exists(p) else ImageFont.load_default()

def blender(loc, tod, renders):
    cmd = [blender_bin(), "-b", "--factory-startup", "--python-exit-code", "1", "-P", os.path.join(ROOT, "tools/bg/_blender_build.py"),
           "--", loc, tod, "--samples", "8"]
    for r in renders: cmd += ["--render", r]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: sys.stderr.write(r.stdout[-2000:] + r.stderr[-2000:]); raise SystemExit("blender failed")
    line = next((l for l in r.stdout.splitlines() if l.startswith("CAMS_JSON ")), "CAMS_JSON {}")
    return json.loads(line[10:])

def sheet(loc):
    import post
    d = os.path.join(LOCD, loc); os.makedirs(d, exist_ok=True)
    tods = LOC_TODS[loc]; plan_png = os.path.join(d, f"{loc}_plan.png")
    with tempfile.TemporaryDirectory() as td:
        rs = [f"CAM_PLAN_TOP:{plan_png}:1400x1400:PLAN:{PLAN[loc]}"]
        cams = blender(loc, tods[0], rs + [f"{HERO[loc]}:{td}/t0.png:960x540:FULL"])
        post.process(f"{td}/t0.png", f"{td}/t0p.png", tod=tods[0])
        Image.open(f"{td}/t0p.png").convert("RGB").save(os.path.join(d, f"{loc}_tod_{tods[0]}.jpg"), quality=88)
        for tod in tods[1:]:
            blender(loc, tod, [f"{HERO[loc]}:{td}/t.png:960x540:FULL"])
            post.process(f"{td}/t.png", f"{td}/tp.png", tod=tod)
            Image.open(f"{td}/tp.png").convert("RGB").save(os.path.join(d, f"{loc}_tod_{tod}.jpg"), quality=88)
    # camera markers on plan
    pl = Image.open(plan_png).convert("RGB"); dr = ImageDraw.Draw(pl)
    plan_cam = json.load(open(os.path.join(LOCD, loc, "cameras_plan.json"))) if False else None
    S = PLAN[loc]; W = pl.size[0]
    import importlib; cx, cy = PLAN_CENTER[loc]
    def to_px(x, y): return (W/2 + (x - cx)/S*W, W/2 - (y - cy)/S*W)
    cols = [(230,40,90), (40,120,230), (20,160,90), (200,120,20), (140,60,200), (20,150,170), (120,120,120)]
    for i, (name, c) in enumerate(cams.items()):
        p = to_px(c["loc"][0], c["loc"][1]); t = to_px(c["target"][0], c["target"][1])
        ang = math.atan2(t[1]-p[1], t[0]-p[0]); half = math.atan(18.0/c["lens"])
        L = W*0.16; col = cols[i % len(cols)]
        dr.polygon([p, (p[0]+math.cos(ang-half)*L, p[1]+math.sin(ang-half)*L), (p[0]+math.cos(ang+half)*L, p[1]+math.sin(ang+half)*L)], outline=col, width=4)
        dr.ellipse([p[0]-9, p[1]-9, p[0]+9, p[1]+9], fill=col)
        dr.text((p[0]+12, p[1]+6), name.replace("CAM_", ""), fill=col, font=F(22))
    # scale bar
    m = 1 if S < 12 else 10
    dr.rectangle([30, W-50, 30 + m/S*W, W-38], fill=(20,20,20)); dr.text((30, W-34), f"{m} m", fill=(20,20,20), font=F(20))
    pl.save(plan_png, optimize=True)
    # assemble sheet
    SW, SH = 3000, 1700; sh = Image.new("RGB", (SW, SH), (250,246,244)); D = ImageDraw.Draw(sh)
    D.rectangle([0, 0, SW, 110], fill=(255,214,228))
    D.text((40, 28), f"DREAM GIRL  EP01  LOCATION DESIGN SHEET  —  {TITLE[loc]}", fill=(60,20,50), font=F(46))
    D.text((SW-760, 40), f"set: tools/bg/sets.py::{loc}", fill=(90,40,80), font=F(26, False))
    p2 = pl.resize((1100, 1100)); sh.paste(p2, (40, 150)); D.text((40, 1260), "FLOOR PLAN (top ortho) + camera presets / FOV", fill=(40,40,40), font=F(26))
    x0, y0 = 1180, 150
    for i, tod in enumerate(tods[:6]):
        im = Image.open(os.path.join(d, f"{loc}_tod_{tod}.jpg")); im.thumbnail((880, 495))
        px, py = x0 + (i % 2)*900, y0 + (i // 2)*540
        sh.paste(im, (px, py)); D.text((px, py + im.size[1] + 4), f"TOD BOARD: {tod}", fill=(40,40,40), font=F(24))
    # palette chips from the TOD table
    sys.path.insert(0, os.path.join(ROOT, "tools/bg"))
    import re
    src = open(os.path.join(ROOT, "tools/bg/anime_lib.py")).read()
    yy = 1330; D.text((40, yy), "TOD palette (sky top / horizon / sun / shadow tint / line):", fill=(40,40,40), font=F(24)); yy += 40
    for tod in tods:
        mt = re.search(r'"%s":\s+dict\((.*?)\),\n' % tod, src, re.S)
        if not mt: continue
        vals = dict(re.findall(r'(\w+)=\(([\d., ]+)\)', mt.group(1)))
        D.text((40, yy+8), tod, fill=(40,40,40), font=F(22, False))
        for k, key in enumerate(("sky_top", "sky_hor", "sun", "shadow", "line")):
            c = tuple(int(min(1, float(v))*255) for v in vals[key].split(","))
            D.rectangle([300 + k*90, yy, 380 + k*90, yy+40], fill=c, outline=(60,60,60))
        yy += 52
    D.text((1180, SH-60), "Ink/colour = anime_lib.toon() cel ramp + chosen shadow colour; plates finished by tools/bg/post.py (撮影).", fill=(90,90,90), font=F(22, False))
    sh.save(os.path.join(d, f"{loc}_DESIGN_SHEET.jpg"), quality=88)
    json.dump(cams, open(os.path.join(d, "cameras.json"), "w"), indent=1)
    print("sheet", loc)

PLAN_CENTER = {"tammy_room": (2.6, 2.1), "quezada_room": (2.2, 1.9), "quickie_mart": (0, 10), "skate_park": (0, 0),
               "alley_rooftop": (4, 10), "town_street": (0, 0), "record_shop": (4, 3)}

def color_script():
    cuts = json.load(open(os.path.join(ROOT, "production/backgrounds/cuts.json")))["cuts"]
    ims = []
    for c in cuts:
        p = os.path.join(ROOT, "production/backgrounds/plates/ep01", c["cut"], f"EP01_{c['cut']}_preview.jpg")
        if os.path.exists(p): ims.append((c, Image.open(p).convert("RGB")))
    tw, th = 400, 225; cols = 7; rows = (len(ims)+cols-1)//cols
    S = Image.new("RGB", (cols*tw + 40, rows*(th+50) + 120), (30,24,36)); D = ImageDraw.Draw(S)
    D.text((20, 30), "DREAM GIRL EP01 PART 1 — BG COLOUR SCRIPT (plate order = e-konte order, then script Part 1 scenes)", fill=(255,214,228), font=F(30))
    for i, (c, im) in enumerate(ims):
        im = im.copy(); im.thumbnail((tw-10, th)); x = 20 + (i % cols)*tw; y = 90 + (i // cols)*(th+50)
        S.paste(im, (x, y)); D.text((x, y+im.size[1]+6), f"{c['cut']}  {c['location']}  {c['tod']}", fill=(240,230,240), font=F(17, False))
    out = os.path.join(ROOT, "production/backgrounds/COLOR_SCRIPT_EP01_P1.jpg"); S.save(out, quality=88); print("wrote", out)

if __name__ == "__main__":
    args = sys.argv[1:]
    if "--color-script" in args:
        color_script(); sys.exit()
    for loc in (args or list(LOC_TODS)):
        sheet(loc)
