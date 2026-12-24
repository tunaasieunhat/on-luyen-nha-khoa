from ic import *
from t03 import *
def cui(o, x, y, z=1): return G(f'translate({o.X(x):.0f},{o.Y(y):.0f}) scale({z})', P('M-46,20 L-34,-60 C-20,-68 20,-68 34,-60 L46,20 Z', '#F3E2B8', INK, 7))
A = ([(1.0, [1]), (1.0, [1.15, 1], 12)], [
  dict(boi='pk2', nv=[('men', .26, .65, .88, dict(mat='thuong', mieng='noi', tay='gio', do='mauham')), ('bay', .77, .65, .88, dict(mat='soc', mieng='noi', tay='omma'))], noi=[(0, 'Làm cầu thì mài răng 5 với răng 7 làm trụ nghen chú.', dict(o=(.3, .15), n=2)), (1, 'Hai đứa nó có làm gì nên tội đâu!', dict(o=(.78, .15), n=2))]),
  dict(duoi=ham(.6), nv=[('rang', .26, .62, .76, dict(mat='to', mieng='noi', nhan='răng 7')), ('rang', .77, .62, .76, dict(mat='soc', mieng='nghien', nhan='răng 5'))], noi=[(0, 'Ủa, sao nhắc tên tụi tui?', dict(o=(.42, .17), n=2))]),
  dict(duoi=ham(.72), nv=[('rang', .5, .6, 1.0, dict(mat='gian', mieng='noi', tay='chong', ngh=-3))], noi=[(0, 'Tui còn nguyên nghen! Trám cũng chưa từng trám!', dict(o=(.5, .16), n=2))]),
])
B = ([(1.05, [1]), (1.05, [1]), (1.05, [1, 1.1], 12)], [
  dict(boi=LAMN, nv=[('mk', .25, .56, .92, dict(mat='nham', mieng='noi', tay='chao')), ('rang', .7, .6, .98, dict(mat='soc', mieng='noi', tay='om', them=('mohoi',)))], noi=[(0, 'Xin phép cởi áo khoác của anh chút nghen.', dict(o=(.27, .15), n=2)), (1, 'Áo này là men răng. Cởi ra là hết mặc lại đó!', dict(o=(.73, .15), n=2))]),
  dict(duoi=lambda o: ham(.72)(o) + cui(o, .355, .72, .9) + cui(o, .645, .72, .9), chu='Gắn cầu ba đơn vị', nv=[('cau', .5, .62, 1.16, dict(mat='cuoi', mieng='cuoito', ngh=0))], noi=[(0, 'Lên vai đi! Ba đứa mình thành một khối.', dict(o=(.6, .16), n=1))]),
  dict(duoi=ham(.7), nv=[('rang', .5, .59, .86, dict(mat='xiet', mieng='nghien', them=('mohoi',), nhan='răng trụ', ngh=3))], noi=[(0, 'Phần tui tui nhai, phần người mất tui cũng nhai giùm!', dict(o=(.5, .16), n=2))]),
  dict(duoi=lambda o: ham(.78)(o) + P(f'M{o.x-9},{o.y-9} H{o.x+o.w+9} V{o.Y(.2):.0f} C{o.X(.78):.0f},{o.Y(.3):.0f} {o.X(.7):.0f},{o.Y(.42):.0f} {o.X(.5):.0f},{o.Y(.42):.0f} C{o.X(.3):.0f},{o.Y(.42):.0f} {o.X(.22):.0f},{o.Y(.3):.0f} {o.x-9},{o.Y(.2):.0f} Z', '#FFF6DF', INK, 6) + T('gầm cầu', o.X(.5), o.Y(.13), 34), nv=[('vk', .24, .68, .7, dict(mat='nham', mieng='cuoito')), ('vk', .74, .68, .78, dict(mat='cuoi', mieng='noi', tay='chong', mau='#E0B34A'))], noi=[(1, 'Dưới này mát rượi, không ai quét!', dict(o=(.46, .34), n=2))]),
])
C_ = ([(1.05, [1]), (1.0, [1, 1.1], 12), (1.05, [1])], [
  dict(boi='pk3', nv=[('nga', .24, .67, .88, dict(mat='lolang', mieng='noi', tay='xuoi')), ('tuy', .73, .66, .9, dict(mat='thuong', mieng='noi', tay='chong'))], noi=[(0, 'Vậy là uổng hả cô?', dict(o=(.22, .15), n=1)), (1, 'Răng kế còn nguyên thì uổng. Răng kế đã trám lớn, đằng nào cũng phải bọc, thì cầu răng lại hợp.', dict(o=(.68, .17), n=3))]),
  dict(boi=KEM, nv=[('nga', .5, .7, .96, dict(mat='cuoi', mieng='noi', tay='gio', do='mauham', lat=False))], noi=[(0, 'Còn có cầu dán, chỉ mài chút xíu men, hợp với răng cửa.', dict(o=(.5, .16), n=2))]),
  dict(boi='pk1', nv=[('men', .3, .7, .84, dict(mat='to', mieng='noi', tay='xuoi')), ('tuy', .76, .69, .84, dict(mat='cuoi', mieng='noi', tay='chi'))], noi=[(0, 'Gầm cầu ai quét cô?', dict(o=(.27, .16), n=2)), (1, 'Chủ nhà quét. Luồn chỉ mỗi tối!', dict(o=(.76, .16), n=2))]),
  dict(boi='quan', tren=ban8, nv=[('bay', .3, .62, .88, dict(mat='nham', mieng='noi', tay='cam', do='trada')), ('be', .79, .66, .82, dict(mat='cuoi', mieng='cuoito', tay='gio'))], noi=[(0, 'Cầu khỉ quê tui còn có người coi, huống chi cầu răng!', dict(o=(.32, .15), n=2)), (1, 'Con đứng gác, thu tiền qua cầu nghen!', dict(o=(.79, .17), n=2))]),
])
