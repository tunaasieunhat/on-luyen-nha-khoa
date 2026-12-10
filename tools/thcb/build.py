# Giáo trình "Ôn thi chứng chỉ Tin học cơ bản" (14 bài; hình thật chụp trên Office 2021 của chủ dự án, 9–10/12/2026).
# Form chuẩn 30/11/2026: bìa không tiêu đề phụ, mục lục = tên bài + nguồn biên soạn, Times New Roman.
#   (cd /home/claude/work261 && node ../on-luyen-nha-khoa/tools/thcb/cov/shot.js <abs>/cov/cover.html <abs>/cov/cover.png <abs>/cov/cover-1x.png)
#   python3 -I build.py   -> out/GiaoTrinh-Tin-hoc-co-ban.pdf + out/THCB-Bai-NN.pdf
import os, sys, re, json, html, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pypdf import PdfReader, PdfWriter
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__)); OUT=D+('/out-rieng' if os.environ.get('RIENG')=='1' else '/out'); os.makedirs(OUT,exist_ok=True)
PW='/home/claude/work261'; PRINT=os.path.abspath(D+'/../daitu/print.js')
E=lambda s: html.escape(str(s),quote=False); BOOK='Ôn thi chứng chỉ Tin học cơ bản'
from build_meta import LESSONS, PARTS, M
FONT=''.join("@font-face{font-family:'Times New Roman';src:local('Times New Roman'),url('file:///usr/share/fonts/truetype/liberation/LiberationSerif-%s.ttf');font-weight:%s;font-style:%s}"%(f,w,s)
 for f,w,s in [('Regular',400,'normal'),('Bold',700,'normal'),('Italic',400,'italic'),('BoldItalic',700,'italic')])
AC='#1F4E79'
CSS=FONT+'''@page{size:A4;margin:16mm 16mm 18mm 18mm}*{box-sizing:border-box}
body{margin:0;font-family:'Times New Roman','Liberation Serif',serif;font-size:12.5pt;line-height:1.42;color:#1b1b1b;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.no{font-size:11pt;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:AC;margin:0 0 2px}
h1{font-size:20pt;color:AC;border-bottom:2px solid AC;padding-bottom:5px;margin:0 0 10px;line-height:1.2}
p.lead{font-size:12.5pt;background:#f3f7fb;border-radius:4px;padding:6px 10px}
h3{font-size:14pt;color:#fff;background:AC;padding:4px 10px;border-radius:4px;margin:16px 0 8px;break-after:avoid}
h4{font-size:13pt;color:AC;margin:12px 0 4px;break-after:avoid}
p{margin:4px 0}ul,ol{margin:3px 0 6px;padding-left:22px}li{margin:2px 0}
figure{margin:8px auto;text-align:center;break-inside:avoid}
figure img{max-width:100%;max-height:105mm;border:1px solid #cfd8e3;border-radius:4px}
figcaption{font-size:10.5pt;font-style:italic;color:#444;margin-top:3px}
.row2,.row3{display:flex;gap:10px;align-items:flex-start;break-inside:avoid}.row2 figure,.row3 figure{flex:1;min-width:0}
.tip,.warn,.th-note{border-left:5px solid #2E75B6;background:#eef4fb;padding:6px 10px;border-radius:4px;margin:8px 0;break-inside:avoid}
.tip,.th-note.tip{background:#eaf4ea;border-color:#2e7d32}.warn,.th-note.warn{background:#fff3e0;border-color:#e65100}
.th-note p{margin:3px 0}
table{border-collapse:collapse;width:100%;margin:8px 0;font-size:11.5pt}tr{break-inside:avoid}
th,td{border:1px solid #9fb3c8;padding:4px 6px;vertical-align:top}th{background:#dbe7f3}
table.qa td:nth-child(2){font-family:Consolas,'DejaVu Sans Mono',monospace;font-size:10pt;color:#1F4E79;font-weight:bold;word-break:break-all}
.bk{background:#f6f8fb;border:1px dashed #9fb3c8;padding:6px 10px;border-radius:4px}
code{font-family:Consolas,'DejaVu Sans Mono',monospace;font-size:10pt;background:#f3f5f8;padding:1px 3px;border-radius:3px}
.tocp h2{font-size:22pt;color:AC;margin:0 0 4px}.tocp .sj{font-size:13pt;margin:0 0 12px;color:#444}
.tocp td.n{white-space:nowrap;font-weight:700}.tocp td.pg{text-align:right;white-space:nowrap}.tocp td.s{font-size:10.5pt;color:#333}
.tocp tr.pt td{background:#eef3f9;font-weight:700;color:AC}.tocp .note{font-size:10.5pt;font-style:italic;color:#444;margin-top:10px}
'''.replace('AC',AC)
page=lambda body,t='': f'<!doctype html><html lang="vi"><head><meta charset="utf-8"><title>{E(t)}</title><style>{CSS}</style></head><body>{body}</body></html>'
# Hình gv-sNNN = cắt từ file bài giảng (có bản quyền) -> CHỈ bản PDF riêng (RIENG=1), không commit, không vào app.
RIENG=os.environ.get('RIENG')=='1'; GV='/home/claude/thcb/lt2/cropsj'
def fig(m):
    n,c=m.group(1),m.group(2)
    if n.startswith('gv-'):
        if not RIENG: return ''
        p=f'{GV}/{n[3:]}.jpg'
        if not os.path.exists(p): raise SystemExit('thiếu hình '+n)
        return f'<figure class="th-fig gv"><img src="file://{p}" style="max-height:88mm;max-width:100%;width:auto"><figcaption>{c} <span style="font-style:normal;color:#888">(hình từ bài giảng)</span></figcaption></figure>'
    for p in (D+'/real/'+n+'.jpg',D+'/fig/'+n+'.png'):
        if os.path.exists(p): break
    else: raise SystemExit('thiếu hình '+n)
    return f'<figure class="th-fig"><img src="file://{p}"><figcaption>{c}</figcaption></figure>'
