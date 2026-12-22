# 17. Nhổ răng
from m import *
SO, NHAN, HOI, PHU, VAT = 17, '17 · Đi lâm sàng', ['Lần đầu', '*nhổ răng*'], 'Sao kéo hoài mà nó không ra?', 'kemnho'
MAU = dat_(SO); VATS = 1.65; VATY = 24
def oxuong(X, Y, s=1, ngh=0, no=0, kem=True, ra=0):
    """răng hàm trên trong ổ xương (xương ở trên, thân răng quay xuống), lung lay"""
    r = P(f'M-190,-6 C-150,-22 {-104-no},-20 {-74-no},-4 C{-78-no},40 -58,90 -46,130 C-38,160 38,160 46,130 C58,90 {78+no},40 {74+no},-4 C{104+no},-20 150,-22 190,-6 V176 H-190 Z', '#F1DFB2', INK, 6) + ''.join(C(a, b, 5, '#D9BE7A', K0, 0) for a, b in ((-150, 40), (-120, 90), (-160, 120), (-96, 140), (150, 40), (118, 96), (160, 130), (98, 146)))
    r += P(f'M-190,-6 C-150,-22 {-104-no},-20 {-74-no},-4 L{-80-no},-26 C-120,-44 -160,-40 -190,-30 Z M190,-6 C150,-22 {104+no},-20 {74+no},-4 L{80+no},-26 C120,-44 160,-40 190,-30 Z', '#F2A3AC', INK, 5)
    r += G(f'translate(0,{-ra}) rotate({ngh} 0 120)', P('M-66,-40 C-72,-110 -40,-122 0,-106 C40,-122 72,-110 66,-40 C66,20 40,90 28,122 C18,140 -18,140 -28,122 C-40,90 -66,20 -66,-40 Z', '#FFFDF6', INK, 6) + P('M-64,-24 C-30,-10 30,-10 64,-24', K0, '#C99B5B', 5) + (P('M-74,-150 C-96,-100 -84,-60 -62,-30 M74,-150 C96,-100 84,-60 62,-30', K0, INK, 20) + P('M-74,-150 C-96,-100 -84,-60 -62,-30 M74,-150 C96,-100 84,-60 62,-30', K0, '#C8D3E0', 12) if kem else ''))
    return G(f'translate({X:.0f},{Y:.0f}) scale({s},{-s})', r)
def balay(o):
    s = .74; y = o.Y(.36); return oxuong(o.X(.18), y, s, -9, 6) + oxuong(o.X(.5), y, s, 9, 14) + oxuong(o.X(.82), y, s, 0, 22, ra=52) + mui(o.X(.18) + 50, o.Y(.75), -100, 0, '#5FB79C', 10) + mui(o.X(.5) - 50, o.Y(.75), 100, 0, '#5FB79C', 10) + mui(o.X(.935), o.Y(.5), 0, 84, '#5FB79C', 10)
