# Bản xem thử: python3 -I preview.py lt   (Bài 1–7 lý thuyết)   |  python3 -I preview.py 11
import os, re, json, sys, subprocess
D=os.path.dirname(os.path.abspath(__file__))
TITLES={1:'Hiểu biết cơ bản về máy tính và công nghệ thông tin',2:'Sử dụng hệ điều hành Windows',
 3:'Xử lý văn bản với Microsoft Word',4:'Bảng tính Microsoft Excel cơ bản',5:'Các hàm thường dùng trong Excel',
 6:'Trình chiếu với Microsoft PowerPoint',7:'Internet và thư điện tử',11:'Giải đề tham khảo 1'}
SRC='Nguồn: đề trắc nghiệm ôn thi CNTT cơ bản (Module 1–6) và đáp án do người học cung cấp; Thông tư 03/2014/TT-BTTTT – Chuẩn kỹ năng sử dụng CNTT cơ bản; tài liệu trợ giúp Microsoft Office (support.microsoft.com).'
def fig(m):
    n,c=m.group(1),m.group(2)
    for p in (D+'/real/'+n+'.jpg', D+'/fig/'+n+'.png'):
        if os.path.exists(p): break
    return f'<figure class="th-fig"><img src="file://{p}"><figcaption>{c}</figcaption></figure>'
CSS='''@page{size:A4;margin:16mm 16mm 18mm}
body{font-family:'Times New Roman','Liberation Serif',serif;font-size:12.5pt;line-height:1.45;color:#1b1b1b}
.cover{height:255mm;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;background:linear-gradient(160deg,#1F4E79,#2E75B6);color:#fff;border-radius:6px;break-after:page}
.cover h1{font-size:30pt;margin:0 20mm;border:0;color:#fff;line-height:1.25}.cover p{font-size:13pt;opacity:.9}
.toc{break-after:page}.toc h2{color:#1F4E79;font-size:18pt;border-bottom:2px solid #1F4E79}
.toc li{margin:6px 0}.toc small{color:#555}
h1{font-size:20pt;color:#1F4E79;border-bottom:2.5px solid #1F4E79;padding-bottom:4px;margin:0 0 10px}
.lesson{break-before:page}
h3{font-size:14.5pt;color:#fff;background:#1F4E79;padding:5px 10px;border-radius:4px;margin:16px 0 8px;break-after:avoid}
h4{font-size:13pt;color:#1F4E79;margin:12px 0 4px;break-after:avoid}
figure{margin:8px auto;text-align:center;break-inside:avoid}
figure img{max-width:100%;max-height:105mm;border:1px solid #cfd8e3;border-radius:4px}
figcaption{font-size:10.5pt;font-style:italic;color:#444;margin-top:3px}
.row2,.row3{display:flex;gap:10px;align-items:flex-start}.row2 figure,.row3 figure{flex:1}
.tip,.warn,.th-note{border-left:5px solid #2E75B6;background:#eef4fb;padding:6px 10px;border-radius:4px;margin:8px 0;break-inside:avoid}
.tip,.th-note.tip{background:#eaf4ea;border-color:#2e7d32}.warn,.th-note.warn{background:#fff3e0;border-color:#e65100}
.th-note p{margin:3px 0}
table{border-collapse:collapse;width:100%;margin:8px 0;font-size:11.5pt}
th,td{border:1px solid #9fb3c8;padding:4px 6px;vertical-align:top}th{background:#dbe7f3}
table.qa td:last-child{color:#1F4E79;font-weight:bold}
.bk{background:#f6f8fb;border:1px dashed #9fb3c8;padding:6px 10px;border-radius:4px}
code{font-family:Consolas,'DejaVu Sans Mono',monospace;font-size:10pt;background:#f3f5f8;padding:1px 3px;border-radius:3px}
.fx td:nth-child(2){white-space:nowrap}'''
arg=sys.argv[1] if len(sys.argv)>1 else 'lt'
nums=list(range(1,8)) if arg=='lt' else [int(arg)]
parts=[]
if arg=='lt':
    parts.append('<div class="cover"><h1>ÔN THI CHỨNG CHỈ<br>TIN HỌC CƠ BẢN</h1><p>Phần lý thuyết – bản xem thử</p></div>')
    parts.append('<div class="toc"><h2>MỤC LỤC</h2><ol>'+''.join(f'<li><b>Bài {n}. {TITLES[n]}</b></li>' for n in nums)+f'</ol><p><small>{SRC}</small></p></div>')
for n in nums:
    b=re.sub(r'\{\{fig:([\w-]+)\|([^}]*)\}\}',fig,open(f'{D}/bai/{n}.html',encoding='utf8').read())
    parts.append(f'<section class="lesson"><h1>Bài {n}. {TITLES[n]}</h1>{b}</section>')
name={'lt':'THCB-Ly-thuyet-xem-thu'}.get(arg,f'THCB-Bai-{arg}')
os.makedirs(D+'/out',exist_ok=True); h=f'{D}/out/{name}.html'
open(h,'w',encoding='utf8').write(f'<!doctype html><meta charset="utf-8"><style>{CSS}</style>'+''.join(parts))
j=f'{D}/out/{name}.json'
json.dump([{'html':h,'pdf':f'{D}/out/{name}.pdf','footer':'Ôn thi chứng chỉ tin học cơ bản – Lý thuyết'}],open(j,'w'))
subprocess.run(['node',os.path.abspath(D+'/../daitu/print.js'),j],check=True,cwd='/home/claude/work261')
