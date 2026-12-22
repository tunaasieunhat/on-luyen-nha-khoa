# Trang giải thích: cú pháp gọn -> HTML
#  > trả lời gọn | # mục | ## mục nhỏ | - gạch | 1) bước | |bảng| | !vd Tên: a // b | !nn a // b | !sai câu sai => câu đúng | !tu từ: nghĩa // …
#  !hinh khoá | chú thích | cao(mm) | !noi ai:mắt:miệng | lời | !so 26% | nghĩa || … | !nguon a // b | === sang trang
import re
from ve2 import *
def ct(t):
    t = e(t); t = re.sub(r' (\[\d)', r'\1', t); t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t); t = re.sub(r'(?<![\w*])\*(?!\s)(.+?)\*', r'<i>\1</i>', t)
    t = re.sub(r'\[(\d+(?:[,–]\d+)*)\]', r'<sup>\1</sup>', t); t = re.sub(r'\^\{(.+?)\}', r'<sup class="mu">\1</sup>', t); t = re.sub(r'_\{(.+?)\}', r'<sub>\1</sub>', t); return t
def daunv(q, h=88):
    a = q.split(':'); t = a[0]; m = a[1] if len(a) > 1 else 'thuong'; mi = a[2] if len(a) > 2 else 'cuoi'
    g, _ = nguoi(t, 0, 0, 1, m, mi, 'xuoi') if t in NGUOI else li(t, 0, 0, 1.25, m, mi)
    IDC[0] += 1; i = f'n{IDC[0]}'
    return f'<svg class="dau" viewBox="-130 -140 260 260"><clipPath id="{i}"><circle cx="0" cy="-10" r="124"/></clipPath><circle cx="0" cy="-10" r="124" fill="var(--m2)" stroke="{INK}" stroke-width="8"/><g clip-path="url(#{i})">{g}</g><circle cx="0" cy="-10" r="124" fill="none" stroke="{INK}" stroke-width="8"/></svg>'
def giai(nd, hinh):
    trang = []; o = ''; bang = []; ds = []; loai = ''; dau_ = ''
    def xa():
        nonlocal o, bang, ds, loai
        if bang:
            h = bang[0]; o += '<table><thead><tr>' + ''.join(f'<th>{ct(c)}</th>' for c in h) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{ct(c)}</td>' for c in r) + '</tr>' for r in bang[1:]) + '</tbody></table>'; bang = []
        if ds: o += f'<{loai}{chr(32)+"start="+dau_ if dau_ and dau_ != "1" else ""}>' + ''.join(f'<li>{ct(x)}</li>' for x in ds) + f'</{loai}>'; ds = []
    for l in nd.strip().split('\n'):
        l = l.strip()
        if not l: continue
        if l.startswith('|'):
            if ds: xa()
            bang.append([c.strip() for c in l.strip('|').split('|')]); continue
        m = re.match(r'(- |\d+\) )(.*)', l)
        if m:
            lo = 'ul' if m[1] == '- ' else 'ol'
            if bang or (ds and lo != loai): xa()
            if not ds: dau_ = m[1][:-2] if lo == 'ol' else ''
            loai = lo; ds.append(m[2]); continue
        xa()
        if l == '===': trang.append(o); o = ''
        elif l.startswith('> '): o += f'<div class="gon"><span>{hinh.get("_gon", "Trả lời gọn")}</span><p>{ct(l[2:])}</p></div>'
        elif l.startswith('## '): o += f'<h3>{ct(l[3:])}</h3>'
        elif l.startswith('# '): o += f'<h2>{ct(l[2:])}</h2>'
        elif l.startswith('!vd '):
            t, x = l[4:].split(':', 1); o += f'<div class="vd"><h4>{ct(t)}</h4>' + ''.join(f'<p>{ct(q.strip())}</p>' for q in x.split('//')) + '</div>'
        elif l.startswith('!nn '): o += '<div class="nn"><h4>Nhớ nhanh</h4><ul>' + ''.join(f'<li>{ct(q.strip())}</li>' for q in l[4:].split('//')) + '</ul></div>'
        elif l.startswith('!sai '):
            a, b = l[5:].split('=>'); o += f'<div class="sai"><p class="x"><b>Sai</b>“{ct(a.strip())}”</p><p class="v"><b>Đúng</b>{ct(b.strip())}</p></div>'
        elif l.startswith('!tu '): o += '<dl class="tu">' + ''.join(f'<div><dt>{ct(q.split(":",1)[0].strip())}</dt><dd>{ct(q.split(":",1)[1].strip())}</dd></div>' for q in l[4:].split('//')) + '</dl>'
        elif l.startswith('!hinh '):
            q = [c.strip() for c in l[6:].split('|')]; w, h, s = hinh[q[0]]() if callable(hinh[q[0]]) else hinh[q[0]]
            o += f'<figure><svg viewBox="0 0 {w} {h}" style="height:{q[2] if len(q)>2 else 52}mm">{s}</svg><figcaption>{ct(q[1])}</figcaption></figure>'
        elif l.startswith('!noi '):
            q = l[5:].split('|', 1); o += f'<div class="noi">{daunv(q[0].strip())}<p>{ct(q[1].strip())}</p></div>'
        elif l.startswith('!so '): o += '<div class="so">' + ''.join(f'<div><b>{ct(q.split("|")[0].strip())}</b><span>{ct(q.split("|")[1].strip())}</span></div>' for q in l[4:].split('||')) + '</div>'
        elif l.startswith('!nguon '): pass  # gom về trang Nguồn cuối số
        elif l.startswith('<'): o += l
        else: o += f'<p>{ct(l)}</p>'
    xa(); trang.append(o); return trang
