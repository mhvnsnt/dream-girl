import sys
from PIL import Image
imgs = [Image.open(p).convert('RGB') for p in sys.argv[2:]]
W = 1365
def rs(im): return im.resize((W, int(im.height*W/im.width)), Image.LANCZOS)
imgs = [rs(i) for i in imgs]
canvas = Image.new('RGB', (W, sum(i.height for i in imgs)), (255,255,255))
y = 0
for i in imgs: canvas.paste(i, (0,y)); y += i.height
canvas.save(sys.argv[1]); print(sys.argv[1], canvas.size)
