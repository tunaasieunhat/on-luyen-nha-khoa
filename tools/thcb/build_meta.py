BOOK='Ôn thi chứng chỉ Tin học cơ bản'
M='Đề trắc nghiệm ôn thi Module {} do người học cung cấp; Thông tư 03/2014/TT-BTTTT; tài liệu trợ giúp Microsoft Office'
LESSONS=[
 (1,'Hiểu biết cơ bản về máy tính và công nghệ thông tin','May-tinh-va-CNTT',M.format('1 (IU01)')),
 (2,'Sử dụng hệ điều hành Windows','Windows',M.format('2 (IU02)')),
 (3,'Xử lý văn bản với Microsoft Word','Word',M.format('3 (IU03)')+'; hình chụp thật Word 2021'),
 (4,'Bảng tính Microsoft Excel cơ bản','Excel',M.format('4 (IU04)')+'; hình chụp thật Excel 2021'),
 (5,'Các hàm thường dùng trong Excel','Ham-Excel',M.format('4 (IU04)')+'; support.microsoft.com'),
 (6,'Trình chiếu với Microsoft PowerPoint','PowerPoint',M.format('5 (IU05)')+'; hình chụp thật PowerPoint 2021'),
 (7,'Internet và thư điện tử','Internet',M.format('6 (IU06)')),
 (8,'Làm quen Word, Excel, PowerPoint trên máy thật','Lam-quen-Office','Hình chụp thật trên Microsoft Office 2021 (bản tiếng Anh)'),
]+[(8+k,f'Giải đề thực hành tham khảo {k}',f'Giai-de-{k}',f'Đề thực hành tham khảo {k} do người học cung cấp; làm và chụp thật trên Microsoft Office 2021') for k in range(1,7)]
PARTS={1:'Phần I. Lý thuyết (theo đề trắc nghiệm)',8:'Phần II. Thực hành (giải đề có hình chụp thật)'}
