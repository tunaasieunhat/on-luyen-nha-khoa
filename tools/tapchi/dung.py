# python3 -I dung.py [nhap] : dựng PDF số 1. 'nhap' = bìa + câu 1
import sys, os, importlib, subprocess, json, re
D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, D + '/so1']
import khuonmau as k, giai as g, ve2, bia
CHROME = {**os.environ, 'PLAYWRIGHT_BROWSERS_PATH': '/opt/pw-browsers'}
JS = '''const{chromium}=require('playwright');(async()=>{const[h,o]=process.argv.slice(2);const b=await chromium.launch(),p=await b.newPage({viewport:{width:643,height:907}});await p.goto('file://'+h);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
console.log(JSON.stringify(await p.evaluate(()=>[...document.querySelectorAll('.tr')].map((t,i)=>{const d=t.querySelector('.than-trang');if(!d)return null;let y=0;for(const c of d.children)y=Math.max(y,c.getBoundingClientRect().bottom);const r=d.getBoundingClientRect();return[i+1,Math.round((y-r.top)/(r.bottom-r.top)*100)]}).filter(Boolean))));
await p.pdf({path:o,width:'170mm',height:'240mm',printBackground:true,preferCSSPageSize:true});await b.close()})()'''
def cautrang(m, so):
    ts = g.giai(m.GIAI, m.HINH); assert len(ts) == 3, m.__name__
    return [f'<section class="tr">{s.replace("<svg ", "<svg class=day ", 1)}</section>' for s in k.batrang(m, so)] + [g.tranggiai(t, so + 3 + i, m.MAU, ('Nói cho đúng', 'Nói cho đúng', 'Ra phòng khám')[i], f'Câu hỏi {m.SO}') for i, t in enumerate(ts)]
def cau_moi(m, so):
    ts = g.giai(m.GIAI, m.HINH); L = [k.trangdau(m, *m.A), k.trangtruyen(*m.B, f'{m.__name__} tr2'), k.trangtruyen(*m.C_, f'{m.__name__} tr3')]
    return [tr(s + k.chantrang(so + i)) for i, s in enumerate(L)] + [g.tranggiai(t, so + 3 + i, m.MAU, ('Nói cho đúng', 'Nói cho đúng', 'Ra phòng khám')[i], f'Câu hỏi {m.SO}') for i, t in enumerate(ts)]
def tr(s): return f'<section class="tr">{k.svg(s).replace("<svg ", "<svg class=day ", 1)}</section>'
def xuat(ds, ra):
    os.makedirs(D + '/out', exist_ok=True); h = D + '/out/_t.html'; open(h, 'w').write(f'<!doctype html><meta charset=utf-8><title>Vì Răng? số 1</title><style>{k.PHONG}{k.CHU}{g.CSS}</style>' + ''.join(ds))
    open('/home/claude/work261/_pdf.js', 'w').write(JS); r = subprocess.run(['node', '_pdf.js', h, ra], cwd='/home/claude/work261', env=CHROME, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-1500:]); sys.exit(1)
    d = json.loads(r.stdout); print('tràn:', [x for x in d if x[1] > 100] or 'không', '| trống nhiều:', [x for x in d if x[1] < 86] or 'không'); print('\n'.join(ve2.CB) or 'thoại ổn'); return len(ds)
def gt(nd, so, mau, muc, nhan):
    ts = g.giai(nd, dict(_gon='Tên này ở đâu ra?')); assert len(ts) == 1; return g.tranggiai(ts[0], so, mau, muc, nhan)
def ca_so():
    import phu, ca
    ms = [importlib.import_module(f't{i:02d}') for i in range(1, 11)]; g.CSS += phu.CSSPHU; M = '#1B1B3A'
    ds = [tr(bia.bia()), gt(phu.NGO, 2, ve2.CAM, 'Mở số đầu tiên', 'Lời ngỏ'), tr(phu.nhanvat(3)), tr(phu.tihon(4)), tr(phu.mucluc(5, ms)), tr(phu.bando(6, ms)), tr(phu.tim(7))]
    for m in ms: assert len(ds) + 1 == 8 + 6 * (m.SO - 1); ds += cautrang(m, len(ds) + 1)
    for c, h, n in ((ca.CA1, ca.HS1, 1), (ca.CA2, ca.HS2, 2)):
        so = len(ds) + 1; ds += [tr(k.trangca(c, n) + k.chantrang(so)), gt(h, so + 1, M, 'Ca khó đoán', f'Ca số {n}')]
    ds += [gt(phu.TRA, 72, '#E0322B', 'Đau kiểu nào, nghĩ gì?', 'Bảng tra'), gt(phu.NHAM, 73, ve2.TIM, 'Nhầm hoài', '8 cặp dễ lẫn')]
    ds += [gt(phu.dohtml(0, 5), 74, ve2.BACHA, 'Đố nhanh', 'Câu 1–5'), gt(phu.dohtml(5, 10), 75, ve2.BACHA, 'Đố nhanh', 'Câu 6–10'), gt(phu.dapan(), 76, ve2.BACHA, 'Đáp án đố nhanh', '10 câu'), gt(phu.DAPCA, 77, M, 'Đáp án ca khó đoán', '2 ca')]
    ds += [gt(phu.tudien(), 78, ve2.XANH, 'Từ điển bỏ túi', '26 thuật ngữ'), gt(phu.nguon(ms), 79, ve2.XANH, 'Nguồn', 'Tra lại ở đây'), tr(phu.biasau())]
    assert len(ds) == 80, len(ds); return ds
if __name__ == '__main__':
    if 'nhap' in sys.argv: print(xuat([tr(bia.bia())] + cau_moi(importlib.import_module('t01m'), 2), D + '/out/ViRang-so1-nhap2.pdf'))
    else: print(xuat(ca_so(), D + '/out/ViRang-so1.pdf'))
