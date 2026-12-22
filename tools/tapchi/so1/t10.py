from chung import *
from giai import L, dan
SO, MAU = 10, '#C8388B'
HOI = ['Ê tới chừng nào', 'thì *phải lo?*']
TUA = 'Cuộc gọi lúc 2 giờ sáng'
def gio2(o, x, y, s=1): return G(f'translate({o.X(x):.0f},{o.Y(y):.0f}) scale({s})', R(-86, -40, 172, 80, 14, '#1B1B3A', '#fff', 5) + T('02:00', 0, 16, 44, '#FF6F61', 'to'))
def giuong(o, y=.8): return R(o.x - 9, o.Y(y), o.w + 18, o.h, 0, '#F2616B', INK, 6) + P(f'M{o.x},{o.Y(y+.09)} q{o.w*.12},26 {o.w*.25},0 t{o.w*.25},0 t{o.w*.25},0 t{o.w*.27},0', K0, '#fff', 7, 'opacity=".7"')
MO = dict(boi='dem', nv=[('bay', .5, .58, 2.2, dict(mat='lolang', mieng='hela', tay=((-92, 232), (88, 40)), do='phone', them=('mohoi',)))], tren=lambda o: gio2(o, .18, .44, 1.5), sfx=[('RENG!', .82, .4, 88, '#FFE45C', 10)])
def tudien(o, x=.5): return P(f'M{o.X(x)},{o.y-9} l-26,{o.h*.5} l52,{o.h*.1} l-26,{o.h*.6}', K0, '#fff', 13) + P(f'M{o.X(x)},{o.y-9} l-26,{o.h*.5} l52,{o.h*.1} l-26,{o.h*.6}', K0, INK, 5)
T1 = ([(1.1, [1]), (1.05, [1, 1.05], 16), (1.05, [1.05, 1], 16)], [
  dict(boi='mau:#2A2F66', chu='2 giờ sáng', duoi=lambda o: R(o.X(.5), o.y - 9, o.w * .55, o.h + 18, 0, '#3B4392', K0, 0) + G('', R(o.x - 9, o.Y(.88), o.w * .52, 80, 0, BACHA, INK, 6) + R(o.X(.5), o.Y(.88), o.w * .55, 80, 0, SAN, INK, 6)) + tudien(o), nv=[('bay', .24, .66, .96, dict(mat='lolang', mieng='noi', tay=((-92, 232), (80, 46)), do='phone')), ('tuy', .76, .68, .94, dict(mat='nham', mieng='mim', tay=((-80, 46), (92, 232)), do2='phone', them=('mohoi',)))],
    noi=[(0, 'Bác sĩ ơi, răng tui *còn ê!* Tui có chết không?'), (1, 'Chú Bảy… *2 giờ sáng* rồi…')]),
  dict(boi='mau:#3B4392', nv=[('tuy', .5, .72, 1.06, dict(mat='lim', mieng='noi', tay='chi'))], noi=[(0, 'Câu một: *tự nhiên* đau, hay có lạnh mới ê?')]),
  dict(boi='mau:#4C57B0', nv=[('bay', .45, .68, 1.14, dict(mat='thuong', mieng='noi', tay='suynghi'))], noi=[(0, 'Có *uống lạnh* mới ê.')]),
  dict(boi='mau:#3B4392', nv=[('tuy', .5, .72, 1.06, dict(mat='thuong', mieng='noi', tay='chi'))], noi=[(0, 'Câu hai: hết lạnh thì *mấy giây* hết ê?')]),
  dict(boi='mau:#4C57B0', nv=[('bay', .45, .68, 1.14, dict(mat='nham', mieng='noi', tay='nhun'))], noi=[(0, 'Một… hai… *hết rồi* đó.')]),
])
def den3(o, x, y, s=1): return G(f'translate({o.X(x):.0f},{o.Y(y):.0f}) scale({s})', R(-42, -120, 84, 230, 22, '#1B1B3A', '#fff', 5) + C(0, -76, 29, '#E0322B', '#fff', 4) + C(0, -5, 29, '#FFC145', '#fff', 4) + C(0, 66, 29, '#17B794', '#fff', 4))
T2 = ([(1.12, [1]), (1.1, [1, 1.12], 16), (1.0, [1.12, 1], 14)], [
  dict(boi='tuy', chu='Hai người báo tin trong tủy', nv=[('ad', .25, .54, 1.05, dict(mat='gian', mieng='cuoito', tay='chi', nhan='sợi Aδ: nhanh, nhói')), ('c', .7, .54, 1.05, dict(mat='lim', mieng='noi', nhan='sợi C: chậm, âm ỉ'))],
    noi=[(0, 'Tui la *một tiếng* rồi thôi!'), (1, 'Còn ta… chậm… mà *dai*… Ta nhức *cả đêm*…')]),
  dict(boi='tuy', phong=1.1, duoi=lambda o: P(f'M{o.x-9},{o.y-9} H{o.x+o.w+9} V{o.Y(.99)} H{o.x-9} Z M{o.x+34},{o.Y(.3)} V{o.Y(.93)} H{o.x+o.w-34} V{o.Y(.3)} Z', '#F4C95D', INK, 6, 'fill-rule="evenodd"'), nv=[('giot', .22, .58, .62, dict(mat='xiet', mieng='meo', mau='#FF6B6B')), ('nbn', .42, .68, .66, dict(mat='xiet', mieng='nghien')), ('giot', .6, .6, .62, dict(mat='soc', mieng='o', mau='#FF6B6B')), ('giot', .79, .64, .62, dict(mat='chong', mieng='meo', mau='#FF6B6B'))], noi=[(2, 'Sưng lên mà vách *cứng ngắc*, không nở được!', dict(o=(.5, .15), n=2))]),
  dict(boi='mau:#FFE3F1', duoi=lambda o: den3(o, .82, .56, 1.1), nv=[('tuy', .28, .72, .95, dict(mieng='noi', tay='chingang'))], can=[(.7, .1, .95, .98)], noi=[(0, 'Đau *tự phát*, đau *kéo dài*, đau *thức giấc*: đi khám liền!')]),
  dict(boi='dem', nv=[('bay', .4, .74, .98, dict(mat='cuoi', mieng='cuoito', tay=((-92, 232), (88, 40)), do='phone'))], noi=[(0, 'Vậy tui khỏe re! Gọi giờ này có *phiền* không bác sĩ?')]),
  dict(boi='mau:#3B4392', nv=[('tuy', .5, .7, 1.02, dict(mat='lim', mieng='nghien', tay=((-80, 46), (92, 232)), do2='phone', them=('tuc', 'uthe')))], noi=[(0, 'KHÔNG… PHIỀN…', dict(k='thi'))]),
])
def h_briso():
    s = R(0, 0, 1000, 270, 0, '#fff', K0, 0)
    for i, (t, v, m) in enumerate((('Xoang I (một mặt)', 5, '#F3B6D8'), ('Xoang II (hai mặt: MO, OD)', 15, '#DD6FB0'), ('Xoang II (ba mặt: MOD)', 26, '#C8388B'))):
        y = 26 + i * 68; s += L(t, 392, y + 32, 24, 'end') + R(410, y, v * 18, 46, 6, m, INK, 4) + L(f'{v}%', 410 + v * 18 + 16, y + 33, 28, dam=800)
    return 1000, 234, s + P('M410,14 V218', K0, INK, 5)
