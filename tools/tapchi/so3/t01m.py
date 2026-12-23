from rk import *
from t01 import *
A = ([(1.0, [1]), (1.0, [1, 1.12], 12)], [
  dict(boi='quan', tren=ban8, nv=[('be', .2, .62, .78, dict(mat='to', mieng='noi', tay='nhun')), ('men', .54, .57, .86, dict(mat='nham', mieng='cuoito', tay='chong')), ('bay', .85, .58, .84, dict(mat='cuoi', mieng='cuoi', tay='cam', do='trada'))],
    noi=[(0, 'Chú Men ơi, mọc răng khôn là mình khôn hơn hả chú?', dict(o=(.23, .16), n=2)), (1, 'Chớ sao! Chú có bốn cái lận, khôn gấp bốn!', dict(o=(.67, .17), n=2))]),
  dict(boi=XANHN, nv=[('nga', .5, .66, 1.0, dict(mat='lim', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Tui có hai cái thôi.', dict(o=(.5, .15), n=1))]),
  dict(boi='pk3', nv=[('tuy', .5, .67, 1.0, dict(mat='cuoi', mieng='noi', tay='xuoi', lat=False))], noi=[(0, 'Cô thì không có cái nào hết.', dict(o=(.5, .15), n=1))]),
])
B = ([(.95, [1]), (1.15, [1]), (1.1, [1.12, 1], 12)], [
  dict(boi=LAMN, nv=[('be', .27, .68, .92, dict(mat='liec', mieng='noi', tay='suynghi')), ('men', .73, .64, .98, dict(mat='soc', mieng='nghien', tay='xuoi', them=('mohoi',)))], noi=[(0, 'Vậy sao cô giỏi hơn chú Men?', dict(o=(.27, .17), n=2)), (1, '…', dict(o=(.76, .14), co=44))]),
  dict(duoi=ham(.42), chu='Trong hàm của mỗi người có một lịch hẹn dài.', rchu=.9, nv=[('rang', .2, .5, .74, dict(mat='cuoi', mieng='cuoito', nhan='răng 6', ngh=2)), ('rang', .47, .5, .74, dict(mat='nham', mieng='cuoi', nhan='răng 7', ngh=-2)), ('khon', .8, .68, .56, dict(mat='nham', mieng='o', nhan='mầm răng 8', ngh=-24))],
    noi=[(0, 'Tui có mặt từ hồi sáu tuổi lận.', dict(o=(.3, .18), n=1)), (2, 'Chừng nào tới lượt thì kêu tui dậy nghen.', dict(o=(.78, .2), n=2))]),
  dict(boi='pk1', nv=[('tuy', .5, .7, .94, dict(mat='thuong', mieng='noi', tay='cam2', lat=False))], noi=[(0, 'Nó mọc lúc mười bảy tới hai mươi mấy tuổi. Lớn rồi, biết nghĩ rồi, nên người ta mới gọi là răng khôn.', dict(o=(.5, .2), n=4))]),
  dict(boi=HONG, nv=[('be', .5, .7, 1.0, dict(mat='lap', mieng='noi', tay='chi', lat=False))], noi=[(0, 'À, là mình khôn trước rồi răng mọc sau!', dict(o=(.5, .17), n=2))]),
])
C_ = ([(1.05, [1]), (1.0, [1]), (1.05, [1, 1.35], 12)], [
  dict(duoi=ham(.42, sau=lambda o: P(f'M{o.X(.67):.0f},{o.Y(.5):.0f} h{o.w*.2:.0f} v{o.h*.34:.0f} h{-o.w*.2:.0f} Z', '#F8EED2', INK, 5, 'stroke-dasharray="16 11"') + T('chỗ trống', o.X(.77), o.Y(.7), 30)), chu='Cũng có người chờ hoài không thấy.', rchu=.9, nv=[('rang', .45, .5, .8, dict(mat='to', mieng='noi', nhan='răng 7', ngh=2)), ('xuong', .14, .78, .82, dict(mat='nham', mieng='noi'))],
    noi=[(0, 'Ủa, số 8 không tới hả?', dict(o=(.52, .2), n=1)), (1, 'Nhà này đâu có mầm số 8.', dict(o=(.2, .52), n=2))]),
  dict(boi='pk3', nv=[('be', .24, .72, .86, dict(mat='cuoi', mieng='noi', tay='cam', do='phim')), ('tuy', .74, .68, .88, dict(mat='thuong', mieng='noi', tay='chong'))], noi=[(0, 'Phim của con nè! Con có mấy cái cô?', dict(o=(.24, .18))), (1, 'Con mới năm tuổi, chưa thấy được. Chừng chín, mười tuổi mình coi lại.', dict(o=(.68, .18), n=3))]),
  dict(boi=TIMN, nv=[('be', .5, .7, .98, dict(mat='lolang', mieng='mim', tay='khoanh', lat=False))], noi=[(0, 'Vậy mai con đi học chưa khôn được rồi.', dict(o=(.5, .17), n=2))]),
  dict(boi='quan', tren=ban8, nv=[('bay', .3, .64, .86, dict(mat='cuoi', mieng='cuoito', tay='gio')), ('be', .79, .7, .76, dict(mat='nham', mieng='cuoito', tay='chong'))], noi=[(0, 'Con học bài đi. Ngoại đủ bốn cái răng khôn mà toán lớp một còn phải hỏi con nè!', dict(o=(.46, .2), n=3))]),
])
