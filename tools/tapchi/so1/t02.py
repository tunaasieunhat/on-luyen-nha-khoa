from chung import *
from giai import L, dan
SO, MAU = 2, BACHA
HOI = ['Vì sao *thổi khô*', 'ngà lại hỏng?']
TUA = 'Sợi mì hết nước'
def hoi_(o, x0, y0, x1, n=4, cach=34): return ''.join(P(f'M{o.X(x0):.0f},{o.Y(y0)+i*cach:.0f} Q{o.X((x0+x1)/2):.0f},{o.Y(y0)+i*cach-24:.0f} {o.X(x1):.0f},{o.Y(y0)+i*cach:.0f}', K0, '#fff', 9, 'opacity=".9" stroke-dasharray="60 22"') for i in range(n))
MO = dict(boi='tia:#17B794,#35C9A8,.3,.5', nv=[('men', .27, .5, 1.75, dict(mat='gian', mieng='cuoito', tay=((-92, 232), (128, 150)), do='xit', gang=True)),
   ('cola', .62, .66, 1.25, dict(mat='xiet', mieng='meo', ngh=38, h=200)), ('cola', .78, .74, 1.3, dict(mat='chong', mieng='hela', ngh=62, h=200)), ('cola', .9, .62, 1.15, dict(mat='soc', mieng='o', ngh=30, h=200)), ('giot', .74, .47, 1.0, dict(mat='khoc' if 0 else 'xiet', mieng='hela', tay='len', ngh=24)), ('giot', .92, .42, .8, dict(mat='soc', mieng='o', tay='len', ngh=30))],
   duoi=lambda o: hoi_(o, .5, .5, 1.0, 6, 60), sfx=[('XÌÌÌ!', .72, .335, 118, '#fff', -8)])
