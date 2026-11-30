# Slide AVCN3 theo khung slide AVCN2 (từng từ, trắc nghiệm sau mỗi 4 từ, tổng kết) sinh từ bài lý thuyết.  -> out/a3.json
import os, re, json, html as H, random, zlib
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(D + '/../../..')
SRC = open(R + '/index.html', encoding='utf8').read()
J = lambda i: json.loads(re.search(r'<script type="application/json" id="%s">(.*?)</script>' % i, SRC, re.S).group(1).replace('<\\/', '</'))
T, F = J('theory-data'), J('fixed-data')
TITLE = {l['id']: l for s in F['subjects'] for l in s['lessons']}
QS = {}
for q in F['questions']: QS.setdefault(q['bank'], []).append(q)
tx = lambda h: re.sub(r'\s+', ' ', H.unescape(re.sub(r'<[^>]+>', '', h or ''))).strip()
g = lambda pat, h: (re.search(pat, h, re.S) or [None, ''])[1]
A = {}
for n in range(1, 11):
    k = f'avcn3-b{n}'; h = T['lessons'][k]['html']; L = TITLE[k]
    en, vi = (L['title'].split(' – ', 1) + [''])[:2] if ' – ' in L['title'] else (L['title'], '')
    words = []
    for blk in re.split(r'(?=<div class="vw" id=)', h)[1:]:
        ex = re.findall(r'<span lang="en">(.*?)</span>.*?<span class="vw-exv">→?\s*(.*?)</span>', blk, re.S)
        ck = re.findall(r'<span class="ck"><i>(.*?)</i><small>(.*?)</small></span>', blk, re.S)
        w = {'k': 'word', 'u': n, 'a3': 1, 't': tx(g(r'<b class="vw-t">(.*?)</b>', blk)), 'ipa': tx(g(r'<span class="vw-ipa">(.*?)</span>', blk)),
             'say': tx(g(r'Đọc gần giống: <b>(.*?)</b>', blk)), 'm': tx(g(r'<p class="vw-m">(.*?)<span', blk)), 'pos': tx(g(r'<span class="vw-pos">(.*?)</span>', blk)),
             'hook': re.sub(r'^Nhớ nhanh:\s*', '', tx(g(r'<p class="vw-hook">(.*?)</p>', blk))),
             'ex': [[tx(a), tx(b).lstrip('→ ').strip()] for a, b in ex][:3], 'def': ' '.join(tx(a) for a, _ in ck), 'defv': ' '.join(tx(b) for _, b in ck),
             'kw': tx(g(r'<p class="vw-kw">Trong đề thấy <b>(.*?)</b>', blk))}
        if w['t']: words.append(w)
    qs = QS.get(k, []); rnd = random.Random(zlib.crc32(k.encode())); rnd.shuffle(qs)
    pool = {lv: [q for q in qs if (q.get('level') or 'cb') == lv] for lv in ('cb', 'vd', 'nc')}
    def quiz(j, sub):
        q3 = []
        for lv, lab in (('cb', 'Hiểu'), ('vd', 'Vận dụng'), ('nc', 'Vận dụng cao')):
            if pool[lv]: q = pool[lv].pop(); q3.append({'lab': lab, 'p': q['q'], 'o': q['options'], 'a': q['answer'], 'why': q.get('explain') or ''})
        return {'k': 'quiz', 'u': n, 'a3': 1, 'title': f'Trắc nghiệm nhanh {j}', 'sub': sub, 'q': q3}
    S = [{'k': 'title', 'u': n, 'a3': 1, 'en': en, 'vi': vi, 'n': len(words), 'mins': 10 + 2 * len(words)},
         {'k': 'map', 'u': n, 'a3': 1, 'words': [[w['t'], w['m']] for w in words]}]
    j = 0
    for i, w in enumerate(words, 1):
        S.append(w)
        if i % 4 == 0 or i == len(words):
            j += 1; grp = words[(j - 1) * 4:i]; S.append(quiz(j, 'Hiểu · Vận dụng · Vận dụng cao'))
    S.append({'k': 'recap', 'u': n, 'a3': 1, 'words': [[w['t'], w['ipa'], w['m']] for w in words]})
    nx = TITLE.get(f'avcn3-b{n + 1}')
    S.append({'k': 'end', 'u': n, 'a3': 1, 'next': nx['title'] if nx else None})
    A[k] = S; print(k, len(words), 'từ', len(S), 'slide', sum(1 for w in words if not w['def'] or not w['ex']), 'thiếu')
json.dump(A, open(D + '/out/a3.json', 'w', encoding='utf8'), ensure_ascii=False)
