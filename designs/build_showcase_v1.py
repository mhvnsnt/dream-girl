from PIL import Image, ImageDraw, ImageFont, ImageFilter
DG = '/home/hatch/workspace/dream-girl/designs'
W, H = 1240, 1754
BAND = 1604
canvas = Image.open(f'{DG}/layers-ep1-cover/00-background.png').convert('RGBA').resize((W, H))

def place(name, target_h, cx, bottom):
    im = Image.open(f'{DG}/{name}').convert('RGBA')
    sc = target_h / im.height
    im = im.resize((int(im.width * sc), int(im.height * sc)), Image.LANCZOS)
    x = int(cx - im.width / 2)
    y = int(bottom - im.height)
    sh = Image.new('RGBA', im.size, (178, 52, 108, 0))
    sh.putalpha(im.split()[3].point(lambda v: int(v * 0.45)))
    canvas.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)), (x + 7, y + 12))
    canvas.alpha_composite(im, (x, y))
    return (x, y, im.width, im.height)

place('cutout-terico.png',  int(H*0.56), int(W*0.865), 1420)
place('cutout-boochie.png', int(H*0.36), int(W*0.96), 1400)
place('cutout-montray.png', int(H*0.38), int(W*0.20), 800)
place('cutout-quezada.png', int(H*0.60), int(W*0.315), 1460)
place('cutout-janae.png',   int(H*0.47), int(W*0.415), 1520)
place('cutout-ozzie.png',   int(H*0.52), int(W*0.155), BAND)
place('tammy-figure-cutout-v2-tablet.png', int(H*0.655), int(W*0.685), BAND)

canvas.alpha_composite(Image.open(f'{DG}/layers-ep1-cover/09-masthead.png').convert('RGBA').resize((W, H)), (0, 0))

d = ImageDraw.Draw(canvas)
d.rectangle([0, BAND, W, H], fill=(196, 58, 118, 255))
d.rectangle([0, BAND, W, BAND + 4], fill=(255, 240, 246, 255))
F = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc', 32)
order = ['オジー', 'モントレイ', 'クエザダ', 'ジャネー', 'タミー', 'テリコ', 'ブーチー']
widths = [d.textlength(t, font=F) + 24 for t in order]
total = sum(widths) + 10 * (len(order) - 1)
x = (W - total) / 2
y = BAND + (H - BAND - 52) / 2
for t, tw in zip(order, widths):
    d.rounded_rectangle([x, y, x + tw, y + 52], 10, fill=(20, 16, 24, 220))
    d.text((x + 15, y + 5), t, font=F, fill=(255, 214, 232, 255))
    x += tw + 10
canvas.convert('RGB').save(f'{DG}/cast-showcase-v1.png')
print('showcase v1 final layout saved')
