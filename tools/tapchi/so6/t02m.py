from ts import *
from t02 import *
A = ([(1.05, [1]), (1.0, [1, 1.1], 12)], [
  dict(boi='pk2', chu='Ngày Ngà gắn mắc cài', nv=[('nga', .27, .66, .88, dict(mat='to', mieng='niengnoi', tay='xuoi')), ('men', .77, .66, .88, dict(mat='nham', mieng='noi', tay='khoanh'))], noi=[(0, 'Răng nằm cứng trong xương, sợi dây này kéo sao nổi?', dict(o=(.3, .22), n=2)), (1, 'Thì đó, như cọc bê tông vậy.', dict(o=(.79, .24), n=2))]),
  dict(boi=KEM, nv=[('be', .5, .72, .98, dict(mat='cuoi', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Răng có chân thì nó đi chớ sao!', dict(o=(.5, .15), n=2))]),
  dict(boi=LAN, nv=[('tuy', .5, .7, .96, dict(mat='cuoi', mieng='noi', tay='chong', lat=False))], noi=[(0, 'Bé Na nói gần đúng đó. Mà nó đi được là nhờ người khác dọn đường.', dict(o=(.5, .17), n=3))]),
])
B = ([(1.05, [1]), (1.0, [1.1, 1], 12), (1.05, [1])], [
  dict(duoi=omrang(.09, xa=.2), chu='Phía răng bị đẩy tới', nv=[('dc', .24, .56, .62, dict(mat='xiet', mieng='noi')), ('hcb', .66, .62, .92, dict(mat='gian', mieng='noi', tay='dang', nhan='hủy cốt bào'))], noi=[(0, 'Chật quá! Ép tụi tui dẹp lép rồi!', dict(o=(.32, .22), n=2)), (1, 'Chật hả? Để tui dọn bớt xương cho.', dict(o=(.72, .16), n=1))]),
  dict(duoi=omrang(.3, moi=1, xa=.16), chu='Phía bên kia', nv=[('dc', .31, .6, .8, dict(mat='soc', mieng='noi', tay='keo')), ('tcb', .74, .64, .74, dict(mat='gian', mieng='noi', tay='chi'))], noi=[(0, 'Bên này lại căng như dây đàn!', dict(o=(.38, .19), n=2)), (1, 'Chỗ trống để tụi tui xây!', dict(o=(.76, .3), n=2))]),
  dict(boi='mau:#F4E4BA', nv=[('rang', .34, .58, .74, dict(mat='cuoi', mieng='noi', ngh=5)), ('xuong', .74, .68, .8, dict(mat='nham', mieng='noi'))], noi=[(0, 'Ủa, tui đi được một bước rồi nè!', dict(o=(.42, .14), n=2)), (1, 'Tui dời theo chớ ai.', dict(o=(.74, .37), n=2))]),
  dict(boi='pk3', nv=[('men', .27, .67, .88, dict(mat='to', mieng='noi', tay='xuoi')), ('tuy', .75, .66, .9, dict(mat='thuong', mieng='noi', tay='chi'))], noi=[(0, 'Mỗi tháng nó đi được bao xa cô?', dict(o=(.27, .16), n=2)), (1, 'Chừng một, hai li. Vì vậy cả hành trình thường gần hai năm.', dict(o=(.73, .15), n=2))]),
])
C_ = ([(1.05, [1.1, 1], 12), (1.0, [1]), (1.1, [1])], [
  dict(boi=XANHN, nv=[('nga', .5, .71, .94, dict(mat='to', mieng='niengnoi', tay='suynghi', lat=False))], noi=[(0, 'Vậy người dời răng là tế bào, đâu phải sợi dây!', dict(o=(.5, .15), n=2))]),
  dict(boi=HONG, nv=[('tuy', .5, .71, .94, dict(mat='cuoi', mieng='noi', tay='cam2', lat=False))], noi=[(0, 'Đúng rồi. Sợi dây chỉ ra lệnh thôi.', dict(o=(.5, .15), n=2))]),
  dict(boi='mau:#F4E4BA', nv=[('mc', .24, .55, .82, dict(mat='nham', mieng='noi')), ('hcb', .57, .66, .66, dict(mat='gian', mieng='cuoito')), ('tcb', .83, .66, .72, dict(mat='lim', mieng='noi'))], noi=[(0, 'Tui là sếp công trường đó!', dict(o=(.29, .15), n=1)), (2, 'Sếp đứng ngoài, tụi tui vác gạch.', dict(o=(.73, .2), n=2))]),
  dict(boi='quan', tren=ban8, nv=[('be', .27, .69, .84, dict(mat='nham', mieng='noi', tay='chi')), ('bay', .77, .63, .88, dict(mat='cuoi', mieng='noi', tay='chong'))], noi=[(0, 'Vậy con cột dây kéo cái tủ lạnh lại gần giường nghen!', dict(o=(.31, .14), n=2)), (1, 'Tủ lạnh không có tế bào con ơi!', dict(o=(.77, .15), n=2))]),
])
