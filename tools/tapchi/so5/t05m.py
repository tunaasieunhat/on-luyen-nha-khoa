from ic import *
from t05 import *
A = ([(1.0, [1]), (1.0, [1, 1.1], 12)], [
  dict(boi='quan', tren=ban8, chu='Ba ngày sau khi cắm implant', nv=[('bay', .28, .64, .88, dict(mat='gian', mieng='noi', tay='chong')), ('be', .78, .68, .82, dict(mat='thuong', mieng='noi', tay='gio', do='lich'))], noi=[(0, 'Cắm xong rồi sao cô Tủy chưa gắn răng cho tui?', dict(o=(.3, .22), n=2)), (1, 'Mới gạch có ba ô thôi ngoại.', dict(o=(.69, .23), n=2))]),
  dict(boi='pk2', nv=[('men', .5, .7, .96, dict(mat='nham', mieng='noi', tay='chong', lat=False))], noi=[(0, 'Hôm đó em vặn chặt cứng rồi mà cô!', dict(o=(.5, .15), n=2))]),
  dict(boi=LAN, nv=[('tuy', .5, .7, .96, dict(mat='thuong', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Chặt lúc này là nhờ ren. Chưa phải nhờ xương đâu em.', dict(o=(.5, .16), n=2))]),
])
B = ([(1.0, [1, 1.1], 12), (1.05, [1]), (1.0, [1])], [
  dict(duoi=trongxuong(.1), chu='Tuần đầu', nv=[('imp', .5, .66, 1.0, dict(mat='gian', mieng='cuoito', tay='chong'))], noi=[(0, 'Ren tui bấu chắc lắm, khỏi lo!', dict(o=(.58, .22), n=2))]),
  dict(duoi=trongxuong(.1, .05), nv=[('hcb', .55, .66, .96, dict(mat='thuong', mieng='noi', tay='dang', nhan='hủy cốt bào'))], noi=[(0, 'Khoan. Xương dập quanh anh, để tui dọn đã.', dict(o=(.56, .17), n=2))]),
  dict(duoi=trongxuong(.07, .1), chu='Tuần thứ hai, thứ ba', nv=[('imp', .28, .64, .96, dict(mat='lolang', mieng='noi', ngh=6, them=('mohoi',))), ('tcb', .62, .72, .74, dict(mat='gian', mieng='noi', tay='len')), ('tcb', .86, .76, .62, dict(mat='xiet', mieng='nghien', mau='#A9D0C4'))], noi=[(0, 'Sao tự nhiên tui thấy hơi lỏng?', dict(o=(.44, .2), n=1)), (1, 'Xương cũ dọn rồi, xương mới chưa xong. Đừng ai đụng!', dict(o=(.72, .37), n=2))]),
  dict(duoi=trongxuong(.08), chu='Vài tháng sau', nv=[('imp', .36, .6, .92, dict(mat='cuoi', mieng='cuoito')), ('xuong', .68, .62, .92, dict(mat='cuoi', mieng='noi'))], noi=[(1, 'Giờ thì ôm chặt rồi nghen!', dict(o=(.7, .18), n=1))]),
])
C_ = ([(1.1, [1]), (1.0, [1, 1.05], 12), (1.05, [1])], [
  dict(boi='pk3', nv=[('nga', .23, .68, .86, dict(mat='to', mieng='noi', tay='gio', do='phone')), ('tuy', .73, .67, .9, dict(mat='thuong', mieng='noi', tay='chong'))], noi=[(0, 'Quảng cáo “trồng răng trong một ngày” là thiệt hả cô?', dict(o=(.27, .16), n=3)), (1, 'Làm được, nếu lúc cắm đủ chặt và chọn ca kỹ. Mà răng gắn liền thường là răng tạm.', dict(o=(.72, .16), n=3))]),
  dict(boi=HONG, nv=[('bay', .5, .7, .96, dict(mat='lolang', mieng='noi', tay='gio', do='mia', lat=False))], noi=[(0, 'Vậy trong lúc đợi, tui ăn mía được không?', dict(o=(.46, .15), n=2))]),
  dict(boi=XANHN, nv=[('tuy', .5, .7, .96, dict(mat='gian', mieng='noi', tay='chingang', lat=False))], noi=[(0, 'Cất cây mía đi chú! Chú mới bể răng vì nó đó.', dict(o=(.5, .16), n=2))]),
  dict(boi='quan', tren=ban8, nv=[('bay', .29, .63, .88, dict(mat='lolang', mieng='noi', tay='suynghi')), ('be', .78, .66, .84, dict(mat='xiet', mieng='noi', tay='gio', do='lich'))], noi=[(0, 'Còn mấy ô nữa vậy con?', dict(o=(.29, .15), n=1)), (1, 'Dạ, nhiều lắm. Con đếm hết ngón chân rồi!', dict(o=(.68, .15), n=2))]),
])
