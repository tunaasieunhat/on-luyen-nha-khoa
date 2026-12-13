# Ghép bài giáo trình Mô Phỏng Nha Khoa: spec/NN.html (nội dung mới) + các mục lấy từ giáo trình kham cũ.
# Chỉ thị trong spec:
#   <!--@ n Tiêu đề h3-->            chèn nguyên mục h3 của bài n cũ
#   <!--@ n Tiêu đề h3 / Tiêu đề h4-->  chèn mục h4
#   <!--@h4 n Tiêu đề h3-->          chèn mục h3 nhưng hạ thành h4 (h4 bên trong thành đoạn in đậm)
#   <!--@body n Tiêu đề h3[ / h4]-->  chỉ phần nội dung, bỏ tiêu đề
#   <!--@fig n k-->                  chèn hình thứ k (từ 1) của bài n cũ
#   <!--@svg ten-->                  chèn hình mới fig/ten.html (do figs.py vẽ)
#   <!--@photo ten Chú thích-->      chèn ảnh thật photo/ten.jpg (photos.py), kèm ghi công nguồn
#   <!--@row --> … <!--@/row-->      đặt các ảnh giữa hai dấu này thành một hàng
# Sau khi ghép: đánh số lại h3 (1., 2., …), h4 (1.1., …) và hình (Hình N.1, …).
#   python3 -I assemble.py      -> bai/N.html
import os, re, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import lib
from photos import P as PHOTOS

def figs(n): return re.findall(r'<figure class="th-fig">.*?</figure>', lib.old(n), flags=re.S)

def expand(s):
    def rep(m):
        kind, n, path = m.group(1) or '', m.group(2), m.group(3).strip()
        if kind == 'svg': return open(f'{D}/fig/{n}.html', encoding='utf8').read()
        n = int(n)
        if kind == 'fig': return figs(n)[int(path) - 1]
        keys = [k.strip() for k in path.split(' / ')]
        p = lib.sub(n, keys[0], keys[1]) if len(keys) == 2 else lib.sec(n, keys[0])
        if kind == 'body': return lib.body(p)
        if kind == 'h4':
            p = re.sub(r'<h4>(.*?)</h4>', lambda q: '<p><b>' + re.sub(r'^\d+(\.\d+)*\.\s*', '', q.group(1)) + '</b></p>', p)
            p = re.sub(r'^<h3>(.*?)</h3>', r'<h4>\1</h4>', p)
        return p
    def photo(m):
        name, cap = m.group(1), m.group(2).strip(); assert name in PHOTOS, name
        return (f'<figure class="th-fig"><img src="file://{D}/photo/{name}.jpg"><figcaption><b>Hình 0.0.</b> {cap} '
                f'<span class="src">(Ảnh: {PHOTOS[name][2]})</span></figcaption></figure>')
    s = re.sub(r'<!--@photo\s+([\w-]+)\s+(.*?)-->', photo, s)
    s = s.replace('<!--@row -->', '<div class="row2">').replace('<!--@/row-->', '</div>')
    return re.sub(r'<!--@(fig|body|h4|svg)?\s+(\w+)\s*(.*?)-->', rep, s)

def renumber(s, N):
    out, i, j, f = [], 0, 0, 0
    for tok in re.split(r'(<h3>.*?</h3>|<h4>.*?</h4>|<b>Hình \d+\.\d+\.</b>)', s):
        if tok.startswith('<h3>'):
            i += 1; j = 0; t = re.sub(r'^\d+(\.\d+)*\.\s*', '', tok[4:-5]); tok = f'<h3>{i}. {t}</h3>'
        elif tok.startswith('<h4>'):
            j += 1; t = re.sub(r'^\d+(\.\d+)*\.\s*', '', tok[4:-5]); tok = f'<h4>{i}.{j}. {t}</h4>'
        elif tok.startswith('<b>Hình'):
            f += 1; tok = f'<b>Hình {N}.{f}.</b>'
        out.append(tok)
    return ''.join(out)

FIX = {  # sửa chỗ tham chiếu của bài cũ cho đúng bố cục mới
    7: [('tuyến dưới lưỡi (bài 4).', 'tuyến dưới lưỡi (mục 4).')],
    8: [('Khám nhanh nếu sau đó có khám nha chu đầy đủ (bài 8). ', '')],
}

if __name__ == '__main__':
    os.makedirs(D + '/bai', exist_ok=True)
    for fn in sorted(os.listdir(D + '/spec')):
        N = int(fn.split('.')[0]); s = open(f'{D}/spec/{fn}', encoding='utf8').read()
        s = renumber(expand(s), N)
        for a, b in FIX.get(N, []):
            assert a in s, (N, a); s = s.replace(a, b)
        assert '<!--@' not in s, fn
        open(f'{D}/bai/{N}.html', 'w', encoding='utf8').write(s.strip() + '\n')
        print(N, len(s), 'ký tự,', s.count('<figure'), 'hình')
