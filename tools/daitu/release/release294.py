# Version 2.9.4: giáo trình Mô Phỏng Nha Khoa (13 bài) – thông báo + Có gì mới trong 3 file HTML (chạy lại được)
import sys, re
NOTE = 'Bản cập nhật 2.9.4: Thêm giáo trình Mô Phỏng Nha Khoa – 13 bài khám bệnh vùng miệng, có bài vẽ và ghi sơ đồ răng.'
LI = '''    <ul class="v1-new">
      <li><b>Giáo trình mới: Mô Phỏng Nha Khoa</b> (tab Chuyên ngành) – 13 bài theo khung tài liệu mô phỏng khám bệnh vùng miệng: nguyên tắc khám, khám bệnh nhân mô phỏng, hạch cổ, môi – má – hành lang, khẩu cái, lưỡi, sàn miệng, mô nha chu, răng, thử nghiệm gõ – điện, tầm soát ung thư hốc miệng, ghi phiếu khám.</li>
      <li><b>Bài 13. Vẽ và ghi sơ đồ răng:</b> nhận biết răng, đọc tên răng (R16, R55…), bộ ký hiệu X, /, √, chấm sâu, O, vật liệu A – Co – GIC – Eu, kèm bài luyện tập có đáp án.</li>
      <li>Hơn 25 hình minh họa tự vẽ, đối chiếu thuật ngữ Anh – Việt trong bản PDF.</li>
      <li>Vẫn giữ toàn bộ nội dung trước: Ôn Luyện OSCE 1.600 trạm, tổng cộng 8.440 câu hỏi 3 mức, flashcard 1.800 thẻ.</li>
    </ul>'''
for F in sys.argv[1:]:
    h = open(F, encoding='utf8').read()
    h = re.sub(r'(<span class="beta-txt">)Bản cập nhật [\d.]+:[^<]*(</span>)', lambda x: x.group(1) + NOTE + x.group(2), h)
    i = h.index('    <ul class="v1-new">'); j = h.index('    </ul>', i) + len('    </ul>'); h = h[:i] + LI + h[j:]
    for a, b in [('Version 2.9.3</span>', 'Version 2.9.4</span>'), ('Bản cập nhật 2.9.3', 'Bản cập nhật 2.9.4'), ('Tải app version 2.9.3', 'Tải app version 2.9.4'), ("'2.9.3'", "'2.9.4'"), ('Version 2.9.3', 'Version 2.9.4'), ('2.9.3 đã mở', '2.9.4 đã mở'), ('2.9.3 (Android)', '2.9.4 (Android)'), ('2.9.3</h2>', '2.9.4</h2>')]:
        h = h.replace(a, b)
    open(F, 'w', encoding='utf8').write(h)
    print(F, h.count('2.9.4'), 'chỗ 2.9.4; còn 2.9.3:', [h[m.start()-60:m.start()+20] for m in re.finditer(r"2\.9\.3", h)][:4])
