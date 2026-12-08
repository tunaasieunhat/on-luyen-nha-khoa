# Cập nhật nội dung giáo trình "Tai Mũi Họng thực hành" trong app (bản viết lại 8/12/2026) – chỉ thay html/toc/mins
# của các bài tmhth-bai-* và số trang/kích thước sách tmhth-gt; giữ nguyên các trường khác (bìa, tab môn…).
#   python3 -I tools/tmh-th/build.py
#   python3 -I tools/tmh-th/patch.py check|patch
import os, sys, re, json, shutil, importlib.util
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(D + '/../..')
spec = importlib.util.spec_from_file_location('gtx', R + '/tools/gt-extra/patch.py'); gtx = importlib.util.module_from_spec(spec); spec.loader.exec_module(gtx)
B = next(b for b in gtx.BOOKS if b['id'] == 'tmhth')

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'check'
    lessons, subj, book, pdfs, _ = gtx.build(B)
    print('sách', book['pages'], 'trang', book['size'] // 1024, 'KB', [x['page'] for x in book['lessons']])
    for f in gtx.FILES:
        path = f'{R}/{f}'; s = open(path, encoding='utf8').read()
        m = re.search(r'(<script type="application/json" id="theory-data">)(.*?)(</script>)', s, re.S)
        d = json.loads(m.group(2))
        for lid, e in lessons.items():
            for k in ('html', 'toc', 'mins'): d['lessons'][lid][k] = e[k]
        for k in ('pages', 'lessons', 'size'): d['books']['tmhth-gt'][k] = book[k]
        out = s[:m.start(2)] + gtx.dumps(d) + s[m.end(2):]
        print(f, len(s), '->', len(out))
        if mode == 'patch': open(path, 'w', encoding='utf8').write(out)
    if mode == 'patch':
        shutil.copyfile(f'{D}/out/{B["pdf"]}', f'{R}/pdf/{B["pdf"]}'); print('đã chép', B['pdf'])
