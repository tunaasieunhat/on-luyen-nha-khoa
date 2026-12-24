from mt import *
SO, MAU = 7, XANH
HOI = ['Xếp lịch sao cho', '*kịp hạn* nộp sổ?']
TUA = 'Bệnh nhân mất tích'
def h_gantt():
    s = nen(400); x0, w = 214, 76.5; y0 = 62
    for i in range(10): s += R(x0 + i * w, y0, w, 270, 0, '#FFFFFF' if i % 2 else '#EEF2FB', K0, 0) + L(str(i + 1), x0 + (i + .5) * w, 48, 23, 'middle', dam=800)
    s += R(x0 + 8 * w, y0, 2 * w, 270, 0, '#FBE3A8', K0, 0) + L('tuần', 150, 48, 21, 'middle', dam=700)
    for i, (t, bs) in enumerate((('Phục hình', ((0, 5, '#5F83D6', '5–6 lần hẹn'),)), ('Nội nha', ((0, 3, '#7FA0E6', 'ca 1'), (3, 3, '#7FA0E6', 'ca 2'))), ('Nha chu', ((1, 2, '#8CC6AE', 'đợt 1'), (5, 2, '#8CC6AE', 'đánh giá lại'))), ('Trám răng', ((0, 7.9, '#F2C48C', 'mỗi tuần 1–2 ca, chen vào giữa'),)), ('Nhổ răng', ((2, 1, '#E7998C', ''), (4, 1, '#E7998C', ''), (6, 1, '#E7998C', ''))))):
        y = y0 + 12 + i * 52; s += L(t, 200, y + 27, 23, 'end', dam=800)
        for a, n, m, q in bs: s += R(x0 + a * w + 4, y, n * w - 8, 38, 9, m, INK, 4) + (L(q, x0 + (a + n / 2) * w, y + 26, 19, 'middle', INK, 700) if q else '')
    s += G(f'translate({x0+9*w},{y0+135}) rotate(-90)', L('ĐỂ TRỐNG', 0, -4, 25, 'middle', '#8A5A12', 800) + L('sửa, làm lại, ca trễ', 0, 24, 19, 'middle', '#8A5A12', 700)) + P(f'M{x0},{y0} V{y0+270} H{x0+10*w}', K0, INK, 5) + P(f'M{x0+10*w-2:.0f},{y0-8} V{y0+282}', K0, D0, 8) + L('hạn nộp', x0 + 10 * w, 372, 22, 'end', '#A5352C', 800)
    return 1000, 392, s
def h_tin():
    s = nen(300)
    for x, t, ds in ((20, 'Trước 1 ngày', ('Dạ con là Ngà, sinh viên', 'nha khoa. Mai 8 giờ cô có', 'hẹn trám răng ở phòng 2.', 'Cô ăn sáng, uống thuốc', 'như mọi ngày nha cô.', 'Cô tới được không ạ?')), (345, 'Sáng hôm đó', ('Con đang chờ cô ở phòng', 'khám, tầng 2. Cô đi đường', 'cẩn thận. Kẹt gì cô nhắn', 'con, mình dời lại, không', 'sao hết ạ.')), (670, 'Khi người ta bận', ('Dạ không sao cô. Con còn', 'chiều thứ năm hoặc sáng', 'thứ bảy. Cô chọn giúp con', 'một buổi nha cô.'))):
        s += R(x, 14, 310, 262, 20, '#fff', INK, 5) + R(x, 14, 310, 48, 18, '#D6DFF5', INK, 5) + L(t, x + 155, 47, 23, 'middle', dam=800) + ''.join(L(q, x + 18, 98 + j * 31, 20, 'start', dam=600) for j, q in enumerate(ds))
    return 1000, 290, s
