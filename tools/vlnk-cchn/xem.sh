# xem.sh <từ trang> <đến trang> <tên>  – ghép các trang PDF thành tờ xem nhanh
cd "$(dirname "$0")/out" && rm -f xem-*.png && pdftoppm -r ${4:-62} -f $1 -l $2 -png GiaoTrinh-VLNK-on-thi-hanh-nghe.pdf xem && python3 -I -c "
from PIL import Image;import glob
f=sorted(glob.glob('xem-*.png'));i=[Image.open(x) for x in f];w,h=i[0].size;c=4;s=Image.new('RGB',(c*(w+6),((len(i)+c-1)//c)*(h+6)),'#888')
for k,x in enumerate(i): s.paste(x,((k%c)*(w+6),(k//c)*(h+6)))
s.save('$3.jpg',quality=82)"
