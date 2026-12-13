# Việt hoá hình giáo trình (12/2026)

- `ocr.py` + `score.py`: OCR (tesseract) toàn bộ hình, lọc hình còn chữ tiếng Anh → `res.json`.
- `gv.py src out maxw`: vẽ lưới toạ độ gốc để đo vị trí nhãn.
- `pt.py`: spec từng hình PTTH – nhãn `[x0,y0,x1,y1,'chữ',căn,cỡ,nới,màu]`, khoá `fs`, `crop`, `snap`, `paintex`, `inpaint` (xoá chữ bằng inpaint OpenCV, hợp với ảnh chụp/nền loang).
- `python3 run.py pt /home/claude/ptth/crops/ /home/claude/ptth/crops_vi [hình...]` → ảnh Việt hoá.
- PTTH: `crops_final` = `crops` + đè `crops_vi`; `tools/ptth/build.py` và `patch.py` đọc `PTTH_FIG` (mặc định `/home/claude/ptth/crops_final`).
- Cắn khớp học: `ck.py` (46 hình). Ảnh gốc = `tools/ckh/fig/*.webp` đổi sang jpg ở `/home/claude/ckh/src`, phóng to ×2/×3 nếu nhỏ ở `/home/claude/ckh/up` (toạ độ trong ck.py theo ảnh phóng to) → `python3 run.py ck /home/claude/ckh/up/ /home/claude/ckh/vi` → ghi đè `tools/ckh/fig/*.webp` (giữ kích thước hiển thị cũ trong figs.json) → `md2html.py` → `patch.py patch` → `daitu/gt.py html ckh-gt` + `print.js` + `gt.py book ckh-gt` → `patch.py patch`.
- Nhãn có thể xoay: phần tử thứ 10 = góc (độ).
- TMH: `tm.py` (28 hình, ảnh từ `slides/tmh/fig/*.webp`, toạ độ theo khung xem 900px – hàm `V()` chia lại) → ghi đè webp + kích thước trong `tools/tmh-fig/figs.json` → `tmh-fig/patch.py figs` → `daitu/gt.py html|book tmh-gt` (+ `print.js`) → `tmh-fig/patch.py book`.
- Da Liễu (4), Sinh học miệng (4), VLNK (3): `ot.py`. Da Liễu: ghi đè `slides/da-lieu/fig` → `gt.py html|book dl-gt` → cập nhật pages/size/lessons của sách trong theory-data (không đụng ảnh bìa). VLNK: hình chỉ nằm trong slide bài giảng, chỉ thay webp. SHM: ghi đè `/home/claude/shm/fig/*.jpg` (bản gốc ở `fig_orig/`) → `tools/shm/build.py` → chép PDF + webp (900px, q72) + size sách.
- Banner hình tủy sống (SHM l6) vẽ tay lại bằng đoạn PIL riêng (inpaint không xoá sạch chữ trắng trên nền đỏ).
