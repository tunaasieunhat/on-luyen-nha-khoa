from nc import *
from t05 import *
A = ([(1.0, [1]), (1.0, [1.05, 1], 12)], [
  dict(boi='pk2', nv=[('nga', .27, .61, .9, dict(mat='nham', mieng='noi', tay='chi', do='tdo', gang=True)), ('tu', .77, .62, .8, dict(mat='to', mieng='noi', tay='cam2'))], noi=[(0, 'Hai, ba, hai. Ba, bốn, năm.', dict(o=(.27, .16), n=1)), (1, 'Con đọc số đề hả Ngà?', dict(o=(.78, .17), n=2))]),
  dict(boi=XANHN, nv=[('men', .5, .69, .98, dict(mat='thuong', mieng='noi', tay='cam', do='so', lat=False))], noi=[(0, 'Con số đo túi nướu đó cô. Càng lớn càng mệt.', dict(o=(.5, .16), n=2))]),
  dict(boi=HONG, nv=[('tu', .5, .72, .92, dict(mat='xiet', mieng='meo', tay='khoanh', lat=False))], noi=[(0, 'Vậy tui không đánh số đó đâu.', dict(o=(.5, .14), n=2))]),
])
B = ([(1.15, [1]), (1.0, [1.1, 1], 12), (1.05, [1])], [
  dict(duoi=khe(viem=1, tui=.5, ym=.36, yx=.93, trai=.26, voi=.12), chu='Chỗ đo được số năm', nv=[('vk', .34, .5, .5, dict(mat='cuoi', mieng='noi', tay='len')), ('vk', .32, .73, .56, dict(mat='gian', mieng='cuoito', mau='#8C6BB1', tay='xuong')), ('dc', .56, .76, .8, dict(mat='lolang', mieng='noi', tay='keo', nhan='dây chằng'))],
    noi=[(0, 'Xuống nữa anh em! Dưới này tối thui, không ai quét tới.', dict(o=(.5, .16), n=2)), (2, 'Tụi tui đang giữ răng mà, đừng cắn dây!', dict(o=(.78, .5), n=2))]),
  dict(boi='mau:#F0D9C8', nv=[('xuong', .5, .64, 1.2, dict(mat='lolang', mieng='noi', nhan='xương ổ răng'))], noi=[(0, 'Ồn quá. Thôi, tui lùi xuống chút nghen.', dict(o=(.5, .17), n=2))]),
  dict(boi='tia:#EFB2A8,#F8DAD3', nv=[('dc', .5, .62, 1.25, dict(mat='xiet', mieng='hela', tay='keo', them=('mohoi',)))], noi=[(0, 'Đừng lùi! Ông lùi là tụi tui đứt hết!', dict(o=(.5, .15), n=2))]),
  dict(duoi=khe(viem=.75, tui=.14, ym=.42, yx=.72, trai=.22), chu='Chỗ đo được số hai, số ba', nv=[('nuou', .44, .62, .82, dict(mat='xiet', mieng='noi', mau='#DD6F78')), ('xuong', .78, .82, .72, dict(mat='nham', mieng='cuoi'))], noi=[(0, 'Chỗ này chỉ có tui sưng thôi. Dây với xương còn nguyên.', dict(o=(.6, .16), n=2))]),
])
C_ = ([(1.1, [1]), (1.0, [1.1, 1], 12), (1.0, [1.35, 1], 12)], [
  dict(boi='pk3', nv=[('tuy', .26, .68, .9, dict(mat='thuong', mieng='noi', tay='gio', do='phim')), ('tu', .79, .69, .8, dict(mat='lolang', mieng='noi', tay='cam2'))], noi=[(0, 'Viêm nướu thì chữa là lành lại. Nha chu là đã mất xương, khó mọc lại cho đủ.', dict(o=(.34, .17), n=3)), (1, 'Vậy tui bị cái nào?', dict(o=(.8, .2), n=1))]),
  dict(boi=LAN, nv=[('tuy', .5, .7, .96, dict(mat='thuong', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Phần lớn là viêm nướu. Có hai chỗ nha chu, còn nhẹ.', dict(o=(.5, .17), n=2))]),
  dict(boi=HONG, nv=[('tu', .5, .72, .9, dict(mat='to', mieng='noi', tay='omma2', lat=False))], noi=[(0, 'Hú hồn. Còn kịp không cô?', dict(o=(.5, .14), n=1))]),
  dict(boi='pk1', nv=[('tuy', .25, .69, .86, dict(mat='cuoi', mieng='noi', tay='xuoi')), ('men', .76, .69, .84, dict(mat='cuoi', mieng='noi', tay='cam', do='so'))], noi=[(0, 'Kịp. Làm sạch trong túi, ba tháng sau đo lại.', dict(o=(.27, .2), n=3)), (1, 'Bữa đó có số mới!', dict(o=(.78, .2), n=2))]),
  dict(boi=TIMN, nv=[('tu', .5, .72, .9, dict(mat='nham', mieng='cuoito', tay='chi', lat=False))], noi=[(0, 'Số nào cũng được, miễn đừng quá ba!', dict(o=(.5, .14), n=2))]),
])
