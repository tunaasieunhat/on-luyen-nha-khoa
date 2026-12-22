# 5. Nhìn qua gương
from m import *
SO, NHAN, HOI, PHU, VAT = 5, '5 · Ở trường', ['Lần đầu', '*nhìn qua gương*'], 'Sao tay cứ đi ngược với ý mình?', 'guong'
MAU = dat_(SO); VATS = 1.55; VATY = 44
def tronguong(o, x=.5, y=.56, s=1):
    X, Y = o.X(x), o.Y(y); return G(f'translate({X:.0f},{Y:.0f}) scale({s})', P('M96,96 L190,190', K0, INK, 40) + P('M96,96 L190,190', K0, '#C8D3E0', 28) + C(0, 0, 138, '#C8D3E0', INK, 8) + C(0, 0, 118, '#D7F1FF', INK, 5) + G('translate(-10,24) scale(.72)', P('M-150,-20 C-160,-100 -70,-116 0,-100 C80,-116 160,-90 150,-10 C158,80 70,108 0,94 C-80,108 -156,80 -150,-20 Z', '#FFFDF6', INK, 8) + P('M-90,-6 C-40,-30 40,-30 90,-6 M0,-60 V60', K0, '#B9803A', 7) + C(-84, 40, 20, '#5B4436', INK, 4)) + P('M70,-88 L20,-20', K0, INK, 17) + P('M70,-88 L20,-20', K0, '#C8D3E0', 9))
def vuongcu(o):
    return R(o.X(.62) - 92, o.Y(.7) - 84, 184, 168, 6, '#fff', INK, 5) + P(f'M{o.X(.62)-46},{o.Y(.7)-40} c60,-26 104,-6 88,40 c-4,40 -70,56 -92,22 c-30,-10 -26,-46 4,-62 Z', K0, '#5E86C9', 7) + P(f'M{o.X(.62)-48},{o.Y(.7)-40} h94 v78 h-94 Z', K0, '#8296A6', 3.4, 'stroke-dasharray="9 8"')
