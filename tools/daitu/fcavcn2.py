# Sinh flashcard AVCN2 (và thẻ dễ nhầm, gợi ý của AVCN3 – thẻ từ AVCN3 đã soạn sẵn) từ bảng trong bài: bảng từ (định nghĩa), bảng cặp từ (dễ nhầm), bảng "Thấy trong đề" (gợi ý từ khóa).
import re, json, html as H, os
R = os.path.abspath(__file__ + '/../../..')
s = open(R + '/index.html', encoding='utf8').read()
T = json.loads(re.search(r'<script type="application/json" id="theory-data">(.*?)</script>', s, re.S).group(1).replace('<\\/', '</'))
cell = lambda x: re.sub(r'\s+', ' ', H.unescape(re.sub(r'<[^>]+>', '', x))).strip()
for k in [f'avcn2-u{n}' for n in range(1, 16)] + [f'avcn3-b{n}' for n in range(1, 11)]:
    h = T['lessons'][k]['html']; out = []
    for tb in re.findall(r'<table.*?</table>', h, re.S):
        rows = [[cell(c) for c in re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>', r, re.S)] for r in re.findall(r'<tr.*?</tr>', tb, re.S)]
        if not rows: continue
        hd = rows[0]
        if hd[:3] == ['Từ', 'Đọc gần giống', 'Nghĩa'] and k.startswith('avcn2'):
            out += [f'D {r[0]} | {r[2]} // Đọc: {r[1]}' for r in rows[1:] if len(r) >= 3]
        elif hd[0] == 'Cặp từ':
            out += [f'N {r[0]} | {r[1]}' for r in rows[1:] if len(r) >= 2]
        elif hd[0] == 'Trong slide ghi':
            out += [f'N Slide ghi "{r[0]}" | Sửa lại: {r[1]}' for r in rows[1:] if len(r) >= 2]
        elif hd[0].startswith('Thấy trong đề'):
            out += [f'T Gặp "{r[0]}" trong đề | Chọn: {r[1]}' for r in rows[1:] if len(r) >= 2]
    open(f'{R}/tools/daitu/data/fc/{k}.txt', 'w', encoding='utf8').write('\n'.join(out) + '\n'); print(k, len(out))
