from mt import *
from t07 import *
A = ([(1.05, [1]), (1.0, [1, 1.1], 12)], [
  dict(boi='pk2', chu='Tám giờ rưỡi, ghế còn trống', rchu=.6, nv=[('men', .26, .67, .88, dict(mat='xiet', mieng='noi', tay='gio', do='dongho', lat=False)), ('nga', .8, .67, .88, dict(mat='liec', mieng='noi', tay='chong'))], noi=[(0, 'Hẹn tám giờ mà giờ này chưa thấy ai hết!', dict(o=(.3, .25), n=2)), (1, 'Hồi hôm ông có nhắc người ta chưa?', dict(o=(.8, .17), n=2))]),
  dict(boi=KEM, nv=[('men', .5, .7, .96, dict(mat='lolang', mieng='noi', tay='xuoi', lat=False))], noi=[(0, 'Tui tưởng người ta tự nhớ…', dict(o=(.5, .15), n=2))]),
  dict(duoi=hem((0, 0), '#E6EEF2'), nv=[('ship', .5, .7, .92, dict(mat='soc', mieng='noi', tay='gio', do='phone', lat=False))], noi=[(0, 'Ủa, bữa nay hả? Tui đang giao hàng tuốt bên quận tám!', dict(o=(.5, .16), n=2))]),
])
B = ([(1.05, [1]), (1.0, [1, 1.05], 12), (1.05, [1])], [
  dict(boi='mau:#E3EAF2', nv=[('lichc', .27, .6, .9, dict(mat='lolang', mieng='noi', tay='dang')), ('sct', .75, .6, .86, dict(mat='gian', mieng='noi'))], noi=[(0, 'Còn bảy tuần. Mà ca phục hình cần tới năm lần hẹn!', dict(o=(.3, .15), n=2)), (1, 'Vậy mà ảnh để dành cho tuần cuối đó!', dict(o=(.76, .15), n=2))]),
  dict(boi=HONG, nv=[('nga', .5, .71, .94, dict(mat='cuoi', mieng='noi', tay='gio', do='phone', lat=False))], noi=[(0, 'Nhắn trước một bữa. Sáng đó nhắn thêm một lần nữa.', dict(o=(.46, .16), n=2))]),
  dict(boi=LAMN, nv=[('men', .5, .71, .94, dict(mat='to', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Còn phải có người dự bị, ai bận thì mời người kế!', dict(o=(.5, .16), n=2))]),
  dict(boi='pk3', nv=[('tuy', .3, .66, .9, dict(mat='thuong', mieng='noi', tay='chi')), ('dh', .82, .62, .74, dict(mat='nham', mieng='cuoi'))], noi=[(0, 'Ca nhiều lần hẹn thì làm trước. Hai tuần cuối để trống, lỡ hư còn có đường sửa.', dict(o=(.42, .16), n=2))]),
])
C_ = ([(1.05, [1]), (1.0, [1.1, 1], 12), (1.05, [1])], [
  dict(boi='pk1', chu='Hai tuần sau', nv=[('men', .27, .67, .88, dict(mat='cuoi', mieng='noi', tay='gio', do='lich', lat=False)), ('nga', .78, .67, .88, dict(mat='lolang', mieng='noi', tay='suynghi'))], noi=[(0, 'Kín lịch rồi! Khỏi nghỉ trưa luôn!', dict(o=(.33, .23), n=2)), (1, 'Lỡ một ca kéo dài thì sao?', dict(o=(.79, .17), n=2))]),
  dict(boi='pk2', nv=[('bay', .28, .7, .78, dict(mat='lim', mieng='noi', tay='xuoi')), ('tu', .75, .72, .7, dict(mat='gian', mieng='noi', tay='chong'))], noi=[(0, 'Tui hẹn chín giờ.', dict(o=(.27, .16), n=1)), (1, 'Tui cũng chín giờ!', dict(o=(.74, .24), n=1))]),
  dict(boi=XANHN, nv=[('men', .5, .71, .94, dict(mat='soc', mieng='nghien', tay='omma2', them=('mohoi',), lat=False))], noi=[(0, 'Dạ… con cũng mới biết.', dict(o=(.5, .14), n=1))]),
  dict(boi='quan', tren=ban8, chu='Chiều hôm đó', nv=[('be', .27, .69, .84, dict(mat='nham', mieng='noi', tay='gio', do='lich', lat=False)), ('men', .78, .64, .86, dict(mat='xiet', mieng='noi', tay='xuoi'))], noi=[(0, 'Để con giữ lịch cho. Ai trễ thì bao kem!', dict(o=(.34, .23), n=2)), (1, 'Vậy là chú nợ con mấy cây rồi?', dict(o=(.79, .17), n=2))]),
])
