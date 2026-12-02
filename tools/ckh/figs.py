# Hình minh hoạ Cắn khớp học: figs.txt (bài | mã file bài giảng | ảnh trang-số | đặt sau tiêu đề | chú thích)
#   -> fig/fNNN.webp + figs.json, và chèn dòng [fig n] vào cuối mục tương ứng trong src/bN.md (chạy lại được).
# Ảnh gốc lấy bằng pdfimages -p -png từ PDF bài giảng (không đưa PDF gốc vào repo).
#   python3 -I figs.py <thư mục ảnh: <mã>/i-<trang>-<số>.png>
import os, re, sys, json
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); SRC = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/ckh/img'
os.makedirs(D + '/fig', exist_ok=True)
for f in os.listdir(D + '/fig'): os.remove(D + '/fig/' + f)
out = []; per = {}; place = {}
for ln in open(D + '/figs.txt', encoding='utf8'):
    if not ln.strip() or ln.startswith('#'): continue
    b, code, img, head, cap = [x.strip() for x in ln.split('|', 4)]
    b = int(b); per[b] = per.get(b, 0) + 1
    p = os.path.join(SRC, code, f'i-{img}.png'); assert os.path.exists(p), p
    im = Image.open(p)
    if im.mode in ('P', 'LA', 'RGBA'):
        im = im.convert('RGBA'); bg = Image.new('RGB', im.size, 'white'); bg.paste(im, mask=im.split()[3]); im = bg
    else: im = im.convert('RGB')
    if im.width > 900: im = im.resize((900, round(im.height * 900 / im.width)), Image.LANCZOS)
    fn = f'f{len(out):03d}.webp'; im.save(os.path.join(D, 'fig', fn), 'WEBP', quality=80, method=6)
    out.append({'b': b, 'n': per[b], 'cap': cap, 'img': 'fig/' + fn, 'size': list(im.size)})
    place.setdefault(b, []).append((head, per[b]))
json.dump(out, open(D + '/figs.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0)

# chèn [fig n] vào cuối mục (trước tiêu đề kế tiếp)
for b, items in place.items():
    p = f'{D}/src/b{b}.md'; lines = [l for l in open(p, encoding='utf8').read().split('\n') if not re.match(r'^\[fig \d+', l)]
    heads = [i for i, l in enumerate(lines) if re.match(r'^#{1,3} ', l)]
    ins = {}
    for head, n in items:
        hit = [i for i in heads if head in lines[i]]; assert hit, (b, head)
        h = hit[0]; nxt = next((i for i in heads if i > h), None)
        # mục cuối bài: đặt trước khung "Ghi nhớ cả bài"
        if nxt is None: nxt = next((i for i in range(len(lines) - 1, h, -1) if lines[i].startswith('> key[')), len(lines))
        ins.setdefault(nxt, []).append(n)
    res = []
    for i, l in enumerate(lines + ['']):
        for n in ins.get(i, []): res.append(f'[fig {n}]')
        if i < len(lines): res.append(l)
    open(p, 'w', encoding='utf8').write('\n'.join(res).rstrip('\n') + '\n')
print(len(out), 'hình', per, sum(os.path.getsize(os.path.join(D, 'fig', f)) for f in os.listdir(D + '/fig')) // 1024, 'KB')
