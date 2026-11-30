# Tóm tắt bài lý thuyết để soạn flashcard: định nghĩa (câu "X là"), bảng, ô ghi chú (mẹo, lưu ý, ghi nhớ).
#   python3 -I fcdigest.py <thư mục ra>
import re, sys, json, html as H
R = __import__('os').path.abspath(__file__ + '/../../..')
s = open(R + '/index.html', encoding='utf8').read()
T = json.loads(re.search(r'<script type="application/json" id="theory-data">(.*?)</script>', s, re.S).group(1).replace('<\\/', '</'))
def txt(x):
    x = re.sub(r'</?strong>', '*', x); x = re.sub(r'<br\s*/?>', ' ', x); x = re.sub(r'</(li|p|tr|h\d)>', '\n', x); x = re.sub(r'</t[dh]>', ' | ', x)
    x = re.sub(r'<[^>]+>', '', x); return re.sub(r'[ \t]+', ' ', H.unescape(x)).strip()
out = sys.argv[1]
for k, v in T['lessons'].items():
    h = v['html']; parts = []
    for m in re.finditer(r'<div class="th-note (tip|key|warn|why)">(.*?)</div>', h, re.S): parts.append('[' + m.group(1) + '] ' + txt(m.group(2)))
    for m in re.finditer(r'<table.*?</table>', h, re.S): parts.append('[bảng] ' + txt(m.group(0))[:900])
    body = re.sub(r'<div class="th-note.*?</div>|<table.*?</table>', '', h, flags=re.S)
    for sent in re.split(r'(?<=[.;:])\s+|\n', txt(body)):
        if re.search(r'\*[^*]{2,60}\*\s*(\([^)]*\)\s*)?(là|gồm|có nghĩa|được định nghĩa)', sent): parts.append('[đn] ' + sent[:300])
    d = '\n'.join(parts); d = re.sub(r'\n{2,}', '\n', d)
    open(f'{out}/{k}.txt', 'w', encoding='utf8').write(d[:6000])
    print(k, len(d))
