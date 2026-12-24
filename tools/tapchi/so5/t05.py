from ic import *
SO, MAU = 5, '#C8388B'
HOI = ['Cắm implant rồi, sao', 'phải *đợi mấy tháng*?']
TUA = 'Bê tông chưa khô'
def h_do():
    s = nen(430); X = lambda t: 96 + t * 70; Y = lambda v: 330 - v * 2.6
    s += R(X(1.4), 40, X(4) - X(1.4), 290, 0, '#F8D9DF', K0, 0) + ''.join(P(f'M96,{Y(v)} H{X(12)}', K0, '#E8DDC4', 3) for v in (25, 50, 75, 100)) + P(f'M96,40 V330 H{X(12)+14}', K0, INK, 5)
    f1 = lambda t: 100 / (1 + math.exp((t - 1.75) * 2.0)) * (1 / .97); f2 = lambda t: 100 / (1 + math.exp(-(t - 4.0) * 1.15)) - 1
    pt = [i * .25 for i in range(49)]
    c = lambda f, m, d=8, e='': P(tr2([(X(t), Y(max(0, min(100, f(t))))) for t in pt]), K0, m, d, e)
    s += c(f1, '#2F6C96', 8, 'stroke-dasharray="18 11"') + c(f2, '#0B7A61', 8, 'stroke-dasharray="5 11"') + c(lambda t: min(100, f1(t) + f2(t)), INK, 9)
    s += ''.join(P(f'M{X(t)},330 v10', K0, INK, 4) + L(str(t), X(t), 366, 23, 'middle', dam=700) for t in range(0, 13, 2)) + L('tuần sau khi cắm', X(6), 398, 24, 'middle', dam=800) + f'<g transform="translate(60,190) rotate(-90)">{L("độ vững", 0, 0, 24, "middle", dam=800)}</g>'
    s += L('nhờ ren bấu', X(.1), 28, 22, dam=800).replace(f'fill="{INK}"', 'fill="#2F6C96"') + dan(X(.55), 34, X(.62), 72) + L('nhờ xương mới', X(6.6), 172, 22, dam=800).replace(f'fill="{INK}"', 'fill="#0B7A61"') + dan(X(6.5), 164, X(5.4), 122) + L('cộng lại', X(8.6), 50, 23, dam=800) + nh('khúc trũng', X(2.75), 310, 122, 21) + mui(X(2.75), 286, 0, -46, D0, 8)
    return 1000, 412, s
