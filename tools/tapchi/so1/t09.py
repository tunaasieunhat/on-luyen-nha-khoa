# 9. Mang găng, khẩu trang
from m import *
SO, NHAN, HOI, PHU, VAT = 9, '9 · Đi lâm sàng', ['Lần đầu', '*mang găng*'], 'Găng, khẩu trang tháo sao cho khỏi dơ tay?', 'gang'
MAU = dat_(SO); VATS = 1.7; VATY = 26
def bonthao(o):
    r = ''; Y = o.Y(.55)
    for i, (f, t) in enumerate(((.125, 'găng'), (.375, 'kính'), (.625, 'áo choàng'), (.875, 'khẩu trang'))):
        X = o.X(f); r += C(X, Y, 88, '#FFFEFA', INK, 6) + G(f'translate({X:.0f},{Y:.0f})', (lambda: P('M-34,52 L-34,-6 C-52,-22 -48,-42 -34,-36 L-22,-20 L-24,-56 C-22,-68 -8,-68 -6,-56 L-4,-28 L0,-62 C4,-72 18,-70 17,-58 L14,-26 L24,-50 C30,-58 42,-52 39,-42 L26,6 L26,52 Z', '#A9CBDD', INK, 5),
            lambda: R(-56, -26, 50, 42, 16, '#CFE8F2', INK, 5) + R(6, -26, 50, 42, 16, '#CFE8F2', INK, 5) + P('M-6,-8 q6,-7 12,0 M-56,-12 l-16,-8 M56,-12 l16,-8', K0, INK, 5),
            lambda: P('M-26,-50 L-54,-34 L-48,8 L-34,6 L-38,54 H38 L34,6 L48,8 L54,-34 L26,-50 C14,-38 -14,-38 -26,-50 Z', '#B9DCCB', INK, 5) + P('M0,-40 V54', K0, INK, 3.4),
            lambda: P('M-48,-20 C-20,-34 20,-34 48,-20 C50,14 36,40 0,46 C-36,40 -50,14 -48,-20 Z', '#CFE3EC', INK, 5) + P('M-34,-4 C-10,-12 10,-12 34,-4 M-32,14 C-10,8 10,8 32,14 M-48,-18 q-22,14 -4,34 M48,-18 q22,14 4,34', K0, '#5F8496', 4))[i]())
        r += C(X - 62, Y - 66, 25, '#FFE27A', INK, 5) + T(str(i + 1), X - 62, Y - 55, 32, INK, 'tua')
        if i < 3: r += mui(X + 98, Y, 28, 0, '#8E9BB0', 9)
    return r
