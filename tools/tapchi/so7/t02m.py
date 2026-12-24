from mt import *
from t02 import *
A = ([(1.05, [1]), (1.0, [1, 1.1], 12)], [
  dict(duoi=hem((1, 0, 1, 0, 1)), chu='Sáng chủ nhật, đầu hẻm', nv=[('men', .3, .7, .84, dict(mat='cuoi', mieng='noi', tay='gio', do='bien', lat=False)), ('tu', .82, .7, .74, dict(mat='soc', mieng='noi', tay='omma2'))], noi=[(0, 'Cô bác ơi, há miệng cho con coi cái răng!', dict(o=(.24, .24), n=2)), (1, 'Nó tới nữa kìa, đóng cửa lẹ!', dict(o=(.83, .2), n=2))]),
  dict(boi=LAMN, nv=[('ship', .5, .7, .94, dict(mat='lolang', mieng='noi', tay='omma', lat=False))], noi=[(0, 'Tui giao có tô phở, nó đòi coi luôn răng khôn!', dict(o=(.5, .16), n=2))]),
  dict(boi=XANHN, nv=[('bay', .5, .7, .96, dict(mat='xiet', mieng='noi', tay='chingang', lat=False))], noi=[(0, 'Miệng tui hết chỗ cho nó tập rồi nghen!', dict(o=(.5, .15), n=2))]),
])
B = ([(1.05, [1]), (1.0, [1, 1.05], 12), (1.05, [1])], [
  dict(boi='quan', chu='Quán chè vắng tanh', tren=ban8, nv=[('nga', .27, .64, .86, dict(mat='gian', mieng='noi', tay='chong')), ('men', .77, .64, .86, dict(mat='lolang', mieng='noi', tay='xuoi'))], noi=[(0, 'Ông làm cả hẻm trốn hết rồi! Người ta đâu phải con mồi.', dict(o=(.36, .25), n=2)), (1, 'Vậy chớ kiếm ở đâu? Sổ tui trống trơn.', dict(o=(.79, .17), n=2))]),
  dict(boi='mau:#F8E9E3', nv=[('rang', .5, .57, .78, dict(mat='lolang', mieng='noi', nhan='răng sâu của cô Tư', them=('mohoi',)))], noi=[(0, 'Tui ê thiệt nè. Mà nghe la làng ngoài đường, ai dám ra!', dict(o=(.5, .15), n=2))]),
  dict(boi=KEM, nv=[('tuy', .5, .71, .94, dict(mat='thuong', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Bắt đầu từ phòng khám của trường. Ai tới đó là người đang cần chữa.', dict(o=(.5, .17), n=3))]),
  dict(boi='pk3', nv=[('nga', .27, .67, .88, dict(mat='cuoi', mieng='noi', tay='gio', do='phone', lat=False)), ('men', .77, .67, .88, dict(mat='to', mieng='noi', tay='suynghi'))], noi=[(0, 'Đăng tin thì ghi rõ: sinh viên làm, có thầy cô theo sát.', dict(o=(.33, .15), n=2)), (1, 'Ghi vậy rồi ai dám tới?', dict(o=(.79, .17), n=2))]),
])
C_ = ([(1.05, [1]), (1.0, [1, 1.1], 12), (1.05, [1])], [
  dict(boi='pk1', nv=[('men', .26, .67, .88, dict(mat='liec', mieng='noi', tay='cam2')), ('tuy', .76, .66, .9, dict(mat='gian', mieng='noi', tay='chingang'))], noi=[(0, 'Hay em trả tiền cho người ta tới, được không cô?', dict(o=(.28, .15), n=2)), (1, 'Đừng em. Nhận tiền rồi, người ta khó nói không lắm.', dict(o=(.74, .15), n=2))]),
  dict(boi=HONG, nv=[('men', .5, .71, .94, dict(mat='lolang', mieng='noi', tay='xuoi', lat=False))], noi=[(0, 'Vậy em phải nói sao cho người ta chịu?', dict(o=(.5, .15), n=2))]),
  dict(boi=XANHN, nv=[('tuy', .5, .71, .94, dict(mat='cuoi', mieng='noi', tay='cam2', lat=False))], noi=[(0, 'Nói thiệt: em còn học, làm lâu hơn, có cô coi từng bước, muốn dừng lúc nào cũng được.', dict(o=(.5, .18), n=3))]),
  dict(boi='quan', tren=ban8, nv=[('tu', .22, .66, .78, dict(mat='cuoi', mieng='noi', tay='omma', lat=False)), ('men', .56, .64, .82, dict(mat='soc', mieng='cuoito', tay='xuoi')), ('tam', .87, .66, .78, dict(mat='nham', mieng='noi', tay='gio', do='lyham', lat=True))], noi=[(0, 'Nói vậy từ đầu có phải hơn không! Răng cô ê cả tháng nè.', dict(o=(.28, .15), n=2)), (2, 'Còn cái hàm này ai coi cho tui?', dict(o=(.82, .16), n=2))]),
])
