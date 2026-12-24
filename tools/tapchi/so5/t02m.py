from ic import *
from t02 import *
A = ([(1.05, [1]), (1.0, [1, 1.1], 12)], [
  dict(boi='quan', tren=ban8, nv=[('men', .27, .62, .88, dict(mat='cuoi', mieng='noi', tay='gio', do='so')), ('bay', .77, .62, .88, dict(mat='liec', mieng='noi', tay='suynghi'))], noi=[(0, 'Dạ quán em có ba món: tháo lắp, cầu răng, implant!', dict(o=(.31, .17), n=2)), (1, 'Món nào ăn chắc bụng nhất?', dict(o=(.79, .18), n=2))]),
  dict(boi=HONG, nv=[('be', .5, .71, .98, dict(mat='nham', mieng='noi', tay='gio', lat=False))], noi=[(0, 'Cho con một phần implant, ít đá!', dict(o=(.42, .15), n=2))]),
  dict(boi=XANHN, nv=[('nga', .5, .7, .96, dict(mat='gian', mieng='noi', tay='chong', lat=False))], noi=[(0, 'Phòng khám chớ quán nước đâu con! Còn ông Men nữa!', dict(o=(.5, .17), n=3))]),
])
B = ([(1.0, [1, 1.15], 12), (1.05, [1]), (1.0, [1])], [
  dict(boi='tia:#F2B8BE,#F9DCDC', chu='Món 1: hàm tháo lắp', rchu=.95, nv=[('hg', .5, .64, .98, dict(mat='nham', mieng='cuoito', tay='len'))], noi=[(0, 'Ban ngày đi làm, ban đêm tháo ra ngủ!', dict(o=(.5, .29), n=2))]),
  dict(duoi=ham(.66), chu='Món 2: cầu răng', rchu=.95, nv=[('cau', .5, .56, 1.0, dict(mat='cuoi', mieng='cuoito'))], noi=[(0, 'Tui đứng trên vai hai anh hàng xóm, bắc ngang chỗ trống.', dict(o=(.52, .27), n=2))]),
  dict(duoi=ham(.6), chu='Món 3: implant', nv=[('rang', .16, .64, .72, dict(mat='liec', mieng='o')), ('imp', .5, .78, .74, dict(mat='cuoi', mieng='cuoito')), ('mao', .5, .5, .74, dict(mat='cuoi', mieng='noi')), ('rang', .84, .64, .72, dict(mat='thuong', mieng='cuoi'))], noi=[(2, 'Tụi tui đứng một mình, không mượn vai ai hết.', dict(o=(.56, .17), n=2)), (0, 'Ngon dữ!', dict(o=(.13, .3), n=1))]),
  dict(boi='pk1', nv=[('tuy', .5, .69, .92, dict(mat='cuoi', mieng='noi', tay='cam2', lat=False))], noi=[(0, 'Không có món nào ngon nhất đâu chú. Chỉ có món hợp với miệng mình nhất.', dict(o=(.5, .16), n=2))]),
])
C_ = ([(1.05, [1]), (1.05, [1, 1.05], 12), (1.05, [1])], [
  dict(boi='quan', tren=ban8, nv=[('ship', .27, .63, .88, dict(mat='nham', mieng='noi', tay='chingang')), ('bay', .78, .63, .86, dict(mat='to', mieng='noi', tay='xuoi'))], noi=[(0, 'Đầu hẻm có ông làm răng dạo. Nửa tiếng xong, dán luôn khỏi tháo!', dict(o=(.34, .16), n=2)), (1, 'Nghe khỏe quá ta!', dict(o=(.82, .2), n=1))]),
  dict(boi='tia:#E9A49A,#F4C8C0', nv=[('tuy', .5, .7, .96, dict(mat='gian', mieng='noi', tay='chingang', lat=False))], noi=[(0, 'Hàm dán chết thì không ai chải được bên dưới. Nướu viêm, răng kế hư theo!', dict(o=(.5, .18), n=3))]),
  dict(boi='pk3', nv=[('nga', .5, .71, .94, dict(mat='thuong', mieng='noi', tay='gio', do='so', lat=False))], noi=[(0, 'Chọn thì coi răng kế, coi xương, sức khỏe, tiền bạc, với coi có chịu chải không.', dict(o=(.5, .18), n=3))]),
  dict(boi='quan', tren=ban8, nv=[('bay', .3, .62, .88, dict(mat='cuoi', mieng='noi', tay='chi')), ('be', .79, .68, .8, dict(mat='nham', mieng='noi', tay='chong'))], noi=[(0, 'Vậy cho tui món nào rẻ nhất mà sang nhất!', dict(o=(.32, .15), n=2)), (1, 'Dạ, món đó hết từ hôm qua rồi ngoại.', dict(o=(.79, .17), n=2))]),
])