def L(t, x, y, size=24, neo='start', f=INK, dam=700): return f'<text x="{x}" y="{y}" class="than" font-size="{size}" font-weight="{dam}" fill="{f}" text-anchor="{neo}">{e(t)}</text>'
def dan(x1, y1, x2, y2): return P(f'M{x1},{y1} L{x2},{y2}', K0, INK, 2.6) + C(x2, y2, 4.5, INK, K0, 0)
CSS = '''
@page{size:170mm 240mm;margin:0}*{box-sizing:border-box}html,body{margin:0;padding:0}
body{font-family:Than;color:#1B1B3A;font-size:9.5pt;line-height:1.46;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.tr{width:170mm;height:240mm;position:relative;overflow:hidden;page-break-after:always;break-after:page;background:#fff}
.tr>svg.day{display:block;width:170mm;height:240.04mm}
.gt{padding:20.5mm 13.5mm 12mm}.gt .than-trang{height:209mm;display:flex;flex-direction:column}.than-trang>*{flex:none}
.dinh{position:absolute;left:0;right:0;top:0;height:14.5mm;background:var(--m);border-bottom:1.1mm solid #1B1B3A;display:flex;align-items:center;justify-content:space-between;padding:0 14mm;font-family:To;color:#fff;font-size:12.5pt}
.dinh span:last-child{font-family:Tay;font-size:13pt;background:#1B1B3A;border-radius:4mm;padding:.3mm 4mm;line-height:1.35}
.chan{position:absolute;bottom:4mm;left:14mm;right:14mm;display:flex;justify-content:space-between;align-items:baseline;font-family:Tay;font-size:11.5pt}.chan b{font-family:To;font-weight:400;font-size:12.5pt}.chan.le{flex-direction:row-reverse}.chan img{width:5.4mm;height:5.4mm;border-radius:1.4mm;vertical-align:-1.4mm;margin-right:1.8mm;border:.35mm solid #1B1B3A}
h2{font-family:Tua;font-weight:400;font-size:14.6pt;line-height:1.18;margin:3.3mm 0 1.3mm;color:var(--dam)}h2:first-child{margin-top:0}
h3{font-family:Than;font-weight:800;font-size:10.8pt;margin:3mm 0 1mm}h4{font-family:To;font-weight:400;font-size:10.5pt;margin:0 0 1.2mm;color:var(--dam)}
p{margin:0 0 1.5mm}ul,ol{margin:0 0 2mm;padding-left:5.5mm}li{margin:0 0 .9mm}li::marker{color:var(--dam);font-weight:800}
sup{font-size:.68em;line-height:0;color:var(--dam);font-weight:700}sup.mu,sub{color:inherit;font-weight:inherit;font-size:.72em;line-height:0}
.gon{background:var(--m2);border:.75mm solid #1B1B3A;border-radius:4mm;padding:4.2mm 5.5mm 2.2mm;margin:2.5mm 0 2mm;position:relative}.gon span{position:absolute;top:-3.2mm;left:6mm;background:#1B1B3A;color:#fff;font-family:To;font-size:9.5pt;padding:.7mm 3.5mm;border-radius:3mm}.gon p{font-size:11pt;font-weight:500;line-height:1.45}
table{width:100%;border-collapse:separate;border-spacing:0;margin:1.5mm 0 3mm;font-size:8.9pt;line-height:1.34;border:.6mm solid #1B1B3A;border-radius:3mm;overflow:hidden}
th{background:var(--m);color:var(--chu);text-align:left;padding:1.5mm 2.6mm;font-weight:800}td{padding:1.15mm 2.6mm;vertical-align:top;border-top:.3mm solid #1b1b3a33}td:first-child{font-weight:700;background:var(--m2)}
figure{margin:2mm 0 3mm;text-align:center}figure svg{max-width:100%;border:.6mm solid #1B1B3A;border-radius:3mm;background:#fff}figcaption{font-size:8.8pt;line-height:1.35;margin-top:1mm;color:#44476b}
.vd{border:.6mm solid #1B1B3A;border-left:3.2mm solid var(--m);border-radius:3mm;padding:3mm 4.5mm 1.6mm;margin:1.5mm 0 3mm;background:#fff}
.nn{background:#FFE27A;border:.75mm solid #1B1B3A;border-radius:4mm;padding:3.2mm 5mm 1.8mm;margin:2mm 0 3mm}.nn h4{color:#1B1B3A}.nn li::marker{color:#1B1B3A}
.sai{margin:0 0 2mm;border:.5mm solid #1B1B3A;border-radius:3mm;overflow:hidden}.sai p{margin:0;padding:1.4mm 4mm 1.4mm 17mm;position:relative}.sai b:first-child{position:absolute;left:3.4mm;font-family:To;font-weight:400;font-size:9pt;top:1.6mm}.sai .x{background:#FFE3E0}.sai .x b:first-child{color:#C62F22}.sai .v{background:#E4F7EE}.sai .v b:first-child{color:#0C7A5A}
.tu{margin:1.5mm 0 3mm;display:grid;grid-template-columns:1fr 1fr;gap:2mm}.tu div{border:.5mm solid #1B1B3A;border-radius:3mm;padding:2mm 3mm;background:var(--m2)}.tu dt{font-weight:800;color:var(--dam)}.tu dd::first-letter{text-transform:uppercase}.tu dd{margin:0;font-size:9.1pt;line-height:1.4}
.noi{display:flex;align-items:center;gap:4mm;margin:1mm 0 1.6mm}.noi svg.dau{width:15.5mm;height:15.5mm;flex:none}.noi p{margin:0;font-family:Tay;font-size:12.6pt;line-height:1.18;background:#fff;border:.7mm solid #1B1B3A;border-radius:4.5mm;padding:1.6mm 4.5mm;position:relative}.noi p:before{content:"";position:absolute;left:-3.1mm;top:50%;margin-top:-1.8mm;border:1.8mm solid transparent;border-right:3mm solid #1B1B3A;border-left:0}
.so{display:flex;gap:3mm;margin:2mm 0 3mm}.so div{flex:1;border:.6mm solid #1B1B3A;border-radius:3.5mm;padding:2mm 3mm;text-align:center;background:var(--m2)}.so b{display:block;font-family:Tua;font-weight:400;font-size:16pt;line-height:1.25;color:var(--dam)}.so span{display:block;font-size:8.8pt;line-height:1.35}
.nguon{margin-top:auto;border-top:.5mm solid #1B1B3A;padding-top:1.8mm;font-size:7.6pt;line-height:1.38;color:#44476b}.nguon h4{font-size:8.5pt;margin-bottom:.6mm}.nguon ol{margin:0;padding-left:4.5mm}.nguon li{margin:0 0 .3mm}
'''
LOGO = 'file://' + os.path.normpath(D + '/../../icon-192.png')
def dam(m): return {'#FFC145': '#A66A00', '#17B794': '#0B7A61', '#FF7A1A': '#C44E00'}.get(m, mix(m, '#1B1B3A', .12))
def tranggiai(nd, so, m, muc, cau):
    chu = INK if m in (VANG,) else '#fff'
    return f'<section class="tr gt" style="--m:{m};--m2:{mix(m,"#ffffff",.87)};--dam:{dam(m)};--chu:{chu}"><div class="dinh" style="color:{chu}"><span>{e(muc)}</span><span style="color:#fff">{e(cau)}</span></div><div class="than-trang">{nd}</div><div class="chan{" le" if so%2 else ""}"><b>{so}</b><span><img src="{LOGO}">Vì Răng? · số 1</span></div></section>'
