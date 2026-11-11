from PIL import Image
import numpy as np
DG = '/home/hatch/workspace/dream-girl/designs'
W, H = 1240, 1754
canvas = Image.open(f'{DG}/layers-ep1-cover/00-background.png').convert('RGBA').resize((W, H))
canvas.alpha_composite(Image.open(f'{DG}/layers-ep1-cover/06-deco.png').convert('RGBA').resize((W, H)), (0, 0))
canvas.alpha_composite(Image.open(f'{DG}/layers-ep1-cover/07-side-text-left.png').convert('RGBA').resize((W, H)), (0, 0))
canvas.alpha_composite(Image.open(f'{DG}/layers-ep1-cover/08-side-text-right.png').convert('RGBA').resize((W, H)), (0, 0))

faces_on_canvas = []  # (name, x0, y0, x1, y1) of faces already placed - later figures must not cover them
FACES = {
    'quezada': ((0.46, 0.10), (0.19, 0.085)), 'ozzie': ((0.50, 0.12), (0.20, 0.10)),
    'terico': ((0.70, 0.07), (0.19, 0.06)), 'montray': ((0.45, 0.30), (0.13, 0.11)),
    'boochie': ((0.46, 0.17), (0.15, 0.11)), 'janae': ((0.52, 0.15), (0.20, 0.12)),
    'tammy': ((0.55, 0.16), (0.17, 0.11)),
}
FILES = {'quezada': 'cutout-quezada.png', 'ozzie': 'cutout-ozzie.png', 'terico': 'cutout-terico.png',
         'montray': 'cutout-montray.png', 'boochie': 'cutout-boochie.png', 'janae': 'cutout-janae.png',
         'tammy': 'tammy-figure-cutout-v2-tablet.png'}

def try_place(name, target_h, cx, bottom):
    im = Image.open(f'{DG}/{FILES[name]}').convert('RGBA')
    sc = target_h / im.height
    im = im.resize((int(im.width * sc), int(im.height * sc)), Image.LANCZOS)
    a = np.array(im)[:, :, 3]
    (fx, fy), (hx, hy) = FACES[name]
    for dx, dy in [(0, 0), (0, -35), (0, -70), (-45, 0), (45, 0), (0, -105), (-80, -35), (80, -35), (-45, -70), (45, -70), (0, 35), (-90, 0), (90, 0)]:
        x = int(cx + dx - im.width / 2); y = int(bottom + dy - im.height)
        if x < 24 or y < 310 or x + im.width > W - 24 or bottom + dy > 1565:
            continue
        ok = True
        for (pn, px0, py0, px1, py1) in faces_on_canvas:
            ox0, oy0 = max(px0, x), max(py0, y)
            ox1, oy1 = min(px1, x + im.width), min(py1, y + im.height)
            if ox1 <= ox0 or oy1 <= oy0:
                continue
            patch = a[oy0 - y:oy1 - y, ox0 - x:ox1 - x]
            if (patch > 40).mean() > 0.02:
                ok = False
                break
        if ok:
            canvas.alpha_composite(im, (x, y))
            fx0 = int(x + (fx - hx) * im.width); fx1 = int(x + (fx + hx) * im.width)
            fy0 = int(y + (fy - hy) * im.height); fy1 = int(y + (fy + hy) * im.height)
            faces_on_canvas.append((name, fx0, fy0, fx1, fy1))
            print(f'{name}: placed x {x}-{x + im.width}, y {y}-{bottom + dy}, face ({fx0},{fy0})-({fx1},{fy1}) CLEAR')
            return True
    print(f'{name}: NO CLEAR SPOT FOUND')
    return False

try_place('terico', 830, 995, 1170)
try_place('quezada', 810, 240, 1170)
try_place('montray', 470, 550, 1040)
try_place('janae', 555, 795, 1010)
try_place('ozzie', 900, 250, 1560)
try_place('boochie', 690, 520, 1560)
try_place('tammy', 900, 905, 1560)

canvas.alpha_composite(Image.open(f'{DG}/layers-ep1-cover/09-masthead.png').convert('RGBA').resize((W, H)), (0, 0))
mark = Image.open(f'{DG}/logo/mark-a-ring.png').convert('RGBA').resize((130, 130), Image.LANCZOS)
canvas.alpha_composite(mark, (W // 2 - 65, 1600))
canvas.convert('RGB').save(f'{DG}/cast-showcase-v3.png')
print('showcase v3 saved')
