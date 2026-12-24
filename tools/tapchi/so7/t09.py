from mt import *
SO, MAU = 9, '#5F6B7E'
HOI = ['Thiếu một ca,', '*ký mượn* được không?']
TUA = 'Chữ ký mượn'
def h_doc():
    s = nen(320); ds = (('Mượn một chữ ký', '“một lần thôi mà”', '#DDE3EA'), ('Quen tay', 'lần sau dễ hơn', '#F6E3B4'), ('Ra trường', 'sổ đủ, tay chưa quen', '#F6CDB4'), ('Người bệnh lãnh', 'họ không biết vì sao', '#EDB0A6')); s += P('M20,86 L980,250 V300 H20 Z', '#EFE6D2', INK, 5)
    for i, (t, p, m) in enumerate(ds): x = 26 + i * 240; y = 22 + i * 41; s += R(x, y, 226, 92, 14, m, INK, 5) + L(t, x + 113, y + 40, 23, 'middle', dam=800) + L(p, x + 113, y + 69, 18.5, 'middle', dam=600)
    return 1000, 306, s
def h_cua():
    s = nen(300); W_ = 314
    for i, (n, t, p, q) in enumerate(((1, 'Nếu không có sổ,', 'mình có làm việc này', 'cho người này không?'), (2, 'Mình có dám nói', 'lý do thật với người', 'bệnh không?'), (3, 'Mình có dám ghi', 'lý do đó vào bệnh án', 'cho thầy cô đọc không?'))):
        x = 14 + i * 329; s += R(x, 14, W_, 176, 18, '#fff', INK, 5) + C(x + 42, 56, 28, '#8E9BB0', INK, 5) + f'<text class="to" x="{x+42}" y="70" font-size="38" text-anchor="middle" fill="#fff">{n}</text>' + L(t, x + 86, 64, 23, 'start', dam=800) + L(p, x + W_ / 2, 116, 22, 'middle', dam=600) + L(q, x + W_ / 2, 148, 22, 'middle', dam=600)
    return 1000, 284, s + R(120, 212, 340, 58, 14, '#CFE7DE', INK, 5) + L('Ba câu đều CÓ: làm được', 290, 249, 22, 'middle', dam=800) + R(540, 212, 340, 58, 14, '#F2BDB2', INK, 5) + L('Một câu KHÔNG: dừng lại', 710, 249, 22, 'middle', dam=800)
HINH = dict(doc=h_doc, cua=h_cua)
GIAI = '''
> Không. Ký khống là **làm giả hồ sơ y tế**, vì sổ chỉ tiêu nói rằng một người thật đã được bạn chữa. Khoan một cái răng lành cho đủ ô còn nặng hơn: đó là **làm hại người bệnh**. Thiếu ca thì báo sớm. Báo sớm thì luôn còn đường.
# Con dốc bắt đầu từ một chữ ký
!hinh doc | Hình 1. Ai trượt cũng nghĩ mình chỉ bước một bước. | 40
# Có phổ biến không? Có. Có ổn không? Không
!so 65,6% | sinh viên nha khoa ở một trường tại Iran nhận từng gian lận ít nhất một lần[1] || 92,2% | sinh viên nha khoa ở một trường Hàn Quốc nhận từng làm ít nhất một trong 28 hành vi[2]
Hai khảo sát tự khai, tính cả chuyện như chép bài, nên **không phải** tỷ lệ ký khống. Ở Ecuador, giảng viên và sinh viên **đánh giá khác nhau** về mức nặng nhẹ của việc giả chữ ký, điều trị không cần thiết[3].
# Bốn kiểu gian lận ở lâm sàng
- **Ký khống**: không làm mà có chữ ký.
- **Mượn ca**: bạn làm, tên mình.
- **Sửa hồ sơ**: thêm bớt cho khớp với sổ.
- **Điều trị thừa**: làm vì ô trống, không vì cái răng.
!noi be:lolang:noi | Vậy ô kem thứ mười của con là kiểu số một hả cô?
===
# Ba câu tự hỏi trước khi làm một ca
!hinh cua | Hình 2. Hỏi nhanh trong đầu, trước khi cầm tay khoan. | 41
# Cái bẫy “điều trị thừa”
|Thấy|Dễ bị dụ làm|Nên làm|
|Đốm trắng, bề mặt còn nhẵn|Khoan trám|Dạy chải, **fluor**, theo dõi|
|Rãnh đen, không mềm, phim sạch|Mở rộng rồi trám|Theo dõi, trám bít hố rãnh nếu có chỉ định|
|Miếng trám cũ đổi màu, còn kín|Thay miếng mới|Đánh bóng, sửa chỗ nhỏ|
|Tủy viêm còn hồi phục|Lấy tủy cho đủ ca nội nha|**Giữ tủy sống**|
|Răng khôn mọc thẳng, chải được|Nhổ cho có ca|Để yên, theo dõi|
# Vùng xám: được hay không?
|Tình huống|Trả lời|
|Hai bạn cùng làm một ca|Được, nếu khoa cho và **ghi đúng ai làm bước nào**|
|Đổi bệnh nhân cho nhau|Được, khi người bệnh đồng ý và giảng viên biết|
|Làm đúng mà quên xin ký hôm đó|Báo giảng viên, ký bổ sung **đề ngày thật**|
|Nhờ bạn ký giùm vì thầy cô bận|Không|
===
# Thiếu ca thật, đi đường nào?
1) **Báo ngay khi thấy sẽ thiếu**, đừng đợi ba ngày cuối.
2) Xin **danh sách chờ** của phòng khám.
3) Xin chuyển ca từ bạn đã đủ, **công khai**, có người bệnh đồng ý.
4) Xin thêm buổi, xin gia hạn, hoặc hỏi **ca thay thế** mà khoa chấp nhận.
5) Chấp nhận **học bù**. Trễ vài tuần rẻ hơn mất uy tín cả đời nghề.
!vd Tin nhắn mẫu gửi giảng viên: “Thưa cô, em là …, lớp …. Em còn thiếu 2 ca trám loại II, hạn ngày …. Em có 1 bệnh nhân hẹn thứ năm, còn 1 ca chưa có. Em xin cô cho em vào danh sách chờ hoặc thêm một buổi. Em gửi kèm hình sổ hiện tại.” // **Vì sao tin này được việc:** nói thiếu **bao nhiêu**, đã làm gì, và xin **một việc cụ thể**.
!vd Ca ngắn: Bạn thân nhờ bạn cho mượn một ca đã làm vì “rớt là ở lại một năm”. // **Khó ở chỗ:** mình thương bạn. // **Giúp thật:** nhường một bệnh nhân của mình, đi cùng bạn lên gặp giảng viên, phụ bạn hôm đó. Mượn chữ ký thì **cả hai** cùng làm giả.
!sai Ai cũng làm, không làm thì thiệt. => Ra trường, người bệnh không hỏi sổ của bạn. Họ chỉ gặp **bàn tay** của bạn.
!sai Thầy cô biết mà không nói là cho phép. => Im lặng không phải là đồng ý. Hỏi thẳng một câu là rõ.
!nn Ký khống là làm giả hồ sơ y tế. // Không có sổ mà vẫn làm thì mới là đúng chỉ định. // Thiếu ca: báo sớm, xin việc cụ thể.
'''
