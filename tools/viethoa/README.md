# Việt hoá hình giáo trình (12/2026)

- `ocr.py` + `score.py`: OCR (tesseract) toàn bộ hình, lọc hình còn chữ tiếng Anh → `res.json`.
- `gv.py src out maxw`: vẽ lưới toạ độ gốc để đo vị trí nhãn.
- `pt.py`: spec từng hình PTTH – nhãn `[x0,y0,x1,y1,'chữ',căn,cỡ,nới,màu]`, khoá `fs`, `crop`, `snap`, `paintex`, `inpaint` (xoá chữ bằng inpaint OpenCV, hợp với ảnh chụp/nền loang).
- `python3 run.py pt /home/claude/ptth/crops/ /home/claude/ptth/crops_vi [hình...]` → ảnh Việt hoá.
- PTTH: `crops_final` = `crops` + đè `crops_vi`; `tools/ptth/build.py` và `patch.py` đọc `PTTH_FIG` (mặc định `/home/claude/ptth/crops_final`).
