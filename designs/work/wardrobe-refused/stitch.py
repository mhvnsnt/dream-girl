import sys
from PIL import Image
# stitch.py OUT TOPIMG BOTTOMIMG — stack vertically, width-normalized to 1365
top, bot, out = Image.open(sys.argv[2]).convert('RGB'), Image.open(sys.argv[3]).convert('RGB'), sys.argv[1]
W = 1365
def rs(im):
    return im.resize((W, int(im.height * W / im.width)), Image.LANCZOS)
top, bot = rs(top), rs(bot)
canvas = Image.new('RGB', (W, top.height + bot.height), (255,255,255))
canvas.paste(top, (0,0)); canvas.paste(bot, (0, top.height))
canvas.save(out)
print(out, canvas.size)
