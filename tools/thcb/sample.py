# Dựng thử 1 bài (bai/11.html) ra PDF để xem trước: python3 -I sample.py
import os, re, json, subprocess
D=os.path.dirname(os.path.abspath(__file__))
src=open(D+'/bai/11.html',encoding='utf8').read()
def fig(m):
    n,c=m.group(1),m.group(2)
    p=D+'/real/'+n+'.jpg'
    if not os.path.exists(p): p=D+'/fig/'+n+'.png'
    return f'<figure class="th-fig"><img src="file://{p}"><figcaption>{c}</figcaption></figure>'
body=re.sub(r'\{\{fig:([\w-]+)\|([^}]*)\}\}',fig,src)
css='''@page{size:A4;margin:16mm 16mm 18mm}
body{font-family:'Times New Roman','Liberation Serif',serif;font-size:12.5pt;line-height:1.45;color:#1b1b1b}
h1{font-size:21pt;color:#1F4E79;border-bottom:2.5px solid #1F4E79;padding-bottom:4px;margin:0 0 10px}
h3{font-size:15pt;color:#fff;background:#1F4E79;padding:5px 10px;border-radius:4px;margin:18px 0 8px;break-after:avoid}
h4{font-size:13pt;color:#1F4E79;margin:14px 0 4px;break-after:avoid}
.lead{font-size:12.5pt}
figure{margin:8px auto;text-align:center;break-inside:avoid}
figure img{max-width:100%;max-height:105mm;border:1px solid #cfd8e3;border-radius:4px}
figcaption{font-size:10.5pt;font-style:italic;color:#444;margin-top:3px}
.row2,.row3{display:flex;gap:10px;align-items:flex-start;break-inside:avoid}
.row2 figure{flex:1}.row3 figure{flex:1}.row2 img,.row3 img{max-height:95mm}
.tip,.warn{border-left:5px solid;padding:6px 10px;border-radius:4px;margin:8px 0;break-inside:avoid}
.tip{background:#eaf4ea;border-color:#2e7d32}.warn{background:#fff3e0;border-color:#e65100}
table{border-collapse:collapse;width:100%;margin:8px 0;font-size:11.5pt;break-inside:auto}
th,td{border:1px solid #9fb3c8;padding:4px 6px;vertical-align:top}th{background:#dbe7f3}
code{font-family:Consolas,'DejaVu Sans Mono',monospace;font-size:10pt;background:#f3f5f8;padding:1px 3px;border-radius:3px}
.fx td:nth-child(2){white-space:nowrap}
ol li,ul li{margin:2px 0}'''
html=f'<!doctype html><meta charset="utf-8"><style>{css}</style><h1>Bài 11. Giải đề tham khảo 1</h1>{body}'
os.makedirs(D+'/out',exist_ok=True)
open(D+'/out/bai11.html','w',encoding='utf8').write(html)
jobs=[{'html':D+'/out/bai11.html','pdf':D+'/out/THCB-Bai-11-Giai-de-1.pdf','footer':'Ôn thi chứng chỉ tin học cơ bản – Bài 11. Giải đề tham khảo 1'}]
json.dump(jobs,open(D+'/out/jobs11.json','w'))
subprocess.run(['node',os.path.abspath(D+'/../daitu/print.js'),D+'/out/jobs11.json'],check=True,cwd='/home/claude/work261')
