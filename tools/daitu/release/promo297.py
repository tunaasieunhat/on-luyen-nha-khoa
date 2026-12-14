# Trang giới thiệu: cập nhật lên 2.9.7 (phiên bản, nhật ký, dung lượng APK) – python3 -I promo297.py <index.html> <MB>
import re, sys
p, mb = sys.argv[1], sys.argv[2]
h = open(p, encoding='utf8').read()
def rep(a, b):
    global h
    assert h.count(a) == 1, a; h = h.replace(a, b)
rep('<p class="ver">Bản <b>2.9.6</b>, ra ngày 13/12/2026.', '<p class="ver">Bản <b>2.9.7</b>, ra ngày 14/12/2026.')
rep('<span>Tải OnLuyenNhaKhoa.apk<small>Version 2.9.6</small></span>', '<span>Tải OnLuyenNhaKhoa.apk<small>Version 2.9.7</small></span>')
h = re.sub(r'<small>File APK, \d+ MB</small>', f'<small>File APK, {mb} MB</small>', h)
rep('<span class="new">Mới nhất</span>', '')
i = h.index('<ol class="log" reversed>'); j = h.index('</ol>', i)
log = h[i:j]; n = [0]
def renum(m):
    n[0] += 1; return f'<li style="--i:{n[0]}">'
log = re.sub(r'<li style="--i:\d+">', renum, log)
entry = '''<li style="--i:0">
              <div class="when"><b>2.9.7</b><time datetime="2026-12-14">14/12/2026</time><span class="new">Mới nhất</span></div>
              <ul>
                <li>Giáo trình mới Tiếng Anh mất gốc → B2 VSTEP: 80 bài, 4 chặng, nút riêng ở menu chính</li>
                <li>Bài tập bấm, nghe hội thoại, kiểm tra cuối chặng nhận huy hiệu</li>
                <li>Anh văn chuyên ngành 3: giáo trình ôn thi cuối học phần 12 bài</li>
              </ul>
            </li>
            '''
log = log.replace('<ol class="log" reversed>\n            ', '<ol class="log" reversed>\n            ' + entry, 1)
assert log.count('Mới nhất') == 1 and '<b>2.9.7</b>' in log
h = h[:i] + log + h[j:]
open(p, 'w', encoding='utf8').write(h)
print('ok promo 2.9.7;', n[0] + 1, 'mục; APK', mb, 'MB')
