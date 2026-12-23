from nc import *
from t02 import *
A = ([(1.0, [1]), (1.0, [1, 1.1], 12)], [
  dict(boi='quan', tren=ban8, nv=[('tu', .27, .6, .82, dict(mat='nham', mieng='noi', tay='cam', do='che')), ('men', .76, .6, .9, dict(mat='thuong', mieng='noi', tay='cam', do='trasua'))], noi=[(0, 'Nướu nó đau thì để nó nghỉ. Tui khỏi chải luôn.', dict(o=(.3, .16), n=2)), (1, 'Dạ, nghe cũng có lý…', dict(o=(.78, .17), n=1))]),
  dict(boi=HONG, nv=[('nga', .5, .69, .98, dict(mat='gian', mieng='hela', tay='chingang', lat=False))], noi=[(0, 'Có lý chỗ nào?!', dict(o=(.5, .15), n=1, k='het'))]),
  dict(boi=XANHN, nv=[('men', .5, .69, .98, dict(mat='lolang', mieng='noi', tay='cam2', lat=False))], noi=[(0, 'Thì đau chân mình cũng nghỉ đi bộ mà.', dict(o=(.5, .16), n=2))]),
])
B = ([(1.0, [1, 1.15], 12), (1.15, [1]), (1.0, [1])], [
  dict(duoi=khe(viem=.5, mang=.2, ym=.6, yx=.95, trai=.3), chu='Ngày thứ nhất', nv=[('vk', .52, .5, .72, dict(mat='liec', mieng='noi', tay='chong'))], noi=[(0, 'Ủa, bữa nay không ai quét nhà hả?', dict(o=(.66, .24), n=2))]),
  dict(duoi=khe(viem=.75, mang=.4, ym=.6, yx=.97, trai=.3), chu='Ngày thứ hai', nv=[('vk', .5, .48, .7, dict(mat='cuoi', mieng='noi', tay='chi')), ('vk', .78, .56, .56, dict(mat='nham', mieng='cuoito', mau='#E0B34A'))], noi=[(0, 'Kêu bà con lại đi, nhà trống kìa!', dict(o=(.62, .19), n=2))]),
  dict(duoi=khe(viem=1, mang=.55, ym=.56, yx=.98, trai=.2), chu='Ngày thứ ba', nv=[('bot', .29, .4, .62, dict(mat='cuoi', mieng='cuoito', mau='#E6D27F')), ('vk', .45, .47, .82, dict(mat='cuoi', mieng='hela', tay='len')), ('vk', .61, .5, .6, dict(mat='nham', mieng='cuoito', mau='#E0B34A', tay='len')), ('nuou', .84, .74, .98, dict(mat='xiet', mieng='hela', mau='#DD6F78'))],
    noi=[(1, 'Mở tiệc luôn, khỏi lo ai quét!', dict(o=(.52, .15), n=1)), (3, 'Trời ơi, cứu tui!', dict(o=(.84, .33), n=1))]),
  dict(duoi=nhatam, tren=bon, nv=[('tu', .28, .66, .84, dict(mat='soc', mieng='noi', tay='cam', do='bchaimau', them=('botkem:#EE8F98', 'mohoi'), lat=False)), ('nga', .77, .62, .9, dict(mat='lim', mieng='noi', tay='chong'))], noi=[(0, 'Nghỉ ba bữa mà máu ra nhiều hơn là sao?!', dict(o=(.32, .15), n=2)), (1, 'Con biết mà. Đi gặp cô Tủy thôi cô ơi.', dict(o=(.77, .15), n=2))]),
])
C_ = ([(1.05, [1]), (1.05, [1, 1.15], 12), (1.0, [1.15, 1], 12)], [
  dict(boi='pk3', nv=[('tuy', .26, .67, .92, dict(mat='thuong', mieng='noi', tay='cam', do='bchai')), ('tu', .76, .68, .8, dict(mat='to', mieng='noi', tay='cam2'))], noi=[(0, 'Chân đau thì nghỉ. Nướu viêm là do mảng bám, phải quét nó đi.', dict(o=(.31, .16), n=2)), (1, 'Vậy chảy máu cũng cứ chải hả cô?', dict(o=(.79, .17), n=2))]),
  dict(boi=LAN, nv=[('tuy', .5, .7, .96, dict(mat='cuoi', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Dạ. Chải nhẹ, nghiêng lông bàn chải vô bờ nướu.', dict(o=(.5, .17), n=3))]),
  dict(duoi=khe(viem=.6, mang=.12, ym=.64, yx=.98, trai=.22), nv=[('bchai', .34, .5, .92, dict(mat='gian', mieng='cuoito', ngh=-18)), ('vk', .72, .44, .66, dict(mat='soc', mieng='noi', tay='len', ngh=24)), ('vk', .88, .62, .5, dict(mat='xiet', mieng='hela', mau='#E0B34A', ngh=-30))], noi=[(1, 'Ê, tiệc chưa xong mà!', dict(o=(.7, .17), n=1))]),
  dict(duoi=nhatam, chu='Mười ngày sau', tren=bon, nv=[('tu', .5, .66, .86, dict(mat='cuoi', mieng='cuoito', tay='cam', do='bchai', them=('botkem',), lat=False))], noi=[(0, 'Bọt trắng tinh luôn nè!', dict(o=(.62, .2), n=1))]),
  dict(boi=TIMN, nv=[('be', .5, .72, .94, dict(mat='nham', mieng='noi', tay='cam', do='dongho', lat=False))], noi=[(0, 'Con canh giờ rồi. Chải hai phút, soi gương mười phút.', dict(o=(.5, .18), n=3))]),
])
