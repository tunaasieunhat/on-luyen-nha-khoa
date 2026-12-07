# Trích các mục (h3/h4) từ giáo trình kham cũ để ghép lại thành giáo trình Mô Phỏng Nha Khoa.
import re, os
K = os.path.abspath(os.path.dirname(__file__) + '/../kham/bai')
def old(n): return open(f'{K}/{n}.html', encoding='utf8').read()
def h3s(n):
    s = old(n); parts = re.split(r'(?=<h3>)', s)
    return [p for p in parts if p.startswith('<h3>')]
def title(p): return re.sub(r'^\d+(\.\d+)*\.\s*', '', re.match(r'<h[34]>(.*?)</h[34]>', p).group(1))
def sec(n, key):
    for p in h3s(n):
        if title(p).startswith(key): return p
    raise KeyError((n, key))
def sub(n, key3, key4):
    p = sec(n, key3); parts = re.split(r'(?=<h4>)', p)
    for q in parts:
        if q.startswith('<h4>') and title(q).startswith(key4): return q
    raise KeyError((n, key3, key4))
def body(p):  # nội dung không kèm tiêu đề
    return re.sub(r'^<h[34]>.*?</h[34]>\s*', '', p, count=1)
