import sys
from PIL import Image,ImageDraw,ImageFont
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',11)
src=sys.argv[1]; out=sys.argv[2]; maxw=int(sys.argv[3]) if len(sys.argv)>3 else 900
im=Image.open(src).convert('RGB'); W,H=im.size; s=min(1,maxw/W)
im=im.resize((int(W*s),int(H*s))); d=ImageDraw.Draw(im,'RGBA')
for x in range(0,W,50):
    d.line([(x*s,0),(x*s,H*s)],fill=(0,150,255,70 if x%100 else 130))
    if x%100==0: d.text((x*s+1,1),str(x),fill=(0,0,255),font=f)
for y in range(0,H,50):
    d.line([(0,y*s),(W*s,y*s)],fill=(0,150,255,70 if y%100 else 130))
    if y%100==0: d.text((1,y*s+1),str(y),fill=(0,0,255),font=f)
im.save(out,quality=85)
