from chung import *
from giai import L, dan
SO, MAU = 9, TIM
HOI = ['Vì sao cắn trúng', '*giấy bạc* lại giật?']
TUA = 'Cục pin trong miệng'
def set_(x, y, s=1, m='#FFE45C'): return G(f'translate({x:.0f},{y:.0f}) scale({s})', P('M12,-60 L-30,8 L-4,8 L-14,60 L32,-12 L4,-12 Z', m, INK, 6))
def giaybac(o, x, y, s=1): return G(f'translate({o.X(x):.0f},{o.Y(y):.0f}) scale({s})', P('M-90,-34 L-40,-52 L10,-36 L64,-54 L92,-14 L70,30 L20,20 L-34,40 L-88,16 Z', '#D9DEE8', INK, 6) + P('M-70,-20 L-30,10 L0,-24 L40,8 L74,-20 M-60,18 L-34,-8', K0, '#9AA7BB', 4))
def h_mach():
    s = R(0, 0, 1000, 350, 0, '#DDF1FF', K0, 0)
    s += P('M0,262 H1000 V350 H0 Z', '#FF9FAA', INK, 5) + G('translate(560,216) scale(1.22)', P(RANG, '#fff', INK, 5) + P('M-46,-90 C-34,-52 34,-52 46,-90 C30,-96 24,-88 20,-86 C6,-78 -6,-78 -20,-86 C-26,-90 -32,-94 -46,-90 Z', '#8D97A8', INK, 4) + P('M-16,96 C-30,60 -30,20 -26,0 Q0,-16 26,0 C30,20 30,60 16,96', '#FF8A97', INK, 3.5))
    s += P('M420,46 L520,40 L600,52 L690,38 L700,70 L600,84 L520,76 L424,82 Z', '#D9DEE8', INK, 5) + P('M560,84 V108', K0, '#E0322B', 8)
    s += P('M690,60 Q762,90 756,230 Q730,320 600,322', K0, '#1F5EFF', 7, 'stroke-dasharray="15 11"') + P('M600,322 l22,-13 v26 Z', '#1F5EFF', '#1F5EFF', 3)
    s += P('M560,300 V160', K0, '#1F5EFF', 7, 'stroke-dasharray="15 11"') + P('M560,150 l-13,22 h26 Z', '#1F5EFF', '#1F5EFF', 3)
    s += L('Giấy bạc (nhôm)', 184, 56, 25) + dan(396, 50, 440, 60) + L('Chạm nhau: electron chạy', 130, 116, 24, f='#C62F22', dam=800) + dan(456, 108, 552, 98) + L('Miếng trám amalgam', 146, 168, 25) + dan(424, 160, 524, 134) + L('Tủy răng', 290, 232, 25) + dan(414, 224, 540, 230)
    s += L('Dòng ion khép mạch', 772, 158, 21, f='#1F4FD8', dam=800) + L('qua nước bọt, nướu', 772, 186, 21, f='#1F4FD8') + L('và tủy răng', 772, 214, 21, f='#1F4FD8') + L('nướu', 40, 316, 24)
    return 1000, 350, s
def h_the():
    ds = (('Nhôm', -1.66), ('Kẽm', -.76), ('Thiếc', -.14), ('Đồng', .34), ('Bạc', .8), ('Vàng', 1.5)); s = R(0, 0, 1000, 232, 0, '#fff', K0, 0)
    X = lambda v: 520 + v * 250
    s += P('M60,112 H940', K0, INK, 8) + P('M940,112 l-20,-13 v26 Z M60,112 l20,-13 v26 Z', INK, INK, 3)
    for t, v in ds:
        s += C(X(v), 112, 15, ('#D9DEE8', '#AEB9C9', '#C8D0DC', '#D98A3A', '#E3E8F0', '#F6C544')[[d[0] for d in ds].index(t)], INK, 5) + L(t, X(v), 78, 25, 'middle', dam=800) + L(f'{v:+.2f}'.replace('.', ',').replace('-', '−') + ' V', X(v), 160, 22, 'middle', dam=500)
    s += L('kém quý: dễ mất electron, bị ăn mòn', 62, 212, 23, f='#C62F22', dam=800) + L('quý: giữ electron', 938, 212, 23, 'end', '#A66A00', 800) + L('0 V', X(0), 36, 20, 'middle', dam=500) + P(f'M{X(0)},46 V178', K0, '#9AA3C0', 3, 'stroke-dasharray="6 6"')
    return 1000, 232, s
