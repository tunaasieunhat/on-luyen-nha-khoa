from mt import *
from t10 import *
A = ([(1.05, [1]), (1.0, [1, 1.1], 12)], [
  dict(boi='dem', chu='Hai giờ sáng', nv=[('men', .42, .69, .98, dict(mat='xiet', mieng='noi', tay='omma2', lat=False))], noi=[(0, 'Còn hai bệnh án, mai lại ba ca…', dict(o=(.44, .22), n=1))]),
  dict(boi=HONG, chu='Sáng hôm sau', nv=[('nga', .5, .71, .94, dict(mat='soc', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Ông ngồi cong như con tôm vậy!', dict(o=(.5, .23), n=2))]),
  dict(boi=XANHN, nv=[('men', .5, .7, .96, dict(mat='lim', mieng='noi', tay='omdau', lat=False))], noi=[(0, 'Cúi vầy mới thấy răng số bảy. Mà cổ tui kêu rắc rắc.', dict(o=(.5, .16), n=2))]),
])
B = ([(1.05, [1]), (1.0, [1, 1.05], 12), (1.05, [1])], [
  dict(boi='mau:#F0D9D2', chu='Sau lưng Men', nv=[('dot', .28, .5, .74, dict(mat='xiet', mieng='nghien')), ('dot', .3, .79, .78, dict(mat='gian', mieng='noi', tay='dang')), ('dh', .8, .64, .74, dict(mat='nham', mieng='noi'))], noi=[(1, 'Tụi tui gánh cái đầu cúi này tám tiếng rồi đó!', dict(o=(.55, .2), n=2)), (2, 'Chưa tới giờ nghỉ đâu nghen.', dict(o=(.83, .28), n=2))]),
  dict(boi=KEM, nv=[('nga', .5, .71, .94, dict(mat='cuoi', mieng='noi', tay='gio', do='guong', lat=False))], noi=[(0, 'Nâng ghế bệnh nhân lên, ngồi thẳng, nhìn qua gương!', dict(o=(.46, .16), n=2))]),
  dict(boi=LAMN, nv=[('men', .5, .71, .94, dict(mat='cuoi', mieng='cuoito', tay='gio2', lat=False))], noi=[(0, 'Hết một ca, đứng dậy vươn vai một cái. Đã ghê!', dict(o=(.5, .16), n=2))]),
  dict(boi='pk3', nv=[('men', .26, .67, .88, dict(mat='lolang', mieng='noi', tay='xuoi')), ('tuy', .76, .66, .9, dict(mat='thuong', mieng='noi', tay='cam2'))], noi=[(0, 'Mà em nản quá cô. Ai cũng đủ, còn mình em…', dict(o=(.28, .15), n=2)), (1, 'Em nói ra là tốt rồi. Mệt không phải là dở.', dict(o=(.75, .15), n=2))]),
])
C_ = ([(1.05, [1]), (1.0, [1, 1.05], 12), (1.15, [1])], [
  dict(boi='pk1', nv=[('tuy', .28, .66, .9, dict(mat='cuoi', mieng='noi', tay='chi')), ('men', .78, .67, .88, dict(mat='to', mieng='cuoi', tay='xuoi'))], noi=[(0, 'Tuần này bớt một ca, ngủ cho đủ. Cô dời hạn bệnh án cho em ba ngày.', dict(o=(.4, .16), n=2))]),
  dict(boi=HONG, nv=[('nga', .5, .71, .94, dict(mat='cuoi', mieng='noi', tay='chong', lat=False))], noi=[(0, 'Mai tui rảnh, để tui phụ ông một buổi.', dict(o=(.5, .15), n=2))]),
  dict(boi='mau:#CFE3E6', nv=[('ship', .5, .71, .92, dict(mat='cuoi', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Tui cũng tới. Miệng tui còn nhiều việc lắm!', dict(o=(.5, .15), n=2))]),
  dict(boi='quan', tren=ban8, chu='Ngày nộp sổ', nv=[('men', .2, .66, .78, dict(mat='cuoi', mieng='noi', tay='gio', do='socc', lat=False)), ('nga', .43, .66, .76, dict(mat='cuoi', mieng='cuoito', tay='xuoi')), ('tu', .67, .68, .72, dict(mat='cuoi', mieng='noi', tay='xuoi')), ('be', .89, .7, .66, dict(mat='nham', mieng='noi', tay='chi'))], noi=[(0, 'Đủ rồi! Ô nào cũng thiệt!', dict(o=(.26, .22), n=1)), (2, 'Chè hôm nay cô đãi!', dict(o=(.64, .12), n=1)), (3, 'Con ăn luôn phần răng khôn!', dict(o=(.87, .3), n=2))]),
])
