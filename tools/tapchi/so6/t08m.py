from ts import *
from t08 import *
A = ([(1.05, [1]), (1.0, [1, 1.1], 12)], [
  dict(boi='quan', tren=ban8, nv=[('be', .27, .69, .82, dict(mat='cuoi', mieng='noi', tay='chi')), ('nga', .77, .63, .88, dict(mat='cuoi', mieng='nieng', tay='chong'))], noi=[(0, 'Con cũng muốn gắn dây màu hồng giống dì Ngà!', dict(o=(.3, .16), n=2)), (1, 'Con mới năm tuổi hà.', dict(o=(.78, .17), n=1))]),
  dict(boi=KEM, nv=[('be', .5, .72, .98, dict(mat='gian', mieng='noi', tay='chong', lat=False))], noi=[(0, 'Răng sữa cũng biết đẹp chớ bộ!', dict(o=(.5, .15), n=1))]),
  dict(boi=XANHN, nv=[('tu', .5, .72, .92, dict(mat='lolang', mieng='noi', tay='omma', lat=False))], noi=[(0, 'Còn tui bốn mươi lăm rồi, hết tuổi chưa ta?', dict(o=(.5, .13), n=2))]),
])
B = ([(1.05, [1]), (1.0, [1, 1.05], 12), (1.05, [1])], [
  dict(boi='pk3', nv=[('tuy', .28, .66, .9, dict(mat='cuoi', mieng='noi', tay='chi')), ('be', .78, .7, .82, dict(mat='to', mieng='noi', tay='xuoi'))], noi=[(0, 'Chừng bảy tuổi thì con ghé cho cô coi một lần. Coi thôi, chưa chắc phải niềng.', dict(o=(.36, .16), n=2)), (1, 'Coi có mất tiền không cô?', dict(o=(.82, .2), n=2))]),
  dict(duoi=ham(.62), chu='Trong hàm của bé Na', rchu=.95, nv=[('cua', .3, .62, .66, dict(mat='nham', mieng='noi', nhan='răng sữa', ngh=1)), ('cua', .72, .84, .56, dict(mat='nham', mieng='o', nhan=None, mau='#F3E7CC', ngh=1))], sfx=[('khò…', .82, .62, 30, X0, -8)], noi=[(0, 'Tui đang giữ chỗ cho em nó ngủ. Đừng nhổ tui sớm!', dict(o=(.5, .24), n=2))]),
  dict(boi='tia:#F3D58A,#F9E9BC', nv=[('cua', .5, .6, 1.15, dict(mat='gian', mieng='noi', tay='chi', ngh=1, nhan='cắn ngược'))], noi=[(0, 'Tui cắn ngược ra ngoài nè. Sửa tui sớm nghen!', dict(o=(.5, .15), n=2))]),
  dict(boi='mau:#F4E4BA', chu='Trong hàm của người lớn', nv=[('xuong', .3, .64, .9, dict(mat='nham', mieng='noi')), ('nuou', .75, .64, .8, dict(mat='thuong', mieng='noi'))], noi=[(0, 'Tui lớn tuổi mà vẫn dời được, chậm hơn chút.', dict(o=(.34, .23), n=2)), (1, 'Miễn là tui đừng có viêm!', dict(o=(.77, .22), n=2))]),
])
C_ = ([(1.05, [1]), (1.0, [1, 1.05], 12), (1.05, [1])], [
  dict(boi='pk1', nv=[('tu', .26, .68, .8, dict(mat='nham', mieng='noi', tay='chong')), ('tuy', .75, .66, .9, dict(mat='cuoi', mieng='noi', tay='cam2'))], noi=[(0, 'Nướu tui hết chảy máu từ số trước rồi đó!', dict(o=(.27, .15), n=2)), (1, 'Vậy thì niềng được. Còn viêm mà kéo răng là mất thêm xương.', dict(o=(.74, .15), n=2))]),
  dict(boi=LAN, nv=[('nga', .5, .71, .94, dict(mat='to', mieng='niengnoi', tay='suynghi', lat=False))], noi=[(0, 'Vậy tuổi không quyết định, nướu với xương mới quyết định.', dict(o=(.5, .16), n=2))]),
  dict(boi=HONG, nv=[('tuy', .5, .71, .94, dict(mat='cuoi', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Đúng. Riêng chỉnh xương hàm thì phải canh lúc còn đang lớn.', dict(o=(.5, .16), n=2))]),
  dict(boi='quan', tren=ban8, nv=[('tam', .27, .64, .88, dict(mat='cuoi', mieng='noi', tay='chi', lat=False)), ('men', .78, .64, .88, dict(mat='lolang', mieng='noi', tay='suynghi'))], noi=[(0, 'Vậy bà bảy mươi hai, bà cũng niềng nghen!', dict(o=(.28, .15), n=2)), (1, 'Dạ… bà còn cái nào đâu mà niềng?', dict(o=(.77, .16), n=2))]),
])
