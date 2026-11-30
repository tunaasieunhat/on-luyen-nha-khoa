# Hình minh hoạ BHM2: figs.txt (bài | mã file bài giảng | ảnh trang-số | chú thích) -> fig/fNN.webp + figs.json
# Ảnh gốc lấy bằng pdfimages -p -png từ PDF bài giảng (không đưa PDF gốc vào repo). python3 figs.py <thư mục ảnh>
import os, sys, json
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); SRC = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/bhm/img'
out = []; per = {}
for ln in open(os.path.join(D, 'figs.txt'), encoding='utf8'):
    if not ln.strip() or ln.startswith('#'): continue
    b, code, img, cap = [x.strip() for x in ln.split('|', 3)]
    b = int(b); per[b] = per.get(b, 0) + 1
    p = os.path.join(SRC, code, f'i-{img}.png'); assert os.path.exists(p), p
    im = Image.open(p).convert('RGB')
    if im.width > 900: im = im.resize((900, round(im.height * 900 / im.width)), Image.LANCZOS)
    fn = f'f{len(out):02d}.webp'; im.save(os.path.join(D, 'fig', fn), 'WEBP', quality=80, method=6)
    out.append({'b': b, 'n': per[b], 'cap': cap, 'img': 'fig/' + fn, 'size': list(im.size)})
json.dump(out, open(os.path.join(D, 'figs.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=0)
print(len(out), 'hình', per, sum(os.path.getsize(os.path.join(D, 'fig', f)) for f in os.listdir(os.path.join(D, 'fig'))) // 1024, 'KB')
