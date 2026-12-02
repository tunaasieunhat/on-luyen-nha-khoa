# Version 2.9.1: Nhi khoa thực hành (giáo trình) + 76 hình giáo trình Tai Mũi Họng – thông báo + Có gì mới trong 3 file HTML (chạy lại được)
import sys, re
NOTE = 'Bản cập nhật 2.9.1: Thêm giáo trình Nhi khoa thực hành; giáo trình Tai Mũi Họng có 76 hình minh họa.'
LI = '''    <ul class="v1-new">
      <li><b>Giáo trình mới Nhi khoa thực hành:</b> 6 bài (Viêm phổi – Suy hô hấp, Tiêu chảy cấp, Lỵ, Thiếu máu thiếu sắt – Thalassemia, Xuất huyết giảm tiểu cầu, Hemophilia): hỏi bệnh, khám, xử trí có liều thuốc, ca lâm sàng mẫu và bảng kiểm kỹ năng; đọc trong app hoặc tải PDF.</li>
      <li><b>Giáo trình Tai Mũi Họng có hình:</b> thêm 76 hình minh họa từ bài giảng (giải phẫu, nội soi, X-quang/CT, thủ thuật) vào 6 bài và bản PDF.</li>
      <li>Vẫn giữ toàn bộ nội dung bản 2.9.0: Ôn Luyện OSCE 1.600 trạm, 6.880 câu hỏi 3 mức, flashcard 1.578 thẻ.</li>
    </ul>'''
for F in sys.argv[1:]:
    h = open(F, encoding='utf8').read()
    h = re.sub(r'(<span class="beta-txt">)Bản cập nhật [\d.]+:[^<]*(</span>)', lambda x: x.group(1) + NOTE + x.group(2), h)
    i = h.index('    <ul class="v1-new">'); j = h.index('    </ul>', i) + len('    </ul>'); h = h[:i] + LI + h[j:]
    for a, b in [('Version 2.9.0</span>', 'Version 2.9.1</span>'), ('Bản cập nhật 2.9.0', 'Bản cập nhật 2.9.1'), ('Tải app version 2.9.0', 'Tải app version 2.9.1'), ("'2.9.0'", "'2.9.1'"), ('Version 2.9.0', 'Version 2.9.1'), ('2.9.0 đã mở', '2.9.1 đã mở'), ('2.9.0 (Android)', '2.9.1 (Android)'), ('2.9.0</h2>', '2.9.1</h2>')]:
        h = h.replace(a, b)
    open(F, 'w', encoding='utf8').write(h)
    print(F, h.count('2.9.1'), 'chỗ 2.9.1; còn 2.9.0:', [h[m.start()-60:m.start()+20] for m in re.finditer(r"2\.9\.0", h)][:4])