HINH = dict(gantt=h_gantt, tin=h_tin)
GIAI = '''
> Tính **ngược từ hạn nộp**. Chừa hai tuần cuối để trống. Ca nhiều lần hẹn (phục hình, nội nha) làm trước, ca một lần hẹn chen vào giữa. Nhắc hẹn hai lần, luôn có người dự bị. Đừng xếp kín lịch, vì ca nào của sinh viên cũng kéo dài hơn mình tưởng.
# Vẽ lịch từ hạn nộp vẽ ngược lại
!hinh gantt | Hình 1. Ví dụ một mùa 10 tuần. Số tuần và loại ca thay theo khoa của bạn. | 56
- **Phục hình** đứng đầu: khám, lấy dấu, thử, gắn, chỉnh. Chậm một bước là trễ cả dây.
- **Nha chu** phải chừa thời gian **chờ mô lành** rồi mới đánh giá lại. Không ép lẹ được.
- **Trám răng** co giãn nhất, dùng để lấp khi có người bỏ hẹn.
# Tính thử bằng số
Cần 10 ca trám, còn 8 tuần làm việc. Giả sử cứ 4 người hẹn thì 1 người bận. Vậy phải hẹn khoảng **13–14 người**, tức gần **2 người mỗi tuần**, ngay từ tuần đầu. Nghe nhiều, mà để tới tuần thứ bảy mới bắt đầu thì thành **mỗi tuần bảy người**.
!noi men:soc:noi | Em tính nhẩm ra một người một tuần. Hèn gì!
# Một ca chừa bao nhiêu giờ?
Tính giờ mình làm trên mô hình, rồi **nhân đôi** cho người thật: còn hỏi bệnh, gây tê, chờ tê, chờ giảng viên, viết bệnh án. Mỗi buổi **một ca chính, một việc nhỏ** là vừa.
===
# Người ta quên hẹn, nhắc có ích không?
Có. Tổng quan Cochrane gom các thử nghiệm so tin nhắn nhắc hẹn với không nhắc[1]:
!so Tăng 14% | tỷ lệ tới hẹn khi có tin nhắn nhắc, so với không nhắc (tính tương đối) || Ngang nhau | tin nhắn và gọi điện nhắc hẹn
Bằng chứng ở mức **vừa**, và các thử nghiệm làm ở phòng khám nói chung, không riêng nha khoa.
!hinh tin | Hình 2. Ba tin nhắn mẫu. Tin nào cũng có giờ, chỗ, và một câu hỏi để người ta trả lời. | 41
# Bỏ hẹn hoài thì tìm nguyên nhân
|Lý do hay gặp|Cách gỡ|
|Quên|Nhắc trước 1 ngày và sáng hôm đó|
|Sợ đau|Hẹn đầu tiên chỉ khám và nói chuyện|
|Chờ quá lâu|Nói trước số giờ, bắt đầu đúng giờ|
|Bận đi làm|Hỏi giờ rảnh của họ trước, rồi mới coi lịch mình|
|Hết đau rồi|Giải thích: hết đau **không phải** là hết bệnh|
!noi bay:to:noi | Nó nhắn “chú tới được không ạ”, tui trả lời xong là tự nhiên nhớ luôn.
!noi nga:cuoi:noi | Dạ, nhờ câu hỏi đó. Trả lời rồi thì ít ai quên.
===
# Danh sách dự bị
Mỗi loại ca giữ sẵn **hai người** đã khám, đã có bệnh án, nhà gần. Có ai bận thì mời người kế. Nói thẳng ngay từ đầu: “Con xin số cô để khi trống lịch con mời, cô bận thì thôi ạ.” Không hẹn **hai người một giờ** để phòng hờ. Ai cũng tới thì có một người phải ngồi chờ.
# Bảng tuần của bạn
|Buổi|Ca chính|Người dự bị|Đã nhắc|Giảng viên|
|Thứ …|........|........|........|........|
|Thứ …|........|........|........|........|
|Thứ …|........|........|........|........|
!vd Ca ngắn: Còn 4 tuần, bạn thiếu một mão, ba ca trám, một ca nhổ. // **Làm trước:** bắt đầu mão **ngay tuần này**, vì cần nhiều lần hẹn nhất. // **Song song:** trám một ca mỗi tuần, đặt vào buổi chờ labo. // **Báo giảng viên từ hôm nay**, không đợi tuần cuối. Báo sớm thì còn đường điều ca.
!sai Đầu mùa rảnh, từ từ tính. => Đầu mùa là lúc **dễ xin ca nhất**. Cuối mùa ai cũng giành ghế, giành thầy cô.
!nn Tính ngược từ hạn, chừa hai tuần trống. // Ca nhiều hẹn làm trước. // Nhắc hai lần, có hai người dự bị.
!noi ship:cuoi:noi | Giao hàng tui cũng nhắn trước. Khách có nhà mới giao chớ!
'''
