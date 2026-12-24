from ic import *
SO, MAU = 7, CAM
HOI = ['Tiểu đường, thuốc lá,', 'loãng xương: *cắm được không*?']
TUA = 'Ba người chờ trước cửa'
def h_vong():
    s = nen(352)
    for i, (t, u) in enumerate((('Bình thường', 'dọn xương cũ, đắp xương mới, nhịp nhàng'), ('Dùng thuốc chống tiêu xương', 'đội dọn dẹp nghỉ, xương cũ ở lại'))):
        x = 14 + i * 492; w = 476; nd = R(x - 6, 0, w + 12, 400, 0, '#F4E4BA', K0, 0) + P(f'M{x-6},{226} H{x+w+6} V400 H{x-6} Z', XUONG, '#B8955A', 5)
        if not i:
            nd += P(f'M{x+70},{224} C{x+84},{262} {x+168},{264} {x+186},{224} Z', '#F4E4BA', '#B8955A', 5) + P(f'M{x+290},{228} C{x+306},{262} {x+392},{262} {x+408},{228} Z', '#FBEFCF', '#B8955A', 4) + li('hcb', x + 128, 168, .82, 'gian', 'cuoito', None, ngh=1)[0] + li('tcb', x + 350, 172, .82, 'cuoi', 'cuoi', None, ngh=1)[0] + mui(x + 206, 170, 66, 0, D0, 8)
            nd += nh('hủy cốt bào', x + 128, 92, 120, 21) + nh('tạo cốt bào', x + 350, 76, 120, 21)
        else:
            nd += li('hcb', x + 128, 180, .82, 'nham', 'o', None, ngh=1)[0] + li('tcb', x + 350, 172, .7, 'lolang', 'mim', None, ngh=1)[0] + T('khò…', x + 262, 112, 34, X0) + nh('bị thuốc chặn', x + 128, 92, 130, 21) + ''.join(P(f'M{x+a},{b} l8,9 l-7,8 l9,8', K0, '#A5854A', 4) for a, b in ((40, 232), (104, 240), (190, 234), (262, 238), (330, 232), (400, 240), (446, 232))) + nh('vết nứt li ti không ai sửa', x + 238, 282, 250, 19)
        s += o4(x, 14, w, 282, nd) + L(t, x + w / 2, 322, 25, 'middle', dam=800) + L(u, x + w / 2, 346, 20.5, 'middle', dam=500)
    return 1000, 352, s
