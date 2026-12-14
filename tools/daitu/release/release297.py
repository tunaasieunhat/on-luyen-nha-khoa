# Version 2.9.7: giáo trình Tiếng Anh mất gốc → B2 (mục riêng ở menu chính) + AVCN3 bản ôn thi cuối học phần – thông báo + Có gì mới trong 3 file HTML (chạy lại được)
import sys, re
NOTE = 'Bản cập nhật 2.9.7: giáo trình Tiếng Anh mất gốc → B2 VSTEP (80 bài, mục riêng ở menu chính) và giáo trình AVCN3 bản ôn thi cuối học phần.'
LI = '''    <ul class="v1-new">
      <li><b>Tiếng Anh mất gốc → B2 VSTEP</b> (nút mới ở menu chính): 80 bài, 4 chặng Lấy gốc → A1–A2 → B1 → B2, theo câu chuyện của Minh, Emma, Linh và Jack.</li>
      <li>Khoảng 850 câu bài tập bấm là biết đúng sai ngay, nút 🔊 nghe hội thoại, bài nghe, từ vựng (có chế độ nghe chậm), hình minh hoạ và chân dung nhân vật.</li>
      <li>Kiểm tra cuối mỗi chặng: đạt từ 70% nhận huy hiệu; thanh tiến độ "Hành trình của bạn" lưu trên máy.</li>
      <li><b>Anh văn chuyên ngành 3 – bản ôn thi cuối học phần:</b> 12 bài ôn tập kiến thức bám bộ 500 câu ôn tập của lớp, có bảng trọng tâm, bẫy hay gặp và tự kiểm tra nhanh; thay giáo trình cũ.</li>
      <li>AVCN3 không còn ngân hàng câu hỏi trắc nghiệm (chỉ còn giáo trình ôn thi, bảng từ, Luyện từ 5 bậc, slide).</li>
      <li>Vẫn giữ toàn bộ nội dung trước: Việt hoá hình minh hoạ của 2.9.6, Ôn Luyện OSCE 1.600 trạm, 7.940 câu hỏi, 1.800 thẻ flashcard.</li>
    </ul>'''
for F in sys.argv[1:]:
    h = open(F, encoding='utf8').read()
    h = re.sub(r'(<span class="beta-txt">)Bản cập nhật [\d.]+:[^<]*(</span>)', lambda x: x.group(1) + NOTE + x.group(2), h)
    i = h.index('    <ul class="v1-new">'); j = h.index('    </ul>', i) + len('    </ul>'); h = h[:i] + LI + h[j:]
    for a, b in [('Version 2.9.6</span>', 'Version 2.9.7</span>'), ('Bản cập nhật 2.9.6', 'Bản cập nhật 2.9.7'), ('Tải app version 2.9.6', 'Tải app version 2.9.7'), ("'2.9.6'", "'2.9.7'"), ('Version 2.9.6', 'Version 2.9.7'), ('2.9.6 đã mở', '2.9.7 đã mở'), ('2.9.6 (Android)', '2.9.7 (Android)'), ('2.9.6</h2>', '2.9.7</h2>')]:
        h = h.replace(a, b)
    open(F, 'w', encoding='utf8').write(h)
    print(F, h.count('2.9.7'), 'chỗ 2.9.7; còn 2.9.6:', [h[m.start()-60:m.start()+20] for m in re.finditer(r"2\.9\.6", h)][:4])
