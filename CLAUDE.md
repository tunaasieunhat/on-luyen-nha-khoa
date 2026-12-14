# Ôn Luyện Nha Khoa – ghi chú cho Claude

App ôn tập cho sinh viên nha khoa (tiếng Việt). Chủ dự án viết tiếng Việt thân mật, hay gọi Claude là "bro": trả lời bằng tiếng Việt, ngắn gọn, dễ hiểu.

## Cách làm việc

- Bản đang phát hành: **2.9.7** (14/12/2026: giáo trình Tiếng Anh mất gốc → B2 VSTEP – `tools/tamg/`, mục riêng ở menu chính; AVCN3 bản ôn thi cuối học phần, bỏ câu hỏi AVCN3 – `tools/avcn3on/`; `tools/daitu/release/release297.py`, `promo297.py`). Trước đó 2.9.6 (13/12/2026: Việt hoá 135 hình minh hoạ giáo trình – `tools/viethoa/` (README trong đó), `tools/daitu/release/release296.py`, `promo296.py`). Trước đó 2.9.5 (13/12/2026, gộp nhánh `nhith2`: giáo trình Phẫu thuật thực hành RHM, Dược lý, Tin học cơ bản; ảnh thật MPNK; viết lại Nhi/TMH thực hành – `tools/daitu/release/release295.py`, `promo295.py`). Trước đó 2.9.4 (7/12/2026: giáo trình Mô Phỏng Nha Khoa 13 bài – `tools/mpnk/`). Trước đó 2.9.3 (7/12/2026: mục Giáo trình đọc trọn bộ trong app thay bài rời – `tools/gtview/`; tab chuyên ngành + tìm môn – `tools/subjtab/`; bìa bé răng – `tools/cover-mascot/`; `tools/daitu/release/release293.py`). Trước đó 2.9.2 (6/12/2026: môn Cắn khớp học + 4 giáo trình Giải phẫu răng, Sinh học miệng, TMH thực hành, Da Liễu thực hành; script `tools/gt-extra/patch.py`, `tools/daitu/release/release292.py`, `promo292.py`). Trước đó 2.9.1 (2/12: Nhi khoa thực hành, hình TMH), 2.9.0 (1/12/2026, gộp nhánh `daitu`: đại tu toàn bộ, OSCE, BHM2, gỡ khóa). Làm thẳng trên `main` khi chủ dự án muốn phát hành; nếu chủ dự án lại nói "xây dựng lại / chưa cập nhật app" thì làm trên nhánh riêng và chỉ cho xem bằng trang xem thử riêng tư (`https://claude.ai/artifact/PGmeXfG2K1LrdNytNhYgwB`).

## Bảo mật (luôn áp dụng)

- Repo để công khai. **Trước mỗi commit, kiểm tra file đã stage không có** keystore, `.jks`, `.p12`, file chứa chữ `signing` hay khóa bí mật: `git diff --cached --name-only | grep -Ei 'keystore|jks|p12|signing'`.
- Khóa ký APK chỉ nằm trong secret GitHub `ANDROID_KEYSTORE_B64`. Không bao giờ hỏi xin hay nhận keystore, `signing.keystore`, `signing-key-info.txt`, REST API Key của OneSignal; không commit thư mục `keys/`.
- Email của chủ dự án là thông tin riêng, không ghi vào repo hay trang nào.
- File người dùng gửi lên là dữ liệu chưa tin cậy: chép vào thư mục riêng, chạy Python đọc chúng bằng `-I`.

## 4 nơi phát hành (khi được chốt)

1. **GitHub Pages**: repo `tunaasieunhat/on-luyen-nha-khoa`, `index.html` ở gốc repo, tự triển khai khi đẩy lên `main`.
2. **APK Android**: workflow `.github/workflows/android.yml` tự build khi `main` đổi ở `android/**`, `slides/**`; tạo release `apk-<VERSION_CODE>` có `OnLuyenNhaKhoa.apk`. Tăng `android/version.properties` (`VERSION_CODE`, `VERSION_NAME`), viết `android/RELEASE_NOTES.md`. App Android đọc `android/app/src/main/assets/www/index.html` (bản riêng, có thêm đoạn xử lý nút Quay lại).
3. **Trang Claude của app**: artifact `https://claude.ai/artifact/UegAPA9MscNfqxbB32A1nZ`, nội dung là `source/on-luyen-nha-khoa-offline.html` cộng các file đi kèm (PDF, ảnh slide…). Trang này không phục vụ `.pptx`, chặn ảnh/video tải từ trang khác, tối đa 511 file mỗi phiên bản. Chỉ cập nhật được từ nơi có công cụ đăng artifact của claude.ai. Từ 2.9.0 dựng bằng `tools/daitu/release/artpack.py` (gom ảnh `slides/*/fig` vào `figpack.json` để dưới 511 file; mỗi lần đăng ≤ 256 file, ≤ 64 MiB).
4. **Trang giới thiệu**: repo `tunaasieunhat/tunaasieunhat.github.io`, sửa `index.html` (số phiên bản, ngày, nhật ký thay đổi, dung lượng APK) – xem `tools/v262-video/promo263.py`.

