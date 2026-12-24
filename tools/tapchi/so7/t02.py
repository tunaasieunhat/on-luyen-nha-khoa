from mt import *
SO, MAU = 2, '#E0322B'
HOI = ['Kiếm bệnh nhân', '*ở đâu* cho đúng?']
TUA = 'Cả hẻm đi trốn'
def h_vong():
    s = nen(400); c, y = 250, 200
    for r, m in ((186, '#FCEDE9'), (128, '#F6CFC6'), (70, '#E9958A')): s += C(c, y, r, m, INK, 5)
    s += L('Phòng khám', c, y - 6, 18.5, 'middle', dam=800) + L('của trường', c, y + 18, 18.5, 'middle', dam=800) + L('Người quen', c, y - 94, 22, 'middle', dam=800) + L('Cộng đồng', c, y - 150, 22, 'middle', dam=800)
    for i, (t, p, q, yy, tx) in enumerate((('1. Phòng khám của trường', 'Đúng người đang cần chữa, có hồ sơ,', 'có thầy cô phân ca. Hỏi ở đây trước.', 30, c + 62), ('2. Người nhà, bạn bè, hàng xóm', 'Dễ mở lời, hay tới đúng hẹn. Mà họ dễ nể,', 'dễ giấu bệnh. Vẫn phải hỏi bệnh đủ.', 150, c + 118), ('3. Khám cộng đồng, bài đăng', 'Gặp được nhiều người. Ghi rõ mình là sinh viên,', 'mời về phòng khám, không làm tại chỗ.', 270, c + 172))):
        s += R(470, yy, 512, 104, 14, '#fff', INK, 4.5) + L(t, 490, yy + 34, 24, 'start', '#A5352C', 800) + L(p, 490, yy + 64, 20.5, 'start', dam=600) + L(q, 490, yy + 90, 20.5, 'start', dam=600) + dan(470, yy + 52, tx, y + (-30 if i == 0 else 20 if i == 1 else 60))
    return 1000, 396, s
def dt(x, tieu, ds, ok):
    m = '#CFE7DE' if ok else '#F6D9D3'; s = R(x, 14, 300, 420, 30, INK, INK, 5) + R(x + 14, 34, 272, 380, 16, '#F4F7FA', K0, 0) + R(x + 14, 34, 272, 44, 12, m, K0, 0) + L(tieu, x + 150, 63, 21, 'middle', dam=800); y = 112
    for t in ds: s += L(t, x + 30, y, 19.5, 'start', dam=600) if t else ''; y += 29
    return s
def h_bai():
    s = nen(450); s += dt(20, 'Bài đăng dở', ('NHỔ RĂNG FREE!!!', '', 'Trám, nhổ, cạo vôi', 'đều miễn phí, có', 'cà phê 100k mang về.', 'Bảo đảm không đau,', 'làm nhanh 15 phút!', 'Inbox gấp, còn 2 suất!'), 0) + dt(680, 'Bài đăng được', ('Mình là sinh viên năm 4', 'Răng Hàm Mặt.', 'Cần người có răng sâu', 'nhẹ để trám, có giảng', 'viên theo dõi.', 'Mỗi lần 2–3 giờ.', 'Khám trước rồi mới biết', 'có hợp không. Chi phí:', 'theo bảng của khoa.'), 1)
    for y, t, q in ((70, 'giấu chuyện mình là sinh viên', 0), (150, 'trả tiền để người ta tới', 0), (230, 'hứa điều không ai hứa được', 0)): s += L('✗ ' + t if 0 else t, 500, y + 6, 20.5, 'middle', '#A5352C', 800) + P(f'M338,{y} h-10 m-6,-9 l-14,9 l14,9', K0, D0, 5)
    for y, t in ((290, 'nói rõ ai làm, ai theo dõi'), (340, 'nói trước là lâu hơn'), (390, 'không hứa trước khi khám')): s += L(t, 500, y + 6, 20.5, 'middle', '#1F6B4E', 800) + P(f'M660,{y} h6 m2,-9 l12,9 l-12,9', K0, '#2E8B6B', 5)
    return 1000, 450, s