A = ([(1.0, [1]), (1.0, [1.1, 1], 12)], [
  dict(boi='lab', tren=lambda o: banlab(o, .88, (('rang', .5), ('khay', .6))), nv=[('tuy', .23, .59, .86, dict(mat='thuong', mieng='noi', tay='cam', do='guong')), ('men', .77, .6, .88, dict(mat='cuoi', mieng='cuoito', tay='chong'))],
    noi=[(0, 'Bữa nay mài răng hàm trên. Các em chỉ được nhìn qua gương thôi.', dict(o=(.3, .17), n=2)), (1, 'Soi gương thì ngày nào em chẳng soi!', dict(o=(.77, .18), n=2))]),
  dict(boi=LAMN, chu='Trong gương của Men', duoi=lambda o: tronguong(o, .46, .54, .95), noi=[(None, 'Ủa, tui đẩy tới mà sao nó chạy lui?', dict(o=(.7, .2), n=3))]),
  dict(boi=HONG, nv=[('rang', .5, .7, .98, dict(mat='gian', mieng='noi', nguoc=False))], tren=lambda o: C(o.X(.64), o.Y(.62), 15, '#5B4436', INK, 4), noi=[(0, 'Ê ê, lỗ sâu ở bên này mà!')]),
])
B = ([(1.0, [1.1, 1], 12), (1.05, [1]), (1.05, [1, 1.05], 12)], [
  dict(boi='mau:#F2D3D8', chu='Trong đầu Men', nv=[('c', .5, .62, .92, dict(mat='chong', mieng='noi', tay='xuong', mau='#C9A2D9'))], noi=[(0, 'Mắt kêu tới, tay thấy lui. Tui nghe ai bây giờ?', dict(o=(.62, .24), n=3))]),
  dict(boi=KEM, nv=[('nga', .5, .7, .9, dict(mat='thuong', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Gương chỉ đảo có một chiều hà. Nên não mới rối.')]),
  dict(boi='lab', tren=lambda o: banlab(o, .9), nv=[('men', .23, .63, .82, dict(mat='lolang', mieng='noi', tay='cam2')), ('tuy', .77, .62, .84, dict(mat='cuoi', mieng='noi', tay='xuoi'))],
    noi=[(0, 'Có mẹo gì cho lẹ quen không cô?', dict(o=(.25, .18), n=2)), (1, 'Mẹo là tập. Mỗi ngày ngồi vẽ hình qua gương mười phút.', dict(o=(.73, .18), n=2))]),
  dict(boi='dem', chu='Tối đó, ở nhà', duoi=lambda o: vuongcu(o), nv=[('men', .25, .72, .76, dict(mat='chong', mieng='meo', tay='omdau', lat=False))], noi=[(0, 'Vẽ hình vuông mà sao ra củ hành vậy trời?', dict(o=(.36, .24), n=2))]),
  dict(boi=XANHN, chu='Hai tuần sau', nv=[('men', .25, .72, .78, dict(mat='cuoi', mieng='cuoito', tay='chong')), ('nga', .77, .73, .76, dict(mat='lim', mieng='noi', tay='xuoi'))], noi=[(0, 'Tui tự cắt tóc qua gương luôn nè!', dict(o=(.27, .3), n=3)), (1, 'Hèn chi bên cao bên thấp.', dict(o=(.77, .3), n=3))]),
])
def h_guong():
    s = R(0, 0, 1000, 330, 0, '#fff', K0, 0)
    s += G('translate(330,92) scale(.74)', G('scale(1,-1)', P(RANG, '#fff', INK, 7))) + P('M220,262 L440,196', K0, INK, 20) + P('M220,262 L440,196', K0, '#A9D4FF', 12) + L('gương', 460, 206, 24, dam=800) + L('răng hàm trên', 412, 70, 23, dam=700)
    s += mui(212, 212, -20, -66, '#C8402F', 9) + L('vuông góc', 166, 140, 22, 'end', '#C8402F', 800) + L('với gương:', 166, 168, 22, 'end', '#C8402F', 800) + L('bị đảo', 166, 196, 22, 'end', '#C8402F', 800)
    s += mui(270, 294, 92, -27, '#2F7D5C', 9) + L('song song với gương: giữ nguyên', 386, 296, 22, 'start', '#2F7D5C', 800)
    for i, (t, u, m) in enumerate((('Mắt thấy', 'mũi khoan đi lui', '#1F4FA8'), ('Tay làm', 'đẩy mũi khoan tới', '#B4561B'))):
        y = 60 + i * 92; s += R(640, y - 34, 330, 76, 16, ('#D6E4F5', '#F7D9C4')[i], INK, 4) + L(t, 662, y - 4, 24, dam=800, f=m) + L(u, 662, y + 26, 24, dam=600)
    return 1000, 318, s + mui(805, 104, 0, 18, '#8E9BB0', 7)
HINH = dict(guong=h_guong)
GIAI = '''
> Gương chỉ đảo chiều **vuông góc với mặt gương**. Chiều song song thì giữ nguyên. Mắt báo một đường, tay quen đi một nẻo, nên não phải học lại cách phối hợp.
!hinh guong | Hình 1. Nhìn răng hàm trên qua gương. Chỉ một chiều bị đảo nên tay dễ đi lộn đúng chiều đó. | 34
Làm việc qua gương khó hơn nhìn thẳng rõ rệt, nhưng sinh viên tiến bộ khi tập đều[1]. Một thử nghiệm với 40 sinh viên thấy tập gương tại nhà giúp điểm tạo xoang qua gương tăng lên[2].
# Tập ở nhà mười phút mỗi ngày
1) Dựng gương nhỏ trước mặt, che tờ giấy để **chỉ thấy hình trong gương**.
2) Đi theo đường thẳng, rồi hình vuông, rồi ngôi sao.
# Cây gương trong miệng làm bốn việc
!tu Nhìn gián tiếp: thấy mặt nhai răng trên mà khỏi cong lưng. // Hắt sáng: rọi đèn vào chỗ khuất. // Vén mô: giữ má, lưỡi khỏi mũi khoan. // Che chắn: đỡ mô mềm khi tay lỡ trượt.
**Gương bị mờ?** Nhúng nước ấm hoặc nhờ bệnh nhân thở bằng mũi.
!nn Gương đảo chiều vuông góc với nó. // Tập ngắn mà đều hơn tập dồn. // Gương để nhìn, hắt sáng, vén và che.
'''
