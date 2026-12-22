from chung import *
from giai import L, dan
SO, MAU = 4, SAN
HOI = ['Vì sao *composite*', 'co lại?']
TUA = 'Nắm tay là xích lại'
MO = dict(boi='tia:#F2616B,#F77F88,.5,.6', nv=[('mono', .2, .56, 2.1, dict(mat='cuoi', mieng='cuoito', tay='keo')), ('mono', .5, .6, 2.1, dict(mat='xiet', mieng='nghien', tay='keo', mau='#FFC145')), ('mono', .8, .56, 2.1, dict(mat='soc', mieng='hela', tay='keo')), ('men', .22, .82, .92, dict(mat='lim', mieng='nhech', tay='cam', do='den', gang=True)), ('nga', .8, .83, .92, dict(mat='gian', mieng='hela', tay='chi'))], sfx=[('KÉÉÉO!', .5, .43, 100, '#fff', -4)])
DAY = lambda o, xs, y, m='#FF9F5A': ''.join(P(f'M{o.X(a):.0f},{o.Y(y):.0f} L{o.X(b):.0f},{o.Y(y):.0f}', K0, INK, 16) + P(f'M{o.X(a):.0f},{o.Y(y):.0f} L{o.X(b):.0f},{o.Y(y):.0f}', K0, '#fff', 7) for a, b in zip(xs, xs[1:]))
T1 = ([(1.05, [1]), (1.02, [1]), (1.12, [1, 1.1], 18)], [
  dict(boi='pk2', nv=[('men', .23, .7, 1.0, dict(mat='cuoi', mieng='cuoito', tay='cam', do='den', gang=True)), ('nga', .76, .71, .96, dict(mat='lolang', mieng='noi', tay='nhun'))],
    noi=[(0, 'Đắp *một cục*, chiếu cái rẹt là xong!', dict(o=(.24, .15), n=2)), (1, 'Khoan! Nó *co* đó!', dict(o=(.76, .16))), (0, 'Có giặt đâu mà co?', dict(o=(.5, .5), n=2))]),
  dict(boi='xoang', chu='Trong xoang trám', nv=[('mono', .28, .5, .74, dict(mat='cuoi', mieng='cuoi')), ('mono', .43, .62, .74, dict(mat='nham', mieng='cuoi', mau='#FFC145')), ('hat', .55, .44, .6, dict(mat='lim', mieng='ngang')), ('mono', .66, .6, .74, dict(mat='thuong', mieng='noi')), ('mono', .79, .44, .7, dict(mat='cuoi', mieng='cuoito', mau='#FFC145'))],
    nhan=[('hạt độn', .55, .64)], noi=[(3, 'Đứng *xa xa* cho thoáng nghen mấy bạn!')]),
  dict(boi='tia:#1F5EFF,#5C8BFF', nv=[('goc', .34, .66, 1.2, dict(mat='gian', mieng='cuoito', tay='len', nhan='gốc tự do')), ('mono', .82, .78, .8, dict(mat='soc', mieng='o'))], sfx=[('TÁCH!', .3, .14, 74, '#FFE45C', -8)],
    noi=[(0, 'Đèn bật rồi! Ai *nắm tay* tui trước?', dict(n=3))]),
  dict(boi='xoang', duoi=lambda o: DAY(o, (.32, .44, .56, .68), .6), nv=[('mono', .32, .6, .7, dict(mat='xiet', mieng='nghien')), ('mono', .44, .6, .7, dict(mat='chong', mieng='meo', mau='#FFC145')), ('mono', .56, .6, .7, dict(mat='soc', mieng='noi')), ('mono', .68, .6, .7, dict(mat='lolang', mieng='mim', mau='#FFC145'))],
    noi=[(2, 'Ủa… nắm tay rồi sao *chật* dữ vậy?')]),
])
T2 = ([(1.1, [1]), (1.08, [1, 1.15], 16), (1.0, [1.1, 1], 14)], [
  dict(boi='xoang', duoi=lambda o: DAY(o, (.4, .5, .6), .52) + mui(o.X(.3), o.Y(.28), 90, 0) + mui(o.X(.72), o.Y(.28), -90, 0), nv=[('moi', .25, .66, .66, dict(mat='xiet', mieng='hela', tay='keo', nhan='keo dán', mau='#FFB36B')), ('mono', .4, .52, .72, dict(mat='gian', mieng='nghien')), ('mono', .5, .52, .72, dict(mat='gian', mieng='nghien', mau='#FFC145')), ('mono', .6, .52, .72, dict(mat='gian', mieng='nghien')), ('moi', .75, .66, .66, dict(mat='soc', mieng='hela', tay='keo', nhan='keo dán', mau='#FFB36B'))],
    noi=[(0, 'Kéo từ từ thôi, tui *tuột tay* bây giờ!'), (4, 'Bên này cũng vậy!')]),
  dict(boi='mau:#F9DF9C', duoi=lambda o: R(o.X(.62), o.y - 9, o.w * .4, o.h + 18, 0, '#A9D4FF', INK, 6) + P(f'M{o.X(.5)},{o.y-9} l-18,{o.h*.2} l26,{o.h*.2} l-22,{o.h*.22} l20,{o.h*.2} l-10,{o.h*.24} H{o.X(.62)} V{o.y-9} Z', '#1B1B3A', INK, 5), nv=[('vk', .24, .52, .85, dict(mat='lap', mieng='cuoito', tay='day')), ('giot', .3, .8, .72, dict(mat='cuoi', mieng='cuoito', tay='day'))], sfx=[('RẮC!', .68, .17, 76, '#FFE45C', 8)],
    noi=[(0, 'Có *khe* kìa. Vô tụi bây!')]),
  dict(boi='lop', duoi=lambda o: G(f'translate({o.X(.7)},{o.Y(.3)}) scale(.86)', P('M-100,-70 V60 H100 V-70', K0, '#fff', 8) + R(-92, -52, 184, 104, 4, SAN, '#fff', 4) + mui(-84, 0, 46, 0, '#FFE45C', 7) + mui(84, 0, -46, 0, '#FFE45C', 7) + mui(0, 48, 0, -40, '#FFE45C', 7)), nv=[('tuy', .24, .72, .9, dict(mieng='noi', tay='chingang'))], can=[(.5, .06, .92, .52)],
    noi=[(0, 'Dính năm mặt cùng lúc: muốn co mà *không có chỗ* để co.', dict(o=(.62, .74)))]),
  dict(boi='pk3', nv=[('men', .3, .7, .96, dict(mat='nham', mieng='noi', tay='cam', do='den', gang=True))],
    noi=[(0, 'Dạ, từng lớp *2 mm*, đắp xéo, chiếu từng lớp.')]),
  dict(boi='tia:#FFD3D6,#FFE7E8', nv=[('men', .28, .74, .86, dict(mat='lolang', mieng='mim', tay='cam2')), ('nga', .76, .75, .84, dict(mat='lim', mieng='nhech', tay='khoanh'))],
    noi=[(0, 'Áo tui cũng *co* nè.'), (1, 'Áo không co. Tại *ba tô phở*.')]),
])
def h_khoangcach():
    s = R(0, 0, 1000, 250, 0, '#fff', K0, 0)
    for i in range(4): s += C(80 + i * 118, 90, 34, '#FF9F5A' if i % 2 == 0 else '#FFC145', INK, 5) + P(f'M{66+i*118},84 h28 M{66+i*118},96 h28', K0, INK, 4)
    for i in range(3): s += P(f'M{80+i*118+42},90 h34', K0, '#8E9BB0', 4, 'stroke-dasharray="5 7"')
    s += P('M80,150 v14 h118 v-14', K0, INK, 4) + L('0,3–0,4 nm', 139, 192, 24, 'middle', dam=800) + L('Trước khi chiếu: lực van der Waals yếu', 256, 232, 23, 'middle')
    s += mui(520, 90, 90, 0, '#1F5EFF', 10) + L('ánh sáng xanh', 565, 56, 21, 'middle', '#1F4FD8')
    for i in range(3): s += P(f'M{690+i*72},90 h72', K0, INK, 14) + P(f'M{690+i*72},90 h72', K0, '#fff', 6)
    for i in range(4): s += C(690 + i * 72, 90, 32, '#FF9F5A' if i % 2 == 0 else '#FFC145', INK, 5)
    s += P('M690,150 v14 h72 v-14', K0, INK, 4) + L('≈ 0,15 nm', 726, 192, 24, 'middle', dam=800) + L('Sau khi chiếu: liên kết cộng hóa trị', 780, 232, 23, 'middle')
    return 1000, 250, s
