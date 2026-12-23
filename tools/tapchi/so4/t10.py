from nc import *
SO, MAU = 10, TIM
HOI = ['Chải răng rồi', 'sao *còn hôi*?']
TUA = 'Men có hẹn'
def h_thanh():
    s = nen(250); x = 30; W_ = 940
    for v, m, t in ((43, '#8C78C9', '43%'), (18, '#C98AB8', '18%'), (11, '#E08A92', '11%'), (4, '#F0C9A0', ''), (16, '#A9C7D6', '16%'), (8, '#D9D4CC', '')):
        w = W_ * v / 100; s += R(x, 28, w, 84, 0, m, INK, 4) + (L(t, x + w / 2, 80, 27 if v > 12 else 23, 'middle', dam=800) if t else ''); x += w
    for i, (m, t) in enumerate((('#8C78C9', 'lớp bám trên lưỡi'), ('#C98AB8', 'lưỡi và nướu cùng lúc'), ('#E08A92', 'viêm nướu, nha chu'), ('#F0C9A0', 'chỗ khác trong miệng'), ('#A9C7D6', 'không có mùi thật'), ('#D9D4CC', 'mũi, họng, bệnh khác'))):
        X, Y = 40 + (i % 3) * 320, 146 + (i // 3) * 44; s += R(X, Y, 30, 26, 5, m, INK, 3) + L(t, X + 42, Y + 21, 21.5, dam=700)
    return 1000, 250, s
def h_luoi():
    s = nen(390)
    nd = P('M300,18 C196,20 150,92 158,184 C166,276 226,352 300,356 C374,352 434,276 442,184 C450,92 404,20 300,18 Z', '#E58F97', INK, 6)
    nd += ''.join(C(a, b, 8, '#D9707C', INK, 2.6) for a, b in ((212, 128), (238, 146), (268, 158), (300, 163), (332, 158), (362, 146), (388, 128)))
    nd += P('M196,96 C230,40 370,40 404,96 C420,150 400,214 372,236 C340,206 262,206 228,236 C200,214 180,150 196,96 Z', '#F3EBCF', '#B9A878', 4, 'opacity=".78"') + P('M300,60 V330', K0, '#C96F78', 4, 'opacity=".6"')
    s += o4(20, 14, 560, 360, nd, '#7E3A48') + dan(610, 82, 392, 110) + L('Phía sau lưng lưỡi', 620, 76, 25, dam=800) + ''.join(L(a, 620, 106 + i * 28, 20.5, dam=500) for i, a in enumerate(('gai lưỡi cao, ít cọ xát,', 'lớp bám dày nhất ở đây')))
    return 1000, 390, s + dan(610, 256, 384, 284) + L('Phía trước', 620, 250, 25, dam=800) + ''.join(L(a, 620, 280 + i * 28, 20.5, dam=500) for i, a in enumerate(('cọ vào vòm miệng và răng', 'suốt ngày nên sạch hơn')))
HINH = dict(thanh=h_thanh, luoi=h_luoi)
GIAI = '''
> Phần lớn mùi hôi đến từ **trong miệng**, nhất là **lớp bám ở phía sau lưng lưỡi** và **nướu viêm**. Vi khuẩn ở đó phân hủy chất đạm và nhả ra **khí lưu huỳnh**. Chải mặt răng thôi thì chưa đụng tới hai chỗ này.
# Khám 2.000 người than hôi miệng thì thấy gì?
!hinh thanh | Hình 1. Nguyên nhân ở 2.000 người tới một phòng khám hôi miệng tại Bỉ[1]. | 34
Cộng lại, **76%** có nguyên nhân trong miệng[1]. Điều đáng chú ý là **16%** không có mùi thật, nhưng họ vẫn tin là mình hôi. Nhóm này cần được đo cho thấy, nghe giải thích, và có khi cần gặp chuyên khoa tâm lý.
# Mùi sinh ra thế nào?
1) Thức ăn thừa, tế bào bong, máu và nước bọt có nhiều **chất đạm**.
2) Vi khuẩn **kỵ khí** (loại sống ở nơi ít oxy) phân hủy chất đạm đó.
3) Kết quả là **hợp chất lưu huỳnh bay hơi** (VSC). Hydro sulfua có mùi trứng thối. Methyl mercaptan có mùi bắp cải thối.
**Khô miệng** làm mùi đậm hơn, vì nước bọt là thứ rửa trôi vi khuẩn. Lúc ngủ nước bọt giảm, nên ai mới dậy cũng có mùi. Đó là bình thường.
!noi men:lolang:noi | Vậy sáng nào em cũng hôi là không phải bệnh?
!noi tuy:cuoi:noi | Ăn sáng, chải răng xong mà hết mùi thì là bình thường.
===
# Vì sao lại là lưng lưỡi?
!hinh luoi | Hình 2. Mặt trên của lưỡi. Vùng vàng nhạt là lớp bám. | 40
# Làm gì cho bớt hôi?
|Việc làm|Để làm gì|Bằng chứng|
|**Chữa viêm nướu, nha chu**, làm sạch kẽ răng|Bỏ ổ vi khuẩn và chỗ chảy máu|Đánh vào nguyên nhân|
|**Làm sạch lưng lưỡi**|Lấy lớp bám|Hợp lý, nhưng thử nghiệm còn nhỏ, rất không chắc chắn[2]|
|**Nước súc miệng** sát khuẩn, có kẽm|Giảm vi khuẩn, giữ bớt khí lưu huỳnh|Mức chắc chắn thấp, chưa biết loại nào hơn[2]|
|**Uống nước**, nhai kẹo không đường|Có thêm nước bọt|Đỡ tạm thời|
|Kẹo bạc hà|Che mùi|Hết kẹo là hết thơm|
# Khi nào nghĩ nguyên nhân ngoài miệng?
- Ngậm miệng, **thở ra bằng mũi vẫn hôi**: nghĩ mũi, xoang.
- Hay khạc ra hạt trắng hôi: **sỏi amidan**.
- Hơi thở mùi trái cây chín hoặc **axeton**, kèm mệt lả, khát, ói: có thể là đái tháo đường mất kiểm soát, **đi cấp cứu**.
- Bao tử ít khi là thủ phạm. Đừng uống thuốc bao tử chỉ vì hôi miệng.
!nn Hai chỗ hay quên: lưng lưỡi và kẽ răng. // Nướu viêm cũng gây hôi. // Che mùi không phải là chữa.
===
!vd Ca ngắn: Men, 22 tuổi, bạn bè nói hơi thở nặng mùi. Không hút thuốc, không khô miệng. Lưỡi phủ lớp trắng vàng ở một phần ba sau. Thức ăn kẹt ở kẽ 36–37, nướu kẽ chảy máu. Không sỏi amidan, thở mũi không mùi. // **Nhận định:** hôi miệng từ lưỡi và nướu kẽ. // **Hôm nay:** làm sạch, tập dùng chỉ, tập cạo lưỡi. // **Hẹn:** hai tuần sau, sáng đó đừng ăn hành tỏi và đừng dùng nước hoa để đánh giá mùi cho đúng.
# Cạo lưỡi mà khỏi ói
1) Thè lưỡi ra, **thở ra từ từ** hoặc nín thở.
2) Đặt cây cạo ở phía sau, vừa sức chịu, kéo **ra trước**.
3) Ba tới năm lần, nhẹ tay. Lưỡi rát hoặc chảy máu là quá mạnh.
4) Rửa cây cạo dưới vòi nước rồi để khô.
# Tự thử mùi của mình
Hà hơi vào lòng bàn tay thường không chính xác, vì mũi đã quen mùi. Cách dễ hơn: dùng **chỉ nha khoa** ở răng cối rồi ngửi sợi chỉ, hoặc **hỏi người nhà**.
# Hiểu lầm hay gặp
!sai Hôi miệng là do nóng trong người. => Phần lớn do lớp bám trên lưỡi và nướu viêm. Hai thứ này khám là thấy.
!sai Nước súc miệng càng cay càng sạch. => Cay là do cồn hoặc tinh dầu. Nhiều cồn còn làm khô miệng.
!noi be:cuoi:noi | Mai mốt con ngửi giùm chú cho. Mỗi lần một cây kẹo!
'''
