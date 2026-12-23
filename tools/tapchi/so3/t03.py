from rk import *
SO, MAU = 3, '#1398C7'
HOI = ['Vì sao nó *sưng* rồi hết,', 'hết rồi lại sưng?']
TUA = 'Đêm trước ngày thi'
def h_tui():
    s = nen(400, '#F8E9E3') + P('M-9,196 C120,186 250,206 330,196 L420,196 C520,190 560,150 640,150 C740,150 800,190 1010,190 V409 H-9 Z', '#F2AAB1', INK, 5) + P('M-9,234 C160,226 300,244 1009,228 V409 H-9 Z', '#F1DFB2', '#C9A96A', 4)
    s += rs(236, 220, 1.12, 0, '#fff', '7') + rs(480, 236, 1.08, -10, VANGR, '8')
    # túi và lợi trùm
    s += P('M470,128 C520,112 556,118 590,140 C612,156 612,206 590,236 C584,204 588,170 566,156 C536,140 500,144 470,150 Z', '#8E4A57', K0, 0, 'opacity=".55"')
    s += P('M430,112 C500,70 610,84 654,150 C668,182 640,226 602,244 C612,206 608,166 584,146 C540,118 480,124 440,138 C424,134 420,120 430,112 Z', '#E2707C', INK, 6)
    s += ''.join(C(x, y, 7, m, INK, 2.5) for x, y, m in ((486, 138, '#7BC950'), (516, 134, '#E0B34A'), (546, 140, '#7BC950'), (570, 152, '#B58AD6'), (586, 178, '#7BC950'), (588, 208, '#E0B34A'))) + P('M500,150 l14,4 l-4,10 l-12,-4 Z M560,166 l12,6 l-6,9 l-10,-5 Z', '#C58F5E', INK, 2.5)
    s += G('translate(560,18) scale(1,.62)', P('M-120,-30 C-112,40 -80,86 -46,80 C-20,74 -6,48 10,48 C30,48 44,84 72,80 C104,74 120,30 126,-30 Z', '#fff', INK, 6)) + L('răng đối diện', 562, 30, 21, 'middle', dam=600)
    s += L('Lợi trùm sưng', 760, 92, 25, dam=800) + dan(756, 86, 640, 122) + L('Túi quanh thân răng:', 760, 134, 23, dam=700) + L('thức ăn, vi khuẩn mắc lại', 760, 162, 22, dam=500) + dan(756, 132, 592, 196) + L('nướu', 40, 222, 21, dam=600) + L('xương', 40, 300, 21, dam=600)
    return 1000, 400, s
