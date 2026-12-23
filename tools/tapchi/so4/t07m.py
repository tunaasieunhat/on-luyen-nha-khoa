from nc import *
from t07 import *
A = ([(1.0, [1]), (1.0, [1, 1.05], 12)], [
  dict(boi='quan', tren=ban8, nv=[('bay', .28, .6, .88, dict(mat='xiet', mieng='noi', tay='cam', do='che')), ('tu', .78, .61, .8, dict(mat='lolang', mieng='noi', tay='cam2'))], noi=[(0, 'Nướu tui sưng hoài. Cho chén chè nữa, ăn đồ mềm cho dễ.', dict(o=(.33, .16), n=2)), (1, 'Chén thứ ba rồi đó nghen anh Bảy.', dict(o=(.79, .18), n=2))]),
  dict(boi=HONG, nv=[('be', .5, .71, .94, dict(mat='soc', mieng='hela', tay='gio', do='maydo', lat=False))], noi=[(0, 'Ngoại ơi, máy nó hiện mười một chấm hai!', dict(o=(.46, .14), n=2))]),
  dict(boi=XANHN, nv=[('men', .5, .69, .98, dict(mat='thuong', mieng='noi', tay='suynghi', lat=False))], noi=[(0, 'Đường trong máu thì dính gì tới nướu ta?', dict(o=(.5, .16), n=2))]),
])
B = ([(1.1, [1]), (1.0, [1.1, 1], 12), (1.1, [1])], [
  dict(duoi=trongmach, chu='Trong máu chú Bảy', nv=[('duong', .2, .54, .84, dict(mat='cuoi', mieng='noi', tay='len', nhan='đường')), ('duong', .37, .66, .62, dict(mat='nham', mieng='cuoito')), ('bc', .72, .6, 1.02, dict(mat='xiet', mieng='noi', nhan='bạch cầu', them=('mohoi',))), ('duong', .84, .72, .4, dict(mat='cuoi', mieng='cuoi'))],
    noi=[(0, 'Đông vui quá! Bám đâu cũng được hết!', dict(o=(.32, .19), n=2)), (2, 'Đường dính đầy mình, tui chạy hổng nổi.', dict(o=(.74, .18), n=2))]),
  dict(duoi=khe(viem=1, tui=.36, ym=.6, yx=.98, trai=.24, mang=.2), nv=[('vk', .44, .52, .74, dict(mat='cuoi', mieng='noi', tay='chi')), ('vk', .72, .6, .56, dict(mat='nham', mieng='cuoito', mau='#E0B34A'))], noi=[(0, 'Ê, bữa nay đội cứu hộ đi bộ kìa!', dict(o=(.58, .17), n=2))]),
  dict(boi='pk1', nv=[('tuy', .5, .71, .94, dict(mat='thuong', mieng='noi', tay='cam2', lat=False))], noi=[(0, 'Đường cao thì nướu dễ viêm và lâu lành.', dict(o=(.5, .16), n=2))]),
  dict(duoi=mach(.88, 50), chu='Rồi nướu viêm làm khó lại đường', rchu=.8, nv=[('giot', .24, .58, .95, dict(mat='lolang', mieng='hela', tay='om', mau='#7CC3A4', nhan='insulin')), ('nuou', .73, .62, 1.05, dict(mat='xiet', mieng='hela', mau='#DD6F78', them=('nhoi',)))], noi=[(0, 'Mở cửa cho đường vô nhà đi! Có ai nghe hông?', dict(o=(.32, .25), n=2)), (1, 'Tui đang viêm, ồn lắm, hổng nghe gì hết!', dict(o=(.76, .16), n=2))]),
])
C_ = ([(1.05, [1]), (1.0, [1, 1], 12), (1.05, [1])], [
  dict(boi='pk3', nv=[('bay', .26, .67, .88, dict(mat='to', mieng='noi', tay='chong')), ('tuy', .76, .66, .92, dict(mat='thuong', mieng='noi', tay='chixuong'))], noi=[(0, 'Vậy chữa nướu là đường tui xuống hả cô?', dict(o=(.27, .16), n=2)), (1, 'Dạ có xuống, mà chút xíu thôi chú.', dict(o=(.76, .16), n=2))]),
  dict(boi=KEM, nv=[('bay', .5, .69, .96, dict(mat='cuoi', mieng='cuoito', tay='chi', lat=False))], noi=[(0, 'Vậy tui chữa nướu, khỏi uống thuốc nữa!', dict(o=(.5, .16), n=2))]),
  dict(boi='tia:#F0A58F,#F9D7C9', nv=[('tuy', .5, .7, .96, dict(mat='gian', mieng='hela', tay='chingang', lat=False))], noi=[(0, 'Không được! Phải làm cả hai!', dict(o=(.5, .15), n=2, k='het'))]),
  dict(boi='quan', tren=ban8, nv=[('be', .27, .66, .82, dict(mat='gian', mieng='noi', tay='khoanh')), ('bay', .75, .62, .86, dict(mat='liec', mieng='noi', tay='cam', do='che'))], noi=[(0, 'Ngoại ăn nữa là con méc cô Tủy đó.', dict(o=(.27, .15), n=2)), (1, 'Ngoại có ăn đâu. Ngoại ngửi thôi mà…', dict(o=(.76, .15), n=2))]),
])