A = ([(1.0, [1]), (1.0, [1, 1.1], 12)], [
  dict(boi='pk2', nv=[('men', .22, .6, .88, dict(mat='gian', mieng='noi', tay='cam', do='kemnho', gang=True)), ('bay', .77, .63, .88, dict(mat='lolang', mieng='noi'))],
    noi=[(0, 'Con nhổ răng khôn hàm trên cho chú nha.', dict(o=(.27, .18), n=2)), (1, 'Nhẹ nhẹ tay nghen con.', dict(o=(.76, .22), n=1))]),
  dict(boi=TIA, nv=[('men', .5, .68, 1.02, dict(mat='gian', mieng='nghien', tay=((30, 176), (62, 150)), do='kemnho', gang=True, lat=False, them=('mohoi',)))], sfx=[('Hự! Hự!', .5, .13, 60, V0, -5)]),
  dict(boi='mau:#F6E1DE', chu='Dưới nướu', nv=[('rang', .36, .7, .84, dict(mat='nham', mieng='noi')), ('lx', .74, .6, .8, dict(mat='gian', mieng='nghien')), ('lx', .92, .66, .7, dict(mat='gian', mieng='mim'))], noi=[(0, 'Kéo kiểu đó tới tối tui cũng hổng ra đâu!', dict(o=(.45, .27), n=2))]),
])
B = ([(1.0, [1]), (1.2, [1]), (1.05, [1, 1.05], 12)], [
  dict(boi='pk1', nv=[('tuy', .23, .67, .84, dict(mat='thuong', mieng='noi', tay='chong')), ('men', .77, .69, .82, dict(mat='chong', mieng='noi', tay='cam', do='kemnho', gang=True))],
    noi=[(0, 'Em đang kéo co với nó hả? Răng đâu phải cây đinh mà kéo ra.', dict(o=(.31, .19), n=2)), (1, 'Vậy phải làm sao cô?', dict(o=(.78, .21), n=1))]),
  dict(boi='mau:#E3E9F4', duoi=balay, nhan=[('1. đưa ra phía ngoài', .18, .93), ('2. đưa vào phía trong', .5, .93), ('3. ổ rộng ra, răng ra theo', .82, .93)]),
  dict(boi='pk2', nv=[('men', .26, .71, .8, dict(mat='cuoi', mieng='cuoito', tay='cam', do='rangnho', gang=True)), ('bay', .77, .72, .78, dict(mat='to', mieng='noi'))], noi=[(0, 'Ra rồi chú ơi! Nhẹ hều luôn.', dict(o=(.28, .2), n=2)), (1, 'Ủa, xong rồi hả?', dict(o=(.78, .22), n=2))]),
  dict(boi=XANHN, chu='Đang cắn gòn cầm máu', rchu=.95, nv=[('bay', .27, .72, .78, dict(mat='cuoi', mieng='mim', tay='chi')), ('nga', .78, .73, .76, dict(mat='cuoi', mieng='noi', tay='xuoi'))], noi=[(0, 'Ưm ưm ưm!', dict(o=(.24, .29), n=1)), (1, 'Chú xin cái răng về làm kỷ niệm đó.', dict(o=(.72, .3), n=3))]),
])
HINH = {}
GIAI = '''
> Răng được giữ trong ổ xương nhờ **dây chằng nha chu**. Muốn răng ra, phải làm **ổ xương nở ra** và làm đứt dây chằng từ từ. Kéo thẳng một mạch thì chỉ dồn lực vào chỗ khó nhất, dễ gãy chân răng.
# Lực nào làm răng ra?
1) **Tách nướu** quanh cổ răng cho dụng cụ vào sát chân răng.
2) **Cây nạy**: chêm vào khe giữa răng và xương, xoay nhẹ, giữ vài giây cho xương nở.
3) **Kềm**: ôm **chân răng**, ấn sát về phía chóp. Ôm thân răng là dễ gãy.
4) **Lung lay chậm**: đưa ra ngoài, giữ, rồi vào trong, giữ. Biên độ rộng dần.
5) Răng một chân tròn thì **xoay** được. Răng nhiều chân thì đừng xoay.
6) Thấy lỏng hẳn mới đưa ra khỏi ổ. Tay kia luôn đỡ xương hàm và cảm nhận xương nở.
Răng hàm trên thường ra phía ngoài dễ hơn, vì **bản xương ngoài mỏng hơn**.
# Nhổ xong phải làm gì?
- Kiểm tra răng **đủ chân**, coi ổ răng còn mảnh vỡ hay mô viêm không.
- Bóp nhẹ hai bên ổ răng, cho cắn gòn chặt khoảng 30 phút.
|Dặn bệnh nhân|Vì sao|
|Không súc miệng mạnh, không khạc, không dùng ống hút trong 24 giờ|Giữ **cục máu đông**. Mất nó là dễ bị ổ răng khô, đau nhức sau 2–4 ngày|
|Không hút thuốc|Khói làm chậm lành và dễ khô ổ răng|
|Quay lại nếu chảy máu hoài, sưng tăng dần, sốt, khó nuốt|Dấu hiệu biến chứng|
!sai Nhổ xong ngậm nước muối liền cho sạch. => Ngày đầu để yên cho máu đông. Từ ngày thứ hai mới súc nhẹ.
!nn Làm nở ổ, đừng kéo. // Kềm ôm chân răng, ấn về phía chóp. // Chậm và giữ, đừng giật. // Bảo vệ cục máu đông.
'''
