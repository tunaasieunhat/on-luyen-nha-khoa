# 7. Đặt đê cao su
from m import *
SO, NHAN, HOI, PHU, VAT = 7, '7 · Ở trường', ['Lần đầu', '*đặt đê cao su*'], 'Sao kẹp cứ bật ra hoài?', 'kepde'
MAU = dat_(SO); VATS = 1.9; VATY = 100
def bay_(o, x, y, s=1): return G(f'translate({o.X(x):.0f},{o.Y(y):.0f}) rotate(28) scale({s})', do_ve('kepde', 5)) + ''.join(P(f'M{o.X(x)-60-i*26:.0f},{o.Y(y)+34+i*20:.0f} q-22,12 -46,10', K0, '#8296A6', 6) for i in range(3))
def bondiem(o, x, y, tot=True, s=1):
    X, Y = o.X(x), o.Y(y); k = P('M-104,-36 C-124,-140 124,-140 104,-36', K0, INK, 22) + P('M-104,-36 C-124,-140 124,-140 104,-36', K0, '#C8D3E0', 13); ym = 26 if tot else -34
    r = P(RANG, '#fff', INK, 7) + G(f'translate(0,{ym-8})', k + P('M-116,-44 L-92,-44 L-66,2 L-104,8 Z M116,-44 L92,-44 L66,2 L104,8 Z', '#C8D3E0', INK, 6)) + P('M-200,84 Q-110,54 -76,62 M200,84 Q110,54 76,62', K0, INK, 7)
    return G(f'translate({X:.0f},{Y:.0f}) scale({s})', r)
A = ([(1.0, [1]), (1.0, [1.1, 1], 12)], [
  dict(boi='lab', tren=lambda o: banlab(o, .88, (('rang', .52),)), nv=[('men', .23, .6, .88, dict(mat='cuoi', mieng='cuoito', tay='cam', do='kepde')), ('nga', .78, .61, .85, dict(mat='liec', mieng='noi', tay='suynghi'))],
    noi=[(0, 'Bung cái kẹp ra, tròng vô răng là xong.', dict(o=(.27, .18), n=2)), (1, 'Ông cột chỉ an toàn vô kẹp chưa đó?', dict(o=(.76, .18), n=2))]),
  dict(boi=TIA, tren=lambda o: bay_(o, .66, .52, 1.3), nv=[('men', .27, .74, .86, dict(mat='soc', mieng='o', tay='dang', lat=False))], sfx=[('Tách!', .34, .15, 66, D0, -6)]),
  dict(boi=HONG, nv=[('nga', .5, .67, 1.0, dict(mat='gian', mieng='hela', tay='omdau', lat=False))], noi=[(0, 'Xém chút nữa trúng con mắt tui rồi!')]),
])
B = ([(1.0, [1]), (1.15, [1]), (1.05, [1.15, 1], 12)], [
  dict(boi='lab', tren=lambda o: banlab(o, .9), nv=[('men', .23, .64, .82, dict(mat='lolang', mieng='noi', tay='cam', do='kepde')), ('tuy', .77, .62, .84, dict(mat='thuong', mieng='noi', tay='chong'))],
    noi=[(0, 'Em kẹp chặt lắm mà nó vẫn bật ra cô ơi.', dict(o=(.27, .18), n=2)), (1, 'Tại nó mới chạm răng có hai điểm. Phải đủ bốn điểm lận.', dict(o=(.73, .18), n=2))]),
  dict(boi='mau:#E3E9F4', duoi=lambda o: bondiem(o, .26, .6, False, .92) + bondiem(o, .74, .6, True, .92), nhan=[('nằm trên chỗ phình: dễ bật', .26, .93), ('ôm dưới chỗ phình: chắc', .74, .93)]),
  dict(boi='pk3', nv=[('men', .24, .71, .78, dict(mat='cuoi', mieng='noi', tay='xuoi')), ('tuy', .77, .7, .8, dict(mat='to', mieng='noi', tay='chixuong'))], noi=[(0, 'Được rồi cô! Chắc như đóng đinh.', dict(o=(.25, .21), n=3)), (1, 'Ừ, mà em che luôn mũi bạn rồi kìa.', dict(o=(.74, .21), n=3))]),
  dict(boi=XANHN, nv=[('nga', .5, .66, .95, dict(mat='gian', mieng=''))], tren=lambda o: de_(o, .5, .63, 1.0), noi=[(0, 'Ưm! Ưm ưm!', dict(o=(.5, .15), n=1))]),
])
HINH = {}
GIAI = '''
> Kẹp giữ được là nhờ bốn mũi kẹp chạm răng **bên dưới đường vòng lớn nhất**, tức chỗ thân răng phình ra nhất. Nằm trên chỗ phình hoặc chỉ chạm hai, ba điểm thì lực đàn hồi sẽ đẩy kẹp bật lên.
# Bốn lý do kẹp bật ra
|Lý do|Cách sửa|
|Kẹp quá lớn, quá nhỏ|Thử trước, chọn cái chạm đủ bốn điểm|
|Đặt chưa xuống tới cổ răng|Đưa mũi phía trong xuống trước, rồi mới tới phía ngoài|
|Thân răng còn ngắn|Dùng kẹp có mũi chúc xuống nướu|
|Răng bể lớn|Trám dựng thành tạm trước khi đặt đê|
# Đặt đê trong sáu bước
1) Hỏi **dị ứng latex** và hỏi có nghẹt mũi không. Cần thì dùng đê không latex.
2) Chọn kẹp, **cột chỉ nha khoa** vào kẹp để kéo ra được nếu rơi xuống họng.
3) Thử kẹp trên răng, ấn nhẹ hai bên xem có nhúc nhích không.
4) Đục lỗ, tròng đê qua kẹp, căng khung.
5) Dùng chỉ nha khoa đưa mép đê qua điểm tiếp xúc, nhét mép đê vào khe nướu.
6) **Mép trên của đê nằm dưới lỗ mũi**. Hỏi lại: “Thở được không?”
!noi nga:gian:noi | Hồi nãy ông quên bước sáu đó!
!sai Đặt đê làm bệnh nhân khó chịu hơn. => Nhiều người thấy dễ chịu hơn vì khỏi nuốt nước, khỏi sợ dụng cụ rơi vào họng. Nói trước cho họ biết là được.
!nn Bốn điểm, dưới chỗ phình. // Luôn cột chỉ vào kẹp. // Đê không được che mũi.
'''
