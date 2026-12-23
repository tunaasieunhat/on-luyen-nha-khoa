from rk import *
from t09 import *
SU = 'sung:#E6B48A:to'
def phone(o, x, y, s, chu, mau): return G(f'translate({o.X(x):.0f},{o.Y(y):.0f}) scale({s})', R(-92, -150, 184, 300, 26, '#2A2833', INK, 7) + R(-78, -132, 156, 264, 14, '#EAF1F6', K0, 0) + C(0, -58, 34, K0, mau, 8) + (P('M-12,-70 l24,24 M12,-70 l-24,24', K0, mau, 8) if mau == D0 else P('M-14,-58 l10,12 l20,-24', K0, mau, 9)) + ''.join(T(t, 0, 24 + i * 34, 29) for i, t in enumerate(chu)))
def mach(o):   # mô má: mạch máu giãn, dịch tràn ra
    a, w = o.x - 9, o.w + 18; s = R(a, o.y - 9, w, o.h + 18, 0, '#F8D4CE', K0, 0) + loang(o.x, o.y, o.w, o.h, '#EFA9A2', 5, .35)
    d = f'M{a},{o.Y(.9):.0f} C{o.X(.3):.0f},{o.Y(.72):.0f} {o.X(.6):.0f},{o.Y(1.0):.0f} {a+w},{o.Y(.84):.0f}'
    return s + P(d, K0, INK, 60) + P(d, K0, '#D9574E', 50) + P(d, K0, '#E98A80', 16)
A = ([(1.05, [1]), (1.0, [1.1, 1], 12)], [
  dict(boi=LAN, chu='Sáng ngày thứ hai', tren=lambda o: phone(o, .8, .6, 1.0, ('Không nhận ra', 'khuôn mặt'), D0), nv=[('men', .34, .6, 1.0, dict(mat='gian', mieng='noi', tay='chingang', them=(SU,), lat=False))], noi=[(0, 'Tui nè, chủ mày nè! Mở ra coi!', dict(o=(.5, .15), n=1))]),
  dict(boi=HONG, nv=[('be', .5, .7, .98, dict(mat='liec', mieng='noi', tay='chingang', lat=False))], noi=[(0, 'Chú Men giấu cục kẹo trong má kìa!', dict(o=(.5, .16)))]),
  dict(boi=XANHN, nv=[('men', .5, .69, 1.0, dict(mat='xiet', mieng='noi', tay='omma', them=(SU,), lat=False))], noi=[(0, 'Không phải kẹo!', dict(o=(.5, .15), n=1))]),
])
B = ([(1.05, [1]), (1.0, [1.05, 1], 12), (1.05, [1])], [
  dict(duoi=mach, chu='Bên trong má Men', nv=[('bc', .23, .56, .95, dict(mat='gian', mieng='noi', tay='chi', nhan='bạch cầu')), ('bc', .43, .66, .74, dict(mat='gian', mieng='cuoito')), ('giot', .72, .58, .88, dict(mat='cuoi', mieng='noi', tay='chong', mau='#F2C1B4', nhan='dịch viêm')), ('giot', .88, .66, .66, dict(mat='nham', mieng='cuoi', mau='#F2C1B4'))],
    noi=[(0, 'Tránh đường, đội cứu hộ tới đây!', dict(o=(.4, .19), n=2)), (2, 'Tụi tui chở đồ sửa chữa tới nè!', dict(o=(.78, .2), n=2))]),
  dict(duoi=mach, nv=[('giot', .2, .52, .74, dict(mat='xiet', mieng='meo', mau='#F2C1B4', ngh=-8)), ('giot', .45, .6, .8, dict(mat='gian', mieng='noi', mau='#F2C1B4')), ('giot', .7, .5, .74, dict(mat='xiet', mieng='nghien', mau='#F2C1B4', ngh=9)), ('giot', .9, .64, .66, dict(mat='soc', mieng='o', mau='#F2C1B4'))], noi=[(1, 'Đông quá, thoát ra không kịp!', dict(o=(.5, .15)))], sfx=[]),
  dict(boi='mau:#E9DDEB', nv=[('men', .5, .7, 1.0, dict(mat='lolang', mieng='noi', tay='omma', them=(SU,), lat=False))], noi=[(0, 'Hôm qua có chút xíu, nay bự gấp đôi.', dict(o=(.5, .16)))]),
  dict(boi='pk1', nv=[('men', .25, .68, .9, dict(mat='lolang', mieng='noi', tay='cam2', them=(SU,), lat=False)), ('nga', .77, .68, .86, dict(mat='thuong', mieng='noi', tay='cam', do='so'))], noi=[(0, 'Nhiễm trùng rồi hả Ngà?', dict(o=(.27, .17), n=1)), (1, 'Chưa chắc. Cô dặn sưng cao nhất vào ngày hai, ngày ba, rồi xẹp dần.', dict(o=(.71, .19), n=3))]),
])
C_ = ([(1.05, [1]), (1.0, [1, 1.1], 12), (1.05, [1])], [
  dict(boi='pk3', nv=[('men', .23, .69, .88, dict(mat='to', mieng='noi', tay='cam', do='phone', them=(SU,), lat=False)), ('tuy', .75, .67, .92, dict(mat='thuong', mieng='noi', tay='chi'))], noi=[(0, 'Vậy chừng nào em mới phải lo cô?', dict(o=(.22, .17), n=2)), (1, 'Qua ngày ba mà còn sưng thêm, sốt, chảy mủ, nuốt đau thì quay lại liền.', dict(o=(.69, .18), n=3))]),
  dict(boi=LAMN, nv=[('men', .5, .7, 1.0, dict(mat='nham', mieng='cuoi', tay='omma', do='chuom', them=('sung:#E6B48A',), lat=False))], sfx=[('Mát…', .24, .2, 46, X0, -5)]),
  dict(boi=KEM, nv=[('nga', .5, .69, .96, dict(mat='thuong', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Ngày đầu chườm lạnh, chườm chút nghỉ chút. Đừng áp đá thẳng lên da.', dict(o=(.5, .18), n=3))]),
  dict(boi=LAN, chu='Một tuần sau', tren=lambda o: phone(o, .52, .6, .92, ('Chào Men!',), '#4C9D85'), nv=[('men', .24, .68, .88, dict(mat='cuoi', mieng='cuoito', tay='nhun', lat=False)), ('be', .82, .72, .8, dict(mat='lolang', mieng='mim', tay='khoanh'))], noi=[(0, 'Nó nhận ra tui rồi!', dict(o=(.3, .24), n=1)), (1, 'Con thích chú hồi có kẹo hơn.', dict(o=(.81, .2), n=2))]),
])
