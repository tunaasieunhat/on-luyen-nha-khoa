# 16. Lấy dấu cho bệnh nhân thật
from m import *
SO, NHAN, HOI, PHU, VAT = 16, '16 · Đi lâm sàng', ['Lần đầu', '*lấy dấu thật*'], 'Sao đưa khay vô là người ta mắc ói?', 'khaylay'
MAU = dat_(SO); VATS = 1.7; VATY = 32
def matcat(o, x=.5, y=.55, s=1):
    """mặt cắt dọc miệng: khay lấy dấu, khẩu cái mềm"""
    X, Y = o.X(x), o.Y(y)
    return G(f'translate({X:.0f},{Y:.0f}) scale({s})', P('M-330,-130 C-260,-170 60,-180 200,-120 C270,-86 300,-10 296,150 L230,150 C236,40 220,0 190,-10 C176,10 176,40 160,44 C146,30 160,-10 130,-36 C40,-84 -160,-80 -236,-50 L-250,-10 L-300,-20 Z', '#F2B3B6', INK, 7) + P('M-286,-24 C-292,20 -280,40 -268,40 C-254,40 -246,16 -244,-16 Z', '#fff', INK, 6)
      + P('M-262,44 C-200,18 -60,-20 60,-30 C110,-34 150,-20 164,10 C130,8 60,4 0,14 C-90,26 -200,58 -262,74 Z', '#F2C4CC', INK, 6) + P('M-420,66 L-262,60 C-180,40 -80,24 40,16 L44,30 C-80,40 -180,60 -260,84 L-420,92 Z', '#C8D3E0', INK, 6) + P('M-250,150 C-230,80 -100,60 20,72 C120,82 170,110 176,150 Z', '#E58E98', INK, 7))
A = ([(1.0, [1]), (1.0, [1, 1.05], 12)], [
  dict(boi='pk2', nv=[('men', .22, .61, .88, dict(mat='cuoi', mieng='noi', tay='cam', do='khaylay', gang=True)), ('ship', .77, .62, .86, dict(mat='thuong', mieng='noi'))],
    noi=[(0, 'Anh há to ra giùm em, có chút xíu hà.', dict(o=(.27, .18), n=2)), (1, 'Ừ, anh mới ăn tô bún bò xong là chạy vô liền.', dict(o=(.75, .17), n=2))]),
  dict(boi=TIA, nv=[('ship', .5, .7, 1.0, dict(mat='xiet', mieng='meo', tay='omma2', them=('mohoi', 'khoc'), lat=False))], sfx=[('Ọe…', .5, .12, 66, V0, -4)]),
  dict(boi=HONG, nv=[('nga', .5, .69, .98, dict(mat='gian', mieng='hela', tay='chi', lat=False))], noi=[(0, 'Ông múc nhiều quá! Nó tràn ra tới cổ họng người ta rồi!')]),
])
B = ([(1.15, [1]), (1.0, [1, 1.1], 12), (1.05, [1.1, 1], 12)], [
  dict(boi='mau:#E3E9F4', chu='Chuyện gì xảy ra trong miệng', duoi=lambda o: matcat(o, .47, .54, .84), nhan=[('khay', .12, .7), ('lưỡi', .4, .9), ('alginate dư tràn ra sau', .68, .93, .6, .55), ('khẩu cái mềm: đụng là mắc ói', .82, .2, .66, .52)]),
  dict(boi='pk3', nv=[('tuy', .5, .71, .9, dict(mat='thuong', mieng='noi', tay='dua', lat=False))], noi=[(0, 'Anh ngồi thẳng lên, cúi đầu tới trước, thở bằng mũi nha.', dict(n=3))]),
  dict(boi='pk1', nv=[('men', .24, .71, .78, dict(mat='gian', mieng='noi', tay='chixuong', gang=True)), ('ship', .77, .71, .78, dict(mat='chong', mieng='noi', tay='gio'))], noi=[(0, 'Anh nhấc một chân lên, đếm tới hai mươi giùm em.', dict(o=(.25, .2), n=4)), (1, 'Một, hai… ủa, nhấc chân chi vậy em?', dict(o=(.77, .21), n=3))]),
  dict(boi=XANHN, nv=[('nga', .27, .72, .78, dict(mat='nham', mieng='noi', tay='chi')), ('men', .77, .72, .78, dict(mat='cuoi', mieng='cuoito', tay='cam', do='khaylay', gang=True))], sfx=[('Phụp!', .8, .14, 50, D0, 6)], noi=[(0, 'Để anh lo cái chân, quên cái miệng đi đó.', dict(o=(.3, .22), n=3))]),
  dict(boi=KEM, nv=[('ship', .5, .71, .92, dict(mat='cuoi', mieng='cuoito', tay='nhun', lat=False))], noi=[(0, 'Hay ghê! Mà lần sau anh nhịn bún bò trước cho chắc.')]),
])
HINH = {}
GIAI = '''
> Phản xạ nôn là hàng rào bảo vệ đường thở. Vật lạ chạm vào **phía sau miệng** là cơ thể tự đẩy ra, không ai muốn mà được. Khay quá dài hoặc alginate dư tràn ra sau là hai lỗi hay gặp nhất.
# Năm vùng dễ kích thích
Khẩu cái mềm, gốc lưỡi, hai trụ trước amiđan, lưỡi gà và thành sau họng. Có người chỉ cần **ngửi mùi** hay nhìn cái khay là đã buồn nôn.
# Lấy dấu sao cho êm?
1) Hỏi trước: từng bị buồn nôn khi lấy dấu chưa? Vừa ăn no thì hẹn giờ khác.
2) Cho ngồi **thẳng lưng**. Thử khay trống trước cho quen.
3) Lấy **ít alginate ở phía sau**, chọn loại đông nhanh hoặc pha nước ấm hơn một chút.
4) Ấn khay **từ sau ra trước**, để phần dư chảy ra phía môi.
5) Cúi đầu ra trước, thở chậm bằng mũi, cho nước bọt chảy ra khăn.
6) Kéo sự chú ý đi chỗ khác: nhấc một chân, đếm ngược, nghe nhạc.
# Mấy mẹo này có bằng chứng không?
Tổng quan năm 2023 nhận xét **đánh lạc hướng** có hiệu quả[1]. Còn tổng quan Cochrane 2019 gom bốn thử nghiệm với 328 người thì kết luận chưa đủ bằng chứng để nói cách nào tốt nhất[2]. Vậy cứ bắt đầu bằng cách đơn giản.
|Mức độ|Hướng xử lý|
|Nhẹ|Tư thế, thở mũi, đánh lạc hướng|
|Nặng|Quét dấu kỹ thuật số, hoặc hẹn có tiền mê|
!sai Người ta làm quá, ráng chịu chút là xong. => Đây là phản xạ, không phải làm nũng. La họ thì càng căng, càng dễ ói.
!nn Dư alginate phía sau là thủ phạm. // Ngồi thẳng, cúi tới, thở mũi. // Ấn khay từ sau ra trước.
'''
