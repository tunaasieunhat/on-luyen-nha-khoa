# python3 -I dung.py [nhap] : dựng PDF một số (biến môi trường SO, mặc định 2). 'nhap' = bìa + câu 1
import sys, os, importlib, subprocess, json, re
D = os.path.dirname(os.path.abspath(__file__)); SO = os.environ.get('SO', '2'); sys.path[:0] = [D, D + '/so' + SO]
import khuonmau as k, giai as g, ve2
CHROME = {**os.environ, 'PLAYWRIGHT_BROWSERS_PATH': '/opt/pw-browsers'}
JS = '''const{chromium}=require('playwright');(async()=>{const[h,o]=process.argv.slice(2);const b=await chromium.launch(),p=await b.newPage({viewport:{width:643,height:907}});await p.goto('file://'+h);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
console.log(JSON.stringify(await p.evaluate(()=>[...document.querySelectorAll('.tr')].map((t,i)=>{const d=t.querySelector('.than-trang');if(!d)return null;let y=0;for(const c of d.children)y=Math.max(y,c.getBoundingClientRect().bottom);const r=d.getBoundingClientRect();return[i+1,Math.round((y-r.top)/(r.bottom-r.top)*100)]}).filter(Boolean))));
await p.pdf({path:o,width:'170mm',height:'240mm',printBackground:true,preferCSSPageSize:true});await b.close()})()'''
def cau_moi(m, so):
    ts = g.giai(m.GIAI, m.HINH); L = [k.trangdau(m, *m.A), k.trangtruyen(*m.B, f'{m.__name__} tr2'), k.trangtruyen(*m.C_, f'{m.__name__} tr3')]
    return [tr(s + k.chantrang(so + i)) for i, s in enumerate(L)] + [g.tranggiai(t, so + 3 + i, m.MAU, ('Nói cho đúng', 'Nói cho đúng', 'Ra phòng khám')[i], f'Câu hỏi {m.SO}') for i, t in enumerate(ts)]
def chude(m, so):   # số 1: 2 trang truyện + 1–2 trang kiến thức
    ts = g.giai(m.GIAI, m.HINH); L = [k.trangdau(m, *m.A), k.trangtruyen(*m.B, f'{m.__name__} tr2')]
    return [tr(s + k.chantrang(so + i)) for i, s in enumerate(L)] + [g.tranggiai(t, so + 2 + i, m.MAU, 'Vì sao vậy?', f'Lần đầu số {m.SO}') for i, t in enumerate(ts)]
def ca_so1():
    import phu, bia
    ms = [importlib.import_module(f't{i:02d}') for i in range(1, 21)]; g.CSS += phu.CSSPHU; M = '#4A4660'
    ds = [tr(bia.bia()), gt(phu.NGO, 2, ve2.CAM, 'Mở số đầu tiên', 'Lời ngỏ'), tr(phu.nhanvat(3)), tr(phu.mucluc(4, ms)), tr(phu.phan(5, 1))]
    for m in ms:
        if m.SO == 9: ds += [tr(phu.phan(len(ds) + 1, 2))]
        assert len(ds) + 1 == phu.TRANG[m.SO], (m.SO, len(ds) + 1); ds += chude(m, len(ds) + 1)
    ds += [gt(phu.TUI, 69, ve2.BACHA, 'Túi đồ ngày đầu', 'Đi lâm sàng'), gt('Đọc cột trái, che cột phải và tự nói điểm khác nhau. Nói được trong một câu là đã nhớ.\n<div class="caps">' + phu.cap(phu.CAP) + '</div>', 70, ve2.TIM, 'Nhầm hoài', '8 cặp dễ lẫn')]
    ds += [gt(phu.dohtml(0, 5), 71, '#1398C7', 'Đố nhanh', 'Câu 1–5'), gt(phu.dohtml(5, 10), 72, '#1398C7', 'Đố nhanh', 'Câu 6–10'), gt(phu.dapan(), 73, '#1398C7', 'Đáp án đố nhanh', '10 câu'), tr(phu.solandau(74)), gt(phu.nguon(ms), 75, ve2.XANH, 'Nguồn', 'Tra lại ở đây'), tr(phu.biasau())]
    assert len(ds) == 76, len(ds); return ds