def h_c():
    s = R(0, 0, 1000, 300, 0, '#fff', K0, 0)
    ds = (('Xoang I, V', '5 : 1', (1, 1, 1, 1)), ('Xoang II (MOD)', '2 : 1', (1, 0, 1, 1)), ('Xoang III', '1 : 1', (1, 0, 1, 0)), ('Xoang IV', '0,5 : 1', (0, 0, 1, 0)))
    for i, (t, c, k) in enumerate(ds):
        x = 125 + i * 250; a = 74
        s += R(x - a, 36, 2 * a, 120, 0, '#FBD3D6', K0, 0)
        tu_, dn = 'stroke-dasharray="9 8"', ''
        s += P(f'M{x-a},36 h{2*a}', K0, '#1F5EFF', 7, tu_)
        s += P(f'M{x-a},36 v120', K0, '#C62F22' if k[0] else '#1F5EFF', 9 if k[0] else 7, dn if k[0] else tu_)
        s += P(f'M{x+a},36 v120', K0, '#C62F22' if k[2] and i != 3 else '#1F5EFF', 9 if k[2] and i != 3 else 7, dn if k[2] and i != 3 else tu_)
        s += P(f'M{x-a},156 h{2*a}', K0, '#C62F22' if i < 2 or i == 3 else '#1F5EFF', 9 if i < 2 or i == 3 else 7, dn if i < 2 or i == 3 else tu_)
        s += T(c, x, 112, 44, INK, 'to') + L(t, x, 200, 24, 'middle', dam=800)
    s += P('M150,250 h60', K0, '#C62F22', 9) + L('mặt dán (bị giữ chặt)', 224, 258, 23) + P('M560,250 h60', K0, '#1F5EFF', 7, 'stroke-dasharray="9 8"') + L('mặt tự do (co được)', 634, 258, 23)
    return 1000, 285, s
