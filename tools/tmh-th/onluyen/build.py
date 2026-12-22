# Ôn luyện – Tai Mũi Họng thực hành (Kiến thức cần nắm). Dựng lại 17/12/2026 từ bản trên Drive (14/12), sửa theo giáo trình + bài giảng bổ sung.
#   python3 -I build.py  -> out/OnLuyen-TMHTH-Kien-thuc-can-nam.pdf  (bìa: cover.jpg lấy từ bản cũ)
import os, json, subprocess
from pypdf import PdfWriter, PdfReader
D = os.path.dirname(os.path.abspath(__file__)); OUT = D + '/out'; os.makedirs(OUT, exist_ok=True)
PW = os.environ.get('PW', '/home/claude/work261'); PRINT = os.path.abspath(D + '/../../daitu/print.js')
FONT = ''.join("@font-face{font-family:'Times New Roman';src:local('Times New Roman'),url('file:///usr/share/fonts/truetype/liberation/LiberationSerif-%s.ttf');font-weight:%s;font-style:%s}" % (f, w, s)
               for f, w, s in [('Regular', 400, 'normal'), ('Bold', 700, 'normal'), ('Italic', 400, 'italic'), ('BoldItalic', 700, 'italic')])
CSS = FONT + '''@page{size:A4;margin:16mm 17mm 18mm 17mm}*{box-sizing:border-box;font-family:inherit}
body{margin:0;font-family:'Times New Roman','Liberation Serif',serif;font-size:11.5pt;line-height:1.4;color:#1A1A1A;-webkit-print-color-adjust:exact;print-color-adjust:exact}
h2{font-size:17pt;color:#1F3E66;margin:0 0 8px;break-after:avoid}h2.pb{break-before:page}
h3{font-size:14pt;color:#1F3E66;margin:12px 0 4px;break-after:avoid;border-bottom:1px solid #9BB3CF}
h4{font-size:12.5pt;color:#2E5E91;margin:12px 0 4px;break-after:avoid;border-bottom:1px dotted #B8C7D8;padding-bottom:1px}
.lead{background:#F6F8FA;border-left:3px solid #9BB3CF;padding:4px 8px}
.cd li{font-style:italic}
.rhm{border:1px solid #CFE0CF;border-left:3.5px solid #3E7A4A;background:#F2F8F2;padding:5px 9px;margin:8px 0;break-inside:avoid}
p{margin:4px 0;text-align:justify}ul{margin:2px 0 5px;padding-left:20px}li{margin:1.5px 0;text-align:justify}
table{border-collapse:collapse;width:100%;font-size:10.5pt;margin:5px 0}th,td{border:1px solid #9AA5B1;padding:3px 6px;vertical-align:top;text-align:left}
th{background:#E6EDF5}tr{break-inside:avoid}
.tip{border:1px dashed #C99A1E;background:#FFF8E1;padding:4px 8px;margin:6px 0;break-inside:avoid}
.bl{border:1px solid #9BB3CF;border-left:3.5px solid #2E5E91;background:#F3F7FB;padding:5px 9px;margin:6px 0}.bl ul{margin:2px 0}
.tn{border:1px solid #C9D3DE;background:#EEF2F6;padding:5px 9px;margin:4px 0 8px;break-inside:avoid}.bl p{margin:1px 0;color:#1F3E66}
.warn{border:1px solid #D9A39A;border-left:3.5px solid #B03A2E;background:#FBF1EF;padding:4px 8px;margin:6px 0;break-inside:avoid}
'''
body = open(D + '/on.html', encoding='utf8').read()
h = OUT + '/on-p.html'
open(h, 'w', encoding='utf8').write(f'<!doctype html><html lang="vi"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}</body></html>')
open(OUT + '/cov.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>@page{{size:A4;margin:0}}body{{margin:0}}img{{width:210mm;height:297mm;object-fit:cover;display:block}}</style></head><body><img src="file://{D}/cover.jpg"></body></html>')
jobs = [{'html': OUT + '/cov.html', 'pdf': OUT + '/cov.pdf', 'footer': ''},
        {'html': h, 'pdf': OUT + '/body.pdf', 'footer': 'Tai Mũi Họng thực hành · Kiến thức cần nắm'}]
json.dump(jobs, open(OUT + '/jobs.json', 'w'), ensure_ascii=False)
subprocess.run(['node', PRINT, OUT + '/jobs.json'], check=True, cwd=PW, stdout=subprocess.DEVNULL)
w = PdfWriter()
for f in ['cov.pdf', 'body.pdf']: w.append(PdfReader(f'{OUT}/{f}'))
w.write(OUT + '/OnLuyen-TMHTH-Kien-thuc-can-nam.pdf')
print(len(PdfReader(OUT + '/OnLuyen-TMHTH-Kien-thuc-can-nam.pdf').pages), 'trang', os.path.getsize(OUT + '/OnLuyen-TMHTH-Kien-thuc-can-nam.pdf') // 1024, 'KB')
