# Ôn Luyện Nha Khoa

Ứng dụng ôn thi Răng Hàm Mặt dạng trò chơi phòng khám: làm trắc nghiệm, đọc giáo trình ngay trong app, xem slide bài giảng. **Version 2.9.8** là phiên bản mới nhất; các môn học sẽ được liên tục thêm vào.

| | Link |
| --- | --- |
| **App Android** (khuyên dùng, chạy offline, không cần Chrome) | [OnLuyenNhaKhoa.apk](https://github.com/tunaasieunhat/on-luyen-nha-khoa/releases/latest/download/OnLuyenNhaKhoa.apk) |
| **Bản web** (iPhone, máy tính; dùng offline sau lần mở đầu) | https://tunaasieunhat.github.io/on-luyen-nha-khoa/ |

Bản Online beta 2.3 (có AI, chạy trên Claude) đã chính thức đóng cửa: link cũ và trang `online/` chỉ còn thông báo kèm link tải app.

Phát hiện lỗi, sai đáp án hay câu hỏi có vấn đề: liên hệ tunaasieunhat@gmail.com.

## Tính năng chung

- **Câu hỏi hệ thống:** 6.234 câu của 6 môn, chia theo môn, theo bài và theo mức độ (Dễ, Vận dụng, Nâng cao).
  - Vật liệu nha khoa: 11 bài, mỗi bài 100 câu Dễ, 50 câu Vận dụng, 50 câu Nâng cao.
  - Anh văn chuyên ngành 2: 15 Unit, mỗi Unit 30 câu Dễ, 15 câu Vận dụng, 15 câu Nâng cao.
  - Anh văn chuyên ngành 3: từ bản 2.9.7 chỉ còn giáo trình ôn thi cuối học phần (12 bài), không còn ngân hàng câu hỏi.
  - Nhi khoa: 9 bài, mỗi bài 60 câu Dễ, 30 câu Vận dụng, 30 câu Nâng cao.
  - Mắt: 5 bài, mỗi bài 60 câu Dễ, 30 câu Vận dụng, 30 câu Nâng cao.
  - Tai - Mũi - Họng: 6 bài, mỗi bài 60 câu Dễ, 30 câu Vận dụng, 30 câu Nâng cao.
- **Chọn mức độ** khi làm Câu Hỏi: Tất cả, Dễ, Vận dụng hoặc Nâng cao.
- **Phòng Thi:** thi thử có giờ theo từng môn, đề 60% Dễ, 30% Vận dụng, 10% Nâng cao; chọn 30/60/90 phút và 30/45/60/75/90/105/120 câu; chấm thang 10, xem lại câu sai, lưu lịch sử và làm tiếp bài đang dở. Mở cho cả 5 môn.
- **Hình minh hoạ** cho từng câu hỏi, vẽ sẵn trong file nên không cần mạng.
- **Ôn tập lý thuyết:** 78 bài, bài nào cũng tải về được dạng PDF. Môn Mắt (bản 2.1.1) được biên soạn lại theo lối giảng giải, kèm 30 hình minh hoạ từ bài giảng (nhãn tiếng Việt, chạm để phóng to); môn Nhi khoa (bản 2.1.2) cũng được biên soạn lại, có ví dụ tính toán và phần liên hệ Răng Hàm Mặt. Từ bản 2.3, Mắt và Nhi khoa có thêm **giáo trình trọn bộ**: 1 file PDF gồm bìa, mục lục có số trang (bấm để nhảy trang) và toàn bộ các bài. Bản 2.4 biên soạn lại 15 Unit Anh văn chuyên ngành 2 (phiên âm, cấu tạo từ, ví dụ, từ dễ nhầm, đọc hiểu tình huống) và thêm giáo trình trọn bộ cho môn này. Bản 2.5.7 biên soạn lại môn **Vật liệu nha khoa** theo giáo trình *Vật liệu nha khoa ứng dụng* (21 bài, thêm Bài 12–21, có hình minh hoạ) kèm giáo trình trọn bộ 216 trang. Bản 2.7.0 thêm môn **Da Liễu** (11 bài, 77 hình, giáo trình trọn bộ 91 trang).
- **Tự soạn câu hỏi.** Flashcard đang **tạm khóa** để làm lại (từ bản 2.7.0); 173 thẻ AVCN3 đã soạn sẵn trong dữ liệu.
- **Bản 2.9.0 – đại tu toàn bộ (1/12/2026):** mở Ôn Luyện OSCE (1.600 trạm: BHM2 100 trạm/bài có hình sang thương, TMH 50 trạm/bài; bệnh học, sang thương, toa thuốc; Luyện tập/Thi trạm 60 giây); môn mới Bệnh học miệng – Hàm mặt 2 (13 bài); 6.880 câu hỏi chia Hiểu – Vận dụng – Vận dụng cao 50/30/20, đề thi cùng tỉ lệ; giáo trình thống nhất; flashcard mở lại (1.578 thẻ, lọc theo bài); slide cho 53 bài. Nguồn dựng ở `tools/daitu/`.
- **Bản 2.9.8 (22/12/2026):** môn mới **Mô Phôi Răng Miệng** (giáo trình 11 bài, 123 hình đã Việt hoá – `tools/mprm/`); giáo trình TMH thực hành rà soát theo 10 bài giảng mới và chương **Ôn luyện TMH thực hành** có biện luận (`tools/tmh-th/onluyen/`) – script `tools/rel298/patch.py`.
- **Bản 2.9.7 (14/12/2026):** giáo trình Tiếng Anh mất gốc → B2 VSTEP (80 bài, 4 chặng, mục riêng ở menu chính, bài tập bấm, nghe, huy hiệu – `tools/tamg/`) và AVCN3 bản ôn thi cuối học phần 12 bài, bỏ câu hỏi AVCN3 (`tools/avcn3on/`).
- **Bản 2.9.6 (13/12/2026):** Việt hoá 135 hình minh hoạ còn chữ tiếng Anh trong 7 giáo trình (PTTH 49, Cắn khớp học 46, TMH 28, Da Liễu 4, Sinh học miệng 4, VLNK 3, Giải phẫu răng 1) – script `tools/viethoa/`.
- **Bản 2.9.5 (13/12/2026):** giáo trình **Phẫu thuật thực hành RHM** (6 bài, `tools/ptth/`), **Dược lý** (40 bài, `tools/dly/`), **Tin học cơ bản** (26 bài, `tools/thcb/`); Mô Phỏng Nha Khoa thêm 55 ảnh thật nguồn mở (`tools/mpnk/photos.py`); viết lại Nhi/TMH thực hành, slide cho 6 giáo trình thực hành.
- **Bản 2.9.4 (7/12/2026):** giáo trình **Mô Phỏng Nha Khoa** (13 bài, tab Chuyên ngành; Bài 13 vẽ và ghi sơ đồ răng) – `tools/mpnk/` (`figs.py` → `assemble.py` → `build.py` → `patch.py patch`), kiểm thử `tools/tests/tmpnk.js`.
- **Bản 2.9.3 (7/12/2026):** mục lý thuyết thành **Giáo trình** đọc trọn bộ trong app, bỏ bài rời và 160 PDF từng bài (`tools/gtview/patch.py`); tab **Chuyên ngành / Chuyên ngành khác** + ô tìm môn (`tools/subjtab/patch.py`); bìa 8 giáo trình thêm bé răng (`tools/cover-mascot/`). Kiểm thử `tools/tests/tgtv.js`, `tsjt.js`.
- **Bản 2.9.2 (6/12/2026):** thêm môn **Cắn khớp học** (13 bài, giáo trình, 1.560 câu, 222 flashcard, slide; nguồn `tools/ckh/`) và 4 giáo trình: **Giải phẫu răng** (21 bài, 357 hình, `tools/gpr/`), **Sinh học miệng** (7 bài, `tools/shm/`), **Tai Mũi Họng thực hành** (10 bài, `tools/tmh-th/`), **Da Liễu thực hành** (10 bài, `tools/dl-th/`); vá app bằng `tools/gt-extra/patch.py`.
- **Bản 2.9.1 (2/12/2026):** thêm giáo trình **Nhi khoa thực hành** (6 bài: Viêm phổi – Suy hô hấp, Tiêu chảy cấp, Lỵ, Thiếu máu thiếu sắt – Thalassemia, Xuất huyết giảm tiểu cầu, Hemophilia; 35 trang; nguồn `tools/nhi-th/`); giáo trình Tai Mũi Họng có 76 hình minh họa từ bài giảng (nguồn `tools/tmh-fig/`).
- **Anh văn chuyên ngành 3 (từ bản 2.8.0):** 173 từ vựng nghiên cứu và chuyên khoa (bài giảng *Research in Dentistry* và các bài báo lớp đã dịch) trong 10 bài + Bài 0 · Bắt đầu từ đây; thẻ từ có loa đọc, mẹo nhớ, ví dụ, định nghĩa dịch từng cụm, đoạn trích đọc hiểu, mục sửa lỗi trong slide; Luyện từ 5 bậc; 734 câu hỏi; PDF từng bài, giáo trình trọn bộ 84 trang và bảng từ tóm tắt. Nguồn dựng ở `tools/avcn3/`.
- **Ôn Luyện OSCE:** nút ở menu chính, **sắp ra mắt**.
- **Da Liễu: giáo trình và slide (từ bản 2.7.0):** 11 bài biên soạn lại có hình, mẹo nhớ, liên hệ Răng Hàm Mặt; 11 bộ slide vẽ bằng HTML trong app có 66 câu trắc nghiệm; tải PowerPoint và bản in 4 slide/trang ở `slides/da-lieu/`, nguồn dựng ở `tools/rebuild-da-lieu/`.
- **Slide Anh văn chuyên ngành 2, đủ 15 Unit (từ bản 2.6.3):** slide vẽ bằng HTML ngay trong app (chữ rõ trên điện thoại, nút loa, trắc nghiệm bấm chọn sau mỗi 4 từ và bài kiểm tra cuối Unit), mỗi từ có 3 câu ví dụ; tải PowerPoint và bản in 4 slide/trang ở `slides/avcn2/`, nguồn dựng ở `avcn2-src/`.
- **Anh văn chuyên ngành 2 cho người mất gốc (từ bản 2.6.1):** thẻ từ có nút loa, đọc gần giống, nghĩa ngắn, mẹo nhớ, định nghĩa dịch từng cụm; bài U0 · Bắt đầu từ đây và bài Gốc từ; Luyện từ 5 bậc (nghe → nghĩa → keyword → định nghĩa → điền vào câu); bảng từ tóm tắt in được (`pdf/AVCN2-Bang-tu-tom-tat.pdf`).
- **Slide bài giảng (từ bản 2.6.0):** môn Vật liệu nha khoa có bộ slide cho Bài 1–11, xem ngay trong thẻ “Slide bài giảng” của mỗi bài (vuốt, toàn màn hình) và tải về dạng PowerPoint (.pptx) hoặc bản in PDF 4 slide/trang. File nằm trong thư mục `slides/vlnk/`.
- **Màn mở đầu (từ bản 2.5.9, giống Tiệm Hoa Giấc Mơ):** màn tải “Đang khử khuẩn dụng cụ...”, chữ DREAMER trồi lên từng chữ cái trên trời sao rồi hiện GAMES, quầng sáng hồng nở ra, sau đó nền pastel có hoa giấy rơi cùng logo và tên app, tự vào app; chạm hoặc bấm “Bỏ qua” để vào ngay.
- **Giao diện mùa đông:** tuyết rơi, đèn nháy, **nhạc nền mùa đông** (nhạc chính *Questions by the Hearth*, khi trả lời câu hỏi chuyển sang *Where Snowfall Settles*) và **nền phòng khám hoạt hình** có chuyển động. Từ bản 2.5.5 nhạc nền tự nhỏ đi một nửa khi trả lời câu hỏi.
- **Cài đặt (từ bản 2.5.3):** bật/tắt nhạc nền, chỉnh âm lượng, đổi nhạc chính (Questions by the Hearth, Answers in the Snow, Lo-fi mùa đông), bật/tắt nhạc riêng khi làm bài, âm thanh hiệu ứng và âm lượng hiệu ứng, tiếng khi nhấn nút, **bông tuyết khi nhấn** (từ bản 2.5.4).

## Cấu trúc thư mục

```
index.html, 404.html     Bản web (trang chính của GitHub Pages)
manifest.json, sw.js     Cài như ứng dụng và lưu để dùng offline
pdf/                     PDF tóm tắt lý thuyết và giáo trình trọn bộ
music/                   Nhạc nền MP3
slides/                  Slide bài giảng: ảnh, PowerPoint, bản in (vlnk/, avcn2/, da-lieu/)
icon-*.png, og.png       Biểu tượng và ảnh chia sẻ
online/                  Thông báo bản Online đã đóng cửa, kèm link tải app
source/                  Mã nguồn hai bản đang chạy trên Claude (mỗi bản một file HTML)
android/                 App Android viết bằng Kotlin (gói sẵn toàn bộ app, không cần trình duyệt)
.github/workflows/       Tự build file APK mỗi khi thư mục android/ thay đổi
```

## Bật trang web miễn phí (GitHub Pages)

1. Vào **Settings → Pages**.
2. Ở **Build and deployment**, chọn **Source: Deploy from a branch**.
3. Chọn nhánh **main**, thư mục **/ (root)**, bấm **Save**.
4. Đợi 1–2 phút, trang chạy ở:
   - Bản web: https://tunaasieunhat.github.io/on-luyen-nha-khoa/

## Cài lên điện thoại

- **App Android (khuyên dùng):** tải [OnLuyenNhaKhoa.apk](https://github.com/tunaasieunhat/on-luyen-nha-khoa/releases/latest/download/OnLuyenNhaKhoa.apk), mở file và cho phép cài. App tên **Ôn Luyện Nha Khoa**, chạy hoàn toàn offline, không cần Chrome; có bản mới thì app tự báo.
  - Mã nguồn ở thư mục `android/` (Kotlin). Mỗi lần đẩy thay đổi lên, GitHub Actions tự build và đăng APK lên **Releases** (tăng `VERSION_CODE` trong `android/version.properties` để app trên máy nhận bản mới).
  - Khóa ký nằm trong **Settings → Secrets and variables → Actions → `ANDROID_KEYSTORE_B64`**, không để trong repo. Cất kỹ bản sao của khóa này.
- **Thêm vào màn hình chính:** mở link bản web bằng Chrome → menu ⋮ → **Thêm vào màn hình chính** (hoặc **Cài đặt ứng dụng**).
- **Đóng gói APK:** vào https://www.pwabuilder.com, dán link rồi chọn **Package For Stores → Android → Google Play**.
  - Bản Offline: link gốc, Package ID `io.github.tunaasieunhat.onluyennhakhoa`, tên ngắn `Ôn Luyện NK`.
  - Cất kỹ `signing.keystore` và `signing-key-info.txt` trong gói tải về: sau này làm lại APK phải dùng đúng khoá này.

## Thông báo cập nhật (bản web)

- Ở sảnh có khung **Nhận thông báo khi có bản cập nhật**, bấm **Bật thông báo** rồi cho phép.
- Mỗi lần có bản mới: vào [OneSignal](https://dashboard.onesignal.com) → app **Ôn Luyện Nha Khoa** → **Messages → New Push**, điền tiêu đề, nội dung, **Launch URL** `https://tunaasieunhat.github.io/on-luyen-nha-khoa/` → **Send**.
- Mã nguồn: đoạn OneSignal ở cuối `index.html`, service worker riêng ở `push/onesignal/OneSignalSDKWorker.js`.

## Ghi chú

- File trong `source/` là mã nguồn lưu dự phòng (bản Online beta 2.3 đã đóng cửa).
- Repo đang để công khai, ai có link cũng xem được câu hỏi và phần tóm tắt. Nội dung soạn theo giáo trình môn học, dùng để ôn tập.
