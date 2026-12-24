from ts import *
SO, MAU = 9, '#5F6B7E'
HOI = ['Mua khay niềng trên', 'mạng *được không*?']
TUA = 'Niềng răng giao tận nhà'
def h_ra():
    s = nen(400); W_ = 318
    for i, (t, p) in enumerate((('Răng nằm trong xương', 'xương bọc cả hai mặt'), ('Bị đẩy ra khỏi xương', 'mất xương mặt ngoài, nướu tụt'), ('Thun tự đeo tuột vào nướu', 'trôi dần về phía chóp'))):
        x = 14 + i * 327; c = x + (150 if i else 112); q = 0 if i != 1 else 17; yn = 122 if i != 1 else 176
        nd = P(f'M{c-62},330 C{c-70},240 {c-60},170 {c-40},132 C{c-34},120 {c-26},116 {c-18},122 L{c+14},{yn-4} C{c+30},{yn-8} {c+40},{yn+10} {c+48},{yn+40} C{c+66},240 {c+72},290 {c+70},330 Z', NUOU, INK, 5) + P(f'M{c-48},330 C{c-52},250 {c-44},200 {c-34},158 C{c-30},148 {c-24},148 {c-20},156 L{c+4},250 L{c+20},{156 if i != 1 else 268} C{c+26},{148 if i != 1 else 258} {c+30},{150 if i != 1 else 262} {c+34},{170 if i != 1 else 276} C{c+48},240 {c+56},290 {c+54},330 Z', '#F1DFB2', '#B8955A', 5)
        nd += cuaben(c + (-4 if i != 1 else 30), 34 if i != 1 else 40, 1.08, q if i == 1 else 0, 0)
        if i == 0: nd += L('lưỡi', x + 24, 60, 23, 'start', dam=700) + L('môi', x + 294, 60, 23, 'end', dam=700) + L('xương mặt', x + 296, 200, 21, 'end', dam=800) + L('ngoài, rất', x + 296, 226, 21, 'end', dam=800) + L('mỏng', x + 296, 252, 21, 'end', dam=800) + dan(x + 236, 244, c + 38, 216)
        elif i == 1: nd += mui(x + 34, 70, 74, 0, D0, 10) + L('lộ chân', x + 304, 148, 22, 'end', dam=800) + dan(x + 218, 144, c + 18, 162)
        else: nd += E(c - 2, 178, 34, 11, K0, INK, 13) + E(c - 2, 178, 34, 11, K0, '#E5567A', 8) + mui(x + 262, 96, 0, 78, D0, 9) + L('thun', x + 262, 206, 23, 'middle', dam=800)
        s += o4(x, 12, W_, 306, nd) + L(t, x + W_ / 2, 356, 24, 'middle', dam=800) + L(p, x + W_ / 2, 386, 21, 'middle', dam=600)
    return 1000, 400, s
