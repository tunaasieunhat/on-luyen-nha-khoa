# Đưa giáo trình "Khám ngoài mặt và trong miệng" (chỉ giáo trình, 9 bài) vào app – môn riêng, tab Chuyên ngành.
#   python3 -I tools/kham/build.py   (dựng PDF trước)
#   python3 -I tools/kham/patch.py check|patch
# Dùng lại bộ dựng của tools/gt-extra/patch.py; chỉ chép PDF trọn quyển (từ 2.9.3 không phát hành PDF từng bài).
import os, sys, re, shutil, importlib.util
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(D + '/../..'); T = R + '/tools'
spec = importlib.util.spec_from_file_location('gtx', T + '/gt-extra/patch.py'); gtx = importlib.util.module_from_spec(spec); spec.loader.exec_module(gtx)

SUBJ = 'Khám ngoài mặt và trong miệng'
B = dict(id='kham', subj=SUBJ, after='Sinh học miệng', dir='kham', pre='KHAM', pdf='GiaoTrinh-Kham-ngoai-mat-trong-mieng.pdf',
         note='giáo trình', body=lambda n: open(f'{T}/kham/bai/{n}.html', encoding='utf8').read())
CN_OLD = '"Sinh học miệng"];'; CN_NEW = '"Sinh học miệng", "' + SUBJ + '"];'
SRC_OLD = "'Sinh học miệng']"; SRC_NEW = "'Sinh học miệng', '" + SUBJ + "']"

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'check'
    lessons, subj, book, pdfs, figs = r = gtx.build(B)
    for v in lessons.values(): v.pop('pdf', None)
    print('kham', len(lessons), 'bài', book['pages'], 'trang', book['size'] // 1024, 'KB', 'hình', book['nfig'])
    for f in gtx.FILES:
        p = f'{R}/{f}'
        gtx.patch_file(p, [(B, r)], mode == 'patch')
        if mode == 'patch':
            s = open(p, encoding='utf8').read()
            if CN_NEW not in s:
                assert s.count(CN_OLD) == 1, f; s = s.replace(CN_OLD, CN_NEW); open(p, 'w', encoding='utf8').write(s)
    if mode == 'patch':
        shutil.copyfile(f'{T}/kham/out/{B["pdf"]}', f'{R}/pdf/{B["pdf"]}')
        src = open(f'{T}/subjtab/patch.py', encoding='utf8').read()
        if SUBJ not in src: open(f'{T}/subjtab/patch.py', 'w', encoding='utf8').write(src.replace(SRC_OLD, SRC_NEW, 1))
        print('đã chép PDF, thêm môn vào tab Chuyên ngành')
