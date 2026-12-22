# python3 thu3.py t01m : ba trang truyện kiểu mới
import sys, os, importlib, subprocess
D = os.path.dirname(os.path.abspath(__file__)); SO = os.environ.get('SO', '2'); sys.path[:0] = [D, D + '/so' + SO]
import ve2, khuonmau as k
m = importlib.import_module(sys.argv[1]); ra = [k.svg(k.trangdau(m, *m.A)), k.svg(k.trangtruyen(*m.B, 'tr2')), k.svg(k.trangtruyen(*m.C_, 'tr3'))]
open('/tmp/thu.html', 'w').write(f'<meta charset=utf-8><style>{k.PHONG}{k.CHU}body{{margin:0;display:flex;gap:10px;background:#888;width:3030px}}svg{{width:1000px;height:1412px;background:#fff}}</style>' + ''.join(ra))
subprocess.run(['node', 'chup.js', '/tmp/thu.html', '/tmp/thu.png', '3030', '1412', sys.argv[2] if len(sys.argv) > 2 else '0.64'], cwd='/home/claude/work261', env={**os.environ, 'PLAYWRIGHT_BROWSERS_PATH': '/opt/pw-browsers'}); print('\n'.join(ve2.CB) or 'ổn')
