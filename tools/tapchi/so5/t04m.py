from ic import *
from t04 import *
A = ([(1.05, [1]), (1.0, [1, 1.1], 12)], [
  dict(boi='pk1', nv=[('tuy', .28, .66, .9, dict(mat='cuoi', mieng='cuoi', tay='gio', do='implant')), ('be', .78, .7, .84, dict(mat='to', mieng='noi', tay='chi'))], noi=[(1, 'Ủa, con ốc xe của chú Shipper sao nằm trong tay cô?', dict(o=(.72, .15), n=2))]),
  dict(boi=KEM, nv=[('ship', .5, .7, .96, dict(mat='soc', mieng='noi', tay='omdau', lat=False))], noi=[(0, 'Hèn chi xe anh kêu lộc cộc từ sáng giờ!', dict(o=(.5, .15), n=2))]),
  dict(boi=XANHN, nv=[('nga', .5, .7, .96, dict(mat='lim', mieng='noi', tay='chixuong', lat=False))], noi=[(0, 'Ốc này vặn vô xương, không vặn vô xe đâu anh.', dict(o=(.5, .16), n=2))]),
])
B = ([(1.05, [1]), (1.0, [1, 1.1], 12), (1.05, [1])], [
  dict(duoi=trongxuong(0), chu='Ngày đầu, trong xương hàm', nv=[('imp', .27, .6, .98, dict(mat='cuoi', mieng='noi', tay='chao')), ('xuong', .75, .66, .98, dict(mat='liec', mieng='noi', tay='chong'))], noi=[(0, 'Chào anh Xương, tui tới thay chân răng cũ.', dict(o=(.42, .19), n=2)), (1, 'Có giấy giới thiệu không?', dict(o=(.8, .24), n=2))]),
  dict(boi='tia:#B9CEDD,#DCE8EF', nv=[('imp', .5, .66, 1.12, dict(mat='nham', mieng='noi', tay='chong'))], noi=[(0, 'Tui bằng titan. Ngoài có lớp oxit mỏng, không gỉ, không chọc ghẹo ai.', dict(o=(.5, .16), n=3))]),
  dict(duoi=trongxuong(.12), nv=[('tcb', .42, .68, .82, dict(mat='gian', mieng='noi', tay='chi')), ('tcb', .8, .74, .68, dict(mat='cuoi', mieng='cuoito', mau='#A9D0C4'))], noi=[(0, 'Coi được đó. Anh em xây xương sát vô luôn!', dict(o=(.58, .18), n=2))]),
  dict(duoi=trongxuong(.1), nv=[('imp', .3, .6, .92, dict(mat='cuoi', mieng='noi')), ('dc', .76, .62, .9, dict(mat='lolang', mieng='noi', tay='xuong', nhan='dây chằng'))], noi=[(1, 'Ủa, không có chỗ cho tui hả?', dict(o=(.77, .17), n=2)), (0, 'Không. Tui dính thẳng vô xương.', dict(o=(.36, .16), n=2))]),
])
C_ = ([(1.1, [1]), (1.0, [1, 1.05], 12), (1.05, [1])], [
  dict(boi='mau:#F8E9E3', chu='Một “cái răng implant” gồm ba phần', rchu=.9, nv=[('imp', .2, .6, .98, dict(mat='cuoi', mieng='cuoi', nhan='trụ implant')), ('oc', .5, .58, .9, dict(mat='cuoi', mieng='cuoito', nhan='trụ nối và ốc')), ('mao', .8, .6, .9, dict(mat='nham', mieng='noi', nhan='mão sứ'))], noi=[(2, 'Người ta chỉ thấy có mình tui thôi!', dict(o=(.76, .27), n=1))]),
  dict(boi='pk3', nv=[('men', .5, .71, .94, dict(mat='to', mieng='noi', tay='suynghi', lat=False))], noi=[(0, 'Không có dây chằng thì khác gì hả cô?', dict(o=(.5, .15), n=2))]),
  dict(boi=LAMN, nv=[('tuy', .5, .71, .94, dict(mat='thuong', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Thì nó không nhún. Cắn mạnh quá chú Bảy cũng khó biết. Nên phải chỉnh cắn cho kỹ.', dict(o=(.5, .18), n=3))]),
  dict(boi='quan', tren=ban8, nv=[('ship', .28, .63, .88, dict(mat='gian', mieng='noi', tay='chingang')), ('be', .74, .66, .84, dict(mat='cuoi', mieng='noi', tay='gio', do='tuavit', lat=False))], noi=[(0, 'Bé Na! Trả anh con ốc xe!', dict(o=(.3, .15), n=1)), (1, 'Chờ con chút. Con đang trồng răng cho gấu bông!', dict(o=(.72, .15), n=2))]),
])
