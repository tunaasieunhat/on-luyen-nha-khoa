from nc import *
from t01 import *
A = ([(1.0, [1]), (1.0, [1, 1.1], 12)], [
  dict(duoi=nhatam, chu='Sáng sớm, bé Na qua nhà cô Tư', tren=bon, nv=[('tu', .3, .6, .84, dict(mat='soc', mieng='noi', tay='cam', do='bchaimau', them=('botkem:#F3A9B0',))), ('be', .8, .68, .78, dict(mat='to', mieng='noi', tay='xuoi'))],
    noi=[(0, 'Trời đất, máu! Cây bàn chải này đâm tui rồi!', dict(o=(.44, .16), n=2)), (1, 'Bà Tư ăn thanh long hả?', dict(o=(.82, .26), n=2))]),
  dict(boi=HONG, nv=[('tu', .5, .72, .92, dict(mat='gian', mieng='hela', tay='chong', lat=False))], noi=[(0, 'Thanh long gì! Máu đó con!', dict(o=(.5, .13), n=1))]),
  dict(boi=XANHN, nv=[('be', .5, .7, 1.0, dict(mat='lolang', mieng='noi', tay='suynghi', lat=False))], noi=[(0, 'Vậy là bà Tư bị cây bàn chải cắn rồi.', dict(o=(.5, .16), n=2))]),
])
B = ([(1.1, [1]), (1.0, [1, 1.1], 12), (1.1, [1])], [
  dict(duoi=khe(viem=.25, mang=.3, ym=.5, yx=.86, trai=.26), chu='Ngay bờ nướu của cô Tư', nv=[('bot', .33, .52, .62, dict(mat='nham', mieng='cuoi', mau='#E6D27F', nhan='mảng bám')), ('vk', .48, .5, .62, dict(mat='cuoi', mieng='noi', tay='chong')), ('nuou', .8, .7, .92, dict(mat='gian', mieng='noi', nhan='nướu'))],
    noi=[(1, 'Chỗ này êm ghê. Ba bữa nay chưa ai quét tới.', dict(o=(.5, .18), n=2)), (2, 'Có người lạ trong nhà! Kêu đội cứu hộ!', dict(o=(.81, .3), n=2))]),
  dict(duoi=mach(.86, 52), nv=[('bc', .3, .56, .85, dict(mat='gian', mieng='noi', tay='chi', nhan='bạch cầu')), ('bc', .74, .6, .64, dict(mat='gian', mieng='cuoito'))], noi=[(0, 'Mở rộng đường cho tụi tui qua!', dict(o=(.46, .17), n=2))]),
  dict(duoi=mach(.7, 150), chu='Mạch máu giãn ra', nv=[('hc', .2, .68, .62, dict(mat='xiet', mieng='nghien')), ('hc', .47, .6, .82, dict(mat='gian', mieng='noi')), ('hc', .76, .7, .66, dict(mat='soc', mieng='o'))], noi=[(1, 'Đông quá! Thành mạch mỏng dính rồi nè.', dict(o=(.54, .2), n=2))]),
  dict(duoi=khe(viem=1, mang=.3, ym=.46, yx=.9, trai=.22), nv=[('nuou', .45, .72, 1.05, dict(mat='xiet', mieng='noi', mau='#DD6F78')), ('bchai', .84, .68, .8, dict(mat='to', mieng='noi', ngh=-14))], tren=lambda o: giot(o.X(.29), o.Y(.32), 1.5) + giot(o.X(.26), o.Y(.17), 1.1) + giot(o.X(.655), o.Y(.56), 1.2), sfx=[('tách!', .69, .4, 46, D0, -6)],
    noi=[(0, 'Tui sưng một cục rồi. Đụng nhẹ cũng rách đó!', dict(o=(.48, .17), n=2)), (1, 'Tui mới đi ngang thôi mà!', dict(o=(.84, .15), n=2))]),
])
C_ = ([(1.05, [1]), (1.0, [1, 1.05], 12), (1.05, [1])], [
  dict(boi='pk3', nv=[('tu', .25, .68, .8, dict(mat='lolang', mieng='noi', tay='cam', do='bchai')), ('tuy', .74, .66, .92, dict(mat='thuong', mieng='noi', tay='chong'))], noi=[(0, 'Tại cây này cứng quá, tui đổi cây khác nghen cô?', dict(o=(.27, .15), n=2)), (1, 'Không phải tại nó. Nướu khỏe thì chải không chảy máu.', dict(o=(.73, .15), n=2))]),
  dict(boi=LAN, nv=[('tuy', .5, .69, .98, dict(mat='thuong', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Chải nhẹ mà ra máu là nướu đang viêm.', dict(o=(.5, .16), n=2))]),
  dict(boi=KEM, nv=[('men', .5, .69, .98, dict(mat='cuoi', mieng='noi', tay='chong', lat=False))], noi=[(0, 'Cây bàn chải chỉ là cái chuông báo thôi cô.', dict(o=(.5, .16), n=2))]),
  dict(boi='quan', tren=ban8, nv=[('tu', .3, .62, .84, dict(mat='soc', mieng='noi', tay='omma2')), ('be', .78, .64, .84, dict(mat='cuoi', mieng='cuoito', tay='gio', do='bchai'))], noi=[(0, 'Chết, tui quăng nó vô thùng rác rồi. Thôi mua cây mới!', dict(o=(.32, .13), n=2)), (1, 'Con lượm lại rồi nè!', dict(o=(.8, .14), n=1))]),
])
