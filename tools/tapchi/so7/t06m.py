from mt import *
from t06 import *
A = ([(1.05, [1]), (1.0, [1, 1.1], 12)], [
  dict(boi='pk1', chu='Hàng chờ trình ca', nv=[('men', .27, .67, .88, dict(mat='cuoi', mieng='noi', tay='gio', do='so', lat=False)), ('tuy', .78, .66, .9, dict(mat='lim', mieng='noi', tay='chong'))], noi=[(0, 'Dạ thưa cô, sáng nay bác đi xe buýt, gặp mưa, ghé mua bánh mì…', dict(o=(.35, .24), n=2)), (1, 'Men, sau lưng em còn tám bạn.', dict(o=(.8, .18), n=2))]),
  dict(boi=HONG, nv=[('men', .5, .7, .96, dict(mat='lolang', mieng='noi', tay='suynghi', lat=False))], noi=[(0, 'Mà ổ bánh mì có liên quan không ta?', dict(o=(.5, .15), n=2))]),
  dict(boi=XANHN, nv=[('nga', .5, .7, .96, dict(mat='lim', mieng='noi', tay='chong', lat=False))], noi=[(0, 'Nãy giờ ông chưa nói cái răng nào đau!', dict(o=(.5, .15), n=2))]),
])
B = ([(1.05, [1]), (1.0, [1, 1.05], 12), (1.05, [1])], [
  dict(boi='tia:#F3D58A,#F9E9BC', nv=[('dh', .26, .58, .92, dict(mat='gian', mieng='noi', tay='len')), ('rang', .74, .6, .76, dict(mat='gian', mieng='noi', tay='chi'))], noi=[(0, 'Sáu mươi giây, bắt đầu!', dict(o=(.27, .14), n=1)), (1, 'Nói tui trước! Tui mới là người đau!', dict(o=(.74, .16), n=2))]),
  dict(boi=KEM, nv=[('nga', .5, .71, .94, dict(mat='cuoi', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Câu đầu: ai, mấy tuổi, đau gì. Câu hai: khám thấy gì.', dict(o=(.5, .16), n=2))]),
  dict(boi=LAMN, nv=[('men', .5, .71, .94, dict(mat='to', mieng='noi', tay='suynghi', lat=False))], noi=[(0, 'Câu ba: nghĩ bệnh gì, vì sao không phải bệnh kia.', dict(o=(.5, .16), n=2))]),
  dict(boi='pk3', nv=[('tuy', .29, .66, .9, dict(mat='cuoi', mieng='noi', tay='chi')), ('men', .79, .67, .88, dict(mat='soc', mieng='o', tay='omma2'))], noi=[(0, 'Câu bốn quan trọng nhất: chỗ nào em chưa chắc. Cô đứng đây để nghe chỗ đó.', dict(o=(.4, .16), n=2))]),
])
C_ = ([(1.1, [1]), (1.0, [1, 1.05], 12), (1.05, [1])], [
  dict(boi='pk1', nv=[('nga', .27, .69, .86, dict(mat='thuong', mieng='noi', tay='gio', do='phim', lat=False)), ('tuy', .79, .68, .88, dict(mat='cuoi', mieng='noi', tay='chong'))], noi=[(0, 'Cô Tư, 45 tuổi, răng 36 buốt lạnh vài giây. Em nghĩ viêm tủy có hồi phục. Em chưa chắc có cần che tủy.', dict(o=(.34, .18), n=3)), (1, 'Rồi. Đi, cô coi chỗ em chưa chắc.', dict(o=(.82, .17), n=2))]),
  dict(boi=HONG, nv=[('men', .5, .71, .94, dict(mat='soc', mieng='noi', tay='omma2', lat=False))], noi=[(0, 'Có bốn câu thôi hả? Tui soạn tới bốn trang!', dict(o=(.5, .16), n=2))]),
  dict(boi=LAN, nv=[('tuy', .5, .71, .94, dict(mat='thuong', mieng='noi', tay='cam2', lat=False))], noi=[(0, 'Không biết thì nói không biết. Cô chỉ sợ em không biết mà im.', dict(o=(.5, .17), n=3))]),
  dict(boi='quan', tren=ban8, nv=[('men', .27, .64, .86, dict(mat='nham', mieng='noi', tay='chi')), ('tu', .78, .66, .8, dict(mat='liec', mieng='noi', tay='gio', do='che', lat=False))], noi=[(0, 'Chè đậu, một ly, ít ngọt. Con chưa chắc có cần thêm đá.', dict(o=(.32, .15), n=2)), (1, 'Trình ca hay kêu chè vậy con?', dict(o=(.79, .16), n=2))]),
])
