from ic import *
from t01 import *
def nharang(o):   # cung răng dưới có chỗ trống, cung răng trên lơ lửng
    return ham(.62)(o)
def duoitren(o):
    a, w = o.x - 9, o.w + 18; return R(a, o.y - 9, w, o.h + 18, 0, '#F8E9E3', K0, 0) + P(f'M{a},{o.y-9} H{a+w} V{o.Y(.3):.0f} C{o.X(.7):.0f},{o.Y(.27):.0f} {o.X(.3):.0f},{o.Y(.34):.0f} {a},{o.Y(.3):.0f} Z', NUOU, INK, 6) + P(f'M{a},{o.Y(.93):.0f} C{o.X(.3):.0f},{o.Y(.9):.0f} {o.X(.6):.0f},{o.Y(.97):.0f} {a+w},{o.Y(.93):.0f} V{o.y+o.h+9} H{a} Z', NUOU, INK, 6)
A = ([(1.0, [1]), (1.0, [1, 1.1], 12)], [
  dict(boi='quan', tren=ban8, chu='Bốn tháng sau khi chú Bảy cắn mía bể răng 46', rchu=.9, nv=[('bay', .28, .64, .86, dict(mat='nham', mieng='cuoito', tay='chi')), ('be', .78, .7, .78, dict(mat='to', mieng='noi', tay='chi'))],
    noi=[(0, 'Nhổ rồi nhẹ cả người! Còn hai mươi mấy cái, thiếu gì nhai.', dict(o=(.32, .24), n=2)), (1, 'Chỗ trống đó cất hột me được nè ngoại!', dict(o=(.78, .27), n=2))]),
  dict(boi=XANHN, nv=[('bay', .5, .71, .94, dict(mat='lim', mieng='noi', tay='chong', lat=False))], noi=[(0, 'Khoảng trống có chút xíu, ai mà thấy.', dict(o=(.5, .15), n=2))]),
  dict(boi=KEM, nv=[('be', .5, .72, .98, dict(mat='cuoi', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Con thấy nè! Ngoại cười là con thấy liền.', dict(o=(.5, .16), n=2))]),
])
B = ([(1.05, [1]), (1.05, [1, 1.05], 12), (1.05, [1])], [
  dict(duoi=ham(.5), chu='Vài tháng sau, trong miệng chú Bảy', nv=[('rang', .8, .58, .76, dict(mat='liec', mieng='cuoi', nhan='răng 5', ngh=-1, lat=True)), ('rang', .26, .56, .84, dict(mat='nham', mieng='noi', nhan='răng 7', ngh=15))], tren=lambda o: P(f'M{o.X(.45):.0f},{o.Y(.5):.0f} C{o.X(.48):.0f},{o.Y(.62):.0f} {o.X(.62):.0f},{o.Y(.62):.0f} {o.X(.66):.0f},{o.Y(.5):.0f}', K0, INK, 5, 'stroke-dasharray="15 11"') + T('nhà trống', o.X(.555), o.Y(.74), 30),
    noi=[(1, 'Nhà kế bên bỏ trống kìa. Để tui dựa qua chút cho khỏe.', dict(o=(.5, .2), n=2))]),
  dict(duoi=duoitren, nv=[('rtren', .5, .6, .82, dict(mat='to', mieng='noi', tay='xuong', nhan='răng 16', ngh=-3))], noi=[(0, 'Dưới kia hết ai đỡ rồi. Tui tuột xuống coi thử.', dict(o=(.5, .13), n=2))]),
  dict(duoi=trongxuong(0), nv=[('xuong', .3, .72, .84, dict(mat='lolang', mieng='noi', nhan='xương ổ')), ('hcb', .73, .58, .84, dict(mat='lim', mieng='cuoito', nhan='hủy cốt bào'))], noi=[(0, 'Không ai nhai, tui đứng đây làm chi?', dict(o=(.34, .18), n=2)), (1, 'Để tui dọn bớt cho.', dict(o=(.77, .2), n=2))]),
  dict(boi='pk1', nv=[('tuy', .3, .67, .9, dict(mat='thuong', mieng='noi', tay='gio', do='phim')), ('men', .78, .68, .88, dict(mat='to', mieng='o', tay='xuoi'))], noi=[(0, 'Có người răng xê dịch mấy li, có người gần như đứng yên. Khó đoán trước lắm.', dict(o=(.37, .16), n=2)), (1, 'Vậy phải canh chừng hả cô?', dict(o=(.82, .2), n=2))]),
])
C_ = ([(1.05, [1]), (1.0, [1, 1.05], 12), (1.05, [1])], [
  dict(boi='pk3', nv=[('bay', .26, .67, .88, dict(mat='lolang', mieng='noi', tay='omma')), ('tuy', .75, .66, .9, dict(mat='thuong', mieng='noi', tay='chong'))], noi=[(0, 'Vậy tui phải trồng liền hả cô?', dict(o=(.25, .15), n=2)), (1, 'Chưa chắc. Phải coi mất răng nào, chú còn nhai được không, có thấy xấu không.', dict(o=(.7, .16), n=3))]),
  dict(boi=LAN, nv=[('nga', .5, .7, .96, dict(mat='thuong', mieng='noi', tay='gio', do='so', lat=False))], noi=[(0, 'Có người mất răng cối cuối, vẫn nhai êm thì chỉ cần theo dõi.', dict(o=(.5, .17), n=3))]),
  dict(boi=HONG, nv=[('tuy', .5, .7, .96, dict(mat='lim', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Còn chú mất răng số 6. Răng nhai chính đó chú!', dict(o=(.5, .16), n=2))]),
  dict(boi='quan', tren=ban8, nv=[('bay', .3, .63, .86, dict(mat='xiet', mieng='meo', tay='omma', them=('mohoi',))), ('be', .78, .68, .8, dict(mat='cuoi', mieng='cuoito', tay='gio'))], noi=[(0, 'Ui da, hột me kẹt vô chỗ trống rồi!', dict(o=(.3, .15), n=2)), (1, 'Con nói rồi, chỗ đó cất hột me được mà!', dict(o=(.78, .16), n=2))]),
])
