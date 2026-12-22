# 14. Bị kim đâm (4 trang)
from m import *
SO, NHAN, HOI, PHU, VAT = 14, '14 · Đi lâm sàng', ['Lần đầu', '*bị kim đâm*'], 'Mấy phút đầu tiên phải làm gì?', 'chich'
MAU = dat_(SO); VATS = 1.55; VATY = 36
def voinuoc(o, x=.5, y=.5, s=1):
    return G(f'translate({o.X(x):.0f},{o.Y(y):.0f}) scale({s})', P('M-190,-120 H-20 C30,-120 40,-100 40,-60 V-40 H0 V-62 C0,-76 -6,-80 -24,-80 H-190 Z', '#C8D3E0', INK, 7) + R(-120, -160, 60, 40, 8, '#D9574E', INK, 6) + P('M4,-36 C0,20 8,60 2,120 M20,-36 C24,20 14,60 22,120 M36,-36 C32,20 40,60 34,120', K0, '#7DB9E0', 8)
      + P('M-150,64 C-110,40 -60,30 -30,32 C-10,20 20,12 40,18 C70,14 96,26 88,40 C104,44 100,62 84,64 C92,74 76,86 60,82 C56,94 30,96 14,90 C-20,100 -60,112 -150,118 Z', '#E6B48A', INK, 7) + P('M52,42 C64,38 76,38 86,42 M50,62 C62,60 72,60 82,64 M40,80 C48,80 54,80 60,82', K0, INK, 4.5) + C(34, 52, 5, '#C8402F', K0, 0) + P('M-190,150 C-120,190 120,190 190,150 V200 H-190 Z', '#fff', INK, 7)
      + ''.join(C(a, b, r, '#EAF4FB', INK, 4) for a, b, r in ((-40, 60, 13), (-14, 76, 16), (66, 98, 12), (96, 78, 9))))
A = ([(1.0, [1]), (1.0, [1, 1.05], 12)], [
  dict(boi='pk1', chu='Dọn khay sau ca chích tê', nv=[('men', .23, .62, .88, dict(mat='cuoi', mieng='noi', tay='cam', do='chich', gang=True)), ('nga', .78, .63, .85, dict(mat='soc', mieng='hela', tay='gio'))],
    noi=[(0, 'Cầm nắp đậy kim lại cho gọn cái đã.', dict(o=(.27, .26), n=2)), (1, 'Đừng đậy bằng hai tay!', dict(o=(.76, .2), n=1))]),
  dict(boi=TIA, nv=[('men', .5, .68, 1.0, dict(mat='soc', mieng='nghien', tay=((-104, 246), (60, 180)), gang=True, lat=False, them=('mohoi',)))], sfx=[('Phập!', .5, .13, 68, D0, -5)]),
  dict(boi=HONG, nv=[('men', .5, .71, .95, dict(mat='lolang', mieng='mim', tay='cam2', lat=False))], noi=[(0, 'Có chút xíu máu hà. Nặn ra là hết… hay là khỏi nói ai?', dict(n=3))]),
])
B = ([(1.0, [1.15, 1], 12), (1.05, [1]), (1.1, [1])], [
  dict(boi='pk3', nv=[('tuy', .27, .68, .82, dict(mat='thuong', mieng='noi', tay='chixuong')), ('men', .77, .71, .78, dict(mat='khoc' if 0 else 'lolang', mieng='mim'))], noi=[(0, 'Đừng nặn. Ra vòi nước rửa liền đi em. Cô đi với em.', dict(o=(.42, .19), n=3))]),
  dict(boi='mau:#DCEAF0', chu='Xà phòng và nước chảy', rchu=.95, duoi=lambda o: voinuoc(o, .53, .54, .86)),
  dict(boi='pk1', nv=[('nga', .2, .69, .8, dict(mat='thuong', mieng='noi', tay='cam', do='so')), ('tuy', .52, .69, .8, dict(mat='thuong', mieng='noi', tay='xuoi', lat=False)), ('men', .84, .7, .78, dict(mat='to', mieng='ngang'))],
    noi=[(0, 'Tui báo khoa rồi. Bệnh nhân cũng chịu xét nghiệm giùm.', dict(o=(.2, .19), n=3)), (1, 'Giờ mình đi khám liền. Cần uống thuốc thì càng sớm càng tốt.', dict(o=(.56, .19), n=3))]),
  dict(boi=TIMN, chu='Vài ngày sau', nv=[('men', .2, .68, .82, dict(mat='cuoi', mieng='noi', tay='xuoi')), ('tuy', .55, .67, .82, dict(mat='cuoi', mieng='noi', tay='chi', lat=True)), ('nga', .85, .69, .78, dict(mat='nham', mieng='cuoi'))],
    noi=[(0, 'Bệnh nhân âm tính hết rồi cô. Bữa đó em sợ muốn khóc.', dict(o=(.27, .24), n=3)), (1, 'Em nói ra liền là em làm đúng rồi. Nhớ tái khám đủ lịch.', dict(o=(.66, .19), n=3))]),
])
def h_muc():
    s = R(0, 0, 1000, 250, 0, '#fff', K0, 0)
    for i, (t, m) in enumerate((('1. Nắp nằm trên khay', INK), ('2. Một tay luồn kim vào', INK), ('3. Dựng đứng, bấm chặt', INK))):
        x = 170 + i * 330; s += R(x - 145, 22, 290, 160, 12, '#EAF1F6', INK, 4) + R(x - 130, 146, 260, 16, 5, '#B9C7D3', INK, 4)
        if i == 0: s += R(x - 90, 118, 96, 26, 10, '#E5853F', INK, 5) + P(f'M{x+34},{70} H{x+88}', K0, INK, 4) + R(x + 88, 56, 44, 28, 5, '#E9F0F5', INK, 5)
        if i == 1: s += P(f'M{x-60},131 H{x+34}', K0, INK, 4) + R(x - 90, 118, 96, 26, 10, '#E5853F', INK, 5) + R(x + 34, 117, 70, 28, 5, '#E9F0F5', INK, 5) + mui(x + 84, 96, -52, 0, '#5FB79C', 7)
        if i == 2: s += R(x - 14, 104, 28, 42, 5, '#E9F0F5', INK, 5) + R(x - 13, 34, 26, 72, 10, '#E5853F', INK, 5) + mui(x + 52, 44, 0, 34, '#5FB79C', 7)
        s += L(t, x, 222, 24, 'middle', m, 800)
    return 1000, 240, s
