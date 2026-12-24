from ts import *
from t04 import *
A = ([(1.05, [1]), (1.0, [1.1, 1], 12)], [
  dict(boi='pk2', nv=[('nga', .27, .66, .88, dict(mat='nham', mieng='niengnoi', tay='chi')), ('tuy', .77, .66, .9, dict(mat='liec', mieng='noi', tay='chong'))], noi=[(0, 'Cô siết mạnh thêm đi! Em muốn xong trước Tết.', dict(o=(.3, .15), n=2)), (1, 'Tết năm nào em?', dict(o=(.79, .17), n=1))]),
  dict(boi='quan', tren=ban8, nv=[('ship', .5, .67, .9, dict(mat='cuoi', mieng='noi', tay='gio', do='tuavit', lat=False))], noi=[(0, 'Đúng rồi! Như siết ốc xe, càng chặt càng lẹ!', dict(o=(.46, .15), n=2))]),
  dict(boi=KEM, nv=[('be', .5, .72, .98, dict(mat='lim', mieng='noi', tay='chong', lat=False))], noi=[(0, 'Siết lố là gãy ốc đó chú!', dict(o=(.5, .15), n=2))]),
])
B = ([(1.05, [1]), (1.05, [1]), (1.0, [1.05, 1], 12)], [
  dict(duoi=omrang(.1, ho=1, xa=.18), chu='Lực vừa phải', nv=[('hcb', .56, .62, .88, dict(mat='cuoi', mieng='noi', tay='chao')), ('giot', .23, .6, .42, dict(mat='cuoi', mieng='cuoi', mau='#D9574E'))], noi=[(0, 'Máu còn chạy, đường còn thông, tụi tui làm thong thả!', dict(o=(.64, .18), n=2))]),
  dict(duoi=omrang(.08, xiu=1, xa=.2), chu='Lực quá mạnh', nv=[('dc', .25, .56, .6, dict(mat='xiet', mieng='nghien')), ('hcb', .72, .64, .84, dict(mat='gian', mieng='noi', tay='chi'))], noi=[(0, 'Mạch máu bẹp dí, tụi tui xỉu hết rồi!', dict(o=(.34, .24), n=2)), (1, 'Cửa trước bị bít! Phải đào vòng cửa sau!', dict(o=(.76, .22), n=2))]),
  dict(boi='tia:#B9CEDD,#DCE8EF', nv=[('rang', .5, .62, .92, dict(mat='liec', mieng='noi', tay='chong'))], noi=[(0, 'Kéo mạnh muốn chết mà tui có nhúc nhích gì đâu!', dict(o=(.5, .15), n=2))]),
  dict(boi='pk1', nv=[('tuy', .5, .7, .94, dict(mat='thuong', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Nhẹ mà đều thì răng đi êm. Mạnh quá thì mô nghẹt máu, răng khựng lại, còn đau hơn.', dict(o=(.5, .17), n=3))]),
])
C_ = ([(1.05, [1]), (1.0, [1, 1.1], 12), (1.05, [1])], [
  dict(boi='pk3', nv=[('men', .27, .67, .88, dict(mat='nham', mieng='noi', tay='gio', do='phone')), ('tuy', .76, .66, .9, dict(mat='thuong', mieng='noi', tay='chong'))], noi=[(0, 'Có máy rung, đèn laser bấm vô cho răng chạy lẹ nè cô!', dict(o=(.29, .15), n=2)), (1, 'Bằng chứng còn yếu lắm. Đừng đặt cọc vì mấy cái đó.', dict(o=(.76, .15), n=2))]),
  dict(boi=LAN, nv=[('nga', .5, .71, .94, dict(mat='lolang', mieng='niengnoi', tay='xuoi', lat=False))], noi=[(0, 'Vậy em phải làm gì cho lẹ?', dict(o=(.5, .15), n=1))]),
  dict(boi=HONG, nv=[('tuy', .5, .71, .94, dict(mat='cuoi', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Tới đúng hẹn, đừng làm rớt mắc cài, đeo thun đủ giờ. Vậy là lẹ nhất rồi.', dict(o=(.5, .17), n=3))]),
  dict(boi='quan', tren=ban8, chu='Hôm sau', nv=[('nga', .28, .65, .86, dict(mat='xiet', mieng='meo', tay='omma', them=('mohoi',))), ('tu', .78, .65, .8, dict(mat='cuoi', mieng='noi', tay='gio', do='che', lat=True))], noi=[(0, 'Mới siết nhẹ mà nhai cháo còn ê nè trời.', dict(o=(.3, .23), n=2)), (1, 'Chè bột báng nè con, khỏi nhai!', dict(o=(.76, .16), n=2))]),
])