def h_dem():
    s = R(0, 0, 1000, 280, 0, '#fff', K0, 0)
    for i in (0, 1):
        x = 250 + i * 500; s += R(x - 232, 14, 464, 214, 10, '#F4C95D', INK, 5) + P(f'M{x-150},226 V120 Q{x-150},52 {x-104},52 Q{x-60},52 {x-40},92 Q{x},104 {x+40},92 Q{x+60},52 {x+104},52 Q{x+150},52 {x+150},120 V226 Z', '#FFB3B8' if i == 0 else '#F2616B', INK, 5)
        s += P(f'M{x-30},226 C{x-40},170 {x-110},150 {x-104},80 M{x+30},226 C{x+40},170 {x+110},150 {x+104},80', K0, '#C62F22', 9 if i == 0 else 20)
        if i:
            for a, b, c, d in ((-80, 130, -44, 0), (80, 130, 44, 0), (0, 150, 0, -36)): s += mui(x + a, b, c, d, '#FFE45C', 9)
        s += L(('Tủy bình thường', 'Tủy viêm: sưng trong hộp cứng')[i], x, 262, 25, 'middle', ('#0C7A5A', '#C62F22')[i], 800)
    s += L('ngà cứng', 34, 46, 22)
    return 1000, 276, s
HINH = dict(briso=h_briso, dem=h_dem)
GIAI = '''
> Ê khi có lạnh, hết lạnh vài giây là hết, và **giảm dần theo ngày**: theo dõi được. Đau tự nhiên, đau kéo dài sau khi hết kích thích, đau làm thức giấc hoặc ngày càng tăng: đi khám sớm.
# Sau trám mà ê, có thường gặp không?
Có. Một nghiên cứu theo dõi 292 miếng trám composite răng sau, hỏi bệnh nhân sau 24 giờ[1]:
!hinh briso | Hình 1. Tỉ lệ răng còn ê sau 24 giờ, theo số mặt răng được trám (Briso và cs., 2007). | 34
Xoang càng nhiều mặt, tỉ lệ ê càng cao. Ở các mốc 7, 30 và 90 ngày, tỉ lệ này **giảm ở mọi nhóm**[1]. Vì vậy hướng đi theo thời gian quan trọng hơn việc có ê hay không.
# Ba câu hỏi phân loại nhanh
|Hỏi|Yên tâm hơn|Đáng lo hơn|
|Tự nhiên đau, hay phải có lạnh, ngọt mới ê?|Phải có kích thích|**Đau tự phát**|
|Hết kích thích thì bao lâu hết?|Trong vài giây|**Kéo dài**, thường từ 30 giây trở lên[2]|
|So với tuần trước?|Đỡ dần|Tăng dần, hoặc đang đau tự nhiên im hẳn|
!noi men:to:noi | “Tự nhiên im hẳn” là tốt mà cô?
!noi tuy:thuong:noi | Chưa chắc. Tủy hoại tử thì hết báo đau. Phải thử tủy và theo dõi quanh chóp.
===
# Viêm tủy có hồi phục và không hồi phục
| |Có hồi phục|Không hồi phục, có triệu chứng|
|Thử lạnh|Nhói, hết trong vài giây|Nhói rồi kéo dài, thường ≥ 30 giây[2]|
|Đau tự phát|Không|Có|
|Đau lan|Không|Có thể lan sang tai, thái dương, hàm đối|
|Thuốc giảm đau|Thường không cần|Thuốc thông thường hay kém hiệu quả[2]|
|Gõ|Thường không đau|Giai đoạn đầu có thể **chưa** đau[2]|
|Hướng xử trí|Loại nguyên nhân, trám kín, theo dõi|Điều trị tủy: từ bảo tồn tủy tới nội nha, tùy ca|
!vd Tin mới: Tên gọi bệnh tủy đang được viết lại. Hội Nội nha Hoa Kỳ (AAE) và châu Âu (ESE) đã đưa ra dự thảo thuật ngữ mới, dùng các tên như **tủy quá cảm** (hypersensitive pulp), **viêm tủy nhẹ** và **viêm tủy nặng**[3]. Dự thảo còn đang lấy ý kiến. Đi thi vẫn dùng bảng trên cho tới khi có thông báo mới.
# Vì sao đau tủy hay nhức về đêm?
!hinh dem | Hình 2. Tủy nằm trong hộp ngà cứng. Khi viêm, mạch giãn và dịch thoát ra nhưng không có chỗ nở. | 40
- **Nằm xuống** thì máu tới tủy nhiều hơn. Đo trên người: chuyển từ nằm sang đứng làm giảm tưới máu tủy[4].
- Trong buồng tủy kín, máu tăng là **áp lực tăng**, kích thích cả sợi Aδ lẫn sợi C.
- Ban đêm yên tĩnh, não ít bị xao nhãng nên thấy đau rõ hơn.
===
!vd Hai bệnh nhân, cùng than “răng trám còn ê”: **Bệnh nhân A:** trám 5 ngày, uống đá ê 2 giây, hôm nay đỡ hơn hôm qua. // **Bệnh nhân B:** trám 5 ngày, đêm qua nhức thức giấc, uống nước ấm đau tới vài phút, đau lan lên tai. // **Phân tích:** A có kích thích mới ê, hết nhanh, giảm dần: theo dõi, hẹn 2–4 tuần. B đau tự phát, kéo dài, lan: nghĩ viêm tủy không hồi phục, khám ngay.
# Đèn giao thông cho bệnh nhân mang về
!tu Xanh – theo dõi: ê khi lạnh, vài giây hết, mỗi ngày mỗi đỡ. // Vàng – gọi hẹn trong tuần: cắn đau, cộm, hoặc ê không giảm sau 2–4 tuần. // Đỏ – đi khám ngay: đau tự phát, nhức đêm, đau kéo dài, đau lan. // Cấp cứu: sưng mặt, sốt, há miệng khó, khó nuốt hoặc khó thở.
# Thử lạnh cho đúng
1) Thử răng chứng trước: răng lành cùng loại bên đối diện.
2) Lau khô, cách ly, đặt viên gòn lạnh lên mặt ngoài 1/3 giữa.
3) Ghi ba thứ: **có đau không, mức mấy, bao nhiêu giây hết**.
4) Kết hợp gõ, cắn, sờ và phim. Không kết luận từ một thử nghiệm.
# Hiểu lầm hay gặp
!sai Trám xong mà ê là bác sĩ trám hư. => Ê nhẹ, giảm dần là chuyện có thể gặp dù làm đúng. Ê tăng dần mới cần tìm lỗi.
!nn Hỏi ba câu: tự phát? mấy giây hết? đỡ hay tăng? // Aδ: nhói, nhanh. C: âm ỉ, dai, thường gắn với tủy viêm. // Nhức đêm, đau kéo dài, đau lan: khám ngay.
'''
