# 18. Lấy tủy: tìm ống tủy
from m import *
SO, NHAN, HOI, PHU, VAT = 18, '18 · Đi lâm sàng', ['Lần đầu', '*lấy tủy*'], 'Sao ngồi hoài mà tìm không ra ống tủy?', 'tram'
MAU = dat_(SO); VATS = 1.8; VATY = 44
def santuy(X, Y, s=1, chu=True):
    """sàn tủy răng 16: MB1, MB2, DB, P. Mặt ngoài ở trên, phía gần bên phải"""
    r = P('M-190,-10 C-206,-130 -110,-176 -10,-158 C100,-180 200,-130 190,-6 C196,110 110,176 8,160 C-110,184 -192,120 -190,-10 Z', '#FFF6E0', INK, 7)
    r += P('M-112,-70 C-90,-104 90,-112 118,-76 C130,-40 70,70 40,104 C20,120 -14,116 -30,96 C-70,50 -128,-20 -112,-70 Z', '#E7C48C', INK, 6) + P('M96,-66 C70,-50 60,-20 48,4 C34,40 20,60 8,88 M96,-66 C40,-80 -40,-76 -88,-54 M-88,-54 C-60,-20 -30,30 8,88', K0, '#A8743C', 6)
    for a, b, q, m in ((96, -66, 15, INK), (-88, -54, 14, INK), (8, 88, 17, INK), (83, -24, 10, '#C8402F')): r += C(a, b, q, m, INK, 4)
    return G(f'translate({X:.0f},{Y:.0f}) scale({s})', r)
A = ([(1.0, [1]), (1.0, [1.05, 1], 12)], [
  dict(boi='pk3', chu='Lấy tủy răng 16', nv=[('men', .22, .62, .88, dict(mat='cuoi', mieng='cuoito', tay='cam', do='tram', gang=True)), ('nga', .78, .63, .85, dict(mat='liec', mieng='noi', tay='suynghi'))],
    noi=[(0, 'Ba chân thì ba ống. Tui tìm đủ hết rồi nè!', dict(o=(.27, .26), n=2)), (1, 'Vậy sao lần nào hẹn lại người ta cũng còn đau?', dict(o=(.74, .18), n=2))]),
  dict(boi='mau:#E9CFA0', chu='Trên sàn tủy', nv=[('sl', .5, .69, 1.05, dict(mat='liec', tay='xuong', nhan='ống thứ tư'))], noi=[(0, 'Suỵt, đừng nói tui ở đây nghen.', dict(o=(.6, .25), n=2))]),
  dict(boi=HONG, nv=[('men', .5, .7, .98, dict(mat='chong', mieng='meo', tay='omdau', gang=True, lat=False))], noi=[(0, 'Dòm bốn mươi phút rồi, giờ thấy toàn sao không hà.')]),
])
B = ([(1.0, [1]), (1.2, [1]), (1.05, [1.15, 1], 12)], [
  dict(boi='pk3', nv=[('tuy', .23, .67, .84, dict(mat='thuong', mieng='noi', tay='chi')), ('men', .78, .69, .8, dict(mat='soc', mieng='o'))],
    noi=[(0, 'Răng cối lớn trên hay có ống thứ tư, trốn trong chân gần ngoài. Người ta gọi nó là MB2.', dict(o=(.42, .19), n=3))]),
  dict(boi='mau:#E3E9F4', chu='Nhìn thẳng xuống sàn tủy răng 16', duoi=lambda o: santuy(o.X(.5), o.Y(.56), 1.12), nhan=[('gần ngoài (MB1)', .82, .3, .62, .41), ('MB2', .84, .56, .602, .505), ('xa ngoài (DB)', .15, .34, .39, .435), ('trong (P)', .2, .84, .5, .77)]),
  dict(boi=XANHN, nv=[('nga', .25, .71, .78, dict(mat='thuong', mieng='noi', tay='chi')), ('men', .77, .7, .8, dict(mat='cuoi', mieng='cuoito', tay='cam', do='tram', gang=True))], noi=[(0, 'Ông đi theo cái đường sậm màu trên sàn đó.', dict(o=(.28, .2), n=3)), (1, 'A, lọt rồi! Bắt được rồi!', dict(o=(.77, .21), n=2))]),
  dict(boi=TIMN, nv=[('men', .25, .72, .76, dict(mat='lap', mieng='noi', tay='nhun', gang=True)), ('tuy', .77, .71, .78, dict(mat='lim', mieng='noi', tay='khoanh'))], noi=[(0, 'Để em khoan tìm ống thứ năm luôn nha cô!', dict(o=(.26, .2), n=4)), (1, 'Khoan nữa là thủng sàn đó em.', dict(o=(.77, .2), n=3))]),
])
HINH = {}
GIAI = '''
> Số chân răng không bằng số ống tủy. Răng cối lớn thứ nhất hàm trên có ba chân, nhưng chân gần ngoài rất hay có **hai ống**. Ống thứ hai (MB2) nhỏ, miệng ống bị một gờ ngà che nên dễ bỏ sót.
# Hay gặp cỡ nào?
!so 73,8% | trung bình ở 21 vùng trên thế giới, đo bằng CBCT[1] || 48–97,6% | dao động từ nơi thấp nhất tới cao nhất[1] || 63,7% | phân tích gộp ở người Hán[2]
Nghĩa là gặp răng 16, 26 thì cứ **coi như có MB2** cho tới khi tìm kỹ mà không thấy. Bỏ sót một ống là để lại vi khuẩn.
# Tìm sao cho ra?
1) **Đọc phim trước**: số chân, độ cong, buồng tủy. Chụp thêm một phim lệch góc.
2) **Mở tủy đủ rộng**, lấy sạch trần tủy. Lỗ mở nhỏ thì khó thấy.
3) Rửa, thổi khô, nhìn **sàn tủy**: các rãnh sậm màu dẫn tới miệng ống.
4) MB2 thường nằm **phía trong của MB1**, sát đường nối từ MB1 tới ống trong.
5) Dùng thám trâm nội nha dò dọc theo rãnh. Có kính phóng đại thì dễ hơn nhiều.
6) Vẫn nghi mà chưa thấy: hỏi thầy cô, cân nhắc chụp CBCT.
# Dấu hiệu còn sót ống
- Trâm nằm lệch hẳn một bên chân răng trên phim.
- Sàn tủy còn điểm rỉ máu, hoặc bệnh nhân còn ê khi rửa ở một chỗ.
!sai Tìm không ra thì khoan sâu thêm. => Khoan mù là thủng sàn. Dừng lại, đo, chụp phim rồi mới tính.
!nn Ba chân có thể bốn ống. // Mở đủ rộng rồi mới tìm. // Đi theo rãnh sậm màu. // Không khoan mù.
'''