T1 = ([(1, [1.35, 1], 18), (1.15, [1]), (1.05, [1, 1.1], 16)], [
  dict(boi='lab', chu='Giờ thực tập dán', nv=[('nga', .27, .72, .9, dict(mat='thuong', mieng='noi', tay='cam', do='so')), ('men', .76, .72, .92, dict(mat='cuoi', mieng='cuoito', tay='gio', do='xit', gang=True))],
    noi=[(0, 'Rửa axit xong rồi. Bước tiếp theo là…'), (1, 'Thổi cho *khô queo*, vậy mới dính chắc!')]),
  dict(boi='tia:#1F5EFF,#5C8BFF,.4,.6', nv=[('men', .36, .64, 1.15, dict(mat='gian', mieng='nghien', tay=((-92, 232), (120, 130)), do='xit', gang=True))], duoi=lambda o: hoi_(o, .66, .5, 1.02, 4, 38), sfx=[('XÌÌÌÌ!', .56, .16, 78, '#FFE45C', -5)]),
  dict(boi='lai', chu='Cùng lúc đó, trên mặt ngà…', nv=[('cola', .16, .42, 1.0, dict(mat='cuoi', mieng='cuoito', h=170, tay='len')), ('giot', .3, .56, .62, dict(mat='cuoi', mieng='cuoi')), ('cola', .44, .46, 1.0, dict(mat='thuong', mieng='noi', h=160)), ('giot', .59, .52, .66, dict(mat='thuong', mieng='cuoi')), ('cola', .74, .43, 1.0, dict(mat='nham', mieng='cuoi', h=168)), ('giot', .89, .6, .6, dict(mat='cuoi', mieng='cuoito'))],
    nhan=[('ngà bên dưới', .5, .94), ('sợi collagen', .1, .8)], noi=[(2, 'Axit lấy hết khoáng rồi. Tụi mình đứng thẳng được là nhờ có *nước*.')]),
  dict(boi='lai', duoi=lambda o: hoi_(o, -.02, .2, .9, 5, 50), nv=[('giot', .2, .58, .7, dict(mat='xiet', mieng='hela', tay='len', ngh=30)), ('giot', .85, .5, .66, dict(mat='soc', mieng='o', tay='len', ngh=36)), ('cola', .52, .62, .85, dict(mat='soc', mieng='hela', h=110, ngh=16, tay='len'))],
    noi=[(2, 'Nước ơi, đừng đi!', dict(n=1, o=(.5, .17)))]),
  dict(boi='lai', nv=[('cola', .2, .6, .95, dict(mat='chong', mieng='meo', h=150, ngh=-72)), ('cola', .5, .72, .95, dict(mat='nham', mieng='meo', h=150, ngh=-84)), ('cola', .74, .56, .95, dict(mat='chong', mieng='mim', h=140, ngh=-64))], sfx=[('XẸP…', .72, .18, 78, '#F0CF9A', 6)],
    noi=[(0, 'Xẹp… hết… rồi…')]),
])
T2 = ([(1.1, [1]), (1.08, [1, 1.1], 16), (1.08, [1, 1.15], 14)], [
  dict(boi='lai', chu='Primer và nhựa dán tới', nv=[('moi', .16, .5, .85, dict(mat='soc', mieng='noi', tay='len', nhan='primer')), ('mono', .36, .52, .75, dict(mat='lolang', mieng='mim', tay='chong', nhan='monome nhựa')), ('cola', .53, .72, .8, dict(mat='nham', mieng='meo', h=150, ngh=-82)), ('cola', .78, .66, .85, dict(mat='chong', mieng='noi', h=140, ngh=-76))],
    noi=[(0, 'Cho tụi tui *thấm vô* với!'), (3, 'Sợi dính chùm rồi, hết chỗ chen…')]),
  dict(boi='ong1', nv=[('giot', .3, .56, .85, dict(mat='cuoi', mieng='cuoito', tay='day')), ('giot', .56, .64, .75, dict(mat='lap', mieng='cuoito', tay='day')), ('ad', .84, .62, .85, dict(mat='xiet', mieng='hela', tay='len', nhan='sợi Aδ'))],
    noi=[(0, 'Dưới lớp keo còn *trống* nè, chạy thôi!'), (2, 'LẠI NỮA?!', dict(k='het'))]),
  dict(boi='pk3', nv=[('tuy', .3, .66, 1.0, dict(mieng='noi', tay='cam', do='bong', gang=True))],
    noi=[(0, 'Thấm, đừng thổi khô. Mặt ngà phải còn *ẩm bóng* mà không đọng vũng.')]),
  dict(boi='lai', nv=[('cola', .2, .44, .95, dict(mat='lap', mieng='cuoito', h=150, tay='len')), ('giot', .42, .56, .66, dict(mat='cuoi', mieng='cuoito', tay='len')), ('cola', .64, .5, .95, dict(mat='cuoi', mieng='cuoito', h=140, tay='len')), ('moi', .87, .58, .62, dict(mat='cuoi', mieng='cuoi'))],
    noi=[(0, 'Có nước là *đứng dậy* liền!')]),
  dict(boi='mau:#FFE7B8', nv=[('men', .3, .74, .92, dict(mat='chong', mieng='meo', tay='omdau')), ('nga', .76, .74, .9, dict(mat='lim', mieng='nhech', tay='khoanh'))],
    noi=[(0, 'Khô quá hỏng, ướt quá cũng hỏng?!'), (1, 'Y như nấu mì. Ông nấu lần nào cũng *nhão*.')]),
])
def h_baam():
    s = R(0, 0, 1000, 330, 0, '#fff', K0, 0)
    for i, (t, m) in enumerate((('Quá khô', '#C62F22'), ('Ẩm vừa đủ', '#0C7A5A'), ('Quá ướt', '#C62F22'))):
        x = 20 + i * 327; s += R(x, 14, 306, 210, 10, '#FF9F5A', INK, 5) + R(x, 14, 306, 60, 10, '#A9D4FF', INK, 5) + R(x + 2.5, 94, 301, 86, 0, '#FFE3C2' if i != 1 else '#FFB57E', K0, 0) + R(x, 180, 306, 44, 8, '#F4C95D', INK, 5)
        if i == 0:
            s += R(x + 2.5, 112, 301, 68, 0, '#D9EEFF', K0, 0)
            for j in range(7): s += P(f'M{x+14+j*32},{164-(j%3)*9} q18,-8 36,2 t30,2', K0, '#B9803A', 8)
        else:
            for j in range(8): s += P(f'M{x+24+j*37},180 q-12,-22 0,-42 t0,-38', K0, '#B9803A', 8)
        if i == 2: s += ''.join(C(x + a, b, r, '#CFEBFF', '#2F6FA8', 3) for a, b, r in ((50, 104, 15), (112, 128, 20), (176, 98, 13), (226, 136, 22), (274, 108, 14), (152, 156, 12)))
        s += L(t, x + 153, 258, 27, 'middle', m, 800) + L(('lưới xẹp, nhựa không vào', 'nhựa ôm quanh từng sợi', 'giọt nước chen vào nhựa')[i], x + 153, 292, 22, 'middle', dam=500)
    s += L('composite', 34, 53, 21) + L('keo dán', 34, 90, 17) + L('ngà còn khoáng', 34, 210, 21)
    return 1000, 312, s