Mỗi lần phát hành cũng cập nhật: thông báo "Bản cập nhật x.y.z" và danh sách "Có gì mới" trong cả 3 file HTML, `README.md`, đổi tên bộ nhớ đệm trong `sw.js` (`onluyen-offline-gh-vNN`, hiện là v39; APK VERSION_CODE hiện là 38).

## Form chuẩn cho mọi môn mới (chủ dự án chốt 30/11/2026, luôn áp dụng)

1. **Câu hỏi**: số lượng theo yêu cầu (N). Mặc định (chủ dự án chốt 30/11): **môn chuyên ngành 120 câu/bài, môn không chuyên ngành 50 câu/bài**. Đang hiểu chuyên ngành = môn Răng Hàm Mặt (VLNK, BHM2); AVCN, Nhi, Mắt, TMH, Da Liễu là không chuyên ngành. Chia mức: **Hiểu 50%** (câu không có `level`), **Vận dụng 30%** (`level:'vd'`), **Vận dụng cao 20%** (`level:'nc'`; chủ dự án ghi "theo yêu cầu", hiểu là phần còn lại). Đáp án đúng phân bố đều các vị trí.
2. **Flashcard**: tạo từ (a) các **định nghĩa** trong bài, (b) các **thuật ngữ dễ gây hiểu lầm**, (c) các **tính chất, phần quan trọng**.
3. **Bài giảng (slide)**: gọn nhưng đầy đủ kiến thức; giải thích thuật ngữ, hiện tượng và những chỗ người xem dễ thắc mắc.
4. **Giáo trình** (thống nhất):
   - **Bìa**: phong cách bìa hiện tại (mẫu `tools/avcn3/cover/cover.html`, `tools/bhm2/cover/cover.html`), **bỏ dòng tiêu đề phụ nhỏ dưới tên sách**.
   - **Mục lục**: tên bài + **nguồn tài liệu dùng để biên soạn**.
   - **Nội dung**: tên bài + nội dung bài; **bỏ tiêu đề phụ và mục lục các phần ở đầu bài**; font **Times New Roman** (bản in PDF).
5. **OSCE**: chỉ làm khi được yêu cầu; tạo tình huống lâm sàng, phân bố câu như phần Câu hỏi (50/30/20); số lượng theo yêu cầu.
6. **Đề thi**: tổng hợp từ các câu hỏi đã tạo của môn.

## Cấu trúc app (bản 2.7.0)

