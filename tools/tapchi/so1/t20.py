# 20. Bệnh nhân xỉu trên ghế (4 trang)
from m import *
SO, NHAN, HOI, PHU, VAT = 20, '20 · Đi lâm sàng', ['Lần đầu gặp', '*bệnh nhân xỉu*'], 'Phải làm gì trước tiên?', 'dongho'
MAU = dat_(SO); VATS = 2.0; VATY = 60
def namghe(o, x=.5, y=.62, s=1):
    """bệnh nhân nằm ngửa, chân kê cao"""
    X, Y = o.X(x), o.Y(y); r = P('M-330,34 C-340,18 -320,6 -290,8 L60,20 L300,-70 C330,-80 346,-52 320,-38 L80,60 L-280,62 C-316,62 -326,50 -330,34 Z', '#8CC6CF', INK, 6) + R(-90, 62, 130, 64, 10, '#C8D3E0', INK, 6) + R(-160, 120, 270, 26, 12, '#8E9BB0', INK, 6)
    r += P('M-190,4 C-180,-54 -60,-64 40,-50 C70,-46 80,-10 60,18 L-180,8 Z', '#E5853F', INK, 6) + P('M30,-48 C120,-70 200,-110 280,-146 L300,-104 C220,-62 140,-20 60,18 C40,0 30,-24 30,-48 Z', '#5A6A88', INK, 6) + P('M276,-150 C286,-176 314,-176 318,-150 L322,-106 L296,-98 Z', '#F6F1E8', INK, 6) + P('M-120,-34 C-90,-10 -40,0 10,-4', K0, '#A85A22', 5)
    r += G('translate(-246,-34) rotate(-84) scale(.62)', nguoi('ship', 0, 0, 1, 'nham', 'o', 'xuoi', lat=False, ngh=0)[0]) if 0 else P('M-196,-8 C-200,-46 -226,-66 -262,-60 C-302,-54 -316,-22 -300,2 C-286,18 -230,20 -196,-8 Z', '#D79F72', INK, 6) + P('M-300,2 C-322,-22 -312,-62 -272,-72 C-250,-78 -236,-70 -232,-62 C-256,-54 -270,-34 -268,6 Z', '#7D8FB3', INK, 6) + P('M-246,-34 q-8,5 -14,1 M-222,-30 q-7,5 -13,1', K0, INK, 5) + C(-218, -8, 4, '#8A3B42', INK, 3)
    return G(f'translate({X:.0f},{Y:.0f}) scale({s})', r)