def h_lai():
    s = R(0, 0, 1000, 300, 0, '#fff', K0, 0) + R(0, 0, 620, 74, 0, '#A9D4FF', K0, 0) + R(0, 74, 620, 40, 0, '#FF9F5A', K0, 0) + R(0, 114, 620, 62, 0, '#FFC79A', K0, 0) + R(0, 176, 620, 124, 0, '#F4C95D', K0, 0)
    for j in range(17): s += P(f'M{18+j*36},176 q-10,-14 0,-28 t0,-28', K0, '#B9803A', 6)
    for j in range(6): s += P(f'M{52+j*102},112 L{44+j*102},176 L{48+j*102},262 Q{54+j*102},274 {60+j*102},262 L{64+j*102},176 L{56+j*102},112 Z', '#FF9F5A', '#C9641F', 3)
    s += P('M0,74 H620 M0,114 H620 M0,176 H620 M620,0 V300', K0, INK, 4)
    for t, y, yy in (('Composite', 44, 40), ('Lớp keo dán', 98, 94), ('Lớp lai: nhựa + collagen', 152, 146), ('Đuôi nhựa trong ống ngà', 224, 226), ('Ngà còn khoáng', 280, 282)): s += dan(664, y, 600 if 'Đuôi' not in t else 562, yy) + L(t, 674, y + 8, 25)
    return 1000, 300, s