HINH = dict(vong=h_vong)
GIAI = '''
> Phần lớn là **được, nếu chuẩn bị đúng**. Tiểu đường thì cần đường huyết ổn. Hút thuốc thì nguy cơ hỏng implant khoảng **gấp đôi**. Uống thuốc loãng xương thì nguy cơ hoại tử xương hàm rất thấp nhưng phải nói trước. Người dùng thuốc này **liều cao để trị ung thư** thì khác hẳn.
# Ba người, ba loại nguy cơ
|Tình trạng|Lo điều gì?|Số liệu|
|**Đái tháo đường**|Lành chậm, dễ nhiễm trùng|Phân tích gộp 2013 chưa thấy implant hỏng nhiều hơn rõ rệt[3]|
|**Hút thuốc**|Mạch co, mô thiếu oxy, xương tiêu thêm|Nguy cơ hỏng gấp **2,2 lần**[1]; tổng hợp mới hơn cũng cho kết quả tương tự[2]|
|**Thuốc chống tiêu xương, liều loãng xương**|Hoại tử xương hàm do thuốc|Dưới **0,05%** người dùng[4]|
|**Thuốc chống tiêu xương, liều ung thư**|Như trên, nặng hơn|Dưới **5%**, cao hơn hẳn nhóm trên[4]|
|**Đã xạ trị vùng hàm**|Xương nghèo máu nuôi|Nguy cơ hỏng gấp **2,3 lần**[3]|
# Khói thuốc phá implant bằng cách nào?
- **Nicotin** làm mạch máu nhỏ co lại, máu tới nướu và xương ít đi.
- **Khí CO** chiếm chỗ oxy trong hồng cầu, mô lành chậm.
- **Bạch cầu** làm việc kém, nướu dễ viêm mà lại ít chảy máu nên khó thấy.
# Đọc con số của người tiểu đường cho đúng
Con số của người tiểu đường ở bảng trên đến từ những nghiên cứu phần lớn nhận những người đã **kiểm soát đường huyết**. Nó không có nghĩa là đường huyết 15 vẫn cắm được.
!noi men:to:noi | Vậy câu hỏi đúng không phải là “có bệnh gì”, mà là “bệnh đang ổn không”.
===
# Thuốc loãng xương dính gì tới xương hàm?
Xương luôn được thay mới: **hủy cốt bào** dọn xương cũ, **tạo cốt bào** đắp xương mới. Người loãng xương dọn nhiều hơn đắp. Thuốc **bisphosphonate** (alendronate, zoledronate) và **denosumab** kìm hủy cốt bào lại, nhờ đó giảm gãy xương.
!hinh vong | Hình 1. Vì sao thuốc giữ xương lại có thể làm xương hàm khó lành. | 50
Xương hàm thay mới nhanh, lại nằm sát vi khuẩn trong miệng. Khi nhổ răng hay cắm implant mà việc dọn dẹp bị chậm, xương chết có thể nằm lại và lộ ra. Đó là **hoại tử xương hàm do thuốc** (MRONJ). Chẩn đoán khi đủ ba điều[4]:
1) Đang hoặc từng dùng thuốc chống tiêu xương (có thể kèm thuốc chống tạo mạch, điều hòa miễn dịch).
2) Xương hàm **lộ ra hoặc dò được** qua lỗ dò, kéo dài **trên 8 tuần**.
3) Không có xạ trị vào hàm, không có di căn vào hàm.
# Có phải ngưng thuốc trước khi cắm không?
Nhóm chuyên gia quốc tế về hoại tử xương hàm năm 2025 gợi ý **không cần ngưng** thuốc loãng xương trước khi đặt implant, nhưng ghi rõ chứng cứ rất yếu[5]. Riêng **denosumab** mà tự ý bỏ mũi tiêm thì dễ gãy đốt sống dồn dập. Mọi thay đổi phải do bác sĩ kê thuốc quyết định.
!nn Hút thuốc: nguy cơ hỏng khoảng gấp đôi. // Thuốc loãng xương: nguy cơ thấp, phải nói trước. Liều ung thư: tránh cắm. // Không ai được tự ngưng thuốc.
===
!vd Ca ngắn: Ba người, ba kế hoạch. // **Chú Bảy**, HbA1c từ 8,6% xuống 7,1% sau sáu tháng. Cắm được. Hẹn buổi sáng, ăn uống và dùng thuốc như thường, thử đường huyết trước khi làm. // **Anh Shipper**, bỏ thuốc 40 ngày. Ngừng càng lâu càng tốt. Khuyên không hút lại ít nhất tới khi xương lành, tốt nhất là bỏ luôn. // **Bà Tám**, 72 tuổi, alendronate mỗi tuần, ba năm. Bà mang hàm toàn bộ, tính hai implant cho hàm dưới. Bàn với bác sĩ kê thuốc, giải thích nguy cơ, ký đồng ý, theo dõi lành thương kỹ hơn.
# Hỏi gì ở lần khám đầu?
1) Bệnh gì, **đang kiểm soát tới đâu**? Xem xét nghiệm gần nhất.
2) Có uống hay **tiêm, truyền thuốc cho xương** không? Tên gì, để trị gì, bao lâu rồi?
3) Có đang dùng thuốc chống đông, corticoid, hóa trị không?
4) Đã từng **xạ trị** vùng đầu cổ chưa? Hút mấy điếu một ngày?
# Khi nào thì nên hoãn, hoặc đừng cắm?
- Mới nhồi máu cơ tim, đột quỵ. Đường huyết đang rất cao.
- Đang truyền thuốc chống tiêu xương **liều ung thư**, đang hóa trị.
- Nha chu chưa chữa, miệng không chải sạch được.
- **Trẻ còn đang lớn.** Xương hàm phát triển mà implant đứng yên, răng sẽ bị thụt lại.
# Hiểu lầm hay gặp
!sai Tiểu đường là cấm cắm implant. => Kiểm soát tốt thì cắm được. Cần theo dõi nướu kỹ hơn.
!sai Bỏ thuốc lá một tuần trước khi cắm là đủ. => Nướu và xương cần vài tháng để lành. Hút lại giữa chừng thì nguy cơ quay lại.
!noi tam:cuoi:cuoito | Tui già rồi mà còn được xếp hàng chung với tụi nhỏ, vui ghê!
'''
