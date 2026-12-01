# Version 2.9.0 (đại tu): thông báo cập nhật + Có gì mới trong 3 file HTML (chạy lại được)
import sys, re
NOTE = 'Bản cập nhật 2.9.0: Đại tu toàn bộ môn; mở Ôn Luyện OSCE (1.600 trạm) và môn Bệnh học miệng – Hàm mặt 2.'
LI = '''    <ul class="v1-new">
      <li><b>Ôn Luyện OSCE đã mở:</b> 1.600 trạm lâm sàng cho <b>Bệnh học miệng – Hàm mặt 2</b> (100 trạm/bài, có hình sang thương) và <b>Tai – Mũi – Họng</b> (50 trạm/bài): bệnh học, sang thương, toa thuốc; chế độ Luyện tập hoặc Thi trạm 60 giây.</li>
      <li><b>Môn mới Bệnh học miệng – Hàm mặt 2:</b> 13 bài, giáo trình có hình minh họa, bài giảng, câu hỏi, flashcard.</li>
      <li><b>Đại tu mọi môn:</b> ngân hàng 6.880 câu chia 3 mức <b>Hiểu – Vận dụng – Vận dụng cao</b> (50/30/20), đề thi theo cùng tỉ lệ; giáo trình thống nhất (mục lục kèm nguồn biên soạn).</li>
      <li><b>Flashcard mở lại:</b> 1.578 thẻ định nghĩa, thuật ngữ dễ nhầm và ý quan trọng, lọc theo từng bài; thêm bài giảng cho 53 bài chưa có slide.</li>
    </ul>'''
for F in sys.argv[1:]:
    h = open(F, encoding='utf8').read()
    h = re.sub(r'(<span class="beta-txt">)Bản cập nhật [\d.]+:[^<]*(</span>)', lambda x: x.group(1) + NOTE + x.group(2), h)
    i = h.index('    <ul class="v1-new">'); j = h.index('    </ul>', i) + len('    </ul>'); h = h[:i] + LI + h[j:]
    for a, b in [('Version 2.8.0</span>', 'Version 2.9.0</span>'), ('Bản cập nhật 2.8.0', 'Bản cập nhật 2.9.0'), ('Tải app version 2.8.0', 'Tải app version 2.9.0'), ("'2.8.0'", "'2.9.0'"), ('Version 2.8.0', 'Version 2.9.0'), ('2.8.0 đã mở', '2.9.0 đã mở'), ('2.8.0 (Android)', '2.9.0 (Android)'), ('2.8.0</h2>', '2.9.0</h2>')]:
        h = h.replace(a, b)
    open(F, 'w', encoding='utf8').write(h)
    print(F, h.count('2.9.0'), 'chỗ 2.9.0; còn 2.8.0:', len(re.findall(r"2\.8\.0", h)))