HINH = dict(baam=h_baam, lai=h_lai)
GIAI = '''
> Sau khi xoi mòn bằng axit, mặt ngà chỉ còn một lưới sợi collagen mềm, được nước nâng đỡ. Thổi khô thì nước bay đi, lưới xẹp xuống và nhựa dán không chui vào được. Kết quả là dán yếu và răng dễ ê.
# Axit đã làm gì với ngà?
Axit phosphoric 35–37% hòa tan lớp mùn ngà và lấy khoáng ở vài micromet ngà trên cùng. Chỗ khoáng vừa mất được nước lấp vào. Còn lại là các **sợi collagen** treo trong nước, giống sợi mì trong tô.
Mục tiêu của dán ngà là thay phần nước đó bằng nhựa. Nhựa bọc quanh từng sợi rồi đông cứng, tạo thành **lớp lai** (hybrid layer).
# Thổi khô thì chuyện gì xảy ra?
1) Nước bay hơi, các sợi collagen mất chỗ dựa và dính vào nhau.
2) Lưới xẹp, khe giữa các sợi hẹp lại. Primer và nhựa bị chặn ở phía trên.
3) Bên dưới còn một vùng collagen trần ngậm nước. Dịch ngà vẫn di chuyển được ở đó nên răng ê.
4) Về lâu dài, vùng collagen không được nhựa bảo vệ bị enzym và nước phá hủy dần.
!hinh baam | Hình 1. Ngà đã xoi mòn ở ba mức ẩm. Chỉ mức giữa cho nhựa thấm hết lưới collagen. | 46
# Còn men thì sao?
Men gần như không có collagen nên thổi khô thoải mái. Men xoi mòn đúng sẽ có màu **trắng đục như phấn** khi khô. Xoang có cả men và ngà thì lấy ngà làm chuẩn: nhìn men trắng đục, ngà ẩm bóng.
===
# Lớp lai nằm ở đâu?
!hinh lai | Hình 2. Các lớp từ composite xuống ngà. Lớp lai chỉ dày vài micromet nhưng quyết định độ kín của miếng trám. | 42
# Keo nào sợ khô, keo nào đỡ sợ?
|Hệ dán|Với ngà bị thổi khô|Ghi nhớ|
|Xoi mòn và rửa, dung môi **acetone**|Bất lợi: acetone đuổi nước, không làm lưới nở lại|Càng cần giữ ngà ẩm|
|Xoi mòn và rửa, dung môi **cồn/nước**|Đỡ nhạy hơn: có nước nên lưới nở lại được một phần[1]|Vẫn nên giữ ẩm|
|**Tự xoi mòn**|Không rửa axit trên ngà nên không có bước làm xẹp lưới|Chà keo chủ động đủ thời gian|
|**Keo đa năng** (universal)|Tùy sản phẩm, có loại bị ảnh hưởng rõ bởi độ ẩm[2]|Đọc hướng dẫn của hãng|
Kết quả phòng thí nghiệm không đồng nhất. Một nghiên cứu năm 2016 thử ba keo, chỉ một keo khác biệt rõ giữa thổi khô và thấm ẩm[1]. Vì vậy hãy theo hướng dẫn của từng sản phẩm.
# Ướt quá cũng không được
Nước đọng làm loãng keo. Phần nhựa kỵ nước tách ra, để lại giọt nước, lớp lai bị rỗ.
!noi men:lolang:noi | Vậy đổi sang keo tự xoi mòn là hết ê hả cô?
!noi tuy:thuong:noi | Chưa chắc. Gộp 13 thử nghiệm lâm sàng ở răng sau thì hai cách dán không khác nhau về ê sau trám[3]. Làm đúng bước quan trọng hơn chọn loại keo.
===
!vd Ca ngắn: Sinh viên trám xoang I răng 46 bằng keo hai bước, dung môi acetone. Sau khi rửa axit, bạn thổi hơi mạnh 10 giây cho khô hẳn. Hai ngày sau, bệnh nhân ê khi uống lạnh, hết ngay khi ngưng. Khớp cắn bình thường. // **Phân tích:** theo cơ chế, keo acetone trên ngà khô là cặp bất lợi. Lớp lai có thể không kín, dịch ngà còn di chuyển. // **Xử trí:** ê nhẹ và giảm dần thì theo dõi 2–4 tuần. Không giảm thì tháo ra dán lại đúng cách. Tủy vẫn cần được thử lạnh để có mốc so sánh.
# Giữ ẩm đúng trong 5 bước
1) Xoi mòn men trước, ngà sau. Ngà không quá 15 giây.
2) Rửa nước ít nhất bằng thời gian xoi mòn.
3) Lấy nước đọng bằng viên gòn ẩm hoặc đầu hút. Nếu thổi thì thổi nhẹ, gián tiếp, 1–2 giây.
4) Nhìn: men trắng đục, ngà ẩm bóng, không có vũng nước.
5) Lỡ khô rồi thì **chấm nước lại** bằng cọ, chờ khoảng 30 giây rồi thấm. Đừng bôi keo lên ngà khô.
# Hiểu lầm hay gặp
!sai Keo nào cũng cần bề mặt khô mới dính. => Đúng với men và sứ. Ngà đã xoi mòn axit cần ẩm.
!sai Thổi khô rồi thì phải xoi mòn lại từ đầu. => Chỉ cần làm ẩm lại, lưới collagen sẽ nở ra. Xoi mòn thêm làm ngà mất khoáng sâu hơn mức nhựa thấm tới.
!nn Ngà xoi mòn axit: ẩm bóng, không vũng, không khô. // Collagen đứng thẳng nhờ nước. Mất nước là xẹp, nhựa không vào. // Keo không chứa nước (như loại acetone) càng cần ngà ẩm. // Lỡ khô: chấm nước lại, đừng xoi mòn lại.
'''
