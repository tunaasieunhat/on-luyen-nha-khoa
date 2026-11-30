# Vá app: cập nhật giáo trình trọn bộ theo form chuẩn (số trang, trang mở đầu từng bài, dung lượng, bìa mới) + thêm giáo trình Tai Mũi Họng.
# python3 -I patchgt.py <file.html>…   (chạy sau gt.py book). Chạy lại nhiều lần vẫn ra cùng kết quả.
import sys, re, json, os
D = os.path.dirname(os.path.abspath(__file__))
B = json.load(open(D + '/out/books.json'))
jdump = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
for F in sys.argv[1:]:
    s = open(F, encoding='utf8').read()
    m = re.search(r'(<script type="application/json" id="theory-data">)(.*?)(</script>)', s, re.S)
    td = json.loads(m.group(2).replace('<\\/', '</'))
    for k, v in B.items():
        if k not in td['books']:
            assert k == 'tmh-gt'
            td['books'][k] = {'name': 'Tai - Mũi - Họng', 'prefix': 'tmh-bai-', 'unit': 'bài', 'file': 'GiaoTrinh-Tai-Mui-Hong.pdf', 'pdf': 'pdf/GiaoTrinh-Tai-Mui-Hong.pdf'}
        b = td['books'][k]
        b.update({'pages': v['pages'], 'size': v['size'], 'lessons': v['lessons'], 'cover': v['cover'], 'cw': 600, 'ch': 850})
        b['nfig'] = sum(td['lessons'][x['id']]['html'].count('<figure') for x in v['lessons'])
    s = s[:m.start(2)] + jdump(td) + s[m.end(2):]
    open(F, 'w', encoding='utf8').write(s); print(F, len(B), 'giáo trình')