def run(jobs,name):
    p=f'{OUT}/{name}.json'; json.dump(jobs,open(p,'w'),ensure_ascii=False)
    subprocess.run(['node',PRINT,p],check=True,cwd=PW,stdout=subprocess.DEVNULL)
jobs=[]
for n,t,slug,src in LESSONS:
    b=re.sub(r'\{\{fig:([\w-]+)\|([^}]*)\}\}',fig,open(f'{D}/bai/{n}.html',encoding='utf8').read())
    b=re.sub(r'<div class="row[23]">\s*</div>','',b)
    b=re.sub(r'<div class="row[23]">\s*(<figure[^>]*>(?:(?!</figure>).)*</figure>)\s*</div>',r'\1',b,flags=re.S)
    h=f'{OUT}/bai{n}.html'; open(h,'w',encoding='utf8').write(page(f'<p class="no">Bài {n}</p><h1>{E(t)}</h1>{b}',t))
    jobs.append({'html':h,'pdf':f'{OUT}/THCB-Bai-{n:02d}-{slug}.pdf','footer':E(f'{BOOK} · Bài {n}. {t}')})
run(jobs,'jobs')
npg={n:len(PdfReader(j['pdf']).pages) for (n,*_),j in zip(LESSONS,jobs)}
def toc(start):
    pg={}; s=start
    for n,*_ in LESSONS: pg[n]=s; s+=npg[n]
    rows=''
    for n,t,_,src in LESSONS:
        if n in PARTS: rows+=f'<tr class="pt"><td colspan="4">{E(PARTS[n])}</td></tr>'
        rows+=f'<tr><td class="n">Bài {n}</td><td>{E(t)}</td><td class="s">{E(src)}</td><td class="pg">{pg[n]}</td></tr>'
    body=(f'<div class="tocp"><h2>Mục lục</h2><p class="sj">Giáo trình {E(BOOK)}</p>'
      f'<table><thead><tr><th>Bài</th><th>Tên bài</th><th>Nguồn tài liệu biên soạn</th><th style="text-align:right">Trang</th></tr></thead><tbody>{rows}</tbody></table>'
      '<p class="note">Phần lý thuyết (Bài 1–19) viết lại theo bài giảng Tin học của GV Lưu Nguyễn Anh Thư (5 chương: kiến thức cơ bản và Windows, Word, Excel, PowerPoint, Internet). '
      'Hình giao diện được chụp thật trên Microsoft Office 2021 bản tiếng Anh (bài giảng dùng Office 2010 – tên lệnh gần như giống nhau, chỗ khác có ghi chú); hình Windows, Unikey, trình duyệt là hình vẽ mô phỏng'+(', hình ghi “hình từ bài giảng” lấy từ file bài giảng (bản dùng riêng)' if RIENG else '')+'. '
      'Phần thực hành (Bài 20–26) giải 6 đề tham khảo. Tài liệu mang tính tham khảo.</p></div>')
    return page(body,'Mục lục'),s
ntoc=1
for _ in range(3):
    h,end=toc(2+ntoc); open(f'{OUT}/toc.html','w',encoding='utf8').write(h)
    run([{'html':f'{OUT}/toc.html','pdf':f'{OUT}/toc.pdf','footer':E(f'{BOOK} · Mục lục')}],'jobs-toc')
    k=len(PdfReader(f'{OUT}/toc.pdf').pages)
    if k==ntoc: break
    ntoc=k
Image.open(f'{D}/cov/cover.png').convert('RGB').save(f'{OUT}/cover.jpg',quality=90)
open(f'{OUT}/cover-p.html','w').write('<!doctype html><html><head><meta charset="utf-8"><style>@page{size:A4;margin:0}body{margin:0}img{width:210mm;height:297mm;object-fit:cover;display:block}</style></head><body><img src="cover.jpg"></body></html>')
run([{'html':f'{OUT}/cover-p.html','pdf':f'{OUT}/cover.pdf','footer':''}],'jobs-cov')
wr=PdfWriter()
for f in [f'{OUT}/cover.pdf',f'{OUT}/toc.pdf']+[j['pdf'] for j in jobs]:
    for p in PdfReader(f).pages: wr.add_page(p)
wr.add_metadata({'/Title':'Giáo trình '+BOOK,'/Author':'Ôn Luyện Nha Khoa'})
bp=f'{OUT}/GiaoTrinh-Tin-hoc-co-ban.pdf'; wr.write(bp)
n=len(PdfReader(bp).pages); assert n==end-1,(n,end)
print('trang mỗi bài',npg,'| tổng',n,'trang |',os.path.getsize(bp)//1024,'KB')
