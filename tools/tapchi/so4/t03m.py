from nc import *
from t03 import *
A = ([(1.0, [1]), (1.0, [1.05, 1], 12)], [
  dict(boi='quan', tren=ban8, nv=[('tu', .26, .6, .82, dict(mat='lolang', mieng='noi', tay='chi')), ('bay', .77, .6, .84, dict(mat='to', mieng='noi', tay='cam', do='trada'))], noi=[(0, 'Sau răng cửa dưới của tui có cục gì cứng ngắc à.', dict(o=(.3, .16), n=2)), (1, 'Chắc cô mọc thêm răng đó. Hên dữ!', dict(o=(.77, .16), n=2))]),
  dict(boi=KEM, nv=[('tu', .5, .72, .92, dict(mat='lap', mieng='cuoito', tay='omma2', lat=False))], noi=[(0, 'Thiệt hả? Bốn lăm tuổi mà còn mọc răng!', dict(o=(.5, .14), n=2))]),
  dict(boi=XANHN, nv=[('men', .5, .69, .98, dict(mat='liec', mieng='noi', tay='gio', do='guong', lat=False))], noi=[(0, 'Dạ… hổng phải răng đâu cô.', dict(o=(.5, .16), n=1))]),
])
B = ([(1.15, [1]), (1.0, [1, 1.05], 12), (1.1, [1])], [
  dict(duoi=khe(viem=.4, mang=.42, ym=.62, yx=.97, trai=.2), chu='Mặt trong răng cửa dưới, chỗ nước bọt đổ ra', rchu=.9, nv=[('bot', .33, .52, .82, dict(mat='cuoi', mieng='noi', tay='len', mau='#E6D27F', nhan='mảng bám')), ('giot', .68, .56, .92, dict(mat='cuoi', mieng='noi', tay='dang', nhan='nước bọt')), ('giot', .88, .6, .66, dict(mat='nham', mieng='cuoi'))],
    noi=[(0, 'Để chỗ tui nè, để nhiều vô!', dict(o=(.32, .24), n=1)), (1, 'Canxi, phốt phát tới đây! Ai nhận hàng?', dict(o=(.74, .22), n=2))]),
  dict(duoi=khe(viem=.5, mang=.42, ym=.7, yx=.98, trai=.24), chu='Vài ngày sau', nv=[('bot', .52, .6, .98, dict(mat='soc', mieng='o', tay='dang', mau='#DFC67E'))], noi=[(0, 'Ủa, sao tay tui cứng ngắc vậy?', dict(o=(.56, .22), n=2))]),
  dict(duoi=khe(viem=.6, voi=.3, ym=.7, yx=.98, trai=.24), chu='Chừng mười hai ngày', nv=[('voi', .54, .6, .98, dict(mat='lim', mieng='nhech', tay='chong', nhan='cao răng'))], noi=[(0, 'Xong. Từ nay tui là đá.', dict(o=(.58, .22), n=1))]),
  dict(duoi=khe(viem=1, voi=.4, ym=.6, yx=.98, trai=.2), nv=[('voi', .32, .52, .8, dict(mat='lim', mieng='cuoi')), ('vk', .32, .33, .5, dict(mat='cuoi', mieng='noi', tay='len')), ('vk', .46, .44, .5, dict(mat='nham', mieng='cuoito', mau='#E0B34A')), ('nuou', .8, .74, 1.0, dict(mat='lolang', mieng='noi', mau='#DD6F78'))],
    noi=[(1, 'Có nhà đá rồi bà con ơi, leo lên ở đi!', dict(o=(.55, .13), n=1)), (3, 'Trời ơi, ở sát vách tui luôn!', dict(o=(.81, .36), n=2))]),
])
C_ = ([(1.05, [1, 1.1], 12), (1.05, [1]), (1.0, [1.1, 1], 12)], [
  dict(duoi=nhatam, tren=bon, nv=[('tu', .5, .66, .88, dict(mat='xiet', mieng='nghien', tay='an', do='bchai', them=('mohoi',), lat=False))], noi=[(0, 'Chà hai mươi phút rồi, nó hổng nhúc nhích!', dict(o=(.5, .16), n=2))]),
  dict(duoi=khe(viem=.8, voi=.3, ym=.72, yx=.99, trai=.2), nv=[('voi', .36, .62, .8, dict(mat='cuoi', mieng='cuoito')), ('bchai', .76, .6, .98, dict(mat='xiet', mieng='meo', ngh=10, them=('mohoi',)))], noi=[(1, 'Mềm thì tui lo được. Đá thì tui chịu.', dict(o=(.56, .15), n=2))]),
  dict(boi='pk2', nv=[('tu', .25, .68, .8, dict(mat='lolang', mieng='noi', tay='cam2')), ('tuy', .75, .66, .92, dict(mat='thuong', mieng='noi', tay='gio', do='maycao', gang=True))], noi=[(0, 'Vậy là hổng phải răng mới hả cô?', dict(o=(.25, .16), n=2)), (1, 'Là cao răng. Cứng rồi thì phải nhờ máy cạo vôi.', dict(o=(.72, .16), n=2))]),
  dict(boi='quan', nv=[('bay', .5, .68, .92, dict(mat='lolang', mieng='noi', tay='gio', do='veso', lat=False))], noi=[(0, 'Hổng phải hả? Tui lỡ mua vé số mừng cô rồi.', dict(o=(.5, .17), n=2))]),
  dict(boi=TIMN, nv=[('be', .5, .7, .98, dict(mat='cuoi', mieng='cuoito', tay='chi', lat=False))], noi=[(0, 'Con có răng mới thiệt nè!', dict(o=(.5, .16), n=1))]),
])
