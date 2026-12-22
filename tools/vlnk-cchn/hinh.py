# Tách hình của giáo trình VLNK cũ (đang có sẵn trong app, data:webp trong theory-data) -> out/hinh/<bài>-<n>.webp + danh mục chú thích
import re, json, base64, os
D = os.path.dirname(os.path.abspath(__file__)); O = D + '/out/hinh'; os.makedirs(O, exist_ok=True)
h = open(D + '/../../index.html', encoding='utf8').read(); m = re.search(r'<script type="application/json" id="theory-data">(.*?)</script>', h, re.S); L = json.loads(m.group(1))['lessons']
it = L.items() if isinstance(L, dict) else [(x.get('id'), x) for x in L]; dm = []
for k, v in it:
    if not str(k).startswith('vlnk-bai-'): continue
    b = str(k).split('-')[-1]; s = v if isinstance(v, str) else (v.get('html') or v.get('body') or json.dumps(v, ensure_ascii=False))
    for i, g in enumerate(re.finditer(r'<figure.*?</figure>', s, re.S), 1):
        x = re.search(r'data:image/(\w+);base64,([A-Za-z0-9+/=]+)', g.group(0)); c = re.sub('<[^>]+>', '', (re.search(r'<figcaption.*?</figcaption>', g.group(0), re.S) or [''])[0])
        if x: open(f'{O}/{b}-{i}.webp', 'wb').write(base64.b64decode(x.group(2))); dm.append(f'{b}-{i}\t{c}')
open(O + '/ds.txt', 'w', encoding='utf8').write('\n'.join(dm)); print(len(dm))
