# Flashcard theo form chuẩn: (D) định nghĩa, (N) thuật ngữ dễ nhầm, (T) tính chất / phần quan trọng.
# Nguồn: data/fc/<bank>.txt, mỗi dòng "D|N|T mặt trước | mặt sau" (xuống dòng ở mặt sau viết " // ").
#   python3 -I fcbuild.py check            -> đếm thẻ từng bài
#   python3 -I fcbuild.py patch <html>…    -> ghi fixed-data.flashcards (giữ thẻ AVCN3 soạn sẵn)
import os, re, sys, json, glob, collections
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(D + '/../..')
RX = r'(<script type="application/json" id="fixed-data">)(.*?)(</script>)'
jdump = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
KIND = {'D': 'dn', 'N': 'nham', 'T': 'tc'}

def load(html):
    return json.loads(re.search(RX, html, re.S).group(2).replace('<\\/', '</'))

def cards(F):
    meta = {}
    for q in F['questions']: meta.setdefault(q['bank'], (q['subject'], q['topic']))
    out = []
    for p in sorted(glob.glob(D + '/data/fc/*.txt'), key=lambda x: [int(t) if t.isdigit() else t for t in re.split(r'(\d+)', os.path.basename(x))]):
        bank = os.path.basename(p)[:-4]; sub, top = meta[bank]; n = 0
        pre = re.sub(r'-bai-|-b(?=\d)|-u(?=\d)', '-', bank)
        for ln in open(p, encoding='utf8'):
            ln = ln.strip()
            if not ln or ln.startswith('#'): continue
            k, rest = ln[0], ln[1:].strip(); assert k in KIND, (p, ln)
            f, b = [x.strip() for x in rest.split(' | ', 1)]; n += 1
            out.append({'id': f'{pre}-fc-{n:03d}', 'subject': sub, 'topic': top, 'bank': bank, 'kind': KIND[k], 'front': f, 'back': b.replace(' // ', '\n')})
    return out

if sys.argv[1] == 'check':
    F = load(open(R + '/index.html', encoding='utf8').read()); cs = cards(F)
    c = collections.defaultdict(collections.Counter)
    for x in cs: c[x['bank']][x['kind']] += 1
    for b, v in c.items(): print(b.ljust(12), sum(v.values()), dict(v))
    print('tổng', len(cs), 'thẻ mới,', len(c), 'bài')
elif sys.argv[1] == 'patch':
    for f in sys.argv[2:]:
        s = open(f, encoding='utf8').read(); F = load(s)
        keep = [x for x in F['flashcards'] if x.get('subject') == 'AVCN3' and '-fc-' in x.get('id', '') and x['id'].startswith('avcn3-fc-b')]
        F['flashcards'] = cards(F) + keep
        s = re.sub(RX, lambda m: m.group(1) + jdump(F) + m.group(3), s, count=1, flags=re.S)
        open(f, 'w', encoding='utf8').write(s); print(f, len(F['flashcards']), 'thẻ')
