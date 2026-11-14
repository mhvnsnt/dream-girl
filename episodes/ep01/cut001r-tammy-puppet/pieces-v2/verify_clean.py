from PIL import Image, ImageDraw
import numpy as np, os, glob
CW, CH = 940, 2282
PINK = (247, 183, 199, 255)
ORDER = ['HAIRBACK', 'LEG_L', 'LEG_R', 'BOOT_L', 'BOOT_R', 'RARM', 'TORSO', 'LARM', 'LARM_FRONT',
         'RARM_FRONT', 'NECKCHOKER', 'HEADBASE', 'EYES_OPEN', 'MOUTH_NEUTRAL_REST', 'HAIRFRONT',
         'TABLET', 'HAND_R']
def load(n, folder='pieces'): return Image.open(f'{folder}/DG_TAMMY_FRONT_{n}.png').convert('RGBA')
def assemble(order=ORDER, skip=()):
    base = Image.new('RGBA', (CW, CH), PINK)
    for n in order:
        if n in skip: continue
        base.alpha_composite(load(n), (0, 0))
    return base
re = assemble()
src = Image.open('/home/hatch/workspace/dream-girl/designs/tammy-figure-fullbody-v1.png').convert('RGBA')
sbs = Image.new('RGB', (CW * 2 + 20, CH), (255, 255, 255))
sbs.paste(src, (0, 0), src); sbs.paste(re, (CW + 20, 0), re)
sbs.resize((940, 1120)).save('proofs/proof-clean-reassembly.png')
re.crop((180, 20, 680, 620)).resize((660, 792)).save('proofs/proof-clean-head.png')
print('clean reassembly saved')
# contact sheet clean
names = sorted([os.path.basename(p)[len('DG_TAMMY_FRONT_'):-4] for p in glob.glob('pieces/DG_TAMMY_FRONT_*.png') if 'CYCLE' not in p])
cols, cell = 6, 300
rows = (len(names) + cols - 1) // cols
sheet = Image.new('RGB', (cols * cell, rows * (cell + 22)), (30, 30, 30))
d = ImageDraw.Draw(sheet)
for i, n in enumerate(names):
    im = load(n); bb = im.getbbox()
    crop = im.crop(bb) if bb else im
    crop.thumbnail((cell - 8, cell - 8))
    bg = Image.new('RGB', (cell, cell), PINK[:3])
    bg.paste(crop, ((cell - crop.width) // 2, (cell - crop.height) // 2), crop)
    x, y = (i % cols) * cell, (i // cols) * (cell + 22)
    sheet.paste(bg, (x, y)); d.text((x + 6, y + cell + 4), n, fill=(255, 255, 120))
sheet.save('proofs/proof-clean-contact-sheet.png')
print('clean contact sheet:', len(names))
# joint test clean
JOINTS = [('LARM', (185, 510)), ('LARM_FRONT', (160, 720)), ('RARM', (660, 510)), ('RARM_FRONT', (660, 700)),
          ('LEG_L', (285, 1100)), ('LEG_R', (545, 1100)), ('BOOT_L', (300, 2080)), ('BOOT_R', (540, 2080)),
          ('HEADBASE', (415, 380))]
rest_cov = np.array(assemble())[:, :, 3] > 10
tiles = []
for name, (px, py) in JOINTS:
    piece = load(name)
    others = assemble(skip=(name,))
    worst = 0
    for ang in (8, -8):
        rot = piece.rotate(ang, resample=Image.BICUBIC, center=(px, py))
        comp_img = others.copy(); comp_img.alpha_composite(rot, (0, 0))
        cov = np.array(comp_img)[:, :, 3] > 10
        yy, xx = np.mgrid[0:CH, 0:CW]
        disc = (xx - px) ** 2 + (yy - py) ** 2 <= 45 ** 2
        worst = max(worst, int((disc & rest_cov & ~cov).sum()))
        if ang == 8:
            t = comp_img.crop((max(0, px - 130), max(0, py - 130), px + 130, py + 130)).convert('RGB')
            t.thumbnail((220, 220)); tiles.append((name, t))
    print(f'joint {name}: worst gap {worst}')
tw = 220 * 4; th = 238 * ((len(tiles) + 3) // 4)
js = Image.new('RGB', (tw, th), (30, 30, 30)); jd = ImageDraw.Draw(js)
for i, (name, t) in enumerate(tiles):
    x, y = (i % 4) * 220, (i // 4) * 238
    js.paste(t, (x, y)); jd.text((x + 5, y + 222), f'{name} +8deg', fill=(255, 255, 120))
js.save('proofs/proof-clean-joint-test.png')
print('clean joint sheet saved')
# ---- OUTFIT 2 assembly ----
O2 = ['HAIRBACK', 'LEGS', 'UARM_L', 'UARM_R', 'TORSO', 'PELVIS', 'FARM_L', 'FARM_R', 'CHOKER', 'HEAD', 'HAIRFRONT', 'HAND_PEACE', 'HAND_PHONE', 'BAG']
o2im = Image.new('RGBA', (CW, CH), PINK)
for n in O2:
    o2im.alpha_composite(Image.open(f'pieces-o2/DG_TAMMY_O2_FRONT_{n}.png').convert('RGBA'), (0, 0))
o2im.resize((470, 1141)).save('proofs/proof-o2-reassembly.png')
print('o2 reassembly saved')
