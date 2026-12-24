from ic import *
from t06 import *
A = ([(1.05, [1]), (1.0, [1, 1.1], 12)], [
  dict(boi='pk1', nv=[('tu', .28, .67, .84, dict(mat='cuoi', mieng='noi', tay='chi')), ('tuy', .77, .66, .9, dict(mat='to', mieng='noi', tay='gio', do='phim'))], noi=[(0, 'Tui cũng muốn trồng một cái như anh Bảy!', dict(o=(.27, .14), n=2)), (1, 'Cô Tư mất răng này lâu chưa?', dict(o=(.76, .15), n=2))]),
  dict(boi=HONG, nv=[('tu', .5, .72, .92, dict(mat='nham', mieng='noi', tay='chong', lat=False))], noi=[(0, 'Mới đây à. Hồi thằng Men còn học lớp năm.', dict(o=(.5, .13), n=2))]),
  dict(boi=XANHN, nv=[('men', .5, .7, .96, dict(mat='soc', mieng='noi', tay='omdau', lat=False))], noi=[(0, 'Dạ, vậy là mười hai năm rồi đó cô Tư!', dict(o=(.5, .15), n=2))]),
])
B = ([(1.1, [1]), (1.05, [1]), (1.0, [1, 1.1], 12)], [
  dict(duoi=nhaxoang(.66, .1, 0, .88), chu='Hàm trên của cô Tư, chỗ mất răng 26', rchu=.9, nv=[('xuong', .24, .74, .62, dict(mat='lolang', mieng='noi', nhan='xương ổ')), ('xg', .7, .42, .96, dict(mat='nham', mieng='noi', nhan='xoang hàm'))], noi=[(0, 'Hết chân răng, tui thất nghiệp, teo lần lần.', dict(o=(.26, .33), n=2)), (1, 'Dưới này trống, tui hạ sàn cho rộng nhà.', dict(o=(.72, .13), n=2))]),
  dict(duoi=nhaxoang(.36, .24, 0, .8), nv=[('imp', .3, .6, .92, dict(mat='soc', mieng='noi', tay='len')), ('nuou', .8, .8, .6, dict(mat='liec', mieng='meo'))], noi=[(0, 'Móng nhà dày có bốn li, còn tui dài mười li. Đứng chỗ nào?', dict(o=(.56, .16), n=2))]),
  dict(boi='pk3', nv=[('tuy', .5, .7, .94, dict(mat='thuong', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Thiếu thì mình bù. Nâng sàn xoang lên, bỏ vật liệu ghép vô dưới.', dict(o=(.5, .17), n=3))]),
  dict(duoi=nhaxoang(.7, .1, .28, .9), nv=[('xg', .2, .3, .56, dict(mat='xiet', mieng='noi', tay='len')), ('tcb', .6, .5, .54, dict(mat='gian', mieng='cuoito', tay='chi'))], noi=[(0, 'Nhẹ tay nghen! Màng tui mỏng lắm!', dict(o=(.66, .11), n=2)), (1, 'Có giàn giáo rồi, leo lên xây!', dict(o=(.42, .88), n=2))]),
])
C_ = ([(1.05, [1]), (1.0, [1, 1.05], 12), (1.05, [1])], [
  dict(boi='pk1', nv=[('nga', .25, .67, .88, dict(mat='thuong', mieng='noi', tay='gio', do='implant')), ('tuy', .75, .66, .9, dict(mat='cuoi', mieng='noi', tay='chong'))], noi=[(0, 'Hay mình dùng implant ngắn, khỏi nâng xoang?', dict(o=(.27, .14), n=2)), (1, 'Được chớ, nếu xương còn đủ cho nó đứng. Mỗi cách có cái giá của nó.', dict(o=(.72, .15), n=3))]),
  dict(boi=LAN, nv=[('men', .5, .71, .94, dict(mat='to', mieng='noi', tay='suynghi', lat=False))], noi=[(0, 'Vậy lúc nhổ răng, mình ghép xương vô ổ răng luôn được không?', dict(o=(.5, .17), n=3))]),
  dict(boi=KEM, nv=[('tuy', .5, .71, .94, dict(mat='thuong', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Được. Nó giúp xương bớt tiêu, chớ không giữ được nguyên đâu.', dict(o=(.5, .17), n=3))]),
  dict(boi='quan', tren=ban8, nv=[('tu', .28, .63, .84, dict(mat='gian', mieng='noi', tay='chong')), ('ship', .78, .63, .88, dict(mat='nham', mieng='noi', tay='chi'))], noi=[(0, 'Thì ra để trống lâu là mất đất!', dict(o=(.29, .14), n=2)), (1, 'Y chang chỗ đậu xe đầu hẻm. Bỏ đi một bữa là có người giành!', dict(o=(.72, .16), n=3))]),
])
