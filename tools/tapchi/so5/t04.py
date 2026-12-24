from ic import *
SO, MAU = 4, '#1398C7'
HOI = ['Implant là con ốc', 'hay *cái răng*?']
TUA = 'Con ốc đi xin việc'
def h_cat():
    s = nen(520); ym = 208
    # răng thật
    x, w = 14, 474; T_ = Rang(x + 236, 36, 196, 452, 92); s += o4(x, 14, w, 462, T_.mo(-1, x - 6, 490, ym, 22, 236, 0) + T_.mo(1, x + w + 6, 490, ym, 22, 236, 0) + T_.lien(490) + T_.ve(5)) + L('Răng thật', x + w / 2, 508, 27, 'middle', dam=800)
    s += dan(x + 350, 70, x + 312, 118) + L('men, ngà', x + 352, 62, 22, dam=800) + dan(x + 96, 120, x + 226, 200) + L('tủy sống', x + 26, 112, 22, dam=800) + nh('dây chằng nha chu', x + 356, 400, 186, 20) + dan(x + 316, 378, x + 290, 350) + nh('nướu bám', x + 78, 250, 112, 20) + nh('xương', x + 70, 400, 84, 21)
    x = 512; b = x + 236; xh_ = hamduoi(x - 6, ym, w + 12, 300, 30)
    nd = xh_ + tru(b, ym + 30, 44, 92, 5) + fix(b, ym + 28, 210, 46, 5) + trong(mao_(b, ym + 6, 96, 164, 5, SU), .5) + P(f'M{b-13},{52} V{150} H{b-20} V{168} H{b-9} V{300} Q{b},{312} {b+9},{300} V{168} H{b+20} V{150} H{b+13} V{52}', '#E6C15C', INK, 4, 'fill-opacity=".85"') + R(b - 13, 50, 26, 98, 4, '#FFF3D6', '#B39A5A', 3)
    s += o4(x, 14, w, 462, nd) + L('Răng trên implant', x + w / 2, 508, 27, 'middle', dam=800)
    s += dan(x + 370, 70, x + 318, 104) + L('mão sứ', x + 372, 62, 22, dam=800) + dan(x + 110, 96, x + 222, 160) + L('ốc nối', x + 40, 90, 22, dam=800) + dan(x + 396, 176, x + 270, 178) + nh('trụ nối', x + 414, 182, 84, 20) + nh('trụ titan', x + 396, 330, 100, 21) + dan(x + 346, 326, x + 284, 322) + nh('xương dính thẳng', x + 104, 420, 168, 20) + dan(x + 176, 402, x + 200, 376)
    return 1000, 520, s
HINH = dict(cat=h_cat)
GIAI = '''
> Đúng ra implant chỉ là **trụ titan** nằm trong xương, làm việc của **chân răng**. Cái răng trắng nhìn thấy trong miệng là **mão sứ** gắn ở trên. Ở giữa là **trụ nối** và một con ốc nhỏ. Người ta hay gọi chung cả bộ là “răng implant”.
# Cắt dọc ra coi
!hinh cat | Hình 1. Răng thật và răng trên implant. Khác nhau lớn nhất là implant không có dây chằng nha chu. | 74
- **Trụ implant** (fixture): bằng titan, có ren, nằm trong xương.
- **Trụ nối** (abutment): đoạn đi xuyên qua nướu, siết vào implant bằng ốc.
- **Mão răng** (crown): bằng sứ, gắn bằng ốc hoặc bằng xi măng.
# Bắt ốc hay dán xi măng?
|Tiêu chí|Bắt ốc|Dán xi măng|
|Tháo, sửa|**Dễ**|Khó, có khi phải cắt mão|
|Rủi ro|Có lỗ ốc trên mặt nhai|**Xi măng dư** dưới nướu gây viêm|
|Hợp khi|Trục implant thẳng, đường nướu sâu|Trục implant lệch, lỗ ốc rơi ra mặt ngoài|
===
# Vì sao xương chịu “ôm” titan?
Titan ra không khí hay gặp dịch cơ thể là có ngay một **lớp oxit titan** rất mỏng. Lớp này bền, không gỉ, không làm mô phản ứng. Tế bào tạo xương bám được lên đó và đắp xương sát vào bề mặt.
Hiện tượng xương sống **tiếp xúc thẳng** với bề mặt implant, không có lớp mô mềm xen giữa, gọi là **tích hợp xương** (osseointegration)[1].
|So sánh|Răng thật|Implant|
|Nối với xương bằng|**Dây chằng nha chu**|Xương dính thẳng|
|Nhúc nhích khi cắn|Khoảng 25–100 µm|Khoảng 3–5 µm[2]|
|Biết mình cắn mạnh|Rất nhạy, nhờ thụ thể trong dây chằng|Kém hơn nhiều lần|
|Sợi nướu|Cắm thẳng góc vào chân răng|Chạy **song song**, ôm lỏng hơn|
|Đau, ê, sâu|Có|Không|
|Viêm nướu, tiêu xương|Có|**Có** (câu hỏi 8)|
|Di chuyển khi niềng|Được|**Không**|
Hai dòng đầu quan trọng khi làm răng. Răng thật nhún xuống khi cắn, implant thì không. Nếu chỉnh hai bên chạm bằng nhau lúc cắn nhẹ, tới lúc cắn mạnh implant sẽ **gánh hết**. Vì vậy bác sĩ thường chỉnh cho răng implant chạm **nhẹ hơn** răng thật một chút.
!noi men:to:noi | Vậy implant giống cọc bê tông, còn răng thật giống cái ghế nệm.
!noi tuy:cuoi:noi | Ừ. Người ngồi ghế nệm biết mình nặng cỡ nào, cọc bê tông thì không.
!nn Trụ titan thay chân răng, mão sứ thay thân răng, ốc nối hai phần. // Tích hợp xương: xương dính thẳng vào titan. // Không có dây chằng: không nhún, ít cảm giác, không niềng được.
===
!vd Ca ngắn: Chú Bảy gắn mão implant răng 46. Lúc cắn nhẹ, giấy cắn dày lem đậm cả răng 46 và răng 47. // **Vấn đề:** cắn nhẹ mà đã chạm đậm như răng thật thì khi nhai mạnh, răng 46 sẽ chịu nhiều nhất. // **Xử trí:** chỉnh cho răng 46 chỉ chạm nhẹ khi cắn nhẹ, chạm đều khi cắn mạnh. Bỏ các điểm chạm lúc đưa hàm qua bên. // **Dặn:** nghe “lộp cộp” hay thấy lúc lắc thì quay lại liền.
# Trước khi cắm, phải tránh những gì?
1) **Dây thần kinh răng dưới** ở hàm dưới: chừa khoảng an toàn, thường là 2 mm.
2) **Xoang hàm** ở hàm trên phía sau (câu hỏi 6).
3) **Chân răng kế**: thường chừa ít nhất 1,5 mm mỗi bên.
Ba khoảng cách này đo trên phim CBCT, không ước chừng bằng mắt.
# Hiểu lầm hay gặp
!sai Titan để lâu sẽ gỉ trong xương. => Lớp oxit bảo vệ titan. Nếu nó trầy thì lớp mới tự hình thành.
!sai Có implant là không chụp MRI được. => Titan không bị nam châm hút mạnh. Đa số trường hợp vẫn chụp được, nhưng phải **báo trước** cho nơi chụp.
!sai Cơ thể sẽ “đào thải” implant như ghép thận. => Titan không phải mô sống. Implant rớt là do xương không dính hoặc do viêm.
!noi ship:gian:noi | Nói gì nói, trả anh con ốc xe trước đã!
'''