HINH = dict(kc=h_khoangcach, c=h_c)
GIAI = '''
> Trước khi chiếu đèn, các phân tử nhựa đứng cách nhau khoảng 0,3–0,4 nm. Khi trùng hợp, chúng nối tay bằng liên kết cộng hóa trị và chỉ còn cách nhau khoảng 0,15 nm. Hàng tỉ cặp cùng xích lại nên cả khối co.
# Co vì khoảng cách giữa các phân tử ngắn lại
!hinh kc | Hình 1. Cùng số phân tử, nhưng sau khi nối thành chuỗi thì chiếm ít chỗ hơn. | 38
**Trùng hợp** là phản ứng nối nhiều phân tử nhỏ (monome) thành chuỗi dài (polyme). Đèn kích hoạt chất khởi đầu, sinh ra **gốc tự do**: phân tử có một electron lẻ, rất ham nối. Gốc tự do mở nối đôi C=C của monome đầu tiên, rồi phản ứng lan như domino.
!so 1–6% | co thể tích của composite nha khoa, tùy công thức[1] || 5–15 MPa | ứng suất co kéo lên mặt dán[2] || 0% | co của hạt độn: càng nhiều hạt, càng ít co
# Co nhiều chưa đáng sợ bằng không có chỗ để co
Composite nằm trong xoang bị keo giữ chặt vào vách. Nó muốn nhỏ lại nhưng vách không cho. Lực kéo căng đó gọi là **ứng suất co**. Lúc đầu nhựa còn chảy được nên tự giãn ra bù vào. Sau **điểm gel**, nhựa hết chảy, mọi phần co tiếp theo đều dồn thành lực kéo lên mặt dán.
!noi nga:to:noi | Vậy vật liệu càng cứng thì kéo càng mạnh hả cô?
!noi tuy:cuoi:cuoi | Đúng. Cùng một mức co, vật liệu có mô đun đàn hồi cao tạo ứng suất lớn hơn.
===
# C-factor: đếm mặt dán và mặt tự do
**Yếu tố hình dạng (C-factor)** bằng diện tích mặt dán chia cho diện tích mặt tự do. Mặt tự do là nơi nhựa lõm xuống được để xả bớt lực. C-factor càng cao, ứng suất càng lớn[3].
!hinh c | Hình 2. C-factor gần đúng theo loại xoang. Xoang I và V bất lợi nhất dù trông nhỏ và đơn giản. | 43
!vd Tính thử: Xoang I hình hộp dài 4 mm, rộng 3 mm, sâu 2 mm. // Mặt dán = đáy 4 × 3 + hai vách 4 × 2 × 2 + hai vách 3 × 2 × 2 = 12 + 16 + 12 = **40 mm²**. // Mặt tự do = 4 × 3 = **12 mm²**. C-factor = 40 : 12 ≈ **3,3**. Xoang càng sâu, con số này càng tăng.
# Hậu quả nhìn thấy trên răng
|Lực kéo thắng ở đâu|Biểu hiện|
|Mặt dán với ngà|Khe ở đáy, ê khi cắn, ê lạnh|
|Bờ men|Đường trắng ở bờ do men nứt, đổi màu bờ về sau|
|Cả thân răng|Hai múi bị kéo lại gần nhau, răng căng tức|
# Làm sao cho đỡ?
- **Đắp từng lớp xéo**, mỗi lớp tối đa 2 mm, không nối hai vách đối diện trong cùng một lớp.
- **Bulk-fill**: loại composite chỉnh công thức để đắp lớp 4–5 mm.
- **Composite lỏng** lót mỏng ở đáy: mềm hơn nên hấp thu bớt lực.
- **Dán tốt**: keo bám chắc thì lực co khó giật ra.
===
!vd Ca ngắn: Nữ 30 tuổi, trám xoang I sâu răng 37 bằng composite thường, đắp một lần dày 4 mm. Sau một tuần vẫn đau nhói khi nhai trúng hạt cứng, nhả ra là hết. Khớp cắn đã chỉnh, thử lạnh bình thường. // **Phân tích:** hai lỗi cùng lúc. Co mạnh trong xoang C-factor cao làm bong đáy, và đèn không chiếu tới đáy 4 mm. Khi nhai, miếng trám nhún xuống, dịch trong khe bị bơm vào ống ngà. // **Xử trí:** tháo miếng trám, kiểm tra vết nứt, dán lại và đắp từng lớp.
# Bằng chứng lâm sàng nói gì?
Tổng quan năm 2022 so sánh đắp từng lớp với đắp khối bằng bulk-fill ở răng sau. Nguy cơ ê sau trám trong 30 ngày đầu và sau 1–3 năm **không khác nhau**[4]. Bài học: bulk-fill đúng loại, đúng độ dày thì dùng được. Lỗi trong ca trên là lấy composite **thường** mà đắp dày như bulk-fill.
# Hiểu lầm hay gặp
!sai Đắp từng lớp chỉ để giảm co. => Còn một lý do chắc chắn hơn: để ánh sáng chiếu tới đáy mỗi lớp (xem câu 5).
!sai Miếng trám co là co về phía đèn. => Composite co theo hướng mặt dán và hình dạng xoang giữ nó. Dán chắc ở đâu thì nhựa kéo về đó.
!sai Co rồi thì mãi nhỏ như vậy. => Composite hút nước và nở nhẹ sau nhiều tuần, bù được một phần. Khe đã bong thì không tự liền.
!nn Co là do phân tử nối lại gần nhau hơn. // Cái gây hại là ứng suất: co mà bị giữ. // C-factor cao nhất ở xoang I và V. // Composite thường: lớp ≤ 2 mm. Bulk-fill: theo hãng, thường 4–5 mm.
'''
