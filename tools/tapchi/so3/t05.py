from rk import *
SO, MAU = 5, XANH
HOI = ['Không đau thì', '*có cần nhổ* không?']
TUA = 'Hai cái răng của anh Shipper'
def h_sau():
    s = nen(330, '#F8E9E3') + xh(-9, 128, 1018, 210, 30) + rs(330, 160, 1.12, 0, '#fff') + rs(560, 196, 1.05, -48, VANGR)
    s += lo_sau(420, 146, 1.25) + P('M424,108 C440,90 466,88 478,104 C470,124 446,146 434,158 C424,142 420,124 424,108 Z', '#C58F5E', INK, 3.5) + ''.join(C(x, y, 6, m, INK, 2.4) for x, y, m in ((440, 112, '#7BC950'), (456, 104, '#E0B34A'), (446, 130, '#B58AD6')))
    s += L('7', 322, 168, 34, 'middle', dam=800) + L('8', 574, 216, 34, 'middle', dam=800) + L('Lỗ sâu ở mặt xa răng 7', 40, 48, 25, dam=800) + dan(200, 60, 408, 142) + L('Kẽ kẹt thức ăn,', 690, 48, 25, dam=800) + L('bàn chải và chỉ không tới', 690, 78, 23, dam=500) + dan(684, 56, 466, 98) + L('Nhìn từ phía ngoài', 720, 270, 22, dam=600) + L('răng 7 vẫn trắng', 720, 298, 22, dam=600)
    return 1000, 330, s
HINH = dict(sau=h_sau)
GIAI = '''
> Không đau **chưa chắc là không bệnh**. Nhưng răng khôn lành, mọc thẳng, chải tới được thì cũng không bắt buộc phải nhổ. Quyết định dựa trên ba thứ: **bệnh đang có**, **nguy cơ sắp tới** và **rủi ro khi nhổ**.
# Không đau mà vẫn có bệnh
Hay gặp nhất là **sâu mặt xa răng 7**. Răng khôn nghiêng tạo một kẽ sâu, thức ăn nằm lại đó ngày này qua ngày khác.
!hinh sau | Hình 1. Răng 8 nghiêng gần tựa vào răng 7. Lỗ sâu nằm ngay dưới chỗ tựa. | 44
!so 25% | răng 7 dưới bị sâu mặt xa trong một nghiên cứu trên phim toàn cảnh[1] || 32% | trong một nghiên cứu dùng phim ba chiều[2] || 28% và 7% | khi răng khôn nghiêng gần và khi nằm ngang[3]
Ngoài sâu răng, răng khôn kẹt còn có thể gây tiêu chân răng 7, tiêu xương phía sau răng 7[3], viêm quanh thân răng, và hiếm hơn là nang quanh thân răng.
Sâu ở vị trí này thường **không đau cho tới khi gần tủy**. Vì vậy phải nhìn phim, không chờ cơn đau báo.
!vd Vì sao lỗ sâu này khó chữa?: Lỗ nằm ở mặt xa, sát hoặc dưới nướu, ngay sau lưng là răng khôn. Không có đường đưa mũi khoan vào, đặt đê khó, máu và nước bọt dễ tràn. Vì vậy thường phải **nhổ răng khôn trước, trám răng 7 sau**.
!noi ship:soc:noi | Vậy là giữ cái răng không xài để mất cái đang xài hả?
===
# Răng khôn lành thì nhổ trước cho chắc, hay để?
Đây là chỗ y văn còn tranh cãi, và ta nên nói thật với bệnh nhân:
- **Cochrane 2020**: chưa đủ bằng chứng để kết luận nên nhổ hay nên để răng khôn kẹt không triệu chứng, không bệnh[4].
- **NICE (Anh, 2000)**: khuyên ngưng nhổ phòng ngừa răng khôn kẹt không có bệnh. Chỉ nhổ khi có bệnh, ví dụ sâu không trám được, áp xe, nang, tiêu răng[5].
- Một nghiên cứu theo dõi gợi ý để lại răng khôn kẹt có thể làm tăng nguy cơ viêm nha chu ở răng 7 về lâu dài, nhưng bằng chứng rất không chắc chắn[4].
|Nghiêng về **nhổ**|Nghiêng về **để lại**|
|Viêm quanh thân răng tái phát|Mọc thẳng, có răng đối, chải tới được|
|Sâu, bệnh tủy không giữ được|Nằm sâu trong xương, không thông với miệng, phim yên|
|Răng 7 bị sâu, tiêu chân hoặc tiêu xương|Chân răng ôm ống răng dưới, nguy cơ tê cao|
|Có nang, u quanh răng|Người lớn tuổi, bệnh nền nặng|
|Răng nghiêng gần đã ló ra miệng, không giữ sạch được|Có thể dùng làm trụ hoặc để ghép về sau|
# Để lại thì phải theo dõi
Khám răng khôn trong mỗi lần khám định kỳ. Hỏi triệu chứng, thăm mặt xa răng 7, chụp phim khi có lý do. “Để” không có nghĩa là quên.
# Răng khôn có ích gì không?
Có khi có. Răng khôn mọc thẳng vẫn nhai được. Nó còn có thể được **ghép răng tự thân**, tức là chuyển sang chỗ một răng cối đã mất. Với răng khôn đã đóng chóp, tỷ lệ răng còn lại sau một năm khoảng 93,6%[6]. Đây là kỹ thuật cần chọn ca kỹ và theo dõi lâu, không phải răng nào nhổ ra cũng đem ghép được.
!noi men:to:noi | Vậy nhổ hay để cũng đều có lý do hết hả cô?
!noi tuy:cuoi:noi | Ừ. Bác sĩ giỏi không phải người nhổ nhiều, mà là người nói được vì sao nhổ, vì sao để.
===
!vd Ca ngắn: Anh Shipper, 27 tuổi, không đau gì. Răng 48 mọc thẳng, có răng đối, không sâu. Răng 38 nằm ngang, ló một góc ra miệng. Phim: mặt xa răng 37 có vùng thấu quang tới nửa ngoài ngà. // **Răng 48:** lành, có ích, giữ sạch được. Để lại, khám định kỳ. // **Răng 38:** đang làm hỏng răng 37. Nên nhổ. // **Răng 37:** trám mặt xa sau khi nhổ răng 38, lúc đó mới có đường vào.
# Nói chuyện với bệnh nhân trong bốn câu
1) “Răng này **đang** gây chuyện gì?” Cho xem phim, chỉ tận chỗ.
2) “Nếu **để** thì có thể xảy ra gì, và khả năng nhiều hay ít?”
3) “Nếu **nhổ** thì rủi ro là gì?” Sưng, đau, khô ổ răng, tê.
4) “Anh chị lo điều gì nhất?” Rồi cùng quyết định.
# Hiểu lầm hay gặp
!sai Không đau là không cần chụp phim. => Sâu mặt xa răng 7 thường im lặng cho tới khi gần tủy.
!sai Còn trẻ thì nhổ hết bốn cái cho khỏi lo về sau. => Nhổ cũng có biến chứng. Xét từng răng, không nhổ theo bộ.
!sai Nhổ răng khôn làm yếu thần kinh, giảm trí nhớ. => Không có cơ sở. Răng khôn không nối với chức năng nhớ của não.
!nn Hỏi bệnh, nguy cơ và rủi ro, đừng chỉ hỏi đau. // Răng khôn nghiêng gần: luôn soi mặt xa răng 7. // Để lại thì phải có hẹn khám lại.
'''
