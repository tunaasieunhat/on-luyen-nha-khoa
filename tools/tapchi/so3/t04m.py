from rk import *
from t04 import *
def chen(o, x, y, s=1): return ''
def toa(o): return R(o.x - 9, o.y - 9, o.w + 18, o.h + 18, 0, '#F3E4CE', K0, 0) + ''.join(R(o.X(.02 + i * .2), o.Y(.06), o.w * .16, o.h * .5, 8, '#E9D3B2', '#CDB188', 5) for i in range(5))
A = ([(1.0, [1]), (1.0, [1, 1.05], 12)], [
  dict(boi='pk1', nv=[('men', .26, .62, .9, dict(mat='to', mieng='nghien', tay='cam', do='guong')), ('nga', .76, .63, .86, dict(mat='thuong', mieng='noi', tay='chong'))], noi=[(0, 'Hồi lớp mười hai răng cửa tui thẳng băng mà. Sao giờ chen nhau vậy?', dict(o=(.32, .17), n=2)), (1, 'Ông nghi ai?', dict(o=(.78, .18), n=1))]),
  dict(boi='tia:#F0B0A8,#F8D2CB', nv=[('men', .5, .67, 1.0, dict(mat='gian', mieng='hela', tay='chingang', lat=False))], noi=[(0, 'Còn ai vô đây! Thằng răng khôn nó đẩy!', dict(o=(.5, .16)))]),
  dict(boi=LAMN, nv=[('khon', .5, .66, 1.1, dict(mat='soc', mieng='o', tay='len', ngh=-20, them=('mohoi',)))], noi=[(0, 'Ủa, sao lại là tui?', dict(o=(.5, .14), n=1))]),
])
B = ([(1.1, [1]), (1.0, [1.1, 1], 12), (1.0, [1])], [
  dict(duoi=toa, tren=lambda o: bantoa(o, .72) + bua(o, .52, .69, .8), chu='Phiên tòa hàm dưới', nv=[('tuy', .28, .58, .92, dict(mat='thuong', mieng='noi', tay='chingang')), ('khon', .8, .52, .82, dict(mat='lolang', mieng='noi', ngh=-18, nhan='bị cáo'))],
    noi=[(0, 'Bị cáo số 8, em có xô răng cửa không?', dict(o=(.36, .2))), (1, 'Dạ em nằm xéo thôi, em không xô ai hết!', dict(o=(.78, .16)))]),
  dict(boi='mieng', nv=[('cua', .24, .62, .88, dict(mat='xiet', mieng='meo', ngh=9)), ('cua', .46, .66, .88, dict(mat='gian', mieng='noi', ngh=-7)), ('cua', .68, .62, .88, dict(mat='lolang', mieng='mim', ngh=12))], noi=[(1, 'Vậy ai làm tụi tui dồn cục vầy nè?', dict(o=(.5, .2), n=2))]),
  dict(duoi=toa, nv=[('nga', .5, .67, .98, dict(mat='gian', mieng='noi', tay='cam', do='so', lat=False))], noi=[(0, 'Thưa tòa, người không có răng khôn, răng cửa vẫn chen!', dict(o=(.5, .17)))]),
  dict(duoi=toa, nv=[('men', .25, .68, .92, dict(mat='gian', mieng='noi', tay='chong')), ('nga', .77, .68, .88, dict(mat='nham', mieng='noi', tay='chi'))], noi=[(0, 'Nhưng nhổ răng khôn thì răng cửa hết chen chớ?', dict(o=(.27, .17))), (1, 'Người ta thử rồi. Nhổ hay để, năm năm sau cũng gần như nhau.', dict(o=(.72, .18), n=3))]),
])
C_ = ([(1.0, [1]), (1.05, [1, 1.1], 12), (1.05, [1])], [
  dict(duoi=ham(.5), nv=[('xuong', .24, .78, 1.0, dict(mat='nham', mieng='noi', tay='chong')), ('cua', .62, .5, .76, dict(mat='to', mieng='noi', ngh=8)), ('cua', .73, .53, .76, dict(mat='lolang', mieng='mim', ngh=-8)), ('cua', .84, .5, .76, dict(mat='nham', mieng='meo', ngh=11))], noi=[(0, 'Thiệt ra càng lớn tuổi, cung răng càng hẹp lại một chút. Ai cũng vậy.', dict(o=(.28, .24), n=3)), (1, 'Hèn chi chật!', dict(o=(.7, .16), n=1))]),
  dict(duoi=toa, tren=lambda o: bantoa(o, .82) + bua(o, .83, .77, .9), nv=[('tuy', .45, .66, .92, dict(mat='nham', mieng='noi', tay='xuoi', lat=False))], sfx=[('Cốp!', .82, .5, 54, V0, 6)], noi=[(0, 'Chưa đủ bằng chứng. Tòa cho về.', dict(o=(.45, .17)))]),
  dict(duoi=ham(.46), nv=[('rang', .28, .58, .88, dict(mat='gian', mieng='noi', tay='chi', nhan='răng 7')), ('khon', .76, .62, .84, dict(mat='soc', mieng='nghien', ngh=-24, them=('mohoi',)))], noi=[(0, 'Khoan! Còn vụ sâu răng sau lưng tui nữa!', dict(o=(.42, .17), n=2))]),
  dict(boi='pk3', nv=[('men', .26, .69, .9, dict(mat='lolang', mieng='noi', tay='cam2')), ('tuy', .77, .67, .9, dict(mat='cuoi', mieng='noi', tay='chong'))], noi=[(0, 'Vậy răng cửa em tại ai cô?', dict(o=(.25, .17), n=2)), (1, 'Hồi tháo niềng xong, hàm duy trì em cất ở đâu?', dict(o=(.73, .17))), (0, 'Dạ… trong tủ.', dict(o=(.45, .44), n=1))]),
])