HINH = dict(vong=h_vong, bai=h_bai)
GIAI = '''
> Bắt đầu từ **phòng khám của trường**, vì ở đó là người đang cần chữa. Người quen là vòng thứ hai. Đi đâu cũng phải nói thật ba chuyện: **mình là sinh viên, có thầy cô theo dõi, làm lâu hơn bình thường**. Không trả tiền, không hứa bậy, không khám giữa đường.
# Ba vòng để tìm
!hinh vong | Hình 1. Đi từ vòng trong ra vòng ngoài. | 56
# Vì sao không trả tiền cho người bệnh?
Người nhận tiền rồi thì **khó nói “không”**: đau cũng ráng, muốn dừng cũng ngại. Có người giấu bệnh để khỏi mất khoản đó. Còn người làm thì dễ chọn ca theo ô trống, không theo răng. Hỗ trợ **tiền xe hay miễn phí dịch vụ** thì hỏi quy định của khoa, làm công khai, ai cũng như ai.
# Khám cộng đồng thì làm tới đâu?
Khám, ghi nhận, dặn chải răng, **mời về phòng khám**. Không cạo vôi hay nhổ răng tại chỗ khi chưa có bệnh án, phim, chỗ tiệt khuẩn và giảng viên.
!noi be:nham:noi | Hèn gì hôm bữa chú Men coi răng con bằng đèn điện thoại!
===
# Đăng tin sao cho đàng hoàng?
!hinh bai | Hình 2. Cùng một nhu cầu, hai cách nói. | 58
- **Không đăng hình** miệng, mặt, phim của người bệnh khi chưa được họ đồng ý.
- **Không chẩn đoán qua hình** gửi tin nhắn. Mời họ tới khám.
- Tin nhắn về sức khỏe là **chuyện riêng**, không chụp màn hình gửi nhóm.
# Luật nói gì về sinh viên thực hành?
Nghị định 111/2017 quy định đào tạo thực hành ngành sức khỏe[1]:
|Điều|Nội dung|
|Điều 3|Bảo đảm **an toàn, tôn trọng, giữ bí mật** cho người bệnh|
|Điều 8|Một người dạy kèm cùng lúc **tối đa 10 sinh viên** đại học|
|Điều 9|Cùng lúc **không quá 3 người học trên 1 ghế răng**|
|Điều 17|Người học làm chuyên môn **vừa năng lực**, dưới sự giám sát của người dạy thực hành|
Không có người giám sát thì **không có ca nào hết**, dù bệnh nhân đã gật đầu.
!noi men:to:noi | Vậy ba đứa mình bu quanh cô Tư là vừa đủ luật hả?
!noi tu:liec:noi | Đủ luật mà không đủ không khí đó con!
===
# Bốn câu phải nói trước khi mời ai lên ghế
1) “Em là **sinh viên năm …**, có thầy/cô … theo dõi và kiểm tra từng bước.”
2) “Làm ở đây **lâu hơn** phòng khám ngoài, khoảng … giờ, có khi … lần hẹn.”
3) “Em khám trước. Nếu ca **không hợp với em**, em chuyển cho bác sĩ.”
4) “Cô chú **muốn dừng lúc nào cũng được**, không ai buồn.”
Nói xong thì **im lặng** cho người ta nghĩ. Gật đầu vì ngại không phải là đồng ý.
# Bệnh nhân là người nhà thì khác gì?
|Dễ quên|Làm cho đúng|
|Bỏ qua hỏi bệnh vì “biết hết rồi”|Hỏi đủ như người lạ, ghi đủ bệnh án|
|Người nhà nể, đau không nói|Hẹn trước dấu hiệu **giơ tay là dừng**|
|Làm ở nhà cho tiện|Chỉ làm ở phòng khám, có giảng viên|
!vd Ca ngắn: Bạn nhờ dì ruột làm ca nhổ răng. Dì nói “dì khỏe re, làm lẹ đi con”. Hỏi kỹ mới biết dì đang uống thuốc chống đông sau đặt stent. // **May nhờ hỏi:** ca này cần hội chẩn, không phải ca tập. // **Cách nói với dì:** “Con thương dì nên con không làm ẩu. Để con nhờ bác sĩ coi thuốc trước.”
!sai Miễn phí thì người ta phải chịu. => Miễn phí không đổi được **quyền được biết, được từ chối, được an toàn**.
!nn Phòng khám trường trước, người quen sau, cộng đồng thứ ba. // Nói thật: sinh viên, có giám sát, lâu hơn. // Không trả tiền, không hứa, không khám giữa đường.
!noi bay:cuoi:noi | Hỏi đàng hoàng vậy thì mở cửa! Vô uống miếng trà đi con.
'''
