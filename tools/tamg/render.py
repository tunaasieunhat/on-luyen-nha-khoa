# Dựng nội dung một bài từ bai/N.html (có chỉ thị) ra HTML cho bản in PDF ('pdf') hoặc cho app ('app').
# Chỉ thị (đặt trong chú thích HTML, mỗi chỉ thị một khối):
#   <!--@dlg Tiêu đề        hội thoại; mỗi dòng "Tên: câu tiếng Anh // nghĩa tiếng Việt"; dòng bắt đầu ">" là lời dẫn
#   <!--@listen Tiêu đề     bài nghe (cùng cú pháp); app có nút nghe + lời thoại ẩn, PDF in lời thoại
#   <!--@quiz Tiêu đề       bài tập; mỗi dòng "câu hỏi || lựa chọn | *đúng | lựa chọn ## giải thích"
#                            hoặc "câu hỏi || =đáp án / cách viết khác ## giải thích" (gõ đáp án); dòng ">" là yêu cầu
#   <!--@test N Tiêu đề     như @quiz nhưng là bài kiểm tra cuối chặng N (app lưu điểm, trao huy hiệu khi ≥ 70%)
#   <!--@from N "Mục A" "Mục B"-->  chép các mục h3 của bản cũ v1/N.html từ "Mục A" đến trước "Mục B" (bỏ trống = 1 mục)
# Bảng từ vựng <table class="vc">: cột đầu là từ tiếng Anh (app thêm nút nghe).
import os, re, json, html as H
D = os.path.dirname(os.path.abspath(__file__))
import sys; sys.path.insert(0, D)
from lessons import LESSONS, STAGES
E = lambda s: H.escape(str(s), quote=False)
A = lambda s: H.escape(str(s), quote=True)
LET = 'ABCDEFGH'
import base64
AVS = ['minh', 'emma', 'linh', 'jack']
def _uri(name): return 'data:image/svg+xml;base64,' + base64.b64encode(open(f'{D}/fig/{name}.svg', 'rb').read()).decode()
def av_css(pre):
    # chân dung nhân vật đặt trước mỗi lời thoại: <p class="ln" data-w="emma">
    r = [f'{pre} .ln[data-w]{{position:relative;padding-left:46px!important;min-height:40px}}',
         f'{pre} .ln[data-w]::before{{content:"";position:absolute;left:4px;top:3px;width:34px;height:34px;background:url({_uri("av-x")}) center/contain no-repeat}}']
    r += [f'{pre} .ln[data-w="{k}"]::before{{background-image:url({_uri("av-" + k)})}}' for k in AVS]
    return '\n'.join(r)


def _fig(m):
    name, cap = m.group(1), m.group(2).strip()
    svg = open(f'{D}/fig/{name}.svg', encoding='utf8').read()
    svg = re.sub(r'<\?xml[^>]*>\s*', '', svg)
    return f'<figure class="tg-fig">{svg}' + (f'<figcaption>{cap}</figcaption>' if cap else '') + '</figure>'


def _from(m):
    n, a, b = m.group(1), m.group(2), m.group(3)
    src = open(f'{D}/v1/{n}.html', encoding='utf8').read()
    q = lambda t: t.replace('“', '"').replace('”', '"')  # chỉ thị viết ngoặc kép cong thay cho ngoặc thẳng
    src = src.replace('<h3>', '<h3>')  # (giữ nguyên)
    hs = {q(h): h for h in re.findall(r'<h3>(.*?)</h3>', src)}
    a = hs[q(a)]; b = hs[q(b)] if b else b
    i = src.index(f'<h3>{a}</h3>')
    if b: j = src.index(f'<h3>{b}</h3>', i)
    else:
        k = src.find('<h3>', i + 4); j = k if k >= 0 else len(src)
    # số bài trong bản cũ (40 bài) → số bài mới (80 bài)
    MAP = {1: 1, 3: 4, 5: 55, 12: 25, 19: 30, 23: 62, 25: 64, 28: 55, 29: 77}
    out = src[i:j].replace('<table class="bk">', '<table class="bk vc">')
    out = re.sub(r'Bài (\d+)', lambda k: 'Bài %d' % MAP.get(int(k.group(1)), 999), out)
    assert 'Bài 999' not in out, f'v1/{n}: tham chiếu bài chưa có trong MAP'
    return out.strip() + '\n'


def _lines(body):
    return [l.strip() for l in body.strip('\n').split('\n') if l.strip()]


