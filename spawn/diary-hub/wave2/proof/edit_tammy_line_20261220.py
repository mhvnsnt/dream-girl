from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
src=Image.open('/home/hatch/workspace/dream-girl-wave1b-20261220/proof/wave1b_hub_tammy_v2.jpg').convert('RGB')
a=np.asarray(src).astype(np.float32)
# erase box: interpolate horizontally between left/right paper samples per row
x0,x1,y0,y1=872,1205,492,612
for y in range(y0,y1):
    left=a[y,845:860].mean(axis=0); right=a[y,1215:1230].mean(axis=0)
    for x in range(x0,x1):
        t=(x-x0)/(x1-x0); a[y,x]=left*(1-t)+right*t
img=Image.fromarray(a.astype(np.uint8))
d=ImageDraw.Draw(img)
# ruled lines, slight upward slope to right
for ly in (517,552,587):
    d.line([(x0,ly+4),(x1,ly-3)],fill=(238,214,214),width=2)
# feather erase edges by slight blur on box border strip
box=img.crop((x0-6,y0-6,x1+6,y1+6)).filter(ImageFilter.GaussianBlur(1.2))
mask=Image.new('L',box.size,0); md=ImageDraw.Draw(mask); md.rectangle([6,6,box.width-7,box.height-7],fill=255)
mask=mask.filter(ImageFilter.GaussianBlur(3))
img.paste(box,(x0-6,y0-6),mask)
# new text on transparent layer, slight rotate to match page slope
for size in (40,44,48):
    layer=Image.new('RGBA',(420,140),(0,0,0,0)); ld=ImageDraw.Draw(layer)
    f=ImageFont.truetype('/tmp/dg-writing/Kalam.ttf',size)
    ld.text((8,2),'I drew us together',font=f,fill=(38,32,44,255))
    ld.text((58,size+8),'again.',font=f,fill=(38,32,44,255))
    layer=layer.rotate(1.6,expand=True,resample=Image.BICUBIC)
    out=img.copy(); out.paste(layer,(878,498),layer)
    out.crop((840,460,1280,660)).resize((880,400)).save(f'/tmp/dg-flip/edit_{size}.jpg',quality=94)
    out.save(f'/tmp/dg-flip/tammy_fixed_{size}.jpg',quality=95)
print('done')
