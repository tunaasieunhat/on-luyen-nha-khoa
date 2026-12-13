# Version 2.9.6: Việt hoá hình minh hoạ giáo trình – thông báo + Có gì mới trong 3 file HTML (chạy lại được)
import sys, re
NOTE = 'Bản cập nhật 2.9.6: Việt hoá 135 hình minh hoạ trong 7 giáo trình (Phẫu thuật thực hành RHM, Cắn khớp học, Tai Mũi Họng, Da Liễu, Sinh học miệng, VLNK, Giải phẫu răng).'
LI = '''    <ul class="v1-new">
      <li><b>Việt hoá hình minh hoạ giáo trình:</b> 135 hình còn chữ tiếng Anh đã được viết lại bằng tiếng Việt ngay trên hình, giữ đúng vị trí nhãn.</li>
      <li>Phẫu thuật thực hành RHM (49 hình): giải phẫu tầng mặt, cơ – thần kinh – mạch máu, đường rạch, khe hở môi – vòm.</li>
      <li>Cắn khớp học (46 hình): xương, cơ nhai, khớp thái dương hàm, vận động hàm dưới, sinh lý thần kinh – cơ, giá khớp; nhãn nhỏ được phóng to rõ hơn.</li>
      <li>Tai Mũi Họng (28 hình), Da Liễu (4), Sinh học miệng (4), Vật liệu nha khoa (3), Giải phẫu răng (1).</li>
      <li>Bỏ chú thích "Figure…" tiếng Anh trong hình; chú thích tiếng Việt dưới hình đã đủ ý.</li>
      <li>Vẫn giữ toàn bộ nội dung trước: 3 giáo trình mới của 2.9.5, Ôn Luyện OSCE 1.600 trạm, 8.440 câu hỏi, 1.800 thẻ flashcard.</li>
    </ul>'''
for F in sys.argv[1:]:
    h = open(F, encoding='utf8').read()
    h = re.sub(r'(<span class="beta-txt">)Bản cập nhật [\d.]+:[^<]*(</span>)', lambda x: x.group(1) + NOTE + x.group(2), h)
    i = h.index('    <ul class="v1-new">'); j = h.index('    </ul>', i) + len('    </ul>'); h = h[:i] + LI + h[j:]
    for a, b in [('Version 2.9.5</span>', 'Version 2.9.6</span>'), ('Bản cập nhật 2.9.5', 'Bản cập nhật 2.9.6'), ('Tải app version 2.9.5', 'Tải app version 2.9.6'), ("'2.9.5'", "'2.9.6'"), ('Version 2.9.5', 'Version 2.9.6'), ('2.9.5 đã mở', '2.9.6 đã mở'), ('2.9.5 (Android)', '2.9.6 (Android)'), ('2.9.5</h2>', '2.9.6</h2>')]:
        h = h.replace(a, b)
    open(F, 'w', encoding='utf8').write(h)
    print(F, h.count('2.9.6'), 'chỗ 2.9.6; còn 2.9.5:', [h[m.start()-60:m.start()+20] for m in re.finditer(r"2\.9\.5", h)][:4])