def _dl(line):
    en, _, vi = line.partition(' // ')
    m = re.match(r'^([A-Z][\w .’\']{0,24}):\s+(.*)$', en)
    return (m.group(1), m.group(2), vi) if m else ('', en, vi)


def _dlg_html(title, body, mode, kind):
    rows = []; say = []
    for l in _lines(body):
        if l.startswith('>'):
            rows.append(f'<p class="nar">{l[1:].strip()}</p>'); continue
        who, en, vi = _dl(l)
        say.append([who, re.sub(r'<[^>]+>', '', H.unescape(en))])
        w = (who.lower() if who.lower() in AVS else 'x') if who else ''
        rows.append(f'<p class="ln"{f" data-w={chr(34)}{w}{chr(34)}" if w else ""}>{f"<b>{E(who)}:</b> " if who else ""}<span class="en">{en}</span>'
                    + (f'<br><span class="vi">{vi}</span>' if vi else '') + '</p>')
    inner = ''.join(rows)
    if mode == 'pdf':
        lab = 'Bài nghe – lời thoại (đọc to hoặc nhờ người đọc)' if kind == 'listen' else (title or 'Hội thoại')
        return f'<div class="dlg{" lst" if kind == "listen" else ""}"><p class="dt">{E(lab)}{" – " + E(title) if kind == "listen" and title else ""}</p>{inner}</div>'
    data = A(json.dumps(say, ensure_ascii=False))
    if kind == 'listen':
        return (f'<div class="tg-lst" data-say="{data}"><p class="dt">🎧 {E(title or "Bài nghe")}</p>'
                '<div class="tg-btns"><button class="btn btn-sm tg-say" type="button">🔊 Nghe</button><button class="btn btn-sm tg-say" data-slow="1" type="button">🐢 Nghe chậm</button><button class="btn btn-sm tg-stop" type="button">■ Dừng</button></div>'
                f'<details><summary>Xem lời thoại</summary>{inner}</details></div>')
    hasvi = ' has-vi' if any(_dl(l)[2] for l in _lines(body) if not l.startswith('>')) else ''
    return (f'<div class="tg-dlg{hasvi}" data-say="{data}"><p class="dt">💬 {E(title or "Hội thoại")}</p>'
            '<div class="tg-btns"><button class="btn btn-sm tg-say" type="button">🔊 Nghe</button><button class="btn btn-sm tg-say" data-slow="1" type="button">🐢 Chậm</button>'
            + ('<button class="btn btn-sm tg-vi" type="button">Hiện nghĩa</button>' if hasvi else '') + f'</div>{inner}</div>')


def _parse_quiz(body):
    items = []; instr = []
    for l in _lines(body):
        if l.startswith('>'):
            items.append(('i', l[1:].strip())); continue
        q, _, rest = l.partition(' || ')
        assert rest, 'thiếu " || " ở: ' + l
        rest, _, ex = rest.partition(' ## ')
        if rest.startswith('='):
            ans = [x.strip() for x in rest[1:].split(' / ')]
            items.append(('g', q.strip(), ans, ex.strip()))
        else:
            ops = [x.strip() for x in rest.split(' | ')]
            k = [i for i, o in enumerate(ops) if o.startswith('*')]
            assert len(k) == 1, 'cần đúng 1 đáp án * ở: ' + l
            ops = [o.lstrip('*') for o in ops]; a = ops[k[0]]
            # trộn thứ tự lựa chọn (cố định theo nội dung câu) để đáp án đúng phân bố đều A–D; giữ nguyên dãy số
            if len(ops) >= 4 and not all(re.fullmatch(r'\[?[A-H]\]?', o) for o in ops) and not all(re.fullmatch(r'[\d.,:/%°£$ –-]+(?: ?[A-Za-z°]{0,3})?', o) for o in ops):
                import random, hashlib
                random.Random(int(hashlib.md5((q + '|'.join(ops)).encode()).hexdigest(), 16)).shuffle(ops)
            items.append(('m', q.strip(), ops, ops.index(a), ex.strip()))
    return items


class Ctx:
    def __init__(s, lid): s.lid = lid; s.num = 0; s.ans = []; s.qk = 0


