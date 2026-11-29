# Version 2.8.0: thông báo cập nhật + Có gì mới trong 3 file HTML (chạy lại được)
import sys, re
NOTE = 'Bản cập nhật 2.8.0: Môn Anh văn chuyên ngành 3 mới (giáo trình 11 bài, 734 câu hỏi, Luyện từ 5 bậc); sắp có Ôn Luyện OSCE.'
LI = '''    <ul class="v1-new">
      <li><b>Môn Anh văn chuyên ngành 3 mới:</b> 173 từ vựng nghiên cứu và chuyên khoa trong 10 bài, kèm bài <b>Bắt đầu từ đây</b>; mỗi từ có loa đọc, mẹo nhớ, ví dụ lấy từ bài báo của lớp, định nghĩa dịch từng cụm.</li>
      <li><b>Đọc bài báo quốc tế:</b> cấu trúc IMRaD, các loại bài báo, đoạn trích để luyện đọc hiểu và mục <b>sửa lỗi hay gặp trong slide</b>.</li>
      <li><b>734 câu hỏi AVCN3</b> đủ 3 mức Cơ bản, Vận dụng, Nâng cao; <b>Luyện từ 5 bậc</b> cho từng bài; tải PDF từng bài, <b>giáo trình trọn bộ</b> và bảng từ tóm tắt.</li>
      <li><b>Ôn Luyện OSCE</b> đã có mặt ở menu chính, <b>sắp ra mắt</b>.</li>
    </ul>'''
for F in sys.argv[1:]:
    h = open(F, encoding='utf8').read()
    h = re.sub(r'(<span class="beta-txt">)Bản cập nhật [\d.]+:[^<]*(</span>)', lambda x: x.group(1) + NOTE + x.group(2), h)
    i = h.index('    <ul class="v1-new">'); j = h.index('    </ul>', i) + len('    </ul>'); h = h[:i] + LI + h[j:]
    for a, b in [('Version 2.7.0</span>', 'Version 2.8.0</span>'), ('Bản cập nhật 2.7.0', 'Bản cập nhật 2.8.0'), ('Tải app version 2.7.0', 'Tải app version 2.8.0'), ("'2.7.0'", "'2.8.0'")]:
        h = h.replace(a, b)
    open(F, 'w', encoding='utf8').write(h)
    print(F, h.count('2.8.0'), 'chỗ 2.8.0; còn 2.7.0:', len(re.findall(r"2\.7\.0", h)))
