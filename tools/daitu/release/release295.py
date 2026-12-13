# Version 2.9.5: 3 giáo trình mới (Phẫu thuật thực hành RHM, Dược lý, Tin học cơ bản) + ảnh thật MPNK + viết lại Nhi/TMH thực hành – thông báo + Có gì mới trong 3 file HTML (chạy lại được)
import sys, re
NOTE = 'Bản cập nhật 2.9.5: Thêm giáo trình Phẫu thuật thực hành RHM, Dược lý, Tin học cơ bản; Mô Phỏng Nha Khoa có 55 ảnh khám thực tế.'
LI = '''    <ul class="v1-new">
      <li><b>Giáo trình mới: Phẫu thuật thực hành Răng Hàm Mặt</b> (tab Chuyên ngành) – 6 bài: giới thiệu chuyên ngành, giải phẫu tầng mặt giữa và tầng mặt dưới, vô trùng – khử khuẩn – dụng cụ, đường vào phẫu thuật, kỹ thuật phẫu thuật cơ bản; gần 200 hình từ bài giảng.</li>
      <li><b>Giáo trình mới: Dược lý</b> (tab Chuyên ngành khác) – 40 bài theo Dược lý học, thêm 4 bài ứng dụng Răng Hàm Mặt: thuốc tê và cách tính liều, kê đơn giảm đau – kháng sinh, dùng thuốc cho người bệnh đặc biệt, cấp cứu tại phòng nha.</li>
      <li><b>Giáo trình mới: Ôn thi chứng chỉ Tin học cơ bản</b> (tab Chuyên ngành khác) – 26 bài lý thuyết và giải đề thực hành Word, Excel, PowerPoint, hình chụp thật từng thao tác.</li>
      <li><b>Mô Phỏng Nha Khoa</b> thêm 55 ảnh khám thực tế (nguồn mở, ghi nguồn dưới ảnh): khám môi, má, lưỡi, sàn miệng, khẩu cái, lợi, răng, khớp cắn, tổn thương tiền ung thư.</li>
      <li>Viết lại Nhi khoa thực hành và Tai Mũi Họng thực hành theo hướng bệnh học; thêm slide cho 6 giáo trình thực hành.</li>
      <li>Vẫn giữ toàn bộ nội dung trước: Ôn Luyện OSCE 1.600 trạm, tổng cộng 8.440 câu hỏi 3 mức, flashcard 1.800 thẻ.</li>
    </ul>'''
for F in sys.argv[1:]:
    h = open(F, encoding='utf8').read()
    h = re.sub(r'(<span class="beta-txt">)Bản cập nhật [\d.]+:[^<]*(</span>)', lambda x: x.group(1) + NOTE + x.group(2), h)
    i = h.index('    <ul class="v1-new">'); j = h.index('    </ul>', i) + len('    </ul>'); h = h[:i] + LI + h[j:]
    for a, b in [('Version 2.9.4</span>', 'Version 2.9.5</span>'), ('Bản cập nhật 2.9.4', 'Bản cập nhật 2.9.5'), ('Tải app version 2.9.4', 'Tải app version 2.9.5'), ("'2.9.4'", "'2.9.5'"), ('Version 2.9.4', 'Version 2.9.5'), ('2.9.4 đã mở', '2.9.5 đã mở'), ('2.9.4 (Android)', '2.9.5 (Android)'), ('2.9.4</h2>', '2.9.5</h2>')]:
        h = h.replace(a, b)
    open(F, 'w', encoding='utf8').write(h)
    print(F, h.count('2.9.5'), 'chỗ 2.9.5; còn 2.9.4:', [h[m.start()-60:m.start()+20] for m in re.finditer(r"2\.9\.4", h)][:4])
