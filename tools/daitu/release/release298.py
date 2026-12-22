# Version 2.9.8: môn Mô Phôi Răng Miệng + TMH thực hành rà soát + Ôn luyện TMH thực hành – thông báo + Có gì mới trong 3 file HTML (chạy lại được)
import sys, re
NOTE = 'Bản cập nhật 2.9.8: môn mới Mô Phôi Răng Miệng (giáo trình 11 bài, 123 hình đã Việt hoá) và giáo trình TMH thực hành bổ sung theo bài giảng, thêm phần Ôn luyện có biện luận.'
LI = '''    <ul class="v1-new">
      <li><b>Mô Phôi Răng Miệng</b> (môn mới, tab Chuyên ngành): giáo trình 11 bài từ mầm răng, men, ngà, tủy, xê măng đến nha chu, xương ổ răng, niêm mạc miệng và ứng dụng lâm sàng; 123 hình minh hoạ đã Việt hoá.</li>
      <li><b>Tai - Mũi - Họng thực hành</b>: rà soát và bổ sung cả 10 bài theo bài giảng mới (chảy máu mũi, dị vật đường thở – đường ăn, viêm amidan, viêm tai giữa, viêm mũi xoang trẻ em, các hội chứng, kỹ năng hỏi khám).</li>
      <li>Chương mới <b>Ôn luyện TMH thực hành</b>: cách làm tình huống lâm sàng và kiến thức từng bệnh theo 6 mục – lâm sàng, hội chứng liên quan, chẩn đoán sơ bộ, cận lâm sàng, chẩn đoán phân biệt và biện luận, điều trị; có bản PDF để in.</li>
      <li>Vẫn giữ toàn bộ nội dung trước: Tiếng Anh mất gốc → B2 VSTEP, AVCN3 bản ôn thi, Ôn Luyện OSCE 1.600 trạm, 7.940 câu hỏi, 1.800 thẻ flashcard.</li>
    </ul>'''
for F in sys.argv[1:]:
    h = open(F, encoding='utf8').read()
    h = re.sub(r'(<span class="beta-txt">)Bản cập nhật [\d.]+:[^<]*(</span>)', lambda x: x.group(1) + NOTE + x.group(2), h)
    i = h.index('    <ul class="v1-new">'); j = h.index('    </ul>', i) + len('    </ul>'); h = h[:i] + LI + h[j:]
    for a, b in [('Version 2.9.7</span>', 'Version 2.9.8</span>'), ('Bản cập nhật 2.9.7', 'Bản cập nhật 2.9.8'), ('Tải app version 2.9.7', 'Tải app version 2.9.8'), ("'2.9.7'", "'2.9.8'"), ('Version 2.9.7', 'Version 2.9.8'), ('2.9.7 đã mở', '2.9.8 đã mở'), ('2.9.7 (Android)', '2.9.8 (Android)'), ('2.9.7</h2>', '2.9.8</h2>')]:
        h = h.replace(a, b)
    open(F, 'w', encoding='utf8').write(h)
    print(F, h.count('2.9.8'), 'chỗ 2.9.8; còn 2.9.7:', [h[m.start()-60:m.start()+20] for m in re.finditer(r"2\.9\.6", h)][:4])
