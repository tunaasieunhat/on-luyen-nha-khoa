from rk import *
from t03 import *
SU = 'sung:#E6B48A'
def tiec(o): return ham(.62)(o) + P(f'M{o.X(.02):.0f},{o.Y(.16):.0f} Q{o.X(.25):.0f},{o.Y(.3):.0f} {o.X(.5):.0f},{o.Y(.16):.0f} T{o.X(.98):.0f},{o.Y(.16):.0f}', K0, INK, 4) + ''.join(P(f'M{o.X(.08+i*.105):.0f},{o.Y(.2+.04*math.sin(i*1.5)):.0f} l{o.w*.03:.0f},0 l{-o.w*.015:.0f},{o.h*.09:.0f} Z', (SAN, VANG, BACHA, '#7DA4E0')[i % 4], INK, 4) for i in range(9))
def nuocxa(o): return ham(.6)(o) + P(f'M{o.x-9},{o.Y(.5):.0f} q{o.w*.12:.0f},{-o.h*.1:.0f} {o.w*.25:.0f},0 t{o.w*.25:.0f},0 t{o.w*.25:.0f},0 t{o.w*.27:.0f},0 V{o.Y(.72):.0f} H{o.x-9} Z', '#BFE0F2', '#7FA9C9', 6)
A = ([(1.05, [1]), (1.0, [1.15, 1], 12)], [
  dict(boi='dem', chu='Một giờ sáng, trước ngày thi', rchu=.9, nv=[('men', .42, .62, 1.0, dict(mat='xiet', mieng='hela', tay='omma', them=(SU, 'nhoi'), lat=False))], noi=[(0, 'Trời ơi, sao lựa ngay bữa nay mà đau vậy nè!', dict(o=(.72, .3)))]),
  dict(duoi=ham(.52), nv=[('khon', .5, .62, .92, dict(mat='lolang', mieng='noi', ngh=-3)), ('trum', .7, .44, .78, dict(mat='nham', mieng='cuoi', nhan='lợi trùm', ngh=6))], noi=[(1, 'Tui che cho khỏi lạnh mà.', dict(o=(.62, .14), n=1))]),
  dict(boi=HONG, nv=[('khon', .5, .68, 1.05, dict(mat='gian', mieng='noi', tay='chong', ngh=2))], noi=[(0, 'Che có một nửa hà! Cơm rớt vô quá trời!', dict(o=(.5, .16)))]),
])
B = ([(1.05, [1]), (1.0, [1, 1.05], 12), (1.05, [1])], [
  dict(duoi=tiec, chu='Dưới lợi trùm', nv=[('vk', .2, .6, .92, dict(mat='cuoi', mieng='cuoito', tay='len')), ('vk', .5, .66, .84, dict(mat='nham', mieng='cuoito', tay='dang', mau='#E0B34A')), ('vk', .8, .6, .9, dict(mat='cuoi', mieng='noi', tay='chi', mau='#B58AD6'))],
    noi=[(0, 'Chỗ này bàn chải quét không tới, ở luôn đi anh em!', dict(o=(.32, .3))), (2, 'Có cơm nguội nữa nè!', dict(o=(.79, .32)))]),
  dict(duoi=ham(.72), nv=[('rang', .5, .27, .86, dict(mat='to', mieng='o', nguoc=True, ngh=1)), ('trum', .5, .74, .96, dict(mat='xiet', mieng='hela', them=('khoc',), ngh=-2))], sfx=[('Cụp!', .82, .5, 56, D0, 8)], noi=[(1, 'Cắn trúng tui rồi!', dict(o=(.23, .53), n=2))]),
  dict(boi='tia:#F0A6A0,#F7C9C2', nv=[('trum', .5, .74, 1.12, dict(mat='xiet', mieng='meo', mau='#DB5F63', ngh=2)), ('bc', .2, .48, .8, dict(mat='gian', mieng='noi', tay='chi', nhan='bạch cầu')), ('bc', .82, .5, .74, dict(mat='gian', mieng='cuoito', tay='len'))], noi=[(1, 'Có báo động! Tới liền!', dict(o=(.44, .15), n=1))]),
  dict(boi='pk2', chu='Sáng hôm sau, vừa thi xong', rchu=.9, nv=[('tuy', .17, .66, .84, dict(mat='thuong', mieng='noi', tay='cam', do='guong', gang=True)), ('men', .5, .67, .88, dict(mat='xiet', mieng='mim', tay='omma', them=(SU,), lat=False)), ('nga', .84, .67, .82, dict(mat='lim', mieng='noi', tay='chong'))],
    noi=[(0, 'Em há miệng cô coi.', dict(o=(.2, .25), n=1)), (1, 'Á iệng ông ược ô ơi.', dict(o=(.5, .16), n=1)), (2, 'Nó nói há miệng không được.', dict(o=(.82, .24), n=2))]),
])
C_ = ([(1.05, [1]), (1.0, [1, 1.05], 12), (1.05, [1.2, 1], 12)], [
  dict(boi='pk3', nv=[('tuy', .26, .67, .92, dict(mat='thuong', mieng='noi', tay='cam', do='chich', gang=True, khau=False)), ('men', .76, .69, .88, dict(mat='nham', mieng='o', tay='xuoi', them=(SU,), lat=False))], noi=[(0, 'Cô bơm rửa dưới lợi trùm trước. Đồ ăn với vi khuẩn trôi ra là dịu lại.', dict(o=(.36, .18), n=2))]),
  dict(duoi=nuocxa, nv=[('vk', .24, .5, .8, dict(mat='soc', mieng='hela', tay='len', ngh=-14)), ('vk', .56, .56, .74, dict(mat='xiet', mieng='hela', tay='keo', mau='#E0B34A', ngh=12)), ('vk', .84, .48, .7, dict(mat='soc', mieng='o', tay='len', mau='#B58AD6', ngh=20))], noi=[(0, 'Lụt rồi, chạy lẹ!', dict(o=(.34, .16), n=1))]),
  dict(duoi=ham(.52), nv=[('khon', .4, .62, .92, dict(mat='cuoi', mieng='cuoi', ngh=-2)), ('trum', .62, .46, .7, dict(mat='nham', mieng='cuoi', ngh=6))], noi=[(1, 'Xẹp rồi. Khỏe ghê!', dict(o=(.6, .15), n=1))]),
  dict(boi='pk1', chu='Ba ngày sau', nv=[('men', .27, .68, .86, dict(mat='cuoi', mieng='cuoito', tay='nhun')), ('nga', .76, .69, .84, dict(mat='lim', mieng='noi', tay='khoanh'))], noi=[(0, 'Hết đau rồi. Khỏi nhổ nghen!', dict(o=(.32, .23), n=2)), (1, 'Bệnh nhân nào cũng nói y chang câu này.', dict(o=(.76, .19), n=3))]),
  dict(duoi=ham(.56), nv=[('trum', .5, .58, .94, dict(mat='nham', mieng='cuoi', ngh=-3)), ('vk', .24, .82, .66, dict(mat='liec', mieng='nhech')), ('vk', .74, .83, .62, dict(mat='liec', mieng='cuoi', mau='#E0B34A'))], noi=[(1, 'Tháng sau mở tiệc nữa nghen.', dict(o=(.5, .15), k='thi', n=2))]),
])
