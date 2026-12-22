from chung import *
from giai import L, dan
SO, MAU = 6, '#3B4392'
HOI = ['Nhầm hoài:', '*vi lậu* và *siêu lậu*']
TUA = 'Hai tên trộm'
def den_(o, x, y, x2, y2, r): return P(f'M{o.X(x):.0f},{o.Y(y):.0f} L{o.X(x2)-r:.0f},{o.Y(y2)-r*.5:.0f} L{o.X(x2)+r:.0f},{o.Y(y2)+r*.7:.0f} Z', '#FFF3A6', K0, 0, 'opacity=".55"')
MO = dict(boi='dem', nv=[('vl', .32, .62, 2.7, dict(mat='liec', mieng='nhech', tay='chong')), ('sl', .79, .72, 1.5, dict(mat='gian', tay='chi')), ('vk', .14, .83, .9, dict(mat='lap', mieng='cuoito')), ('vk', .5, .84, .8, dict(mat='cuoi', mieng='cuoito')), ('vk', .32, .88, .7, dict(mat='thuong', mieng='cuoi'))], sfx=[('SUỴT…', .74, .5, 84, '#fff', 8)])
KHE = lambda o, x, w=.1: R(o.X(x), o.y - 9, o.w * 1.1, o.h + 18, 0, '#A9D4FF', INK, 6) + P(f'M{o.X(x-w)},{o.y-9} l{-10},{o.h*.25} l16,{o.h*.25} l-14,{o.h*.27} l10,{o.h*.3} H{o.X(x)} V{o.y-9} Z', '#22243F', INK, 5)
T1 = ([(1.1, [1]), (1.12, [1.05, 1], 18), (1.05, [1])], [
  dict(boi='mau:#2A2F66', chu='Bờ miếng trám, lúc nửa đêm', duoi=lambda o: R(o.X(.62), o.y - 9, o.w * .5, o.h + 18, 0, '#A9D4FF', INK, 6) + R(o.x - 9, o.Y(.55), o.w * .5, o.h, 0, '#F9DF9C', INK, 6) + P(f'M{o.X(.5)-14},{o.Y(.55)} H{o.X(.62)} V{o.y+o.h+9} H{o.X(.5)-6} l12,{-o.h*.15} l-14,{-o.h*.15} Z', '#22243F', INK, 5), nv=[('vl', .34, .4, 1.0, dict(mat='liec', mieng='noi', tay='chi')), ('vk', .16, .42, .72, dict(mat='lap', mieng='cuoito')), ('vk', .06, .46, .6, dict(mat='cuoi', mieng='cuoi'))],
    nhan=[('composite', .82, .2), ('răng', .2, .86), ('khe hở', .75, .7, .56, .74)], noi=[(0, 'Có *khe* rồi. Gọi anh em vô!', dict(o=(.55, .16)))]),
  dict(boi='mau:#F9DF9C', duoi=lambda o: KHE(o, .78, .3), nv=[('vl', .62, .56, .9, dict(mat='xiet', mieng='nghien', tay='len')), ('vk', .6, .84, .6, dict(mat='cuoi', mieng='cuoito'))], noi=[(0, 'Khe rộng vài *micromet*, vác cả băng vô được!')]),
  dict(boi='mau:#CFE0FF', nv=[('men', .3, .72, .92, dict(mat='gian', mieng='noi', tay='cam', do='guong', gang=True)), ('nga', .77, .73, .88, dict(mat='to', mieng='noi', tay='suynghi'))], noi=[(0, 'Bờ miếng trám *đen thui* kìa!'), (1, 'Có dấu vết rồi.')]),
  dict(boi='tia:#FF7A1A,#FF9A4D', nv=[('men', .13, .7, .84, dict(mat='gian', mieng='hela', tay=((-92, 232), (140, 130)), gang=True)), ('vl', .43, .64, .98, dict(mat='xiet', mieng='meo', tay='len')), ('nga', .85, .74, .8, dict(mat='cuoi', mieng='cuoito', tay='nhun'))], sfx=[('TÓM!', .66, .18, 84, '#FFE45C', 7)],
    noi=[(1, 'Còn *thằng em* tui, mấy người không thấy được đâu…')]),
])
MI = lambda o, n=9: ''.join(P(f'M{o.X((i+.5)/n):.0f},{o.Y(.86):.0f} q-26,{-o.h*.2:.0f} 0,{-o.h*.4:.0f} t0,{-o.h*.36:.0f}', K0, INK, 30) + P(f'M{o.X((i+.5)/n):.0f},{o.Y(.86):.0f} q-26,{-o.h*.2:.0f} 0,{-o.h*.4:.0f} t0,{-o.h*.36:.0f}', K0, '#F0CF9A', 21) for i in range(n))
T2 = ([(1.12, [1]), (1.08, [1.1, 1], 16), (1.12, [1.35, 1], 12)], [
  dict(boi='mau:#FFB57E', chu='Trong lớp lai, không có khe nào', duoi=lambda o: MI(o) + R(o.x - 9, o.Y(.84), o.w + 18, o.h, 0, '#F4C95D', INK, 6), nv=[('sl', .42, .6, 1.0, dict(mat='gian', tay='chi')), ('cola', .87, .56, .85, dict(mat='to', mieng='noi', h=130))],
    noi=[(0, 'Không khe thì *đi xuyên lớp lai*.'), (1, 'Ai mới chạy ngang vậy?')]),
  dict(boi='mau:#FFB57E', duoi=lambda o: MI(o, 5), nv=[('sl', .3, .6, .85, dict(mat='liec', tay='day')), ('giot', .62, .72, .62, dict(mat='cuoi', mieng='cuoito', tay='day')), ('vk', .86, .62, .72, dict(mat='gian', mieng='nghien'))], noi=[(0, 'Lỗ dưới *0,1 micromet*. Chỉ nước theo nổi tui.'), (2, 'Kẹt!')]),
  dict(boi='mau:#C98F66', chu='Vài năm sau…', nv=[('cola', .3, .62, .95, dict(mat='nham', mieng='mim', h=130, mau='#CDB48A')), ('cola', .7, .68, .95, dict(mat='chong', mieng='meo', h=110, mau='#CDB48A', ngh=-16))], noi=[(0, 'Lưng tui… *mục* rồi…')]),
  dict(boi='lop', nv=[('vl', .57, .5, .62, dict(mat='nham', mieng='mim', nhan='có khe')), ('sl', .82, .52, .7, dict(mat='lim', nhan='không khe')), ('tuy', .2, .72, .86, dict(mieng='noi', tay='chingang'))], noi=[(2, 'Thằng anh cần *khe*. Thằng em ở trong *lớp lai*.', dict(o=(.66, .86), n=2))]),
  dict(boi='mau:#E4E7FF', nv=[('men', .5, .74, .9, dict(mat='gian', mieng='cuoito', tay='chong'))], noi=[(0, 'Bắt thằng anh trước, *canh* thằng em sau!')]),
])
def h_lau():
    s = R(0, 0, 1000, 370, 0, '#fff', K0, 0)
    for i, t in enumerate(('Vi lậu (microleakage)', 'Siêu lậu (nanoleakage)')):
        x = 20 + i * 490; s += R(x, 50, 470, 300, 0, '#F4C95D', INK, 5) + R(x + 2.5, 52.5, 465, 90, 0, '#A9D4FF', K0, 0)
        if i == 0:
            s += R(x + 2.5, 142, 465, 34, 0, '#FF9F5A', K0, 0) + P(f'M{x+2.5},176 q40,-8 80,0 t80,0 t80,0 t80,0 t80,0 t65,0 V214 q-30,8 -65,0 t-80,0 t-80,0 t-80,0 t-80,0 t-80,0 Z', '#22243F', INK, 4)
            for a in (50, 130, 220, 300, 390): s += C(x + a, 194, 11, '#7BC950', INK, 3.5)
            s += P(f'M{x+14},194 h420', K0, '#8FE0FF', 4, 'stroke-dasharray="12 9"')
            s += L('composite', x + 18, 106, 23) + L('khe hở: vài micromet', x + 235, 252, 24, 'middle', dam=800) + L('vi khuẩn và dịch cùng đi qua', x + 235, 284, 23, 'middle')
        else:
            s += R(x + 2.5, 142, 465, 34, 0, '#FF9F5A', K0, 0) + R(x + 2.5, 176, 465, 62, 0, '#FFC79A', K0, 0)
            for j in range(15): s += P(f'M{x+18+j*32},238 q-9,-15 0,-30 t0,-30', K0, '#B9803A', 6)
            for j in range(14): s += C(x + 34 + j * 32, 226 - (j % 3) * 8, 4.6, '#1F5EFF', K0, 0)
            s += P(f'M{x},176 h470 M{x},238 h470', K0, INK, 4) + L('composite', x + 18, 106, 23) + L('khít, không khe', x + 452, 166, 20, 'end') + L('lớp lai, lỗ dưới 0,1 micromet', x + 235, 276, 24, 'middle', dam=800) + L('chỉ nước và ion đi qua', x + 235, 308, 23, 'middle')
        s += P(f'M{x},142 h470', K0, INK, 4) + L(t, x + 235, 34, 28, 'middle', '#3B4392', 800)
    return 1000, 370, s
