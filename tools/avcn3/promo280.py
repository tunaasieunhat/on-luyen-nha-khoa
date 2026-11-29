# Trang giới thiệu: cập nhật lên 2.8.0 – python3 -I promo280.py <index.html> <MB>
import re, sys
p, mb = sys.argv[1], sys.argv[2]
h = open(p, encoding='utf8').read()
def rep(a, b, n=1):
    global h
    assert h.count(a) == n, (a[:70], h.count(a)); h = h.replace(a, b)
rep('5 môn, 5.500 câu trắc nghiệm 3 mức độ, Phòng Thi bấm giờ, 67 bài tóm tắt', '6 môn, 6.234 câu trắc nghiệm 3 mức độ, Phòng Thi bấm giờ, 78 bài tóm tắt')
rep('5 môn, 5.500 câu, Phòng Thi', '6 môn, 6.234 câu, Phòng Thi')
rep('<p class="lede">5 môn, 5.500 câu, học cả khi mất mạng.</p>', '<p class="lede">6 môn, 6.234 câu, học cả khi mất mạng.</p>')
rep('<p class="one">67 bài tóm tắt, đọc ngay trong app hoặc tải về PDF.</p>', '<p class="one">78 bài tóm tắt, đọc ngay trong app hoặc tải về PDF.</p>')
rep('<li style="--i:0">Mới: môn Da Liễu 11 bài, 77 hình minh hoạ</li>', '<li style="--i:0">Mới: Anh văn chuyên ngành 3 (đọc bài báo quốc tế) và Da Liễu</li>')
rep('<h2>5 môn, 5.500 câu</h2>', '<h2>6 môn, 6.234 câu</h2>')
rep('''<td class="tot">900</td></tr>''', '''<td class="tot">900</td></tr>
          <tr style="--i:2"><td><b>Anh văn chuyên ngành 3</b><small>10 bài</small></td><td>346</td><td>346</td><td>42</td><td class="tot">734</td></tr>''')
rep('<tr style="--i:2"><td><b>Nhi khoa</b>', '<tr style="--i:3"><td><b>Nhi khoa</b>')
rep('<tr style="--i:3"><td><b>Mắt</b>', '<tr style="--i:4"><td><b>Mắt</b>')
rep('<tr style="--i:4"><td><b>Tai - Mũi - Họng</b>', '<tr style="--i:5"><td><b>Tai - Mũi - Họng</b>')
rep('<tfoot><tr><td>46 bài</td><td data-count="2750">2.750</td><td data-count="1375">1.375</td><td data-count="1375">1.375</td><td data-count="5500">5.500</td></tr></tfoot>',
    '<tfoot><tr><td>56 bài</td><td data-count="3096">3.096</td><td data-count="1721">1.721</td><td data-count="1417">1.417</td><td data-count="6234">6.234</td></tr></tfoot>')
rep('<p class="ver">Bản <b>2.7.0</b>, ra ngày 27/11/2026.', '<p class="ver">Bản <b>2.8.0</b>, ra ngày 29/11/2026.')
rep('<small>Version 2.7.0</small>', '<small>Version 2.8.0</small>')
h = re.sub(r'<small>File APK, \d+ MB</small>', f'<small>File APK, {mb} MB</small>', h)
rep('<span class="new">Mới nhất</span>', '')
i = h.index('<ol class="log" reversed>'); j = h.index('</ol>', i)
log = h[i:j]; n = [0]
def renum(m):
    n[0] += 1; return f'<li style="--i:{n[0]}">'
log = re.sub(r'<li style="--i:\d+">', renum, log)
entry = '''<li style="--i:0">
              <div class="when"><b>2.8.0</b><time datetime="2026-11-29">29/11/2026</time><span class="new">Mới nhất</span></div>
              <ul>
                <li>Môn Anh văn chuyên ngành 3 mới: giáo trình 11 bài, 734 câu hỏi</li>
                <li>Luyện từ 5 bậc, đọc hiểu bài báo quốc tế</li>
                <li>Ôn Luyện OSCE sắp ra mắt</li>
              </ul>
            </li>
            '''
log = log.replace('<ol class="log" reversed>\n            ', '<ol class="log" reversed>\n            ' + entry, 1)
assert log.count('Mới nhất') == 1 and '<b>2.8.0</b>' in log
h = h[:i] + log + h[j:]
open(p, 'w', encoding='utf8').write(h)
print('ok promo 2.8.0; APK', mb, 'MB')
