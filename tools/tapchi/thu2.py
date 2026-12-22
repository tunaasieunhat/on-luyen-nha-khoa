# python3 thu2.py bia | t01 [t02…] : chụp các trang giải thích (và bìa) + đo độ đầy
import sys, os, importlib, subprocess, json
D = os.path.dirname(os.path.abspath(__file__)); SO = os.environ.get('SO', '2'); sys.path[:0] = [D, D + '/so' + SO]
import khuonmau as k, giai as g
ra = []
for a in sys.argv[1:]:
    if a == 'bia': import bia; ra.append(f'<section class="tr">{k.svg(bia.bia())}</section>'); continue
    m = importlib.import_module(a); ts = g.giai(m.GIAI, m.HINH)
    ra += [g.tranggiai(t, i + 7, m.MAU, 'Nói cho đúng' if i < len(ts) - 1 else 'Ra phòng khám', f'Câu hỏi {m.SO}') for i, t in enumerate(ts)]
open('/tmp/thu2.html', 'w').write(f'<meta charset=utf-8><style>{k.PHONG}{k.CHU}{g.CSS}body{{display:flex;flex-wrap:wrap;gap:3mm;width:519mm;background:#888}}</style>' + ''.join(ra))
open('/home/claude/work261/do.js', 'w').write('''const{chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1965,height:+process.argv[2]},deviceScaleFactor:1});await p.goto('file:///tmp/thu2.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(200);console.log(await p.evaluate(()=>[...document.querySelectorAll('.than-trang')].map((d,i)=>{let y=0;for(const c of d.children)if(!c.classList.contains('nguon'))y=Math.max(y,c.getBoundingClientRect().bottom);const q=d.querySelector('.nguon'),r=d.getBoundingClientRect(),lim=q?r.bottom-q.getBoundingClientRect().height:r.bottom;return 'trang '+(i+1)+': '+Math.round((y-r.top)/(lim-r.top)*100)+'%'}).join(' | ')));await p.screenshot({path:'/tmp/thu2.png'});await b.close()})()''')
n = (len(ra) + 2) // 3
r = subprocess.run(['node', 'do.js', str(918 * n)], cwd='/home/claude/work261', env={**os.environ, 'PLAYWRIGHT_BROWSERS_PATH': '/opt/pw-browsers'}, capture_output=True, text=True); print(r.stdout, r.stderr[-600:])
