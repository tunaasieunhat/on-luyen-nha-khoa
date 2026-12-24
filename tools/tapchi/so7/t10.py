from mt import *
SO, MAU = 10, TIM
HOI = ['Qua mùa chỉ tiêu mà', '*không kiệt sức*?']
TUA = 'Cái lưng của Men'
def h_ngoi():
    s = nen(420)
    for i, x in enumerate((14, 506)):
        c = 1 - i; ys = 262; s += R(x, 14, 480, 350, 18, '#F8E3DE' if c else '#DDEEE6', INK, 5) + nguoingoi(x + 104, ys, .84, c) + benhnhannam(x + (258 if c else 236), ys - (2 if c else 44), .68) + L('Cong như con tôm' if c else 'Ngồi thẳng, nâng ghế lên', x + 240, 400, 25, 'middle', dam=800)
    s += L('cổ gập', 292, 66, 20, 'start', '#A5352C', 800) + P('M286,62 L232,84', K0, D0, 4) + L('lưng tròn', 34, 60, 20, 'start', '#A5352C', 800) + P('M76,70 L92,128', K0, D0, 4) + L('miệng quá thấp', 320, 170, 20, 'start', '#A5352C', 800) + P('M340,180 L284,226', K0, D0, 4)
    s += L('đầu chỉ cúi nhẹ', 706, 66, 20, 'start', '#1F6B4E', 800) + P('M700,60 L668,68', K0, '#2E8B6B', 4) + L('khuỷu tay ngang miệng', 734, 134, 20, 'start', '#1F6B4E', 800) + P('M762,142 L742,176', K0, '#2E8B6B', 4) + L('chân chạm đất', 806, 344, 20, 'start', '#1F6B4E', 800) + P('M800,338 L738,340', K0, '#2E8B6B', 4)
    return 1000, 416, s
def h_dau():
    s = nen(210); X = lambda v: 210 + 700 * v / 60
    for i, (t, v, m) in enumerate((('Cổ', 51, '#A893DD'), ('Vai', 45.3, '#BBA9E6'), ('Thắt lưng', 42, '#CFC2EE'))): y = 20 + i * 54; s += L(t, 192, y + 28, 23, 'end', dam=800) + R(X(0), y, X(v) - X(0), 40, 9, m, INK, 4.5) + L(f'{v}%'.replace('.', ','), X(v) + 14, y + 28, 23, 'start', dam=800)
    return 1000, 190, s
