import sys
from PIL import Image
a=Image.open(sys.argv[1]);b=Image.open(sys.argv[2])
S=Image.new('RGB',(a.width+b.width,max(a.height,b.height)),'white');S.paste(a,(0,0));S.paste(b,(a.width,0));S.save(sys.argv[3])
