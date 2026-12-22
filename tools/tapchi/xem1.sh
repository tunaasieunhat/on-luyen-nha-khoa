#!/bin/bash
# SO=1 ./xem1.sh t01 t02 … : dựng thử rồi ghép ảnh /tmp/xem.png (mỗi hàng một chủ đề)
export SO=1; python3 dung.py thu "$@" || exit 1; rm -f /tmp/xm-*; pdftoppm -r ${DPI:-96} -png /tmp/thu.pdf /tmp/xm
python3 - $# <<'P'
import glob, sys
from PIL import Image
f = sorted(glob.glob('/tmp/xm-*.png')); n = int(sys.argv[1]); c = max(3, -(-len(f) // n)) if len(f) > 3 * n else 3; im = [Image.open(x).convert('RGB') for x in f]; w, h = im[0].size
o = Image.new('RGB', (c * (w + 6), -(-len(im) // c) * (h + 6)), '#777')
for i, x in enumerate(im): o.paste(x, ((i % c) * (w + 6), (i // c) * (h + 6)))
o.save('/tmp/xem.png'); print(o.size)
P