HINH = dict(ngoi=h_ngoi, dau=h_dau)
GIAI = '''
> Coi sức mình như một món trong khay dụng cụ: **thiếu nó thì không làm ca**. Ngồi đúng tư thế, đứng dậy giữa hai ca, ngủ đủ, và nói ra khi thấy đuối. Kiệt sức không phải là yếu. Nó là dấu hiệu công việc đang nặng hơn sức chịu.
# Đau ở đâu, bao nhiêu người đau?
!hinh dau | Hình 1. Sinh viên nha khoa bị đau trong 12 tháng, gom 16 nghiên cứu, 3.761 người[1]. | 27
Đau tới sớm từ lúc còn đi học. Cũng tổng quan này thấy **tập thể dục** đi kèm với ít đau hơn.
# Vì sao ngồi cong thì đau?
!hinh ngoi | Hình 2. Cùng một răng, hai cách ngồi. | 57
Đầu người nặng khoảng 4–5 kg. Cúi càng sâu, cơ cổ và đĩa đệm càng phải **ghì lại** lâu. Nâng ghế người bệnh, nhờ họ nghiêng đầu, **nhìn qua gương** thì khỏi cúi.
===
# Kiệt sức nghề nghiệp là gì?
**Kiệt sức** (burnout) gồm ba mặt. Tổng quan 27 nghiên cứu ước tính khoảng **26,5%** sinh viên nha khoa, tức cứ bốn người có một[2]. Con số này dao động nhiều giữa các nơi.
|Mặt|Nghe quen không?|Thử làm|
|**Cạn năng lượng**|“Ngủ dậy vẫn mệt”|Cắt bớt một ca, ngủ đủ ba đêm liền|
|**Xa cách, thờ ơ**|“Bệnh nhân sao cũng được”|Nghỉ một buổi, nói chuyện với bạn cùng nhóm|
|**Thấy mình dở**|“Ai cũng đủ, còn mình em”|Mở sổ, đếm việc **đã làm được**, hỏi thầy cô|
# Mệt thường hay cần giúp?
- **Mệt thường**: nghỉ vài bữa thì đỡ, vẫn còn thấy vui với vài thứ.
- **Cần giúp**: mất ngủ kéo dài, khóc hoài, bỏ ăn, không còn thiết gì, sai sót liên tục, uống rượu để chịu nổi. Đi khám và nói với **người mình tin** trong tuần này.
- Nếu có lúc thấy **không muốn sống nữa**: nói ngay với người bên cạnh, đừng ở một mình, gọi **115** hoặc tới bệnh viện gần nhất.
!noi tuy:thuong:noi | Tới phòng cô lúc nào cũng được. Không cần đợi tới khi không chịu nổi.
!noi nga:cuoi:noi | Hoặc nhắn tui. Tui đem chè tới liền.
# Ba thứ giữ mình khỏi cạn
- **Giấc ngủ**: nhắm khoảng bảy giờ mỗi đêm. Thiếu ngủ thì tay chậm, mắt lộn, dễ cáu.
- **Con người**: một nhóm nhỏ để than, để đổi ca, để ăn chung. Đi một mình thì cái gì cũng nặng hơn.
- **Ý nghĩa**: mỗi tối viết một dòng “hôm nay mình giúp được ai”. Đọc lại lúc nản.
# Bạn mình đuối thì nói gì?
Hỏi thẳng, hỏi nhẹ: “Dạo này ông ngủ được không?” Nghe hết, khoan khuyên. Rồi giúp **một việc nhỏ cụ thể**: phụ một buổi, chở đi ăn, đi cùng lên gặp thầy cô.
===
# Một ngày chỉ tiêu mà vẫn còn sức
|Lúc|Làm|Mất bao lâu|
|Sáng|Ăn sáng, uống nước|15 phút|
|Trước mỗi ca|Chỉnh ghế mình, rồi chỉnh ghế người bệnh|1 phút|
|Giữa hai ca|Đứng dậy, xoay vai, ngửa cổ nhẹ, uống nước|3 phút|
|Trưa|**Nghỉ thật**, không viết bệnh án lúc ăn|30 phút|
|Chiều|Viết xong bệnh án tại chỗ, không mang về|20 phút|
|Tối|Soạn đồ, để điện thoại xa giường|15 phút|
# Bốn động tác giữa hai ca
1) Nhún vai lên tai, giữ 5 giây, thả. Năm lần.
2) Hai tay đan sau lưng, mở ngực, thở sâu ba hơi.
3) Nghiêng đầu sang từng bên, giữ 10 giây.
4) Duỗi cổ tay, xòe nắm bàn tay mười lần.
Động tác nào làm **đau hoặc tê lan xuống tay** thì ngừng và đi khám.
!vd Ca ngắn: Còn hai tuần, bạn thiếu bốn ca, ba đêm ngủ bốn tiếng. Sáng nay có ca nhổ răng cối lớn. Tay run, đọc phim hai lần vẫn lộn bên. // **Việc đúng:** báo giảng viên, **đổi sang ca nhẹ** hoặc dời hẹn. Thiếu ngủ mà nhổ răng là đem người bệnh ra thử vận may. // **Tối đó:** ngủ trước, tính lịch sau.
!sai Nghỉ là thua bạn bè. => Làm ẩu ba ca rồi phải làm lại còn chậm hơn làm kỹ hai ca.
!nn Nâng ghế người bệnh lên, đừng cúi mình xuống. // Giữa hai ca đứng dậy ba phút. // Đuối thì nói sớm, với bạn, với thầy cô, với bác sĩ.
'''
