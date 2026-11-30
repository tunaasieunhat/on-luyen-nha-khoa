# Vá app: thêm môn Bệnh học miệng – Hàm mặt 2 (13 bài lý thuyết + giáo trình trọn bộ). Chạy lại nhiều lần vẫn ra cùng kết quả.
# python3 -I patch.py <file.html>   (chạy sau md2html.py và pdf.py book; hình nằm ở slides/bhm2/fig/)
import sys, re, json, base64, os, io
D = os.path.dirname(os.path.abspath(__file__)); F = sys.argv[1]
s = open(F, encoding='utf8').read(); n0 = len(s)
NAME = 'Bệnh học miệng - Hàm mặt 2'
def jscript(id_):
    m = re.search(r'(<script type="application/json" id="%s">)(.*?)(</script>)' % id_, s, re.S); assert m, id_; return m
def jset(id_, txt):
    global s
    m = jscript(id_); s = s[:m.start(2)] + txt + s[m.end(2):]
jdump = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
M = json.load(open(D + '/meta.json', encoding='utf8'))
L = json.load(open(D + '/out/lessons.json', encoding='utf8')); B = json.load(open(D + '/out/book.json'))
# 1. môn trong danh sách
fd = json.loads(jscript('fixed-data').group(2).replace('<\\/', '</'))
fd['subjects'] = [x for x in fd['subjects'] if x['name'] != NAME] + [{'name': NAME, 'lessons': [
    {'id': f'bhm2-b{x["b"]}', 'name': f'Bài {x["b"]}', 'title': x['title'], 'file': x['file']} for x in M]}]
jset('fixed-data', jdump(fd))
# 2. bài lý thuyết (hình trỏ tới slides/bhm2/fig/, không nhúng) + giáo trình trọn bộ
td = json.loads(jscript('theory-data').group(2).replace('<\\/', '</'))
FIGMAP = {base64.b64encode(open(f'{D}/fig/{fn}', 'rb').read()).decode(): fn for fn in os.listdir(D + '/fig') if fn.endswith('.webp')}
unembed = lambda h: re.sub(r'src="data:image/webp;base64,([A-Za-z0-9+/=]+)"', lambda mm: f'src="slides/bhm2/fig/{FIGMAP[mm.group(1)]}"', h)
for k in [k for k in td['lessons'] if k.startswith('bhm2-')]: del td['lessons'][k]
for x in M:
    k = f'bhm2-b{x["b"]}'; v = L[k]; td['lessons'][k] = {**v, 'mins': int(v['mins']), 'html': unembed(v['html'])}
    assert 'data:image' not in td['lessons'][k]['html']
from PIL import Image
im = Image.open(D + '/print/cover2x.png').convert('RGB').resize((600, 850), Image.LANCZOS); buf = io.BytesIO(); im.save(buf, 'WEBP', quality=86, method=6)
td['books']['bhm2-gt'] = {'name': NAME, 'prefix': 'bhm2-b', 'unit': 'bài', 'file': 'GiaoTrinh-Benh-hoc-mieng-ham-mat-2.pdf', 'pdf': 'pdf/GiaoTrinh-Benh-hoc-mieng-ham-mat-2.pdf',
    'pages': B['pages'], 'lessons': B['lessons'], 'nfig': 91, 'size': B['size'], 'cover': 'data:image/webp;base64,' + base64.b64encode(buf.getvalue()).decode(), 'cw': 600, 'ch': 850}
jset('theory-data', jdump(td))
open(F, 'w', encoding='utf8').write(s); print(os.path.basename(F), n0, '->', len(s))