A = ([(1.0, [1]), (1.0, [1, 1.05], 12)], [
  dict(boi='pk2', nv=[('ship', .23, .62, .86, dict(mat='lolang', mieng='noi', tay='xuoi', them=('mohoi',))), ('men', .77, .61, .86, dict(mat='cuoi', mieng='noi', tay=((-104, 246), (120, 120)), do='chich', gang=True))],
    noi=[(0, 'Anh hổng sợ gì đâu… mà sao cái kim nó dài dữ vậy em?', dict(o=(.3, .18), n=2)), (1, 'Dạ, chút xíu là xong hà anh.', dict(o=(.76, .19), n=2))]),
  dict(boi=LAMN, nv=[('ship', .5, .69, 1.0, dict(mat='chong', mieng='meo', tay='xuoi', them=('mohoi', 'uthe'), lat=False))], noi=[(0, 'Ủa… sao tự nhiên phòng nó tối thui vậy…')]),
  dict(boi=TIA, nv=[('men', .55, .73, .92, dict(mat='soc', mieng='hela', tay='gio2', gang=True, lat=False))], sfx=[('Xỉu…', .2, .3, 46, X0, 8)], noi=[(0, 'Cô ơi! Anh ơi! Cô ơi!!', dict(k='het', n=2, o=(.6, .17)))]),
])
B = ([(1.0, [1]), (1.15, [1]), (1.15, [1, 1.15], 12), (1.1, [1])], [
  dict(boi='pk1', nv=[('tuy', .25, .72, .72, dict(mat='gian', mieng='noi', tay='chingang')), ('men', .75, .73, .7, dict(mat='soc', mieng='nghien', tay='xuoi', gang=True)), ('nga', .91, .74, .68, dict(mat='gian', mieng='mim'))],
    noi=[(0, 'Lấy hết đồ trong miệng ra! Ngả ghế cho nằm ngửa, kê cao chân lên.', dict(o=(.42, .19), n=2))]),
  dict(boi='mau:#E3E9F4', duoi=lambda o: namghe(o, .5, .66, .86), nhan=[('đường thở thông, coi còn thở không', .24, .2, .285, .5), ('nới cổ áo', .5, .3, .41, .52), ('chân cao hơn tim', .82, .14, .76, .34)]),
  dict(boi='mau:#F2D3D8', nv=[('giot', .3, .66, .66, dict(mat='gian', mieng='noi', tay='chi', mau='#D9574E')), ('giot', .7, .7, .54, dict(mat='cuoi', mieng='cuoito', tay='day', mau='#D9574E'))], noi=[(0, 'Dốc xuống rồi, chạy về não lẹ lên!', dict(o=(.5, .2), n=2))]),
  dict(boi='pk2', nv=[('ship', .26, .78, .62, dict(mat='chong', mieng='noi', tay='omma')), ('nga', .77, .78, .62, dict(mat='thuong', mieng='noi', tay='xuoi'))], noi=[(0, 'Ủa, anh đang ở đâu đây?', dict(o=(.24, .22), n=2)), (1, 'Dạ, anh nằm yên nha. Sáng giờ anh ăn gì chưa?', dict(o=(.7, .22), n=3))]),
  dict(boi='quan', chu='Chiều hôm đó', tren=lambda o: ban8(o), nv=[('ship', .12, .7, .62, dict(mat='cuoi', mieng='cuoito', tay='cam', do='che')), ('bay', .37, .69, .66, dict(mat='cuoi', mieng='noi', lat=False)), ('men', .67, .69, .64, dict(mat='nham', mieng='noi', lat=True)), ('nga', .88, .7, .62, dict(mat='cuoi', mieng='cuoito'))],
    noi=[(1, 'Tuần sau tới tui trám răng ba sáu đó nghen!', dict(o=(.36, .24), n=2)), (2, 'Dạ, số ba với số sáu, hàm dưới bên trái!', dict(o=(.73, .25), n=2))]),
])
def h_nao():
    s = R(0, 0, 1000, 250, 0, '#fff', K0, 0)
    ds = (('Sợ, đau, thấy kim', '#F7D9C4'), ('Mạch giãn, tim chậm lại', '#F6E6B4'), ('Huyết áp tụt', '#F3C9C4'), ('Não thiếu máu vài giây', '#D6E4F5'), ('Xỉu', '#C9D0E4'))
    x = 16
    for i, (t, m) in enumerate(ds):
        w = (212, 250, 158, 224, 84)[i] - 14; w = w * .98
        s += R(x, 40, w, 92, 16, m, INK, 4.5); ws = t.split(' '); n = len(ws) // 2 if len(t) >= 12 else 0
        s += (L(' '.join(ws[:n]), x + w / 2, 80, 23, 'middle', dam=700) + L(' '.join(ws[n:]), x + w / 2, 110, 23, 'middle', dam=700)) if n else L(t, x + w / 2, 95, 24, 'middle', dam=800)
        x += w
        if i < 4: s += mui(x + 3, 86, 16, 0, '#C8402F', 5); x += 30
    s += R(16, 164, 968, 62, 16, '#D3EADF', INK, 4.5) + L('Nằm ngửa, kê cao chân: máu từ chân dồn về tim và não, bệnh nhân tỉnh lại', 500, 203, 24, 'middle', '#1F6B4E', 800)
    return 1000, 240, s
