# python3 thu.py <t01> [trang…] : vẽ thử trang mở (0), truyện 1, truyện 2 ra PNG
import sys, os, importlib, subprocess
D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, D + '/so1']
import ve2, khuonmau
ra = []
for a in sys.argv[1:]:
    m = importlib.import_module(a); ra += khuonmau.batrang(m)
open('/tmp/thu.html', 'w').write(f'<meta charset=utf-8><style>{khuonmau.PHONG}{khuonmau.CHU}body{{margin:0;display:flex;flex-wrap:wrap;gap:10px;background:#888;width:{len(ra) if len(ra)<4 else 3}030px;width:3030px}}svg{{width:1000px;height:1412px;background:#fff}}</style>' + ''.join(ra))
n = (len(ra) + 2) // 3
subprocess.run(['node', 'chup.js', '/tmp/thu.html', '/tmp/thu.png', '3030', str(1422 * n), '0.62'], cwd='/home/claude/work261', env={**os.environ, 'PLAYWRIGHT_BROWSERS_PATH': '/opt/pw-browsers'})
print('\n'.join(ve2.CB) or 'ổn')
