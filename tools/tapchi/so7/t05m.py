from mt import *
from t05 import *
A = ([(1.05, [1]), (1.0, [1, 1.1], 12)], [
  dict(boi='pk1', nv=[('tuy', .28, .66, .9, dict(mat='lim', mieng='noi', tay='gio', do='so', lat=False)), ('men', .78, .67, .88, dict(mat='lolang', mieng='noi', tay='cam2'))], noi=[(0, '“Đau răng. Đã hỏi bệnh.” Đau răng nào, đau ra sao?', dict(o=(.35, .15), n=2)), (1, 'Dạ… đau cái răng đau.', dict(o=(.79, .17), n=1))]),
  dict(boi=KEM, nv=[('men', .5, .7, .96, dict(mat='xiet', mieng='noi', tay='gio2', lat=False))], noi=[(0, 'Vòng một trả, vòng hai trả. Tờ giấy sắp thuộc đường luôn!', dict(o=(.5, .16), n=2))]),
  dict(boi=HONG, nv=[('nga', .5, .7, .96, dict(mat='nham', mieng='noi', tay='gio', do='so', lat=False))], noi=[(0, 'Ông viết cho ông đọc, người khác đọc sao hiểu?', dict(o=(.46, .15), n=2))]),
])
B = ([(1.05, [1]), (1.0, [1, 1.05], 12), (1.05, [1])], [
  dict(boi='mau:#E3EAF2', nv=[('ba', .27, .56, .92, dict(mat='gian', mieng='noi', tay='chong', nhan='bệnh án')), ('rang', .75, .58, .74, dict(mat='cuoi', mieng='noi'))], noi=[(0, 'Tui chỉ là tờ giấy mà phải kể được chuyện một con người!', dict(o=(.32, .14), n=2)), (1, 'Nhớ ghi tui số mấy nghen!', dict(o=(.77, .16), n=2))]),
  dict(boi=XANHN, chu='Hỏi lại từ đầu', nv=[('men', .5, .72, .92, dict(mat='thuong', mieng='noi', tay='gio', do='so', lat=False))], noi=[(0, 'Cô Tư, uống nước đá thì răng này buốt bao lâu?', dict(o=(.5, .23), n=2))]),
  dict(boi=HONG, nv=[('tu', .5, .72, .92, dict(mat='nham', mieng='noi', tay='omma', lat=False))], noi=[(0, 'Buốt vài giây rồi hết. Nhai cơm thì không sao.', dict(o=(.5, .14), n=2))]),
  dict(boi='pk3', nv=[('ba', .22, .6, .82, dict(mat='cuoi', mieng='noi', tay='len')), ('tuy', .74, .66, .9, dict(mat='thuong', mieng='noi', tay='chi'))], noi=[(0, 'Vậy mới viết được chớ!', dict(o=(.24, .16), n=1)), (1, 'Không ghi thì coi như chưa làm. Mà ghi đoán thì còn tệ hơn.', dict(o=(.7, .15), n=2))]),
])
C_ = ([(1.05, [1]), (1.0, [1, 1.05], 12), (1.05, [1])], [
  dict(boi='pk1', chu='Vòng thứ tư', nv=[('tuy', .28, .66, .9, dict(mat='cuoi', mieng='noi', tay='gio', do='so', lat=False)), ('men', .78, .67, .88, dict(mat='cuoi', mieng='cuoito', tay='gio2'))], noi=[(0, 'Đủ lý do tới, khám, phim, chẩn đoán, kế hoạch. Cô ký!', dict(o=(.4, .23), n=2)), (1, 'Chữ ký gì mà đẹp dữ!', dict(o=(.81, .19), n=1))]),
  dict(boi=LAMN, nv=[('men', .5, .71, .94, dict(mat='nham', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Để em photo ra, ca sau khỏi viết!', dict(o=(.5, .15), n=2))]),
  dict(boi=LAN, nv=[('tuy', .5, .71, .94, dict(mat='gian', mieng='noi', tay='chingang', lat=False))], noi=[(0, 'Mỗi người một câu chuyện, không có bản photo!', dict(o=(.5, .15), n=2))]),
  dict(boi='quan', tren=ban8, nv=[('tu', .25, .66, .8, dict(mat='liec', mieng='noi', tay='chong')), ('men', .77, .64, .86, dict(mat='to', mieng='noi', tay='gio', do='so', lat=False))], noi=[(0, 'Con ghi cô bốn mươi lăm tuổi hả? Sửa ba mươi chín đi!', dict(o=(.3, .15), n=2)), (1, 'Bệnh án không bớt tuổi được cô ơi!', dict(o=(.76, .16), n=2))]),
])
