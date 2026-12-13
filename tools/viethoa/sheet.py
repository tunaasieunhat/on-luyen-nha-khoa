import sys
from PIL import Image, ImageDraw, ImageFont
src,out=sys.argv[1],sys.argv[2]; names=sys.argv[3:]
f=ImageFont.truetype('/home/claude/on-luyen-nha-khoa/tools/mpnk/BeVietnamPro-Medium.ttf',22)
W,Hc=460,400; cols=3; rows=(len(names)+cols-1)//cols
S=Image.new('RGB',(W*cols,Hc*rows),'white'); d=ImageDraw.Draw(S)
for i,n in enumerate(names):
    im=Image.open(f'{src}/{n}.jpg').convert('RGB'); im.thumbnail((W-10,Hc-30))
    x,y=(i%cols)*W,(i//cols)*Hc; S.paste(im,(x+5,y+28)); d.text((x+5,y+2),n,fill=(200,0,0),font=f)
S.save(out,quality=80)
