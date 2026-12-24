from mt import *
SO, MAU = 4, '#1398C7'
HOI = ['Trước giờ hẹn thì', '*soạn những gì*?']
TUA = 'Thiếu đúng một món'
def h_buoc():
    s = nen(440); W_, H_ = 314, 196
    for i, (t, m, ds) in enumerate((('1. Cô lập', '#CFE3EC', ('đê cao su, kẹp, kềm', 'chỉ nha khoa', 'ống hút')), ('2. Sửa soạn', '#CFE7DE', ('tay khoan, mũi khoan', 'cây nạo ngà', 'khuôn trám, chêm gỗ')), ('3. Dán', '#FBE6B3', ('axit xoi mòn', 'keo dán, cọ', 'đèn trám, kính lọc')), ('4. Đắp', '#F9DCC4', ('composite đúng màu', 'bay đắp, cây nhồi', 'đèn trám')), ('5. Chỉnh', '#F6D9D3', ('giấy cắn, kẹp giấy', 'mũi hoàn tất', 'chỉ nha khoa')), ('6. Đánh bóng', '#E2DBF0', ('đĩa, chổi, mũi silicone', 'sáp hoặc kem bóng', 'gương cho xem')))):
        x, y = 14 + (i % 3) * 329, 14 + (i // 3) * 212; s += R(x, y, W_, H_, 16, m, INK, 5) + L(t, x + 18, y + 40, 26, 'start', dam=800) + ''.join(R(x + 18, y + 62 + j * 42, 20, 20, 4, '#fff', INK, 4) + L(q, x + 48, y + 79 + j * 42, 21, 'start', dam=600) for j, q in enumerate(ds))
    return 1000, 432, s
def h_khay():
    s = nen(300) + R(24, 34, 952, 208, 22, '#E4EBF1', INK, 6) + R(40, 50, 920, 176, 14, '#F4F7FA', '#B7C3CF', 4); ds = (('guong', 'gương'), ('tham', 'thám trâm'), ('gap', 'kẹp gắp'), None, ('nay', 'nạo ngà'), ('bay', 'bay đắp'), ('nhoi', 'cây nhồi'), None, ('chich', 'ống chích')); x = 92
    for d in ds:
        if d is None: s += P(f'M{x-14},62 V214', K0, '#B7C3CF', 5, 'stroke-dasharray="10 8"'); x += 34; continue
        s += dcu(d[0], x, 146, .92) + L(d[1], x, 268, 19.5, 'middle', dam=700); x += 102
    s += R(x - 34, 92, 82, 96, 8, '#fff', INK, 4) + P(f'M{x-22},112 h58 M{x-22},130 h58 M{x-22},148 h40', K0, '#9AA7BB', 4) + L('gòn, gạc', x + 6, 268, 19.5, 'middle', dam=700)
    return 1000, 290, s
def h_moc():
    s = nen(300); W_ = 232
    for i, (t, m, ds) in enumerate((('Tối hôm trước', '#CFE3EC', ('coi lại bệnh án, phim', 'đi lại từng bước', 'nhắn nhắc hẹn')), ('30 phút trước', '#CFE7DE', ('nhận đồ, đếm đồ', 'kiểm gói tiệt khuẩn', 'thử tay khoan, đèn')), ('5 phút trước', '#FBE6B3', ('bệnh án mở sẵn', 'hỏi ăn, hỏi thuốc', 'đo huyết áp')), ('Xong ca', '#F6D9D3', ('bỏ vật nhọn trước', 'đếm lại, trả đồ', 'viết bệnh án, xin ký')))):
        x = 12 + i * 247; s += R(x, 40, W_, 212, 16, m, INK, 5) + L(t, x + W_ / 2, 78, 24, 'middle', dam=800) + ''.join(R(x + 12, 102 + j * 48, 19, 19, 4, '#fff', INK, 4) + L(q, x + 38, 118 + j * 48, 18, 'start', dam=600) for j, q in enumerate(ds)) + (mui(x + W_ + 1, 146, 16, 0, D0, 6) if i < 3 else '')
    return 1000, 280, s
HINH = dict(buoc=h_buoc, khay=h_khay, moc=h_moc)
GIAI = '''
> Đừng học thuộc danh sách đồ. Hãy **đi lại thủ thuật từng bước trong đầu**, tới bước nào thì soạn đồ cho bước đó. Soạn từ tối hôm trước, đếm lại trước giờ hẹn. Mỗi lần chạy đi lấy đồ là một lần người bệnh phải há miệng chờ, và một lần găng tay chạm vào tủ.
# Ví dụ: trám composite, sáu bước, sáu nhóm đồ
!hinh buoc | Hình 1. Đồ chung của ca nào cũng cần: gương, thám trâm, kẹp gắp, găng, khẩu trang, kính, khăn choàng, ly nước, đồ gây tê. | 61
# Xếp khay theo thứ tự dùng
!hinh khay | Hình 2. Từ trái sang phải: khám, trám, gây tê. Dùng xong đặt lại đúng chỗ cũ. | 41
Khay lộn xộn thì mắt phải rời miệng người bệnh để tìm. Khay có trật tự thì tay tự biết đường, và thiếu một món là **thấy ngay**.
===
# Năm món chỉ tiêu, năm bộ đồ
|Thủ thuật|Ngoài bộ khám, cần thêm|Hay quên nhất|
|**Cạo vôi**|Đầu siêu âm và khóa vặn, cây nạo, cây đo túi, tay khoan chậm, chổi, bột đánh bóng|**Khóa vặn đầu cạo**, cây đo túi|
|**Trám răng**|Sáu nhóm ở trang trước|**Chêm gỗ**, giấy cắn, đúng màu composite|
|**Nội nha**|Đê cao su, mũi mở tủy, trâm các số, thước đo, dung dịch bơm rửa, kim bơm rửa, côn giấy, thuốc băng|**Thước đo**, đủ cỡ trâm, vật liệu trám tạm|
|**Nhổ răng**|Ống chích, thuốc tê, cây bóc tách, nạy, kềm đúng răng, cây nạo ổ, gạc, kim chỉ|**Gạc** cắn, tờ dặn sau nhổ|
|**Lấy dấu, mão**|Khay đúng cỡ, vật liệu lấy dấu, chỉ co nướu, sáp cắn, bảng so màu, mão tạm|**Bảng so màu**, xi măng gắn tạm|
!noi men:lolang:noi | Hôm nay em quên cái khóa vặn. Đứng nhìn cái máy cạo mười phút.
!noi nga:lim:noi | Tui dán danh sách vô nắp hộp đồ. Quên cũng không được.
# Kiểm một gói đồ tiệt khuẩn trong 5 giây
1) **Kín**: không rách, không thủng, đường ép còn nguyên.
2) **Khô**: gói ướt coi như đã nhiễm.
3) **Chỉ thị đổi màu** đúng như mẫu in trên bao.
4) **Còn hạn**, có ghi ngày và số mẻ.
Sai một điều là đổi gói khác. Các nguyên tắc này nằm trong quy định kiểm soát nhiễm khuẩn của Bộ Y tế[1] và hướng dẫn của CDC cho phòng nha[2].
# Có mặt hết rồi, còn thiếu cái gì?
- **Ánh sáng**: đèn ghế, đèn đội đầu đã sạc chưa.
- **Chỗ ngồi**: hai ghế xoay, chỗ cho bạn phụ.
- **Người phụ**: ai phụ hôm nay, đã dặn các bước chưa.
- **Kế hoạch B**: tê không đủ thì sao, sâu tới tủy thì có đồ che tủy không.
===
# Bốn mốc giờ
!hinh moc | Hình 3. Chép bốn ô này lên một tờ giấy nhỏ, bỏ túi áo. | 40
!vd Ca ngắn: Bạn mở xoang răng 26, sâu hơn phim nhiều. Lộ tủy một điểm nhỏ. Trên khay chỉ có đồ trám, không có vật liệu che tủy. Chạy đi mượn mất 15 phút. // **Chỗ hụt:** không có kế hoạch B. Phim đã thấy bóng đen **sát tủy** từ đầu. // **Lần sau:** sâu gần tủy thì soạn sẵn đê cao su, vật liệu che tủy, thuốc băng, và báo trước với giảng viên.
!sai Đồ dư càng nhiều càng chắc. => Bày dư thì rối, và **đồ đã bóc là phải tiệt khuẩn lại**. Đồ dự phòng để nguyên gói, đặt gần.
!nn Đi từng bước trong đầu, không học thuộc danh sách. // Gói đồ: kín, khô, đổi màu, còn hạn. // Ca nào cũng có kế hoạch B.
!noi tu:cuoi:noi | Con cứ soạn kỹ, cô đem theo ly chè ngồi chờ cũng được!
'''