def tr(s): return f'<section class="tr">{k.svg(s).replace("<svg ", "<svg class=day ", 1)}</section>'
def xuat(ds, ra):
    os.makedirs(D + '/out', exist_ok=True); h = D + '/out/_t.html'; open(h, 'w').write(f'<!doctype html><meta charset=utf-8><title>Vì Răng? số {SO}</title><style>{k.PHONG}{k.CHU}{g.CSS}</style>' + ''.join(ds))
    open('/home/claude/work261/_pdf.js', 'w').write(JS); r = subprocess.run(['node', '_pdf.js', h, ra], cwd='/home/claude/work261', env=CHROME, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-1500:]); sys.exit(1)
    d = json.loads(r.stdout); print('tràn:', [x for x in d if x[1] > 100] or 'không', '| sát mép:', [x for x in d if 98 < x[1] <= 100] or 'không', '| trống nhiều:', [x for x in d if x[1] < 86] or 'không'); print('\n'.join(ve2.CB) or 'thoại ổn'); return len(ds)
def gt(nd, so, mau, muc, nhan):
    ts = g.giai(nd, dict(_gon='Tên này ở đâu ra?')); assert len(ts) == 1; return g.tranggiai(ts[0], so, mau, muc, nhan)
def ca_so():
    import phu, ca, bia
    ms = [importlib.import_module(f't{i:02d}m') for i in range(1, 11)]; g.CSS += phu.CSSPHU; M = '#1B1B3A'
    ds = [tr(bia.bia()), gt(phu.NGO, 2, ve2.CAM, f'Mở số {SO}', 'Lời ngỏ'), tr(phu.nhanvat(3)), tr(phu.tihon(4)), tr(phu.mucluc(5, ms)), tr(phu.bando(6, ms)), tr(phu.tim(7))]
    for m in ms: assert len(ds) + 1 == 8 + 6 * (m.SO - 1); ds += cau_moi(m, len(ds) + 1)
    for c, h, n in ((ca.CA1, ca.HS1, 1), (ca.CA2, ca.HS2, 2)):
        so = len(ds) + 1; ds += [tr(k.trangca(c, n) + k.chantrang(so)), gt(h, so + 1, M, 'Ca khó đoán', f'Ca số {n}')]
    ds += [gt(phu.TRA, 72, '#E0322B', *getattr(phu, 'TENTRA', ('Đau kiểu nào, nghĩ gì?', 'Bảng tra'))), gt(phu.NHAM, 73, ve2.TIM, 'Nhầm hoài', '8 cặp dễ lẫn')]
    ds += [gt(phu.dohtml(0, 5), 74, ve2.BACHA, 'Đố nhanh', 'Câu 1–5'), gt(phu.dohtml(5, 10), 75, ve2.BACHA, 'Đố nhanh', 'Câu 6–10'), gt(phu.dapan(), 76, ve2.BACHA, 'Đáp án đố nhanh', '10 câu'), gt(phu.DAPCA, 77, M, 'Đáp án ca khó đoán', '2 ca')]
    ds += [gt(phu.tudien(), 78, ve2.XANH, 'Từ điển bỏ túi', '26 thuật ngữ'), gt(phu.nguon(ms), 79, ve2.XANH, 'Nguồn', 'Tra lại ở đây'), tr(phu.biasau())]
    assert len(ds) == 80, len(ds); return ds
if __name__ == '__main__':
    if 'thu' in sys.argv:   # python3 dung.py thu t01 t02 : dựng nhanh vài chủ đề ra /tmp/thu.pdf
        ds = []
        for a in sys.argv[2:]: ds += chude(importlib.import_module(a), 6)
        print(xuat(ds, '/tmp/thu.pdf')); sys.exit()
    if 'nhap' in sys.argv: import bia; print(xuat([tr(bia.bia())] + cau_moi(importlib.import_module('t01m'), 2), D + f'/out/ViRang-so{SO}-nhap.pdf'))
    else: print(xuat(ca_so1() if SO == '1' else ca_so(), D + f'/out/ViRang-so{SO}.pdf'))
