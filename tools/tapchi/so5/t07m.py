from ic import *
from t07 import *
A = ([(1.1, [1]), (1.0, [1, 1.1], 12)], [
  dict(boi='pk1', chu='Trước ngày chú Bảy cắm implant, ở phòng chờ', rchu=.95, nv=[('bay', .18, .69, .78, dict(mat='lolang', mieng='noi', tay='xuoi', lat=False)), ('ship', .5, .69, .78, dict(mat='liec', mieng='noi', tay='xuoi', lat=False)), ('tam', .82, .69, .78, dict(mat='thuong', mieng='noi', tay='gio', do='thuocx', lat=True))], noi=[(0, 'Tui bị tiểu đường.', dict(o=(.17, .27), n=2)), (1, 'Em hút thuốc mười năm, mới bỏ.', dict(o=(.5, .25), n=2)), (2, 'Tui uống thuốc loãng xương.', dict(o=(.83, .26), n=2))]),
  dict(boi='pk2', nv=[('men', .5, .7, .96, dict(mat='nham', mieng='noi', tay='chong', lat=False))], noi=[(0, 'Vậy là rớt hết ba người. Mời về!', dict(o=(.5, .15), n=2))]),
  dict(boi='tia:#F3D58A,#F9E9BC', nv=[('tuy', .5, .7, .96, dict(mat='gian', mieng='noi', tay='chingang', lat=False))], noi=[(0, 'Ai cho em đuổi khách? Chưa ai rớt hết!', dict(o=(.5, .15), n=2))]),
])
B = ([(1.05, [1]), (1.05, [1]), (1.0, [1.05, 1], 12)], [
  dict(duoi=mach(.88, 70), chu='Người thứ nhất: chú Bảy', nv=[('duong', .24, .58, .92, dict(mat='lolang', mieng='noi')), ('bc', .72, .6, 1.0, dict(mat='cuoi', mieng='noi', tay='chi'))], noi=[(0, 'Bữa nay ít bạn quá.', dict(o=(.27, .25), n=1)), (1, 'Đường xuống rồi, tụi tui làm việc lại được!', dict(o=(.72, .18), n=2))]),
  dict(boi='mau:#DCD6DA', chu='Người thứ hai: anh Shipper', nv=[('khoi', .25, .55, .98, dict(mat='lolang', mieng='noi')), ('ship', .75, .68, .92, dict(mat='gian', mieng='hela', tay='chingang', lat=True))], noi=[(0, 'Anh bỏ tui thiệt hả?', dict(o=(.28, .22), n=1)), (1, 'Đi đi! Có mày là nguy cơ hư implant gấp đôi!', dict(o=(.72, .15), n=2))]),
  dict(duoi=trongxuong(0), chu='Người thứ ba: bà Tám', rchu=.95, nv=[('hcb', .27, .7, .74, dict(mat='nham', mieng='o', tay='xuong')), ('xuong', .76, .72, .72, dict(mat='lolang', mieng='noi'))], sfx=[('khò…', .2, .4, 34, X0, -8)], noi=[(1, 'Nó ngủ hết, ai dọn xương cũ cho tui đây?', dict(o=(.68, .28), n=2))]),
  dict(boi='pk3', nv=[('tuy', .25, .72, .78, dict(mat='thuong', mieng='noi', tay='xuoi')), ('tam', .76, .72, .78, dict(mat='thuong', mieng='noi', tay='xuoi'))], noi=[(0, 'Bà uống hay chích? Mấy năm rồi?', dict(o=(.27, .15), n=3)), (1, 'Uống, mỗi tuần một viên, ba năm.', dict(o=(.76, .16), n=3))]),
])
C_ = ([(1.05, [1]), (1.0, [1, 1.05], 12), (1.05, [1])], [
  dict(boi='pk1', nv=[('tuy', .28, .66, .9, dict(mat='thuong', mieng='noi', tay='chi')), ('men', .78, .67, .88, dict(mat='nham', mieng='noi', tay='chong'))], noi=[(0, 'Thuốc viên thì nguy cơ hoại tử xương hàm rất thấp. Nhưng phải nói trước cho bà biết.', dict(o=(.33, .16), n=3)), (1, 'Vậy kêu bà ngưng thuốc cho chắc!', dict(o=(.79, .16), n=2))]),
  dict(boi='tia:#E9A49A,#F4C8C0', nv=[('tuy', .5, .7, .96, dict(mat='gian', mieng='hela', tay='chingang', lat=False))], noi=[(0, 'Không tự ngưng! Té gãy cổ xương đùi còn khổ hơn.', dict(o=(.5, .16), n=2))]),
  dict(boi=LAN, nv=[('nga', .5, .71, .94, dict(mat='cuoi', mieng='noi', tay='gio', do='so', lat=False))], noi=[(0, 'Vậy là ba người, ba cách chuẩn bị. Không ai bị cấm cửa.', dict(o=(.5, .17), n=3))]),
  dict(boi='quan', tren=ban8, nv=[('ship', .19, .64, .82, dict(mat='nham', mieng='noi', tay='chong')), ('tam', .53, .64, .82, dict(mat='cuoi', mieng='noi', tay='xuoi', lat=True)), ('be', .85, .69, .72, dict(mat='soc', mieng='noi', tay='xuoi'))], noi=[(0, 'Em bỏ thuốc được bốn mươi ngày rồi!', dict(o=(.17, .17), n=3)), (1, 'Giỏi. Bà cho cục kẹo dừa nè!', dict(o=(.5, .16), n=2)), (2, 'Coi chừng dính răng bà cố!', dict(o=(.84, .18), n=2))]),
])
