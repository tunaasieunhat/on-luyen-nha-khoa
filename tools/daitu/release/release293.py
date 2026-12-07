# Version 2.9.3: tab Chuyên ngành / Chuyên ngành khác + tìm môn, mục Giáo trình đọc trọn bộ trong app (bỏ bài rời), bìa bé răng – thông báo + Có gì mới trong 3 file HTML (chạy lại được)
import sys, re
NOTE = 'Bản cập nhật 2.9.3: Mục Giáo trình mới đọc trọn bộ ngay trong app, chia tab môn chuyên ngành và tìm môn học nhanh.'
LI = '''    <ul class="v1-new">
      <li><b>Mục Giáo trình mới:</b> thay cho bài rời, mỗi môn mở là đọc trọn bộ giáo trình ngay trong app, không cần tải PDF. Có mục lục chạm để nhảy tới bài và nút nổi “Mục lục” để quay lại.</li>
      <li><b>Slide bài giảng và Luyện từ 5 bậc</b> vẫn còn, mở bằng nút ở đầu mỗi bài trong giáo trình.</li>
      <li><b>Chia tab môn học:</b> Chuyên ngành (Vật liệu nha khoa, Bệnh học miệng 2, Cắn khớp học, Giải phẫu răng, Sinh học miệng) và Chuyên ngành khác, kèm <b>ô tìm môn</b> gõ không dấu hoặc viết tắt (vd. “tmh”).</li>
      <li><b>Bìa mới cho 8 giáo trình</b> có bé răng dễ thương. App nhẹ hơn khoảng 50 MB vì bỏ các file PDF từng bài.</li>
      <li>Vẫn giữ toàn bộ nội dung trước: Ôn Luyện OSCE 1.600 trạm, tổng cộng 8.440 câu hỏi 3 mức, flashcard 1.800 thẻ.</li>
    </ul>'''
for F in sys.argv[1:]:
    h = open(F, encoding='utf8').read()
    h = re.sub(r'(<span class="beta-txt">)Bản cập nhật [\d.]+:[^<]*(</span>)', lambda x: x.group(1) + NOTE + x.group(2), h)
    i = h.index('    <ul class="v1-new">'); j = h.index('    </ul>', i) + len('    </ul>'); h = h[:i] + LI + h[j:]
    for a, b in [('Version 2.9.2</span>', 'Version 2.9.3</span>'), ('Bản cập nhật 2.9.2', 'Bản cập nhật 2.9.3'), ('Tải app version 2.9.2', 'Tải app version 2.9.3'), ("'2.9.2'", "'2.9.3'"), ('Version 2.9.2', 'Version 2.9.3'), ('2.9.2 đã mở', '2.9.3 đã mở'), ('2.9.2 (Android)', '2.9.3 (Android)'), ('2.9.2</h2>', '2.9.3</h2>')]:
        h = h.replace(a, b)
    open(F, 'w', encoding='utf8').write(h)
    print(F, h.count('2.9.3'), 'chỗ 2.9.3; còn 2.9.2:', [h[m.start()-60:m.start()+20] for m in re.finditer(r"2\.9\.1", h)][:4])