HINH = dict(muc=h_muc)
GIAI = '''
> **Dừng tay, rửa ngay, báo ngay, đi khám ngay.** Đa số trường hợp bị kim đâm không bị lây bệnh, nhưng thuốc dự phòng chỉ có tác dụng tốt khi bắt đầu sớm. Giấu đi mới là điều nguy hiểm.
# Làm gì trong giờ đầu tiên?
1) **Dừng tay**, để kim vào chỗ an toàn, tháo găng.
2) **Rửa vết thương bằng xà phòng và nước chảy**[1]. Văng vào mắt, mũi, miệng thì dội nhiều nước sạch.
3) **Không nặn bóp**, không rạch rộng thêm, không đổ Javel lên vết thương.
4) **Báo người phụ trách** và lập biên bản: mấy giờ, kim gì, sâu cỡ nào, có thấy máu không.
5) Xin phép bệnh nhân nguồn cho **xét nghiệm HIV, viêm gan B, viêm gan C**.
6) **Tới nơi điều trị dự phòng ngay trong buổi đó**, không đợi hết giờ học, không đợi có kết quả.
# Nguy cơ thật là bao nhiêu?
Số liệu dưới đây là khi kim có máu của người **đang mang virus**[2]:
!so 0,3% | HIV, khoảng 1 trên 300 lần || 1,8% | viêm gan C; nghiên cứu mới thấy thấp hơn || 6–30% | viêm gan B, nếu bạn chưa có miễn dịch
Viêm gan B dễ lây nhất, mà cũng là bệnh có **vắc xin**. Vì vậy phải chích ngừa đủ mũi và thử kháng thể trước khi đi lâm sàng.
# Vì sao không nên nặn?
Chưa có bằng chứng nặn máu làm giảm nguy cơ lây. Bóp mạnh còn làm dập mô quanh vết đâm. Rửa kỹ là đủ.
!noi tuy:thuong:noi | Bị kim đâm không phải là lỗi để giấu. Cô cũng từng bị rồi.
===
# Dự phòng sau phơi nhiễm
|Bệnh|Làm gì|Mốc thời gian|
|**HIV**|Uống thuốc kháng virus trong 28 ngày nếu bác sĩ đánh giá có nguy cơ|Càng sớm càng tốt, trong vài giờ đầu, **không quá 72 giờ**[3]|
|**Viêm gan B**|Tùy kháng thể của bạn: chích nhắc vắc xin, có khi thêm globulin miễn dịch|Tốt nhất trong **24 giờ**[1]|
|**Viêm gan C**|Chưa có thuốc dự phòng. Theo dõi xét nghiệm, nhiễm thì điều trị được|Xét nghiệm theo lịch hẹn[1]|
Nơi điều trị quyết định thuốc và lịch xét nghiệm, theo hướng dẫn của Bộ Y tế.
# Đậy nắp kim bằng một tay
!hinh muc | Hình 1. Kỹ thuật múc nắp. Tay còn lại không bao giờ ở gần đầu kim. | 32
# Phòng còn hơn chữa
- Hộp đựng vật sắc nhọn đặt **trong tầm tay**, bỏ kim ngay sau khi dùng.
- Tháo mũi khoan, mũi cạo vôi ra khỏi tay khoan khi không dùng.
- Dọn khay bằng kẹp, đừng bốc bằng tay.
!sai Kim chích tê thì sạch, đâm trúng cũng không sao. => Kim đã đi qua mô của bệnh nhân nên có thể dính máu. Vẫn xử trí như mọi vết kim đâm.
!nn Rửa, báo, đi khám: trong giờ đầu. // HIV: không quá 72 giờ. Viêm gan B: tốt nhất trong 24 giờ. // Múc nắp một tay. // Chích ngừa viêm gan B trước khi đi lâm sàng.
'''
