# Cắt hình minh hoạ TMH từ PDF bài giảng (PDF gốc không đưa vào repo).
#   python3 -I crop.py <thư mục PDF> [preview]   -> fig/fNN.webp + figs.json (preview: thêm out/sheet.png để xem)
import os, sys, re, json, subprocess, glob
import pdfplumber
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); SRC = sys.argv[1]
R = os.path.abspath(D + '/../..'); FIG = R + '/slides/tmh/fig'; OUT = D + '/out'
os.makedirs(FIG, exist_ok=True); os.makedirs(OUT, exist_ok=True)
PDFS = {re.match(r'(\d+)\.', os.path.basename(p)).group(1): p for p in glob.glob(SRC + '/*.pdf')}
DPI = 200


def auto_box(page):
    W, H = page.width, page.height; A = W * H; boxes = []
    for im in page.images:
        x0, y0, x1, y1 = max(0, im['x0']), max(0, im['top']), min(W, im['x1']), min(H, im['bottom'])
        a = (x1 - x0) * (y1 - y0)
        if a < A * 0.012 or a > A * 0.8: continue          # logo nhỏ / nền cả trang
        if y1 < H * 0.2 and a < A * 0.06: continue         # trang trí cạnh tiêu đề
        boxes.append([x0, y0, x1, y1])
    if not boxes: return None
    b = [min(x[0] for x in boxes), min(x[1] for x in boxes), max(x[2] for x in boxes), max(x[3] for x in boxes)]
    # nhãn chữ đè lên hình (giải phẫu): lấy chữ nằm trong vùng hình nới 6%
    mx, my = W * 0.06, H * 0.06
    for w in page.extract_words():
        if w['x0'] >= b[0] - mx and w['x1'] <= b[2] + mx and w['top'] >= b[1] - my and w['bottom'] <= b[3] + my and w['bottom'] - w['top'] < 14:
            b = [min(b[0], w['x0']), min(b[1], w['top']), max(b[2], w['x1']), max(b[3], w['bottom'])]
    return [b[0] / W, b[1] / H, b[2] / W, b[3] / H]


out = []; per = {}
for ln in open(D + '/figs.txt', encoding='utf8'):
    if not ln.strip() or ln.startswith('#'): continue
    b, src, pg, box, sec, cap = [x.strip() for x in ln.split('|', 5)]
    b, pg, sec = int(b), int(pg), int(sec)
    with pdfplumber.open(PDFS[src]) as pdf:
        page = pdf.pages[pg - 1]
        bx = auto_box(page) if box == 'auto' else [float(v) for v in box.split(',')]
        if bx is None: print('không thấy ảnh:', src, pg); bx = [0.03, 0.18, 0.97, 0.98]
    tmp = f'{OUT}/p{src}-{pg}'
    if not os.path.exists(tmp + '.png'):
        subprocess.run(['pdftoppm', '-r', str(DPI), '-png', '-singlefile', '-f', str(pg), '-l', str(pg), PDFS[src], tmp], check=True)
    im = Image.open(tmp + '.png').convert('RGB'); W, H = im.size
    pad = 0.006
    crop = im.crop((max(0, int((bx[0] - pad) * W)), max(0, int((bx[1] - pad) * H)), min(W, int((bx[2] + pad) * W)), min(H, int((bx[3] + pad) * H))))
    if crop.width > 1000: crop = crop.resize((1000, round(crop.height * 1000 / crop.width)), Image.LANCZOS)
    per[b] = per.get(b, 0) + 1; fn = f'f{len(out):02d}.webp'
    crop.save(f'{FIG}/{fn}', 'WEBP', quality=80, method=6)
    out.append({'b': b, 'n': per[b], 'sec': sec, 'cap': cap, 'img': fn, 'size': list(crop.size), 'src': f'{src}-p{pg}', 'box': [round(v, 3) for v in bx]})
json.dump(out, open(D + '/figs.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0)
print(len(out), 'hình', per, sum(os.path.getsize(f'{FIG}/{x["img"]}') for x in out) // 1024, 'KB')
if len(sys.argv) > 2:
    from PIL import ImageDraw
    for k in range(0, len(out), 12):
        ch = out[k:k + 12]; sh = Image.new('RGB', (3 * 420, 4 * 340), 'white'); d = ImageDraw.Draw(sh)
        for i, x in enumerate(ch):
            t = Image.open(f'{FIG}/{x["img"]}'); t.thumbnail((410, 300))
            X, Y = (i % 3) * 420, (i // 3) * 340; sh.paste(t, (X + 5, Y + 30)); d.text((X + 5, Y + 5), f'{x["img"]} {x["src"]} B{x["b"]}', fill='red')
        sh.save(f'{OUT}/sheet{k // 12}.png')