HINH = dict(mach=h_mach, the=h_the)
GIAI = '''
> Hai kim loại khác nhau nhúng trong nước bọt tạo thành một cục pin nhỏ. Khi chúng chạm nhau, mạch điện đóng lại, dòng điện chạy qua tủy răng và kích thích thần kinh. Bạn thấy nhói như bị giật.
# Muốn có pin thì cần gì?
1) **Hai kim loại khác nhau**: một cái dễ nhả electron, một cái giữ electron.
2) **Chất điện phân**: nước bọt chứa ion natri, chloride, bicarbonat nên dẫn điện.
3) **Đường nối**: chỗ hai kim loại chạm nhau.
Dòng điện sinh ra gọi là **dòng galvanic**. Hiện tượng vị lạ khi kim loại chạm trong miệng đã được Sulzer mô tả từ năm 1754[1].
!hinh mach | Hình 1. Giấy bạc chạm miếng trám amalgam. Electron đi qua chỗ chạm, ion khép mạch qua nước bọt, nướu và tủy. | 50
# Vì sao lại chọn giấy bạc để giật?
Vì nhôm đứng rất xa các kim loại trong miếng trám. Chênh lệch điện thế càng lớn, dòng điện càng mạnh.
!hinh the | Hình 2. Điện thế khử chuẩn trong phòng thí nghiệm. Trong nước bọt con số khác đi, thứ tự chung vẫn hữu ích. | 33
===
# Bốn tình huống gặp ở phòng khám
|Tình huống|Có giật không?|Vì sao|
|Giấy bạc, muỗng nĩa chạm **amalgam**|Có, thoáng qua|Hai kim loại khác nhau, chạm trực tiếp|
|Amalgam mới **đối diện mão vàng**|Có, mỗi khi cắn chạm|Mạch đóng rồi mở theo nhịp cắn|
|Amalgam **nằm cạnh** mão hợp kim|Có thể, thường kèm vị kim loại|Chạm ở mặt bên, dòng điện nhỏ kéo dài|
|Giấy bạc chạm **composite** hoặc **sứ**|Không|Không phải kim loại, không dẫn điện|
# Vì sao chỉ nhói lúc vừa chạm?
Khi chưa chạm, mạch còn hở. Vừa chạm là **đoản mạch**: dòng điện tăng vọt rồi tụt nhanh. Thần kinh nhạy với thay đổi đột ngột, nên ta thấy một cái “tách”.
Về sau mặt kim loại phủ một lớp sản phẩm ăn mòn, dòng điện yếu dần. Vì vậy sốc galvanic sau trám thường **tự giảm sau vài ngày**.
# Ăn mòn: mặt trái của cục pin
Kim loại nhả electron cũng là kim loại bị tan ra, gọi là **anode**. Amalgam nằm cạnh vàng thì amalgam là anode, bị ăn mòn nhanh hơn.
!noi nga:to:noi | Sách ghi anode là cực dương, sao cô nói nó là cực âm?
!noi tuy:thuong:noi | Trong **pin**, anode mang dấu âm. Trong bể **điện phân** thì mang dấu dương. Nhớ một câu: anode là nơi mất electron.
# Phân biệt bốn kiểu nhói
!tu Sốc galvanic: nhói lúc **vừa chạm**, vị kim loại, có hai kim loại khác nhau. // Trám cao: đau khi **ép lực**, thấy cộm, giấy cắn in đậm. // Nứt răng: đau khi cắn **hoặc khi nhả**, thường kèm ê lạnh. // Ê ngà: do lạnh, hơi, đồ ngọt; **không** do chạm răng.
===
!vd Ca ngắn: Nam 58 tuổi, vừa trám amalgam răng 46, răng 16 phía trên có mão vàng. Từ hôm đó, mỗi lần hai hàm chạm nhau là nhói một cái, kèm vị kim loại. Uống lạnh bình thường, không chạm sớm, gõ không đau. // **Phân tích:** đau đúng lúc hai kim loại chạm, hết ngay, có vị kim loại. Đây là sốc galvanic. // **Xử trí:** giải thích và theo dõi vài ngày. Còn khó chịu thì phủ tạm vecni lên mặt amalgam. Kéo dài mới tính thay một trong hai phục hồi bằng vật liệu không phải kim loại.
# Hiểu lầm hay gặp
!sai Bị giật vậy là miếng amalgam hư, phải tháo. => Miếng trám vẫn tốt. Tháo amalgam còn tốt chỉ làm mất thêm mô răng và phóng thích hơi thủy ngân.
!sai Bao nhiêu miếng amalgam cũng tạo pin với nhau. => Các miếng cùng loại, cùng tuổi có điện thế gần nhau nên dòng điện rất nhỏ.
!sai Người có implant không bao giờ gặp chuyện này. => Titan gắn với hợp kim khác vẫn có thể ăn mòn galvanic[1]. Vì vậy cần chọn hợp kim tương thích.
!nn Pin = hai kim loại khác nhau + nước bọt + chỗ chạm. // Nhói lúc vừa chạm, kèm vị kim loại. // Thường tự giảm sau vài ngày. // Composite, sứ, GIC không giật.
'''
