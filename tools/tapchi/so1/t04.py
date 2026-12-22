# 4. Trộn alginate, đổ mẫu
from m import *
SO, NHAN, HOI, PHU, VAT = 4, '4 · Ở trường', ['Lần đầu', '*trộn alginate*'], 'Sao chưa kịp lấy dấu đã đông, đổ mẫu thì đầy bọt?', 'chen'
MAU = dat_(SO); VATY = 40
HG = '#F2AEBB'
bot_ = lambda o, ds: ''.join(C(o.X(a), o.Y(b), r, '#fff', INK, 4) + P(f'M{o.X(a)-r*.45:.0f},{o.Y(b)-r*.2:.0f} q{r*.2:.0f},{-r*.4:.0f} {r*.5:.0f},{-r*.4:.0f}', K0, '#A9C4D6', 3.4) for a, b, r in ds)
A = ([(1.0, [1]), (1.0, [1, 1.05], 12)], [
  dict(boi='lab', chu='Thực tập lấy dấu', tren=lambda o: banlab(o, .88, (('khay', .52),)), nv=[('men', .23, .6, .88, dict(mat='cuoi', mieng='noi', tay='cam', do='chen')), ('nga', .78, .61, .85, dict(mat='liec', mieng='noi', tay='chong'))],
    noi=[(0, 'Tui pha nước ấm cho bột mau tan nè.', dict(o=(.27, .24), n=2)), (1, 'Ông có đọc hướng dẫn trên bao chưa đó?', dict(o=(.76, .2), n=2))]),
  dict(boi=TIA, nv=[('men', .5, .68, 1.0, dict(mat='gian', mieng='nghien', tay=((40, 170), (70, 150)), do='chen', lat=False))], sfx=[('Bạch! Bạch!', .5, .14, 58, V0, -4)]),
  dict(boi=LAMN, nv=[('bot', .5, .68, 1.05, dict(mat='xiet', mieng='hela', tay='len', mau=HG))], noi=[(0, 'Nóng quá, tui đông đây!')]),
])
B = ([(1.0, [1]), (1.05, [1.2, 1], 12), (1.05, [1, 1.15], 12)], [
  dict(boi='lab', tren=lambda o: banlab(o, .9), nv=[('men', .23, .64, .82, dict(mat='soc', mieng='noi', tay='cam', do='chen')), ('tuy', .77, .62, .84, dict(mat='nham', mieng='noi', tay='xuoi'))],
    noi=[(0, 'Chưa kịp bỏ vô khay mà nó cứng ngắc rồi!', dict(o=(.27, .18), n=2)), (1, 'Nước ấm thì đông lẹ hơn. Em lấy nước mát đi.', dict(o=(.74, .18), n=2))]),
  dict(boi='mau:#F7DDE2', chu='Trong chén, lúc trộn bằng nước mát', rchu=.95, nv=[('mono', .3, .66, .84, dict(mat='gian', mieng='noi', tay='chong', mau='#8CCBB6', nhan='chất làm chậm')), ('goc', .72, .66, .74, dict(mat='lolang', mieng='mim', mau='#F0C05A', nhan='ion canxi'))], noi=[(0, 'Tui giữ canxi lại cho. Mấy bạn trộn lẹ lên!', dict(o=(.44, .27), n=2))]),
  dict(boi='mau:#E6DDC2', chu='Tới lúc đổ thạch cao', duoi=lambda o: bot_(o, ((.2, .5, 15), (.82, .46, 12), (.75, .82, 17), (.24, .86, 11))), nv=[('mono', .5, .68, .9, dict(mat='lap', mieng='cuoito', mau='#FFFFFF', nhan='bọt khí'))], noi=[(0, 'Cho tui núp dưới cái múi này chút nghen.')]),
  dict(boi=XANHN, nv=[('rang', .5, .7, .95, dict(mat='gian', mieng='noi', mau='#EFDDA2'))], tren=lambda o: ''.join(C(o.X(a), o.Y(b), r, '#8F7B45', INK, 4) for a, b, r in ((.36, .53, 13), (.6, .5, 10), (.63, .82, 11))), noi=[(0, 'Ai đục lỗ trên mặt tui vậy?')]),
  dict(boi='lab', tren=lambda o: banlab(o, .91), nv=[('tuy', .25, .7, .76, dict(mat='thuong', mieng='noi', tay='chi')), ('men', .77, .71, .76, dict(mat='chong', mieng='noi', tay='cam', do='mauham'))], noi=[(0, 'Đổ từ một đầu, vừa rung vừa đổ cho bọt thoát ra.', dict(o=(.29, .2), n=3)), (1, 'Dạ. Mà nó dính luôn vô chén rồi cô.', dict(o=(.76, .22), n=3))]),
])
HINH = {}
GIAI = '''
> Alginate đông khi ion canxi nối các chuỗi alginate thành gel. Nước càng ấm, phản ứng càng nhanh. Còn bọt trên mẫu là không khí bị nhốt lại lúc trộn và lúc đổ thạch cao.
# Trong chén có hai phản ứng nối nhau
1) Canxi sulfate gặp **chất làm chậm** (natri phosphate) trước. Đây là lúc bạn được trộn.
2) Hết chất làm chậm, canxi mới gắn vào alginate. Khối bột thành **gel**.
|Bạn làm gì|Chuyện xảy ra[1]|
|Nước ấm hơn|Đông nhanh hơn. Nước mát thì chậm lại|
|Nhiều bột hơn|Đông nhanh, hỗn hợp đặc, khó chảy|
|Nhiều nước hơn|Loãng, dấu yếu và dễ rách|
|Loại đông nhanh / loại thường|1–2 phút / 2–5 phút|
Trộn thì nghiêng chén, **miết bột vào thành chén** để ép bọt khí ra, tới khi mịn như kem.
# Lấy dấu xong phải đổ mẫu sớm
Gel alginate chứa rất nhiều nước. Để ngoài không khí thì nó mất nước và **co lại**. Ngâm trong nước thì nó hút nước và **nở ra**.
1) Rửa sạch nước bọt, khử khuẩn dấu, vẩy bớt nước.
2) Đổ mẫu trong khoảng **10–15 phút**. Phải chờ thì bọc khăn ẩm, cho vào túi kín.
3) Đổ từ **một đầu cung hàm**, rung nhẹ, cho thạch cao đẩy không khí đi trước.
4) Gỡ mẫu sau khoảng 45–60 phút. Để qua đêm thì mặt mẫu dễ bong phấn.
!sai Trộn càng lâu càng mịn. => Trộn quá giờ là bẻ gãy gel đang hình thành, dấu sẽ dễ rách.
!nn Muốn chậm: nước mát. // Miết vào thành chén, đừng quậy vòng tròn. // Đổ mẫu sớm, từ một đầu, vừa rung vừa đổ.
'''