HINH = dict(tui=h_tui)
GIAI = '''
> Đó là **viêm quanh thân răng** (pericoronitis). Nướu phủ một phần răng khôn tạo thành cái túi. Thức ăn và vi khuẩn mắc trong túi mà bàn chải không tới. Đợt viêm dịu đi khi túi được làm sạch, nhưng **cái túi vẫn còn đó** nên nó quay lại.
# Cái túi dưới lợi trùm
**Lợi trùm** (operculum) là vạt nướu phủ lên một phần mặt nhai của răng mọc chưa hết. Khe giữa lợi trùm và thân răng rất khó làm sạch.
!hinh tui | Hình 1. Lợi trùm sưng lên thì bị răng đối diện cắn trúng, càng cắn càng sưng. | 58
1) Thức ăn và mảng bám **mắc lại** dưới lợi trùm.
2) Khe sâu, ít oxy, hợp cho vi khuẩn kỵ khí phát triển.
3) Nướu viêm và sưng. Răng khôn hàm trên cắn vào làm loét thêm[1].
4) Đau nên không dám chải. Càng không chải thì càng viêm.
!so 95% | ca viêm quanh thân răng nằm ở răng khôn hàm dưới[1] || 20–29 tuổi | là nhóm hay gặp nhất, đúng lúc răng khôn đang mọc[1]
Đợt cấp hay bùng lên lúc mệt, thức khuya, cảm cúm hoặc bỏ chải răng vài hôm. Mùa thi hội đủ cả bốn.
===
# Nhẹ, vừa hay nặng?
|Mức|Dấu hiệu|Hướng xử trí|
|**Nhẹ**|Đau tại chỗ, nướu đỏ, há miệng bình thường|Bơm rửa dưới lợi trùm, làm sạch, thuốc giảm đau|
|**Vừa**|Có mủ, nổi hạch dưới hàm, há miệng hơi khó|Làm sạch, xem xét kháng sinh, hẹn lại sớm|
|**Nặng**|Sốt, khít hàm rõ, sưng lan ra má hoặc dưới hàm, nuốt đau|Chuyển bệnh viện ngay|
# Vì sao há miệng không được?
**Khít hàm** (trismus) là tình trạng há miệng bị hạn chế. Viêm lan tới các cơ nhai nằm sát răng khôn dưới, như cơ chân bướm trong và cơ cắn. Cơ bị kích thích thì co cứng lại. Người lớn há miệng tối đa thường trên 35–40 mm. Thấy số đo tụt xuống nghĩa là viêm **không còn nằm yên tại chỗ**.
# Có cần kháng sinh không?
Phần lớn là không. Hướng dẫn của cơ quan y tế Ireland (HSE) nói rõ[2]:
- **Làm sạch tại chỗ** là việc đầu tiên.
- Kháng sinh chỉ dùng khi viêm **lan rộng**, có **khít hàm**, hoặc có dấu hiệu toàn thân như sốt.
Lý do dễ hiểu: thuốc không lấy được miếng cơm đang kẹt dưới lợi trùm.
**Khi đi thi:** giáo trình Bệnh học miệng – Hàm mặt 2 vẫn liệt kê viêm quanh thân răng trong nhóm có chỉ định kháng sinh, thường nhắc metronidazole. Hãy trả lời theo bài giảng của trường và nhớ thêm điều kiện ở trên.
# Rồi sao nữa?
Răng không đủ chỗ mọc mà viêm tái đi tái lại thì **nhổ răng** là cách giải quyết gốc. Một bài tổng quan cho bác sĩ gia đình cũng ưu tiên nhổ răng gây viêm hơn là kê kháng sinh nhiều lần[3]. Răng mọc thẳng, đủ chỗ thì có thể chờ mọc hết hoặc cắt lợi trùm.
!noi men:lolang:noi | Vậy là em đã chữa phần ngọn ba lần rồi hả cô?
!noi tuy:lim:noi | Ừ. Lần thứ tư thì mình chữa phần gốc.
===
!vd Ca ngắn: Nữ 23 tuổi, đau góc hàm dưới bên phải hai ngày. Lợi trùm răng 48 đỏ, ấn ra ít dịch đục. Há miệng 38 mm, không sốt, nuốt bình thường. Đây là đợt thứ ba trong năm. // **Phân tích:** viêm quanh thân răng cấp, mức nhẹ, chưa lan. // **Hôm nay:** bơm rửa, làm sạch, thuốc giảm đau, dặn cách chải. **Không kê kháng sinh.** // **Sau đợt cấp:** chụp phim, bàn chuyện nhổ răng 48 vì viêm tái phát.
# Bơm rửa dưới lợi trùm
1) Hỏi dị ứng, nhất là dị ứng **chlorhexidine**. Đau nhiều thì gây tê trước.
2) Dùng bơm tiêm có **đầu tù**, chứa nước muối sinh lý hoặc chlorhexidine 0,12%.
3) Luồn nhẹ dưới lợi trùm, bơm chậm tới khi nước chảy ra trong.
4) Lấy sạch mảng bám và cao răng quanh răng 7, răng 8.
5) Xem răng đối diện có cắn trúng lợi trùm không.
!vd Chuyển cấp cứu ngay khi có một trong các dấu hiệu: Khít hàm nặng, **sưng sàn miệng**, khó nuốt, **khó thở**[2], giọng nói thay đổi, hoặc sốt cao kèm lừ đừ. Đọc thêm ca khó đoán số 2.
# Hiểu lầm hay gặp
!sai Cắt lợi trùm là xong. => Nướu có thể mọc phủ lại. Cách này chỉ hợp khi răng đủ chỗ để mọc hết.
!sai Đắp tỏi hay ngậm rượu cho mau xẹp. => Tỏi và rượu mạnh có thể làm bỏng niêm mạc, vết đau rộng thêm.
!nn Còn túi thì còn viêm. // Làm sạch trước, kháng sinh chỉ khi lan hoặc có sốt. // Khít hàm, sưng sàn miệng, khó nuốt, khó thở: đi cấp cứu.
'''