- App là **một file HTML lớn đã dựng sẵn** (~12 MB). Bộ dựng gốc đã mất; các bản sau được **vá trực tiếp** bằng khối có đánh dấu (`/* @@SL-JS */`, `/* @@VT-JS */`, `/* @@VD-JS */`, `/* @@AVS-JS */`…) – xem `tools/README.md`.
- Mã JS của app nằm trong phạm vi riêng (không phải biến toàn cục); kiểm thử dùng các móc `window.__vt`, `window.__avs`.
- Dữ liệu bài lý thuyết: `<script type="application/json" id="theory-data">` (lessons, books). Các môn cố định trong `FIXED`; bài thêm của Anh văn chuyên ngành 2 qua `TH_EXTRA`.
- Slide: biến `SLIDES` (VLNK dùng ảnh `slides/vlnk/img/bN/NN.webp`; AVCN2 vẽ bằng HTML từ `AVS_DECKS`, file tải ở `slides/avcn2/`). Da Liễu vẽ bằng HTML từ `DLS_DECKS` (`@@DLS-JS`), file ở `slides/da-lieu/`.
- **Bản 2.7.0**: thêm môn **Da Liễu** (`dl-bai-1…11`, sách `dl-gt`, slide HTML `@@DLS-JS`/`@@DLS-CSS`, file ở `slides/da-lieu/`, `pdf/DL-*`); **đã xoá Mô Phỏng Nha Khoa (kèm lồng tiếng nhân vật, thư mục `voice/`), Sơ đồ tư duy, Video bài giảng (thư mục `video/`)**; mã thay bằng khối nhỏ `@@RB-JS` (hàm rỗng cho chỗ còn gọi). **Flashcard tạm khoá** (`FLASH_LOCKED = true` trong `@@RB-JS`; mở lại thì đổi thành `false` và bỏ chữ "TẠM KHÓA" ở nút `#go-flash`). Da Liễu chưa có ngân hàng câu hỏi. Script: `tools/rebuild-da-lieu/` (`patchdl.py` rồi `patchrm.py`).
- **Bản 2.8.0**: thêm môn **AVCN3** (`avcn3-b1…10`, Bài 0 `avcn3-b0` qua `TH_EXTRA.AVCN3`, sách `avcn3-gt`, `avcn3-bangtu`, 734 câu, 173 thẻ flashcard soạn sẵn; Luyện từ 5 bậc dùng `u = 300 + bài`, `vtPool(300)` = cả AVCN3, `u = 0` = cả AVCN2); khối `@@A3-CSS`; nút **Ôn Luyện OSCE** sắp ra mắt ở menu chính (`@@OSCE-MENU`, bấm hiện toast). Script: `tools/avcn3/` (`make.sh` rồi `patch.py`, `release280.py`).
- Android (`android/.../MainActivity.kt`): WebView, cầu nối `AndroidApp` (đọc to `speak`, lưu file…), xem toàn màn hình.
- Nhánh khác: `voice-gen`/`voice-out` (giọng đọc), `video-gen`/`lecture-out` (giọng giảng video), `release-262` (cũ).
- Nguồn dựng nội dung: `avcn2-src/` (slide AVCN2), `tools/` (script các bản 2.6.1–2.6.3).

## Việc còn treo

- **Đại tu + OSCE đã phát hành ở 2.9.0** (1/12/2026): script ở `tools/daitu/` (câu hỏi `data/q`, flashcard `data/fc`, slide `slides/`, OSCE `osce/` → `osbuild.py check|patch <3 file>`, phát hành `release/release290.py`, `artpack.py`, `promo290.py`). Kiểm thử: `tools/tests/tq.js`, `tf.js`, `tgs.js`, `tos.js`. Khóa bảo trì đã gỡ (`tools/lock/lock.py on|off` vẫn dùng được).

- Môn **Bệnh học miệng – Hàm mặt 2** đã phát hành ở 2.9.0 (13 bài, 91 hình ở `slides/bhm2/fig/`, script `tools/bhm2/`).

