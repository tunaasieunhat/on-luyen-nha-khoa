# Version 2.9.2: môn Cắn khớp học + 4 giáo trình (Giải phẫu răng, Sinh học miệng, TMH thực hành, Da Liễu thực hành) – thông báo + Có gì mới trong 3 file HTML (chạy lại được)
import sys, re
NOTE = 'Bản cập nhật 2.9.2: Thêm môn Cắn khớp học và 4 giáo trình mới: Giải phẫu răng, Sinh học miệng, Tai Mũi Họng thực hành, Da Liễu thực hành.'
LI = '''    <ul class="v1-new">
      <li><b>Môn mới Cắn khớp học:</b> 13 bài lý thuyết có hình, giáo trình PDF, 1.560 câu hỏi 3 mức, 222 thẻ flashcard và slide bài giảng.</li>
      <li><b>Giáo trình Giải phẫu răng:</b> 21 bài (đại cương, từng răng vĩnh viễn, bộ răng sữa, giải phẫu so sánh – tiến hóa – nhân học răng, thực hành vẽ và điêu khắc răng) với 357 hình minh họa.</li>
      <li><b>Giáo trình Sinh học miệng:</b> 7 bài (môi trường miệng, các thành phần tích tụ trên răng, sinh bệnh học mô khoáng hóa và tủy răng, cảm giác xúc giác, nhiệt, vị giác).</li>
      <li><b>Giáo trình thực hành Tai Mũi Họng</b> (10 bài) và <b>Da Liễu</b> (10 bài): cách khám, xử trí, bảng kiểm kỹ năng; đọc trong app hoặc tải PDF.</li>
      <li>Vẫn giữ toàn bộ nội dung trước: Ôn Luyện OSCE 1.600 trạm, tổng cộng 8.440 câu hỏi 3 mức, flashcard 1.800 thẻ.</li>
    </ul>'''
for F in sys.argv[1:]:
    h = open(F, encoding='utf8').read()
    h = re.sub(r'(<span class="beta-txt">)Bản cập nhật [\d.]+:[^<]*(</span>)', lambda x: x.group(1) + NOTE + x.group(2), h)
    i = h.index('    <ul class="v1-new">'); j = h.index('    </ul>', i) + len('    </ul>'); h = h[:i] + LI + h[j:]
    for a, b in [('Version 2.9.1</span>', 'Version 2.9.2</span>'), ('Bản cập nhật 2.9.1', 'Bản cập nhật 2.9.2'), ('Tải app version 2.9.1', 'Tải app version 2.9.2'), ("'2.9.1'", "'2.9.2'"), ('Version 2.9.1', 'Version 2.9.2'), ('2.9.1 đã mở', '2.9.2 đã mở'), ('2.9.1 (Android)', '2.9.2 (Android)'), ('2.9.1</h2>', '2.9.2</h2>')]:
        h = h.replace(a, b)
    open(F, 'w', encoding='utf8').write(h)
    print(F, h.count('2.9.2'), 'chỗ 2.9.2; còn 2.9.1:', [h[m.start()-60:m.start()+20] for m in re.finditer(r"2\.9\.1", h)][:4])