HINH = dict(ra=h_ra)
GIAI = '''
> Không nên. Khay mua trên mạng không biết chân răng bạn nằm đâu, nướu có viêm không, xương có đủ không. Đẩy mù thì răng có thể lệch khớp cắn, tụt nướu, thậm chí **rụng**. Rẻ hay mắc không phải vấn đề. Vấn đề là **không ai khám và theo dõi**.
# Đẩy sai thì hại chỗ nào?
!hinh ra | Hình 1. Răng cửa dưới cắt dọc, môi ở bên phải. Dây chằng không vẽ cho dễ nhìn. | 57
- Xương mặt ngoài răng cửa dưới **mỏng như vỏ trứng**. Đẩy răng ra quá thì xương mất và nướu tụt theo.
- **Thun tự quấn** vào hai răng cửa cho khít kẽ là trò nguy hiểm nhất. Răng thuôn về phía chóp nên thun **trượt vào dưới nướu**, cắt đứt dây chằng và làm tiêu xương. Đã có báo cáo ca mất răng vì vậy[1].
# Cơ quan quản lý nói gì?
**FDA** (Hoa Kỳ) lưu ý: khay niềng bán thẳng cho người dùng mà không có nha sĩ giám sát là **chưa được cho phép**. Nguy cơ gồm khớp cắn lệch, răng chạy ngoài ý muốn, đau và mất răng[2].
!so 41,3% | gặp trục trặc về khớp cắn[3] || 29,8% | đau[3] || 26,6% | có vấn đề nha chu[3]
Ba số trên lấy từ **104 báo cáo sự cố** gửi về FDA. Đây là nhóm **đã có chuyện mới báo**, nên không dùng để tính nguy cơ chung.
===
# So hai con đường
|Bước|Niềng đúng|Niềng giao tận nhà|
|**Khám**|Coi sâu răng, nha chu, khớp cắn, khớp hàm|Tự chụp hình bằng điện thoại|
|**Phim**|Toàn cảnh, sọ nghiêng, thêm phim khi cần|Không có|
|**Kế hoạch**|Giải thích, ký đồng ý, nói rõ rủi ro|Hứa “ba tháng là đều”|
|**Theo dõi**|Hẹn 4–8 tuần, chụp phim lại|Nhắn tin|
|**Khi có chuyện**|Có người chịu trách nhiệm|Khóa trang, đổi số|
# Mắc cài thời trang thì sao?
Mắc cài dán cho đẹp ở tiệm làm tóc, làm móng dùng **keo và dây không rõ nguồn**. Dây vẫn có lực, nên răng vẫn chạy, mà không ai định hướng. Keo dán làm khó chải và dễ sâu. Mắc cài rớt có thể **nuốt hoặc hít vào phổi**.
# Kiểm tra trước khi đặt cọc
1) Người điều trị có **giấy phép hành nghề** răng hàm mặt không? Tên trên giấy có đúng người đang làm cho mình không?
2) Cơ sở có **giấy phép hoạt động**, phạm vi có chỉnh nha không?
3) Có **khám, chụp phim, làm hồ sơ** trước khi báo giá không?
4) Có **bản kế hoạch và chi phí** bằng giấy không?
Luật Khám bệnh, chữa bệnh 2023 buộc người khám chữa bệnh phải có giấy phép hành nghề[4]. Báo trong nước từng ghi nhận người niềng bị chân răng ra ngoài xương, phòng khám đóng cửa giữa chừng[5].
# Nghe mấy câu này thì nên dè chừng
- “Khỏi chụp phim, nhìn là biết.”
- “Ba tháng là xong, ca nào cũng vậy.”
- “Đóng đủ tiền hôm nay mới có giá này.”
- “Bác sĩ bận, bạn phụ tá gắn cho cũng được.”
!noi men:nham:noi | Nghe câu thứ ba là em hay mềm lòng nhất.
===
# Nếu lỡ mang khay mua mạng rồi?
1) **Ngừng đeo.** Giữ lại khay, hộp, hình chụp, hóa đơn.
2) Đi khám nha khoa: chụp phim, đo túi nướu, coi răng nào lung lay, khớp cắn đổi ra sao.
3) Nếu lung lay nhiều hay chảy mủ thì đi **trong ngày**.
4) Đừng giấu bác sĩ. Biết đã đeo bao lâu mới đoán được răng đang đi đâu.
!vd Ca ngắn: Bé gái 11 tuổi, hai răng cửa trên trồi dài, lung lay, nướu sưng đỏ. Mẹ đã cho uống kháng sinh hai đợt. Hỏi kỹ: bé coi mạng rồi **quấn thun buộc tóc nhỏ** cho hết thưa, sáng dậy không thấy thun nữa. // **Nghĩ tới liền:** thun nằm trong túi nướu. Thun thường không hiện trên phim. // **Xử trí:** gây tê, tìm và lấy thun ra, làm sạch, nẹp răng, theo dõi nhiều tháng. // **Bài học:** hai răng cửa trồi và viêm khu trú ở trẻ thì phải hỏi về **thun**.
# Hiểu lầm hay gặp
!sai Khay nào cũng là nhựa, mua đâu chẳng vậy. => Cái đáng tiền là **khám, kế hoạch và theo dõi**, không phải miếng nhựa.
!sai Niềng chỗ xa một lần rồi về nhà tự lo. => Mỗi 4–8 tuần phải có người coi. Chọn chỗ **đi lại được**.
!nn Không khám, không phim, không người theo dõi: đừng niềng. // Đừng tự quấn thun vào răng. // Hỏi giấy phép trước khi hỏi giá.
!noi tu:cuoi:noi | Ai cần khuôn rau câu hình răng thì ghé tui, khỏi cần giấy phép!
'''
