# AVCN3 – Anh văn chuyên ngành 3 (Research in Dentistry)

Làm trên nhánh `avcn3` (29/11/2026). Nguồn: bài giảng "Research in Dentistry" và 5 bài báo lớp đã dịch (file gốc có tên, MSSV sinh viên nên **không** đưa vào repo).

**Dữ liệu**
- `w1.txt`–`w4.txt`: 173 thẻ từ, 10 bài. Cú pháp: `# B<n> | Tên EN – Tên VI | giới thiệu`, `@từ | /IPA/ | ĐỌC-gần | nghĩa | POS | nguồn` (L = bài giảng, N1–N5 = bài báo), `+` mẹo nhớ, `= ví dụ => dịch`, `~ cụm EN = cụm VI | …` (định nghĩa), `! keyword`.
- `extra.py`: nguồn bài báo, từ dễ nhầm, mẹo, đoạn đọc hiểu (trích nguyên văn), lỗi trong slide của lớp, câu hỏi Nâng cao viết tay.

**Dựng**: `sh make.sh` (cần playwright trong `$PW`, mặc định `/home/claude/work261`) →
- `build.py` → `out/lessons.json` (Bài 0 + Bài 1–10), `vt.json` (Luyện từ 5 bậc, `u = 300 + bài`), `questions.json` (734 câu: nghĩa, nghĩa→từ, định nghĩa→từ `vd`, điền câu `vd`, `nc` viết tay), `flashcards.json` (173 thẻ, Flashcard vẫn khoá).
- `pdf.py` + `../v261-avcn2/print261.js` → `out/pdf/AVCN3-Bai-*.pdf`, `AVCN3-Bang-tu-tom-tat.pdf`, `GiaoTrinh-Anh-van-chuyen-nganh-3.pdf` (bìa `cover/cover.html`; font Baloo 2, Be Vietnam Pro tải từ Google Fonts đặt cạnh, không commit).

**Vá app**: `python3 -I patch.py <file.html>` cho 3 file HTML (chạy lại được): môn AVCN3 trong `fixed-data` (sau AVCN2), bài + sách + bảng từ trong `theory-data`, `TH_EXTRA.AVCN3` (Bài 0), từ vào `VT_WORDS` và `vtUnitOf`/`vtPool`/`vtLabel` phân biệt AVCN2 (u < 300) với AVCN3, khối `@@A3-CSS`, nút **Ôn Luyện OSCE – SẮP RA MẮT** (`@@OSCE-MENU`, bấm hiện thông báo). Chép `out/pdf/*.pdf` vào `pdf/`. Kiểm thử: `tools/tests/ta3.js`.