def _quiz_html(title, body, mode, ctx, test=None):
    items = _parse_quiz(body); ctx.qk += 1
    if mode == 'pdf':
        out = [f'<div class="qz{" test" if test else ""}"><p class="qt">{"📝 " if test else "✎ "}{E(title or "Luyện tập")}</p>']
        ol = []
        def flush():
            if ol: out.append(f'<ol start="{ol[0][0]}">' + ''.join(x[1] for x in ol) + '</ol>'); ol.clear()
        for it in items:
            if it[0] == 'i': flush(); out.append(f'<p class="qi">{it[1]}</p>'); continue
            ctx.num += 1
            if it[0] == 'm':
                ops = ''.join(f'<span class="op">{LET[i]}. {o}</span>' for i, o in enumerate(it[2]))
                ol.append((ctx.num, f'<li>{it[1]}<br><span class="ops">{ops}</span></li>'))
                ctx.ans.append((ctx.num, f'{LET[it[3]]}. {it[2][it[3]]}', it[4]))
            else:
                ol.append((ctx.num, f'<li>{it[1]}</li>'))
                ctx.ans.append((ctx.num, ' / '.join(it[2]), it[3]))
        flush(); out.append('</div>')
        return ''.join(out)
    qid = f'{ctx.lid}-{ctx.qk}'
    out = [f'<div class="tg-qz{" tg-test" if test else ""}" data-qz="{qid}"' + (f' data-stage="{test}"' if test else '') + f'><p class="qt">{"🏅 " if test else "✍️ "}{E(title or "Luyện tập")}</p>']
    ol = []; n = 0
    def flush():
        if ol: out.append('<ol>' + ''.join(ol) + '</ol>'); ol.clear()
    for it in items:
        if it[0] == 'i': flush(); out.append(f'<p class="qi">{it[1]}</p>'); continue
        n += 1
        ex = f'<p class="tg-ex" hidden>{it[-1]}</p>' if it[-1] else '<p class="tg-ex" hidden></p>'
        if it[0] == 'm':
            ops = ''.join(f'<button class="tg-op" type="button" data-o="{i}">{o}</button>' for i, o in enumerate(it[2]))
            ol.append(f'<li class="tg-q" data-a="{it[3]}"><div class="tg-qq">{it[1]}</div><div class="tg-ops">{ops}</div>{ex}</li>')
        else:
            ol.append(f'<li class="tg-q" data-ans="{A(json.dumps(it[2], ensure_ascii=False))}"><div class="tg-qq">{it[1]}</div>'
                      f'<div class="tg-gap"><input class="input" type="text" autocomplete="off" autocapitalize="off" spellcheck="false" aria-label="Đáp án câu {n}"><button class="btn btn-sm tg-chk" type="button">Kiểm tra</button></div>{ex}</li>')
    flush()
    out.append(f'<div class="tg-foot"><span class="tg-score" data-n="{n}">0/{n} câu</span><button class="btn btn-sm tg-redo" type="button">Làm lại</button></div></div>')
    return ''.join(out)


def render(n, mode):
    meta = next(x for x in LESSONS if x[0] == n)
    src = open(f'{D}/bai/{n}.html', encoding='utf8').read()
    src = re.sub(r'<!--@from (\d+) "([^"]*)"(?: "([^"]*)")?-->', _from, src)
    src = re.sub(r'<!--@fig ([\w-]+)([^>]*?)-->', _fig, src)
    ctx = Ctx(f'tamg-bai-{n}')

    def blk(m):
        kind, head, body = m.group(1), m.group(2).strip(), m.group(3)
        if kind in ('dlg', 'listen'): return _dlg_html(head, body, mode, kind)
        if kind == 'quiz': return _quiz_html(head, body, mode, ctx)
        st, _, t = head.partition(' ')
        return _quiz_html(t, body, mode, ctx, test=int(st))
    out = re.sub(r'<!--@(dlg|listen|quiz|test)([^\n]*)\n(.*?)-->', blk, src, flags=re.S)
    assert '<!--@' not in out, f'bài {n}: còn chỉ thị chưa xử lý'
    first = min(x[0] for x in LESSONS if x[1] == meta[1])
    if n == first:
        a, b, c = STAGES[meta[1]]
        art = f'{D}/fig/stage{meta[1]}.svg'
        art = open(art, encoding='utf8').read() if os.path.exists(art) else ''
        out = f'<div class="tg-stage s{meta[1]}">{art}<b>{E(a)} · {E(b)}</b><span>{E(c)}</span></div>\n' + out
    if mode == 'pdf' and ctx.ans:
        out += '<h3>Đáp án</h3><ol class="ans">' + ''.join(
            f'<li value="{k}"><b>{a}</b>{" – " + x if x else ""}</li>' for k, a, x in ctx.ans) + '</ol>'
    return out, ctx.num


if __name__ == '__main__':
    import sys
    for a in sys.argv[1:]:
        h, k = render(int(a), 'app'); print(a, 'app ok', k, 'câu', len(h)); render(int(a), 'pdf')
