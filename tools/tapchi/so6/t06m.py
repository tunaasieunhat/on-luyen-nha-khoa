from ts import *
from t06 import *
def rac(o): return P(f'M{o.X(.62):.0f},{o.Y(.5):.0f} H{o.X(.92):.0f} L{o.X(.89):.0f},{o.y+o.h+9} H{o.X(.65):.0f} Z', '#7FA08E', INK, 6) + R(o.X(.6), o.Y(.44), o.w * .34, o.h * .08, 8, '#93B5A2', INK, 6) + P(f'M{o.X(.7):.0f},{o.Y(.6):.0f} V{o.y+o.h} M{o.X(.77):.0f},{o.Y(.6):.0f} V{o.y+o.h} M{o.X(.84):.0f},{o.Y(.6):.0f} V{o.y+o.h}', K0, '#5E7D6C', 5)
def khan(o, x=.5, y=.7, z=1): return G(f'translate({o.X(x):.0f},{o.Y(y):.0f}) scale({z})', P('M-190,30 C-176,-22 -120,-46 -60,-34 C-20,-60 60,-58 96,-32 C150,-40 186,-6 190,32 C120,56 -120,56 -190,30 Z', '#FBFAF5', INK, 6) + P('M-130,4 C-90,-14 -60,-12 -30,2 M40,-10 C80,-26 120,-12 140,8', K0, '#CFC9BC', 5))
A = ([(1.05, [1]), (1.0, [1, 1.05], 12)], [
  dict(boi='quan', tren=ban8, nv=[('men', .27, .63, .88, dict(mat='cuoi', mieng='cuoito', tay='gio', do='khay', lat=False)), ('nga', .78, .63, .88, dict(mat='lim', mieng='niengnoi', tay='chong'))], noi=[(0, 'Tui cũng niềng nè! Khay trong suốt, không ai thấy.', dict(o=(.3, .16), n=2)), (1, 'Ờ, còn tui thì ai cũng thấy.', dict(o=(.79, .17), n=2))]),
  dict(boi=LAMN, nv=[('mc', .5, .64, .95, dict(mat='gian', mieng='noi', nhan='mắc cài'))], noi=[(0, 'Tui dán cứng ở đây, làm việc suốt ngày đêm!', dict(o=(.5, .16), n=2))]),
  dict(boi=HONG, nv=[('khay', .5, .62, .95, dict(mat='nham', mieng='noi', nhan='khay trong'))], noi=[(0, 'Tui tháo ra được. Ăn phở, chải răng, khỏe re!', dict(o=(.5, .16), n=2))]),
])
B = ([(1.05, [1]), (1.0, [1, 1.05], 12), (1.05, [1])], [
  dict(boi='mau:#F8E9E3', nv=[('day', .24, .6, .72, dict(mat='gian', mieng='noi')), ('cua', .52, .58, 1.0, dict(mat='xiet', mieng='noi', ngh=13)), ('khay', .82, .62, .66, dict(mat='liec', mieng='noi'))], noi=[(0, 'Xoay răng, dựng chân răng thì để tui!', dict(o=(.24, .17), n=2)), (2, 'Lệch nhẹ tới vừa thì tui cũng làm tốt lắm.', dict(o=(.77, .17), n=2))]),
  dict(boi='mau:#EADCC3', chu='Giờ ăn trưa', nv=[('khay', .5, .62, .72, dict(mat='lolang', mieng='noi'))], tren=lambda o: khan(o, .5, .84, .8), noi=[(0, 'Ê, đừng gói tui trong khăn giấy!', dict(o=(.5, .24), n=2))]),
  dict(boi='quan', tren=ban8, nv=[('tu', .5, .68, .84, dict(mat='nham', mieng='noi', tay='chong', lat=False))], noi=[(0, 'Ai ăn xong vứt giấy tùm lum. Để tui dẹp cho.', dict(o=(.5, .15), n=2))]),
  dict(boi='quan', nv=[('men', .3, .66, .92, dict(mat='soc', mieng='hela', tay='omdau', lat=False)), ('khay', .77, .3, .4, dict(mat='xiet', mieng='noi', ngh=18))], tren=rac, noi=[(0, 'Cái khay của con đâu rồi cô Tư ơi?', dict(o=(.31, .14), n=2)), (1, 'Cứu tui!', dict(o=(.9, .13), n=1))]),
])
C_ = ([(1.05, [1]), (1.0, [1, 1.1], 12), (1.05, [1])], [
  dict(boi='pk3', nv=[('tuy', .28, .66, .9, dict(mat='thuong', mieng='noi', tay='gio', do='hopkhay', lat=False)), ('men', .78, .67, .88, dict(mat='lolang', mieng='mim', tay='cam2'))], noi=[(0, 'Tháo ra là bỏ vô hộp. Mỗi ngày đeo khoảng hai mươi hai tiếng thì răng mới chạy đúng.', dict(o=(.4, .16), n=3))]),
  dict(boi=KEM, nv=[('nga', .5, .71, .94, dict(mat='to', mieng='niengnoi', tay='xuoi', lat=False))], noi=[(0, 'Vậy cái nào hơn cái nào cô?', dict(o=(.5, .15), n=1))]),
  dict(boi=XANHN, nv=[('tuy', .5, .71, .94, dict(mat='cuoi', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Coi ca khó hay dễ, coi người đeo có kỷ luật không. Cái nào cũng phải có bác sĩ theo.', dict(o=(.5, .17), n=3))]),
  dict(boi='quan', tren=ban8, chu='Nửa tiếng sau', nv=[('men', .28, .63, .88, dict(mat='cuoi', mieng='noi', tay='gio', do='hamgia', lat=False)), ('tam', .78, .64, .88, dict(mat='soc', mieng='noi', tay='chi', lat=True))], noi=[(0, 'Tìm thấy rồi nè!', dict(o=(.28, .22), n=1)), (1, 'Khoan! Cái đó là răng của tui!', dict(o=(.77, .17), n=2))]),
])
