# Sinh hình hướng dẫn: python3 -I shots.py [tên...]  -> fig/<tên>.png (qua uishot.js + playwright ở /home/claude/work261)
import os, sys, json, subprocess
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from ui import *
import importlib
for m in ('shots_lt', 'shots_lt2', 'shots_word', 'shots_excel', 'shots_ppt', 'shots_de'):
    if os.path.exists(f'{D}/{m}.py'): importlib.import_module(m)
if __name__ == '__main__':
    want = sys.argv[1:]
    L = []
    for n, (f, w) in SHOTS.items():
        if want and n not in want and not any(n.startswith(x.rstrip('*')) for x in want if x.endswith('*')): continue
        h = f'{D}/ui/{n}.html'; open(h, 'w', encoding='utf8').write(doc_html(f(), w)); L.append({'html': h, 'png': f'{D}/fig/{n}.png'})
    json.dump(L, open(f'{D}/ui/list.json', 'w'))
    subprocess.run(['node', 'uishot.js', f'{D}/ui/list.json'], check=True, cwd='/home/claude/work261')
