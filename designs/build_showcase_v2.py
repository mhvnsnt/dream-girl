from PIL import Image, ImageFilter
DG = '/home/hatch/workspace/dream-girl/designs'
W, H = 1240, 1754
canvas = Image.open(f'{DG}/layers-ep1-cover/00-background.png').convert('RGBA').resize((W, H))
canvas.alpha_composite(Image.open(f'{DG}/layers-ep1-cover/06-deco.png').convert('RGBA').resize((W, H)), (0, 0))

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
    print(name, 'x', x, '-', x + im.width, ' y', y, '-', bottom)
    return (x, y, im.width, im.height)

# back row
place('cutout-montray.png', 480, 560, 1080)
place('cutout-quezada.png', 840, 215, 1150)
place('cutout-terico.png', 850, 985, 1150)
place('cutout-janae.png', 540, 790, 1080)
# front row
place('cutout-ozzie.png', 920, 235, 1580)
place('cutout-boochie.png', 700, 590, 1580)
place('tammy-figure-cutout-v2-tablet.png', 920, 880, 1580)

# the words: side text blocks + masthead from the approved cover, mark at bottom
canvas.alpha_composite(Image.open(f'{DG}/layers-ep1-cover/07-side-text-left.png').convert('RGBA').resize((W, H)), (0, 0))
canvas.alpha_composite(Image.open(f'{DG}/layers-ep1-cover/08-side-text-right.png').convert('RGBA').resize((W, H)), (0, 0))
canvas.alpha_composite(Image.open(f'{DG}/layers-ep1-cover/09-masthead.png').convert('RGBA').resize((W, H)), (0, 0))
mark = Image.open(f'{DG}/logo/mark-a-ring.png').convert('RGBA').resize((130, 130), Image.LANCZOS)
canvas.alpha_composite(mark, (W // 2 - 65, 1600))
canvas.convert('RGB').save(f'{DG}/cast-showcase-v2.png')
print('showcase v2 saved')
