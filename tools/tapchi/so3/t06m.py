from rk import *
from t06 import *
def ctp(o):   # phim ba chiều: lát cắt ngang qua chân răng và ống thần kinh
    s = R(o.x - 9, o.y - 9, o.w + 18, o.h + 18, 0, '#1D222B', K0, 0); X, Y = o.X(.5), o.Y(.52); k = min(o.w / 520, o.h / 430)
    return s + G(f'translate({X:.0f},{Y:.0f}) scale({k:.2f})', P('M-150,-190 C-170,-60 -140,120 -70,190 C-20,214 60,206 104,160 C160,70 160,-70 140,-190 Z', '#6F7682', '#E9EDF2', 12) + P('M-66,-210 C-80,-120 -40,-60 -14,10 C-4,28 14,28 22,8 C44,-60 74,-120 62,-210 Z', '#C9D0DA', '#F5F7FA', 5) + C(6, 104, 34, '#2A303A', '#F5F7FA', 7))
A = ([(1.0, [1]), (1.0, [1.1, 1], 12)], [
  dict(boi='pk3', nv=[('tuy', .23, .61, .92, dict(mat='thuong', mieng='noi', tay='dua', do='so')), ('men', .76, .62, .9, dict(mat='to', mieng='noi', tay='cam2'))], noi=[(0, 'Răng 48 của em viêm ba lần rồi, mình nhổ nha. Em đọc kỹ rồi hãy ký.', dict(o=(.3, .17), n=2)), (1, 'Dạ. Ủa, “có thể tê môi, tê cằm”?', dict(o=(.78, .18), n=2))]),
  dict(boi=HONG, nv=[('men', .5, .68, 1.0, dict(mat='soc', mieng='hela', tay='omma2', lat=False))], noi=[(0, 'Tê môi rồi sao em uống trà sữa?!', dict(o=(.5, .15)))]),
  dict(boi=XANHN, nv=[('nga', .5, .69, .96, dict(mat='lim', mieng='noi', tay='chong', lat=False))], noi=[(0, 'Ông lo cái đó trước hả?', dict(o=(.5, .15)))]),
])
B = ([(1.15, [1]), (1.0, [1, 1.15], 12), (1.0, [1])], [
  dict(duoi=ham(.3, .86), chu='Ngay dưới chân răng khôn', nv=[('khon', .3, .46, 1.0, dict(mat='nham', mieng='noi', ngh=-6)), ('ad', .72, .74, .8, dict(mat='lim', mieng='noi', tay='len', ngh=1))], nhan=[('ống thần kinh răng dưới', .22, .945)],
    noi=[(0, 'Chân tui gác lên nóc nhà ảnh luôn nè.', dict(o=(.47, .14), n=1)), (1, 'Nhà tui ở đây trước. Nhổ thì nhổ nhẹ tay nghen!', dict(o=(.72, .38)))]),
  dict(boi='tia:#F3D58A,#F9E9BC', nv=[('ad', .5, .55, 1.15, dict(mat='xiet', mieng='hela', tay='keo', them=('nhoi',)))], noi=[(0, 'Ép trúng tui là môi dưới tê liền!', dict(o=(.5, .15)))]),
  dict(boi='pk1', nv=[('tuy', .5, .69, .94, dict(mat='thuong', mieng='noi', tay='xuoi', lat=False))], noi=[(0, 'Đa số tê rồi từ từ hồi phục. Tê luôn thì hiếm, nhưng cô phải nói trước cho em biết.', dict(o=(.5, .19), n=4))]),
  dict(boi='pk3', nv=[('nga', .25, .67, .88, dict(mat='to', mieng='noi', tay='cam', do='phim')), ('tuy', .76, .67, .9, dict(mat='cuoi', mieng='noi', tay='chong'))], noi=[(0, 'Cô ơi, chỗ chân răng này sậm màu, đường trắng của ống bị mất.', dict(o=(.29, .18), n=2)), (1, 'Giỏi. Thấy vậy thì chụp thêm phim ba chiều.', dict(o=(.76, .18), n=2))]),
])
C_ = ([(1.05, [1, 1.05], 12), (1.0, [1]), (1.05, [1, 1.1], 12)], [
  dict(duoi=ctp, chu='Phim ba chiều (CBCT)', rchu=1.0, nhan=[('chân răng', .82, .3, .55, .36), ('còn một lớp xương', .24, .655, .5, .665), ('ống thần kinh', .8, .8, .56, .77)]),
  dict(boi=KEM, nv=[('ad', .5, .5, 1.1, dict(mat='cuoi', mieng='cuoito', tay='om'))], noi=[(0, 'Hú hồn, còn cách nhau một chút!', dict(o=(.5, .15)))]),
  dict(boi='pk2', nv=[('men', .24, .67, .9, dict(mat='lolang', mieng='noi', tay='cam2')), ('tuy', .76, .66, .9, dict(mat='thuong', mieng='noi', tay='chixuong'))], noi=[(0, 'Lỡ nó dính sát ống thì sao cô?', dict(o=(.24, .17), n=2)), (1, 'Thì mình tính cách khác: cắt thân răng, để chân nằm yên lại đó.', dict(o=(.71, .18), n=2))]),
  dict(boi=LAMN, nv=[('men', .5, .69, .98, dict(mat='cuoi', mieng='noi', tay='uong', do='trasua', lat=False))], noi=[(0, 'Em ký. Mà cho em uống hết ly này đã.', dict(o=(.5, .16)))]),
  dict(boi=TIMN, nv=[('nga', .5, .7, .96, dict(mat='liec', mieng='nhech', tay='chi', lat=False))], noi=[(0, 'Uống lẹ đi. Nhổ xong là kiêng ống hút đó.', dict(o=(.5, .16)))]),
])