HINH = dict(nao=h_nao)
GIAI = '''
> **Dừng lại, lấy hết đồ trong miệng ra, cho nằm ngửa và kê cao chân.** Đa số là ngất do phản xạ phế vị: máu lên não thiếu trong chốc lát. Đặt đúng tư thế thì thường tỉnh trong một, hai phút.
# Vì sao lại xỉu?
!hinh nao | Hình 1. Chuỗi phản xạ dẫn tới ngất, và vì sao tư thế nằm lại giúp được. | 36
Ngất là cấp cứu **hay gặp nhất** ở phòng nha, chiếm khoảng một nửa các ca cấp cứu trong một số thống kê[1].
# Bắt được từ sớm
Trước khi xỉu, bệnh nhân thường **tái mặt, vã mồ hôi, buồn nôn, ngáp, chóng mặt, thấy tối sầm**. Gặp dấu hiệu này là ngả ghế liền, đừng đợi xỉu.
# Làm gì, theo thứ tự
1) **Dừng thủ thuật**. Lấy gòn, dụng cụ, khay ra khỏi miệng.
2) **Gọi người giúp**, nhờ lấy túi cấp cứu và oxy.
3) **Nằm ngửa, kê cao chân**[2]. Phụ nữ mang thai tháng lớn thì nghiêng sang trái.
4) Kiểm tra **còn thở không, có mạch không**. Nới cổ áo, thắt lưng.
5) Thở oxy nếu có[2]. Đo mạch, huyết áp, nhìn đồng hồ.
6) Tỉnh rồi vẫn **nằm thêm**, ngồi dậy từ từ. Hôm đó không làm tiếp.
!noi men:lolang:noi | Hồi đó em đứng chết trân luôn cô.
!noi tuy:cuoi:noi | Ai lần đầu cũng vậy. Tập trước vài lần thì tay tự làm.
===
# Không tỉnh sau vài phút thì không phải ngất thường
|Dấu hiệu|Nghĩ tới|Làm ngay|
|Không thở hoặc thở ngáp, không bắt được mạch|**Ngưng tim**|Gọi 115, **ép tim liền**, lấy máy sốc điện tự động|
|Nổi mề đay, sưng môi, khó thở, tụt huyết áp|**Phản vệ**|Gọi 115, tiêm bắp **adrenalin** theo phác đồ Bộ Y tế|
|Run, vã mồ hôi, đói, lú lẫn; có tiểu đường|**Hạ đường huyết**|Còn tỉnh: cho uống đường. Mê: gọi 115, không đổ gì vào miệng|
|Co giật kéo dài, méo miệng, yếu nửa người|Động kinh, đột quỵ|Gọi 115, ghi lại giờ khởi phát|
Vài phút mà chưa tỉnh, hoặc tỉnh rồi vẫn lơ mơ, đau ngực, khó thở: **gọi 115**.
# Phòng trước bao giờ cũng dễ hơn
- Hỏi: “Anh ăn gì chưa? Có bao giờ xỉu khi chích hay lấy máu chưa?”
- Chích tê lúc bệnh nhân **nằm hoặc ngả lưng**, đừng để ngồi thẳng.
- Để ống chích ngoài tầm mắt. Bôi tê trước, bơm chậm.
- Nói chuyện suốt, nhìn màu da và môi. Chích xong đừng bỏ đi.
- Biết trước túi cấp cứu, bình oxy, máy sốc điện đang nằm ở đâu.
!sai Đỡ ngồi dậy, cho uống nước đường liền. => Ngồi dậy là máu lại tụt khỏi não. Chưa tỉnh hẳn mà cho uống thì dễ sặc vào phổi.
!sai Tát vào mặt, giật tóc cho tỉnh. => Không giúp được gì. Tư thế nằm và đường thở thông mới là việc cần làm.
!nn Dừng, lấy đồ ra, nằm ngửa, kê chân. // Coi thở và mạch trước mọi thứ khác. // Không tỉnh sau vài phút: 115. // Hỏi ăn chưa, chích tư thế nằm.
'''