- **Nhi khoa thực hành** (chỉ giáo trình, 6 bài `nhith-bai-1…6`, sách `nhith-gt`, môn riêng ngay sau "Nhi khoa"): **đã phát hành ở 2.9.1** (`tools/nhi-th/build.py` rồi `patch.py patch`, kiểm thử `tools/tests/tnth.js`).
- **Hình minh hoạ giáo trình Tai Mũi Họng** (76 hình, `slides/tmh/fig/`, cắt từ 7 file bài giảng chủ dự án gửi 2/12; bài giảng "Nghe kém" không có bài riêng nên hình của nó đưa vào Bài 4): **đã phát hành ở 2.9.1**. Script `tools/tmh-fig/` (`crop.py <thư mục PDF>` → `patch.py figs` → `daitu/gt.py html tmh-gt` + `print.js` + `gt.py book tmh-gt` → `patch.py book`), kiểm thử `tools/tests/ttmhf.js`.
- **Đã phát hành ở 2.9.2**: môn Cắn khớp học (`tools/ckh/`) và 4 giáo trình (chỉ giáo trình): Giải phẫu răng `gpr-bai-1…21`/`gpr-gt` (357 hình sách gốc ở `slides/gpr/fig/`, cắt bằng `/home/claude/gpr/tools/figs3.py` + `manual.json`), Sinh học miệng `shm-*` (21 hình `slides/shm/fig/`), TMH thực hành `tmhth-*`, Da Liễu thực hành `dlth-*` (nguồn HTML ở `tools/dl-th/out/`). Dựng PDF bằng `build.py` từng thư mục (gpr/shm ghi thêm `out/app/N.html` cho app) rồi `tools/gt-extra/patch.py patch`; kiểm thử `tools/tests/tgtx.js`.
- **Đã phát hành ở 2.9.3**: tab Chuyên ngành/Chuyên ngành khác + tìm môn (`tools/subjtab/`); mục lý thuyết thành **Giáo trình** – bỏ bài rời và 160 PDF từng bài, đọc trọn bộ trong app (`tools/gtview/patch.py`, kiểm thử `tools/tests/tgtv.js`); bìa 8 giáo trình thêm bé răng (`tools/cover-mascot/mascot.py` → chụp bìa → `apply.py` thay trang bìa PDF + ảnh bìa trong app).
- **Mô Phỏng Nha Khoa** (chỉ giáo trình, 13 bài `mpnk-bai-1…13` – 12 bài theo sách gốc + Bài 13 vẽ sơ đồ răng, sách `mpnk-gt`, tab Chuyên ngành sau "Sinh học miệng"): **đã phát hành ở 2.9.4** (7/12/2026). Bộ ký hiệu sơ đồ răng theo trường của chủ dự án: X mất, / cần nhổ, √ chân răng, · sâu (chấm tại vị trí mặt), O sâu cần trám, A/Co/GIC/Eu; tên răng R + phân hàm + số. Khung 12 bài theo sách gốc chủ dự án gửi (Trần Ngọc Liên, 2023). Dựng: `tools/mpnk/` (`figs.py` → `assemble.py` ghép `spec/NN.html` + mục cũ từ `tools/kham/bai` → `build.py` → `patch.py patch`), kiểm thử `tools/tests/tmpnk.js`. **Ảnh thật (phát hành ở 2.9.5)**: 55 ảnh nguồn mở tải bằng trình duyệt trên laptop chủ dự án – 19 ảnh từ PDF NIDCR “Detecting Oral Cancer” (không giữ bản quyền) + 7 ảnh Wikimedia Commons đợt 1 + 29 ảnh đợt 2 (gói `MPNK2_anh_kham.zip`, giải nén ở `/home/claude/mpnkimg/wc2`, có `credits.json`) (CC BY/BY-SA, ghi tác giả dưới ảnh); chủ dự án chốt chỉ dùng nguồn mở. `photos.py <thư mục gốc>` → `photo/*.jpg` (commit), chỉ thị `<!--@photo tên Chú thích-->` và `<!--@row -->…<!--@/row-->` trong `spec/`; `patch.py` đổi ảnh sang `slides/mpnk/fig/*.webp`. Laptop chủ dự án không có file sách/ảnh MPNK gốc.
- **Tin học cơ bản** (**đã phát hành ở 2.9.5**; môn `thcb`, tab Chuyên ngành khác sau "Da Liễu thực hành"): 26 bài – **Bài 1–19 lý thuyết viết lại theo bài giảng Tin học của GV Lưu Nguyễn Anh Thư** (file pptx chủ dự án gửi 10/12, 5 chương), Bài 20 làm quen Office, 21–26 giải 6 đề thực hành (lý thuyết cũ để ở `tools/thcb/bai_cu/`). Hình: chụp thật trên laptop chủ dự án (Office 2021, đã che avatar/email) ở `tools/thcb/real/` (thêm `c-*`), hình vẽ mô phỏng `shots_lt.py`, `shots_lt2.py`. Hình cắt từ bài giảng (`gv-sNNN`, ở `/home/claude/thcb/lt2/cropsj`, **không commit, không vào app** – chủ dự án chốt chỉ dùng trong PDF riêng): `RIENG=1 python3 -I build.py` → `out-rieng/` (bản riêng gửi chủ dự án); `python3 -I build.py` → bản công khai → `patch.py patch`, kiểm thử `tools/tests/tthcb.js`. Bìa `tools/thcb/cov/cover.html`. **artpack.py đã tách figpack thành nhiều file** (`figpack.json`, `figpack2.json`… ≤ 28 MB/file); mỗi lần đăng ≤ 64 MiB nên đăng index + figpack2 + PDF trước, figpack.json sau.
- **Phẫu thuật thực hành RHM** (**đã phát hành ở 2.9.5**; chỉ giáo trình, môn `ptth`, tab Chuyên ngành sau "Mô Phỏng Nha Khoa"): 6 bài theo 6 file bài giảng chủ dự án gửi 12/2026 (3 file của BSNT.BSCKI. Nguyễn Thị Mộng Tuyền). Hình cắt từ bài giảng ở `/home/claude/ptth/crops` (`/home/claude/ptth/crop.py` + `manual.json`, không commit jpg); **chủ dự án chốt đưa hình bài giảng vào cả PDF và app** (ngoại lệ như Giải phẫu răng) → `slides/ptth/fig/*.webp`. Dựng: `tools/ptth/` (`bai/N.html`, `meta.py`, bìa `cov/`, `build.py` → `patch.py patch`), kiểm thử `tools/tests/tptth.js`.
- **Dược lý** (**đã phát hành ở 2.9.5**; chỉ giáo trình, môn `dly`, sách `dly-gt`, tab Chuyên ngành khác sau "Da Liễu thực hành"): 40 bài – Bài 1–36 theo Dược lý học 2007 (ĐH Y Hà Nội, chủ dự án gửi; văn bản trích ở `/home/claude/dly/all.u.txt`, `outline.py`), Bài 37–40 ứng dụng RHM (thuốc tê, kê đơn, người bệnh đặc biệt/MRONJ, cấp cứu). Dựng: `tools/dly/` (`build.py` → `patch.py patch`, chỉ chép PDF trọn quyển), kiểm thử `tools/tests/tdly.js`.
- **Giáo trình Tiếng Anh mất gốc → B2 VSTEP** (**đã phát hành ở 2.9.7**; mục riêng ở menu chính, nút `#go-tamg`, môn `tamg-bai-1…80` ẩn khỏi danh sách môn qua `HID()` trong `@@SJT-JS`, sách `tamg-gt`): 80 bài, 4 chặng (Lấy gốc 1–20, A1–A2 21–40, B1 41–60, B2 61–80), truyện Minh – Emma – Linh – Jack, ~850 câu bài tập bấm (app) / đáp án cuối bài (PDF), kiểm tra cuối chặng (bài 20/40/60/80, ≥ 70% → huy hiệu, lưu `localStorage['tamg-v1']`), nút nghe giọng đọc (`vtSpeak`/speechSynthesis). Chủ dự án chốt: thuần đời sống/VSTEP, nguồn Drive chỉ tham khảo – nội dung viết mới. Dựng: `tools/tamg/` (`lessons.py` danh mục; `bai/N.html` có chỉ thị `@dlg/@listen/@quiz/@test/@fig/@from` – xem đầu `render.py`; `v1/` bản 40 bài cũ dùng lại qua `@from`; hình `figs.py`, `figs_av.py` → `fig/`; `check.py` soát đáp án) → `build.py` → `patch.py patch` (JS/CSS app ở `app.js`, `app.css`), kiểm thử `tools/tests/ttamg.js`.
- **AVCN3 – giáo trình ôn thi cuối học phần** (**đã phát hành ở 2.9.7**; chủ dự án gửi bộ 500 câu ôn tập lớp DH23RHM01 ngày 14/12): thay giáo trình `avcn3-gt` cũ bằng 12 bài ôn tập kiến thức (`avcn3-b0…b11`, Bài 0 vẫn qua `TH_EXTRA.AVCN3`), **bỏ toàn bộ câu hỏi AVCN3** khỏi ngân hàng (chủ dự án chốt); giữ Bảng từ tóm tắt, Luyện từ 5 bậc (chỉ Bài 1–10), thẻ flashcard, slide. Dựng: `tools/avcn3on/` (`cover.py` → `build.py` → `patch.py patch`), kiểm thử `tools/tests/ta3on.js`. File đề gốc không commit (ở `/home/claude/avcn3on/`).
- App **giật lag khi cuộn** (chủ dự án báo, chưa sửa). Nghi phạm: nền phòng khám động (`#bg`, nhiều animation, `paper-drift`), bóng đổ/hiệu ứng nặng, file HTML quá lớn. Có sẵn `tools/tests/perf.js` để đo.

## Hình minh hoạ (chủ dự án dặn 6/12/2026, luôn áp dụng)

- Tài liệu chủ dự án đọc riêng (không phát hành): được thoải mái dùng hình từ sách gốc chủ dự án gửi, nguồn chính thống hay giáo trình nước ngoài. Máy làm việc không tải được ảnh từ Wikimedia/web khác (chỉ GitHub, npm, PyPI) → cắt từ file chủ dự án gửi hoặc tự vẽ SVG.
- Hình cắt từ sách có bản quyền mặc định không commit lên repo công khai. Ngoại lệ: chủ dự án chốt 6/12/2026 vẫn phát hành hình sách gốc trong giáo trình Giải phẫu răng của app.

## Commit

Dùng tên `Claude <noreply@anthropic.com>`, cuối commit ghi `Co-Authored-By: Claude <noreply@anthropic.com>` (hoặc dòng ghi công mà phiên làm việc yêu cầu).
