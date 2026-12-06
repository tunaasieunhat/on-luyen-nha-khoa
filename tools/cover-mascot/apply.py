# Đưa bìa mới (có bé răng) vào app và PDF giáo trình, không phải dựng lại cả quyển:
#  - thay trang 1 (bìa) của pdf/GiaoTrinh-*.pdf bằng ảnh bìa mới (A4, JPEG q90 như build.py)
#  - thay ảnh bìa (webp 600x850) và dung lượng PDF trong theory-data của 3 file HTML
# Chạy sau mascot.py + chụp bìa (daitu/cover-shot.js, shot.js từng thư mục):  python3 -I tools/cover-mascot/apply.py
import os, io, re, json, base64
from PIL import Image
import pypdf
R = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../..')
T = R + '/tools'
COV = {  # sách -> ảnh bìa 2x (1200x1700)
    'bhm2-gt': T + '/daitu/print/cover-bhm2-gt.png', 'tmh-gt': T + '/daitu/print/cover-tmh-gt.png', 'ckh-gt': T + '/daitu/print/cover-ckh-gt.png',
    'gpr-gt': T + '/gpr/out/cover.png', 'shm-gt': T + '/shm/out/cover.png', 'nhith-gt': T + '/nhi-th/out/cover.png',
    'tmhth-gt': T + '/tmh-th/out/cover.png', 'dlth-gt': T + '/dl-th/out/cover.png',
}
FILES = ['index.html', 'android/app/src/main/assets/www/index.html', 'source/on-luyen-nha-khoa-offline.html']

h0 = open(R + '/index.html', encoding='utf8').read()
td = json.loads(re.search(r'<script type="application/json" id="theory-data">(.*?)</script>', h0, re.S).group(1))
new = {}
for b, png in COV.items():
    bk = td['books'][b]; pdf = R + '/' + bk['pdf']
    im = Image.open(png).convert('RGB')
    # trang bìa PDF
    buf = io.BytesIO(); im.save(buf, 'PDF', resolution=im.width / (594.96 / 72), quality=90); buf.seek(0)
    cov = pypdf.PdfReader(buf).pages[0]
    rd = pypdf.PdfReader(pdf); w = pypdf.PdfWriter()
    w.add_page(cov)
    for p in rd.pages[1:]: w.add_page(p)
    if rd.metadata: w.add_metadata({k: v for k, v in rd.metadata.items() if isinstance(v, str)})
    out = io.BytesIO(); w.write(out); open(pdf, 'wb').write(out.getvalue())
    # ảnh bìa trong app
    sm = im.resize((600, 850), Image.LANCZOS); wb = io.BytesIO(); sm.save(wb, 'WEBP', quality=82, method=6)
    new[b] = {'cover': 'data:image/webp;base64,' + base64.b64encode(wb.getvalue()).decode(), 'size': os.path.getsize(pdf)}
    print(b, 'pdf', bk['size'], '->', new[b]['size'], '| bìa', len(wb.getvalue()))

for f in FILES:
    p = R + '/' + f; h = open(p, encoding='utf8').read()
    m = re.search(r'(<script type="application/json" id="theory-data">)(.*?)(</script>)', h, re.S)
    d = json.loads(m.group(2))
    for b, v in new.items(): d['books'][b].update(v)
    s = json.dumps(d, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    h = h[:m.start(2)] + s + h[m.end(2):]
    open(p, 'w', encoding='utf8').write(h); print('ok', f)
