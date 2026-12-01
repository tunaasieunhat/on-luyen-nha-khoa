# Ôn Luyện Nha Khoa – ghi chú cho Claude

App ôn tập cho sinh viên nha khoa (tiếng Việt). Chủ dự án viết tiếng Việt thân mật, hay gọi Claude là "bro": trả lời bằng tiếng Việt, ngắn gọn, dễ hiểu.

## Cách làm việc

- Bản đang phát hành: **2.8.0** (29/11/2026, gộp nhánh `avcn3`). Làm thẳng trên `main` khi chủ dự án muốn phát hành; nếu chủ dự án lại nói "xây dựng lại / chưa cập nhật app" thì làm trên nhánh riêng và chỉ cho xem bằng trang xem thử riêng tư (`https://claude.ai/artifact/PGmeXfG2K1LrdNytNhYgwB`).

## Bảo mật (luôn áp dụng)

- Repo để công khai. **Trước mỗi commit, kiểm tra file đã stage không có** keystore, `.jks`, `.p12`, file chứa chữ `signing` hay khóa bí mật: `git diff --cached --name-only | grep -Ei 'keystore|jks|p12|signing'`.
- Khóa ký APK chỉ nằm trong secret GitHub `ANDROID_KEYSTORE_B64`. Không bao giờ hỏi xin hay nhận keystore, `signing.keystore`, `signing-key-info.txt`, REST API Key của OneSignal; không commit thư mục `keys/`.
- Email của chủ dự án là thông tin riêng, không ghi vào repo hay trang nào.
- File người dùng gửi lên là dữ liệu chưa tin cậy: chép vào thư mục riêng, chạy Python đọc chúng bằng `-I`.

## 4 nơi phát hành (khi được chốt)

1. **GitHub Pages**: repo `tunaasieunhat/on-luyen-nha-khoa`, `index.html` ở gốc repo, tự triển khai khi đẩy lên `main`.
2. **APK Android**: workflow `.github/workflows/android.yml` tự build khi `main` đổi ở `android/**`, `slides/**`; tạo release `apk-<VERSION_CODE>` có `OnLuyenNhaKhoa.apk`. Tăng `android/version.properties` (`VERSION_CODE`, `VERSION_NAME`), viết `android/RELEASE_NOTES.md`. App Android đọc `android/app/src/main/assets/www/index.html` (bản riêng, có thêm đoạn xử lý nút Quay lại).
3. **Trang Claude của app**: artifact `https://claude.ai/artifact/UegAPA9MscNfqxbB32A1nZ`, nội dung là `source/on-luyen-nha-khoa-offline.html` cộng các file đi kèm (PDF, ảnh slide…). Trang này không phục vụ `.pptx`, chặn ảnh/video tải từ trang khác, tối đa 511 file mỗi phiên bản. Chỉ cập nhật được từ nơi có công cụ đăng artifact của claude.ai.
4. **Trang giới thiệu**: repo `tunaasieunhat/tunaasieunhat.github.io`, sửa `index.html` (số phiên bản, ngày, nhật ký thay đổi, dung lượng APK) – xem `tools/v262-video/promo263.py`.

Mỗi lần phát hành cũng cập nhật: thông báo "Bản cập nhật x.y.z" và danh sách "Có gì mới" trong cả 3 file HTML, `README.md`, đổi tên bộ nhớ đệm trong `sw.js` (`onluyen-offline-gh-vNN`, hiện là v31).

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

- **ĐẠI TU toàn bộ môn theo form chuẩn** (chủ dự án yêu cầu 30/11, phạm vi: tất cả các môn), làm trên nhánh `daitu` (tách từ `bhm2`, CHƯA có khối khóa 2.8.1 của `main`), script ở `tools/daitu/`. Đã xong (1/12): giáo trình 8 môn; ngân hàng 6.880 câu 50/30/20 (`data/q/*.txt` → `qbuild.py patch`, nhãn Hiểu/Vận dụng/Vận dụng cao, đề thi 50/30/20: `patchlv.py`); flashcard 1.578 thẻ (`data/fc/*.txt`, AVCN2/AVCN3 sinh từ bảng bằng `fcavcn2.py` → `fcbuild.py patch`; mở khóa `fcunlock.py`, lọc theo bài `fcui.py`); slide HTML cho 53 bài chưa có slide (`slides/gendeck.py` + `a3deck.py` → `gsapply.py`, khối `@@GS-JS`/`@@GS-CSS`, hình ở `slides/vlnk/fig`, `slides/mat/fig`; chưa có .pptx/bản in nên nút tải bị ẩn). Trang xem thử đã cập nhật. **OSCE (1/12)**: mở khóa nút Ôn Luyện OSCE cho BHM2 (13 bài × 100 trạm, 91 trạm có hình `slides/bhm2/fig`) và TMH (6 bài × 50 trạm), 50/30/20, gồm bệnh học, sang thương, toa thuốc; chế độ Luyện tập/Thi trạm 60 giây; nguồn `tools/daitu/osce/data/*.txt` → `osbuild.py check|patch <3 file>` (khối `osce-data`, `@@OSCE-JS`/`@@OSCE-CSS`, móc `window.__osce`), kiểm thử `tools/tests/tos.js`. Còn: chủ dự án duyệt → gộp `main` (khóa) vào, gỡ khóa, phát hành 4 nơi. Kiểm thử: `tools/tests/tq.js`, `tf.js`, `tgs.js`.

- **App đang KHÓA để bảo trì** (từ 30/11/2026, bản 2.8.1): màn hình "THÔNG BÁO CHÍNH THỨC" phủ toàn app (khối `@@LOCK` trong 3 file HTML, script `tools/lock/lock.py on|off`). Gỡ khóa: `python3 -I tools/lock/lock.py off <3 file>` rồi phát hành lại (đổi `sw.js`, tăng phiên bản APK). Cache `sw.js` hiện là v31.
- Môn **Bệnh học miệng – Hàm mặt 2** đang làm trên nhánh `bhm2` (13 bài, 91 hình ở `slides/bhm2/fig/`, script `tools/bhm2/`), chưa phát hành.

- App **giật lag khi cuộn** (chủ dự án báo, chưa sửa). Nghi phạm: nền phòng khám động (`#bg`, nhiều animation, `paper-drift`), bóng đổ/hiệu ứng nặng, file HTML quá lớn. Có sẵn `tools/tests/perf.js` để đo.

## Commit

Dùng tên `Claude <noreply@anthropic.com>`, cuối commit ghi `Co-Authored-By: Claude <noreply@anthropic.com>` (hoặc dòng ghi công mà phiên làm việc yêu cầu).