HINH = dict(do=h_do)
GIAI = '''
> Vì lúc mới cắm, implant đứng vững nhờ **ren bấu vào xương cũ**. Muốn vững lâu dài phải nhờ **xương mới** mọc sát vào titan. Khoảng **tuần thứ hai tới thứ tư**, xương cũ đang bị dọn mà xương mới chưa kịp cứng, nên đó là lúc implant yếu nhất.
# Hai kiểu vững
- **Vững sơ cấp** (primary stability): vững cơ học. Có liền ngay lúc vặn vào, rồi **giảm dần**.
- **Vững thứ cấp** (secondary stability): vững sinh học. Lúc đầu bằng không, rồi **tăng dần** khi xương mới dính vào implant.
!hinh do | Hình 1. Đường liền là tổng độ vững. Hình vẽ theo nguyên lý, không phải số đo của một nghiên cứu. | 60
!noi men:to:noi | Giống đổ bê tông mà rút cốp pha sớm hả cô?
!noi tuy:cuoi:noi | Đúng rồi. Nhìn bên ngoài thì cứng, bên trong chưa chịu lực được.
Theo tài liệu tổng quan, vững sơ cấp chiếm ưu thế trong tuần đầu và xuống thấp nhất khoảng tuần thứ hai. Vững thứ cấp tăng nhanh từ khoảng tuần 2,5 và gần đạt mức ổn định ở tuần 5–6[1]. Có nghiên cứu đo trên người thấy độ vững thấp hơn ở mốc **ba tuần và sáu tuần**[2]. Con số mỗi nơi khác nhau, nhưng ai cũng thấy **có khúc trũng**.
===
# Trong xương diễn ra những gì?
1) **Giờ đầu:** máu đông lấp khe giữa ren và xương.
2) **Tuần đầu:** **hủy cốt bào** (osteoclast) dọn phần xương dập, xương chết do khoan.
3) **Tuần 2–4:** **tạo cốt bào** (osteoblast) đắp xương non. Xương non mềm, chưa chịu được lực mạnh.
4) **Vài tháng:** xương non được thay bằng xương trưởng thành, cứng và có hướng.
Lúc xương còn non mà implant **bị lắc**, tế bào sẽ tạo **mô xơ** thay vì xương. Có mô xơ xen giữa thì implant không bao giờ dính, phải lấy ra.
# Đợi bao lâu là đủ?
|Cách làm|Gắn răng lúc nào|Điều kiện|
|**Tức thì**|Trong vòng 1 tuần|Vững sơ cấp cao, ca chọn kỹ|
|**Sớm**|Từ 1 tuần tới 2 tháng|Xương tốt, bề mặt implant hiện đại|
|**Thông thường**|Sau 2 tháng|Dùng được cho phần lớn trường hợp|
Cách thông thường trước đây hay chờ khoảng **3 tháng ở hàm dưới, 6 tháng ở hàm trên**, vì xương hàm trên xốp hơn[4]. Nay nhiều ca chờ ngắn hơn.
Tổng quan Cochrane so ba cách và **chưa thấy khác biệt rõ** về tỷ lệ hỏng. Tác giả lưu ý muốn gắn răng sớm thì lúc cắm phải **đủ chặt**, lực vặn ít nhất khoảng **35 Ncm**[3]. Các nghiên cứu đó đã chọn sẵn những ca thuận lợi, nên không có nghĩa ai cũng gắn liền được.
!noi nga:to:noi | Vậy “trồng răng trong một ngày” không phải nói dóc, mà là nói thiếu.
!noi tuy:cuoi:noi | Đúng. Thiếu câu “nếu đủ điều kiện” và thiếu chữ “răng tạm”.
!nn Mới cắm: vững nhờ ren. Vài tháng sau: vững nhờ xương. // Tuần 2–4 yếu nhất, đừng để implant bị lắc. // Gắn răng sớm được khi vững sơ cấp cao.
===
!vd Ca ngắn: Tuần thứ ba sau khi cắm implant 46, chú Bảy quên lời dặn, cắn xương gà bên phải. Chú thấy hơi ê, sợ implant rớt. // **Khám:** nướu lành, trụ lành thương còn chặt, không lung lay, không mủ. // **Xử trí:** trấn an, dặn ăn mềm và nhai bên trái, hẹn lại hai tuần. Đo độ vững nếu có máy. // **Nếu implant xoay hoặc nhúc nhích thấy rõ:** coi như không tích hợp, lấy ra, chờ xương lành rồi tính lại.
# Lịch hẹn thường gặp
1) **Ngày cắm:** cắn gạc, chườm lạnh, uống thuốc theo toa. Không súc mạnh.
2) **7–14 ngày:** coi vết thương, cắt chỉ.
3) **2–4 tháng:** kiểm tra độ vững, chụp phim, lấy dấu.
4) **2–3 tuần sau đó:** gắn mão, chỉnh cắn, chụp phim làm mốc để so về sau.
# Gọi bác sĩ ngay khi
- Chảy máu không cầm sau khi cắn gạc 30 phút.
- **Tê môi dưới, cằm** vẫn còn sau khi thuốc tê đã hết.
- Đau hoặc sưng **tăng lên** sau ngày thứ ba, có mủ, sốt.
# Hiểu lầm hay gặp
!sai Đợi là do bác sĩ câu giờ. => Đợi là để xương mọc. Thời gian này không rút ngắn được bằng cách trả thêm tiền.
!sai Hết đau là xương đã lành. => Nướu lành trong khoảng hai tuần. Xương cần vài tháng.
!noi be:xiet:noi | Ngoại ơi, con mượn thêm ngón chân của bà Tư nữa mới đủ đếm!
'''