A = ([(1.0, [1]), (1.0, [1.1, 1], 12)], [
  dict(boi='pk1', chu='Buổi lâm sàng đầu tiên', nv=[('men', .24, .63, .9, dict(mat='cuoi', mieng='', tay='cam', do='phone', gang=True, khau=True)), ('nga', .77, .64, .86, dict(mat='gian', mieng='noi', tay='chixuong'))],
    noi=[(0, 'Tui mang đủ đồ bảo hộ rồi, chụp tấm hình cái đã!', dict(o=(.3, .24), n=2)), (1, 'Ông mang găng mà cầm điện thoại kìa!', dict(o=(.76, .19), n=2))]),
  dict(boi=LAMN, chu='Trên màn hình điện thoại', nv=[('vk', .3, .66, .84, dict(mat='cuoi', mieng='cuoito', tay='len')), ('vk', .72, .72, .68, dict(mat='lap', mieng='cuoito', mau='#E3A94F'))], noi=[(0, 'Có xe đưa rước tận nơi luôn, cảm ơn nghen!', dict(o=(.48, .27), n=2))]),
  dict(boi=HONG, nv=[('men', .5, .7, .98, dict(mat='soc', mieng='', tay=((-104, 246), (52, 92)), gang=True, khau=True, lat=False))], noi=[(0, 'Ngứa mũi quá, gãi chút xíu…', dict(o=(.42, .2), n=2))]),
])
B = ([(1.0, [1]), (1.15, [1]), (1.05, [1, 1.1], 12)], [
  dict(boi='pk3', nv=[('nga', .2, .68, .8, dict(mat='gian', mieng='hela', tay='chi')), ('men', .5, .69, .8, dict(mat='lolang', mieng='', tay='gio2', gang=True, khau=True, lat=False)), ('tuy', .82, .67, .82, dict(mat='thuong', mieng='noi', tay='xuoi'))],
    noi=[(0, 'Đừng đụng mặt trước khẩu trang!', dict(o=(.2, .2), n=3)), (2, 'Mặt ngoài đồ bảo hộ lúc nào cũng coi là dơ. Tháo phải có thứ tự.', dict(o=(.72, .19), n=3))]),
  dict(boi='mau:#E3E9F4', chu='Tháo từ món dơ nhất trước, khẩu trang sau cùng', rchu=.9, duoi=bonthao, nhan=[('găng', .125, .9), ('kính, tấm che mặt', .375, .9), ('áo choàng', .625, .9), ('khẩu trang', .875, .9)]),
  dict(boi='mau:#F2D3D8', chu='Bên trong chiếc găng vừa lột', rchu=.95, nv=[('vk', .32, .7, .8, dict(mat='soc', mieng='o')), ('vk', .7, .74, .66, dict(mat='xiet', mieng='meo', mau='#E3A94F'))], noi=[(0, 'Ủa, sao tự nhiên lộn ngược vô trong vậy?', dict(o=(.5, .29), n=2))]),
  dict(boi='pk1', nv=[('men', .27, .7, .8, dict(mat='lolang', mieng='noi', tay='gio2')), ('nga', .78, .72, .76, dict(mat='nham', mieng='noi', tay='chong'))], noi=[(0, 'Rửa tay xong rồi, giờ ai bấm thang máy giùm tui?', dict(o=(.3, .2), n=3)), (1, 'Trời ơi, bấm đại đi ông!', dict(o=(.78, .22), n=2))]),
])
HINH = {}
GIAI = '''
> Coi mặt ngoài của găng, kính, áo và khẩu trang luôn là **dơ**. Tháo món dơ nhất trước, lột cho mặt dơ quay vào trong, và chừa khẩu trang lại sau cùng.
# Thứ tự tháo
1) **Găng**: nắm mặt ngoài găng này kéo ra, cầm trong tay còn mang găng. Luồn ngón tay trần vào **bên trong** cổ găng kia, lột ngược ra.
2) **Kính, tấm che mặt**: cầm ở gọng hoặc dây đeo phía sau tai.
3) **Áo choàng**: cởi dây, kéo ra khỏi vai, cuộn mặt ngoài vào trong.
4) **Khẩu trang**: chỉ cầm dây, không chạm mặt trước.
5) **Rửa tay ngay** sau khi tháo hết. Lỡ dính dơ ở bước nào thì rửa tay ở bước đó luôn[1].
# Vì sao phải như vậy?
|Hay bị hỏi|Lý do|
|Sao găng đi trước?|Găng chạm máu, nước bọt nhiều nhất. Giữ găng lại là đem chất dơ lên kính, lên tóc.|
|Sao khẩu trang đi sau cùng?|Nó che mũi miệng trong lúc bạn đang xử lý những món dơ khác.|
|Mang găng rồi sao còn rửa tay?|Găng có thể có lỗ nhỏ không thấy được, và tay dễ dính dơ lúc lột găng.|
# Ba thói quen phải bỏ
- Mang găng mà cầm điện thoại, bút, tay nắm cửa, bàn phím.
- Kéo khẩu trang xuống cằm rồi kéo lên lại.
- Dùng một đôi găng cho hai bệnh nhân, hoặc rửa găng để xài tiếp.
!nn Mặt ngoài là dơ. // Găng, kính, áo, khẩu trang, rồi rửa tay. // Mang găng không thay được rửa tay.
'''