def h_thoigian():
    s = R(0, 0, 1000, 210, 0, '#fff', K0, 0) + P('M60,92 H930', K0, INK, 8) + P('M930,92 l-20,-13 v26 Z', INK, INK, 4)
    for i, (t, a, b) in enumerate((('Ngày đầu', 'lớp lai còn vài', 'chỗ nhựa chưa tới'), ('Vài tháng', 'nước thấm vào,', 'kéo nhựa ra dần'), ('Vài năm', 'MMP cắt collagen', 'không được bọc'), ('Về sau', 'lớp lai yếu đi,', 'có thể thành khe thật'))):
        x = 120 + i * 236; s += C(x, 92, 17, ('#17B794', '#FFC145', '#FF7A1A', '#E0322B')[i], INK, 5) + L(t, x, 54, 25, 'middle', dam=800) + L(a, x, 146, 22, 'middle', dam=500) + L(b, x, 174, 22, 'middle', dam=500)
    return 1000, 196, s
HINH = dict(lau=h_lau, tg=h_thoigian)
GIAI = '''
> Vi lậu cần một **khe** giữa miếng trám và răng, vi khuẩn chui qua được. Siêu lậu xảy ra **khi không có khe**: nước và ion thấm qua những lỗ cực nhỏ nằm trong lớp lai.
# Đặt cạnh nhau cho khỏi nhầm
!hinh lau | Hình 1. Cùng một chỗ dán, hai kiểu rò rỉ khác nhau. | 50
|Tiêu chí|Vi lậu|Siêu lậu|
|Vị trí|Khe giữa phục hồi và thành xoang|Bên trong lớp lai|
|Kích thước đường đi|Vài micromet trở lên|Khoảng 20–100 nanomet[1]|
|Cái gì đi qua|Vi khuẩn, dịch, chất màu, thức ăn|Nước, ion, phân tử nhỏ, enzym|
|Có ở men không|Có, khi bờ men hở|Không theo nghĩa gốc, vì men không có lưới collagen|
|Nhìn bằng mắt|Có thể: bờ nâu, đen, giắt|Không. Phải nhuộm bạc nitrat và soi hiển vi điện tử|
|Hậu quả sớm|Ê, đổi màu bờ, sâu thứ phát|Thường không có triệu chứng|
|Hậu quả lâu dài|Viêm tủy, thay miếng trám|Lớp dán thoái biến, giảm độ bền|
===
# Siêu lậu được đặt tên thế nào?
Năm 1995, Sano và cộng sự bơm bạc nitrat vào chỗ dán ngà **không hề có khe**. Dưới kính hiển vi điện tử, bạc vẫn nằm rải rác trong lớp lai. Nhóm đề nghị gọi đó là nanoleakage để phân biệt với vi lậu[2].
Nguyên nhân: axit lấy khoáng sâu hơn mức nhựa thấm tới. Phần chênh lệch là collagen trần, chứa nước (xem lại câu 2).
# Lớp lai già đi như thế nào?
!hinh tg | Hình 2. Tiến trình thoái biến của lớp dán ở ngà. | 28
**MMP** (matrix metalloproteinase) là nhóm enzym cắt collagen có sẵn trong ngà. Khi axit làm lộ collagen, MMP cũng được giải phóng. Collagen không được nhựa bọc trở thành mồi của chúng.
!noi nga:to:noi | Vậy siêu lậu làm bệnh nhân ê hả cô?
!noi tuy:thuong:noi | Không chắc. Siêu lậu nhỏ hơn vi lậu rất nhiều và ý nghĩa lâm sàng của nó tới nay vẫn chưa rõ[1]. Ê nhiều thì đi tìm khe hở, khớp cắn và tủy trước.
# Chống từng tên
|Chống vi lậu|Chống siêu lậu|
|Cách ly tốt, rửa sạch nước bọt|Giữ ngà ẩm vừa đủ|
|Đắp từng lớp, chiếu đủ đèn|Chà keo chủ động, đủ giây|
|Mài vát men, giữ bờ xoang ở men|Thổi bay hết dung môi trước khi chiếu|
|Đánh bóng, không để dư ở bờ|Chiếu đủ đèn lớp keo|
===
!vd Ca ngắn: Nam 40 tuổi, miếng trám composite răng 25 đặt 6 năm. Bờ ngoài có một đường nâu mảnh. Bờ cứng, không ê, phim không thấy vùng thấu quang. Có cần thay không? // **Phân tích:** đổi màu bờ cho biết có rò rỉ chất màu ở mép, chưa chứng minh có sâu. // **Xử trí:** đánh bóng lại bờ, sửa tại chỗ nếu có khuyết nhỏ, chụp ảnh theo dõi. Thay toàn bộ sẽ mất thêm mô răng lành.
# Khi nào mới nghĩ có vi lậu đáng xử trí?
- Có lỗ hoặc bờ mềm khi khám.
- Phim cánh cắn thấy vùng thấu quang cạnh miếng trám.
- Ê lạnh mới xuất hiện hoặc tăng dần ở răng đã trám lâu.
# Mẹo nhớ
!tu **Vi** lậu: “Vi” như trong **vi khuẩn**. Đủ rộng cho vi khuẩn đi qua. // **Siêu** lậu: siêu nhỏ, đơn vị nanomet. Chỉ nước lọt được.
# Hiểu lầm hay gặp
!sai Siêu lậu là vi lậu nhưng nhỏ hơn. => Khác cả vị trí. Vi lậu ở khe hở, siêu lậu ở trong lớp lai khi không có khe.
!sai Miếng trám khít hoàn toàn thì không rò gì hết. => Keo dán ngà hiện nay chưa loại bỏ hoàn toàn được siêu lậu[1].
!nn Vi lậu = có khe, vi khuẩn qua được. // Siêu lậu = không khe, chỉ nước và ion, nằm trong lớp lai. // Bờ đổi màu chưa phải là sâu. // Phòng cả hai bằng cách dán đúng từng bước.
'''
