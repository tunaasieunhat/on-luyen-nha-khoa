import sys
from PIL import Image
ims=[Image.open(f'/home/claude/ckh/vi/{n}.jpg') for n in sys.argv[1:]]
W=1400//len(ims) if len(ims)<=3 else 466
for i in ims: i.thumbnail((W,700))
cols=min(3,len(ims)); rows=(len(ims)+cols-1)//cols
S=Image.new('RGB',(W*cols,700*rows),'white')
for k,i in enumerate(ims): S.paste(i,((k%cols)*W,(k//cols)*700))
S.save('c.jpg',quality=85)
