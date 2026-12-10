BOOK='Ôn thi chứng chỉ Tin học cơ bản'
G='Bài giảng Tin học (GV Lưu Nguyễn Anh Thư), {}'
M=G
R='; hình chụp thật Office 2021'
LESSONS=[
 (1,'Thông tin và biểu diễn thông tin trong máy tính','Thong-tin',G.format('Chương 1')),
 (2,'Tin học, phần cứng, phần mềm và hệ điều hành','Phan-cung-phan-mem',G.format('Chương 1')),
 (3,'Hệ điều hành Windows','Windows',G.format('Chương 1')+'; hình vẽ mô phỏng Windows'),
 (4,'Quản lý tập tin, thư mục với File Explorer','File-Explorer',G.format('Chương 1')+'; hình vẽ mô phỏng Windows'),
 (5,'Gõ tiếng Việt và chương trình Unikey','Unikey',G.format('Chương 1')),
 (6,'Làm quen Word: tập tin, soạn thảo, tìm và thay thế','Word-lam-quen',G.format('Chương 2')+R),
 (7,'Word: trang in, in ấn và định dạng ký tự','Word-ky-tu',G.format('Chương 2')+R),
 (8,'Word: định dạng đoạn, danh sách, khung nền, cột, tab','Word-doan-van',G.format('Chương 2')+R),
 (9,'Word: công thức toán học và bảng biểu','Word-bang',G.format('Chương 2')+R),
 (10,'Word: hình ảnh, hình vẽ và chữ nghệ thuật','Word-hinh-anh',G.format('Chương 2')+R),
 (11,'Làm quen Excel: trang tính, tập tin, ô và kiểu dữ liệu','Excel-lam-quen',G.format('Chương 3')+R),
 (12,'Excel: công thức, địa chỉ ô và định dạng bảng tính','Excel-cong-thuc',G.format('Chương 3')+R),
 (13,'Excel: hàm tính toán và hàm điều kiện IF, AND, OR','Excel-ham-co-ban',G.format('Chương 3')+R),
 (14,'Excel: hàm chuỗi, ngày giờ, dò tìm và thống kê','Excel-ham-nang-cao',G.format('Chương 3')+R),
 (15,'Excel: biểu đồ và in ấn','Excel-bieu-do-in',G.format('Chương 3')+R),
 (16,'Làm quen PowerPoint và xây dựng nội dung bài thuyết trình','PowerPoint-noi-dung',G.format('Chương 4')+R),
 (17,'PowerPoint: đồ họa, liên kết, hiệu ứng và in ấn','PowerPoint-hieu-ung',G.format('Chương 4')+R),
 (18,'Internet và trình duyệt web','Internet',G.format('Chương 5')+'; hình vẽ mô phỏng trình duyệt'),
 (19,'Thư điện tử và điện toán đám mây','Email-dam-may',G.format('Chương 5')),
 (20,'Làm quen Word, Excel, PowerPoint trên máy thật','Lam-quen-Office','Hình chụp thật trên Microsoft Office 2021 (bản tiếng Anh)'),
]+[(20+k,f'Giải đề thực hành tham khảo {k}',f'Giai-de-{k}',f'Đề thực hành tham khảo {k} do người học cung cấp; làm và chụp thật trên Microsoft Office 2021') for k in range(1,7)]
PARTS={1:'Phần I. Lý thuyết (theo bài giảng Tin học)',20:'Phần II. Thực hành (giải đề có hình chụp thật)'}
