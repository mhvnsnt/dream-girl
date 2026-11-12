from PIL import Image, ImageDraw
import numpy as np, os, glob
CW, CH = 940, 2282
PINK = (247, 183, 199, 255)
BODY = ['HAIRBACK', 'LEG_L', 'LEG_R', 'BOOT_L', 'BOOT_R', 'RARM', 'TORSO', 'LARM', 'LARM_FRONT',
        'RARM_FRONT', 'NECKCHOKER']
def body(n): return Image.open(f'pieces/DG_TAMMY_FRONT_{n}.png').convert('RGBA')
def kit(n): return Image.open(f'pieces-kit/DG_TAMMY_KIT_FRONT_{n}.png').convert('RGBA')
def assemble(skip=()):
    base = Image.new('RGBA', (CW, CH), PINK)
    base.alpha_composite(kit('HAIRBACK_COBALT'), (0, 0))
    for n in BODY[1:]:
        if n in skip: continue
        base.alpha_composite(body(n), (0, 0))
    base.alpha_composite(kit('HEADBASE'), (0, 0))
    base.alpha_composite(kit('EYES_OPEN'), (0, 0))
    base.alpha_composite(kit('BROWS_NEUTRAL'), (0, 0))
    base.alpha_composite(kit('MOUTH_CLOSED'), (0, 0))
    base.alpha_composite(kit('HAIRFRONT_COBALT'), (0, 0))
    base.alpha_composite(body('TABLET'), (0, 0))
    base.alpha_composite(body('HAND_R'), (0, 0))
    return base
re = assemble()
re.resize((470, 1141)).save('proofs/proof-kit-reassembly.png')
re.crop((140, 0, 720, 640)).save('proofs/proof-kit-head.png')
print('kit reassembly saved')
# contact sheet: kit pieces tight crops
names = sorted([os.path.basename(p)[len('DG_TAMMY_KIT_FRONT_'):-4] for p in glob.glob('pieces-kit/DG_TAMMY_KIT_FRONT_*.png')])
cols, cell = 6, 300
rows = (len(names) + cols - 1) // cols
sheet = Image.new('RGB', (cols * cell, rows * (cell + 22)), (30, 30, 30))
d = ImageDraw.Draw(sheet)
for i, n in enumerate(names):
    im = kit(n); bb = im.getbbox()
    crop = im.crop(bb) if bb else im
    crop.thumbnail((cell - 8, cell - 8))
    bg = Image.new('RGB', (cell, cell), PINK[:3])
    bg.paste(crop, ((cell - crop.width) // 2, (cell - crop.height) // 2), crop)
    x, y = (i % cols) * cell, (i // cols) * (cell + 22)
    sheet.paste(bg, (x, y)); d.text((x + 6, y + cell + 4), n, fill=(255, 255, 120))
sheet.save('proofs/proof-kit-contact-sheet.png')
print('kit contact sheet:', len(names))
# joint test on the assembled figure (body joints + head)
JOINTS = [('LEG_L', (290, 1080)), ('LEG_R', (540, 1080)), ('BOOT_L', (300, 2080)), ('BOOT_R', (540, 2080)),
          ('LARM', (185, 530)), ('LARM_FRONT', (160, 720))]
rest_cov = np.array(assemble())[:, :, 3] > 10
for name, (px, py) in JOINTS:
    piece = body(name)
    others = assemble(skip=(name,))
    worst = 0
    for ang in (8, -8):
        rot = piece.rotate(ang, resample=Image.BICUBIC, center=(px, py))
        ci = others.copy(); ci.alpha_composite(rot, (0, 0))
        cov = np.array(ci)[:, :, 3] > 10
        yy, xx = np.mgrid[0:CH, 0:CW]
        disc = (xx - px) ** 2 + (yy - py) ** 2 <= 45 ** 2
        worst = max(worst, int((disc & rest_cov & ~cov).sum()))
    print(f'kit-assembly joint {name}: worst gap {worst}')
