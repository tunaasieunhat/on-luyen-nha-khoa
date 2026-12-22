# Câu 7, truyện
from chung import *
from t07 import *
A = ([(1.0, [1]), (1.0, [1, 1.12], 12)], [
  dict(boi='lab', tren=lambda o: banlab(o, .88, (('rang', .56), ('tube', .66))) + nem(o, .46, .885, 4, 130, 22), nv=[('men', .21, .6, .88, dict(mat='cuoi', mieng='cuoito', tay='nhun')), ('nga', .8, .61, .85, dict(mat='lim', mieng='noi', tay='chong'))],
    noi=[(0, 'Lót một lớp, thêm lớp nữa, rồi lớp nữa cho chắc ăn!', dict(o=(.27, .17), n=2)), (1, 'Ông trám răng hay trải nệm vậy?', dict(o=(.77, .18), n=2))]),
  dict(boi='xoang', nv=[('lot', .5, .64, 1.0, dict(mat='cuoi', mieng='noi', tay='dang', nhan='lớp lót'))], noi=[(0, 'Có tui nằm đây là êm, khỏi lo ê.')]),
  dict(boi='xoang', nv=[('lot', .5, .74, .96, dict(mat='nham', mieng='cuoi')), ('mono', .27, .47, .66, dict(mat='gian', mieng='noi')), ('mono', .74, .47, .66, dict(mat='lolang', mieng='mim', mau='#FFC145'))], noi=[(1, 'Ông nằm hết chỗ rồi, tụi tui dán vô đâu?', dict(o=(.45, .17), n=2))]),
])
B = ([(1.0, [1]), (1.0, [1.25, 1], 12), (1.15, [1])], [
  dict(boi='ongnga', nv=[('nbn', .32, .72, .82, dict(mat='thuong', mieng='noi', nhan='nguyên bào ngà')), ('ad', .76, .62, .86, dict(mat='nham', mieng='noi', tay='xuong', nhan='sợi Aδ'))], noi=[(0, 'Ngà trên đầu tụi mình còn dày cui, lót chi vậy ta?', dict(o=(.3, .17), n=2)), (1, 'Ai biết. Để yên cho tui ngủ.', dict(o=(.78, .18), n=2))]),
  dict(boi='pk3', nv=[('men', .24, .71, .78, dict(mat='thuong', mieng='noi', tay='cam2')), ('tuy', .77, .7, .8, dict(mat='thuong', mieng='noi', tay='chong'))], noi=[(0, 'Trám răng là phải lót trước đúng không cô?', dict(o=(.26, .2), n=3)), (1, 'Vậy em coi ngà còn dày bao nhiêu chưa?', dict(o=(.74, .2), n=3))]),
  dict(boi='mau:#F3DDB8', nv=[('men', .5, .7, .95, dict(mat='liec', mieng='meo', tay='omdau', them=('mohoi',), lat=False))], noi=[(0, 'Dạ… chưa cô.')]),
  dict(boi='mau:#CFE3E6', duoi=ba_xoang, nv=[('tuy', .115, .7, .84, dict(mat='thuong', mieng='noi', tay='chingang'))], nhan=[('nông: dán kín là đủ', .36, .95), ('vừa: đa số cũng vậy', .615, .95), ('sát tủy: mới cần che', .87, .95)], noi=[(0, 'Phải hỏi ngà còn dày bao nhiêu trước, rồi mới hỏi lót cái gì.', dict(o=(.32, .13), n=2))]),
])
C_ = ([(1.0, [1.05, 1], 12), (1.0, [1]), (1.05, [1])], [
  dict(boi='xoang', chu='Xoang nông và vừa', nv=[('moi', .34, .64, .78, dict(mat='gian', mieng='noi', tay='chong', mau='#FFB36B', nhan='keo dán')), ('lot', .7, .7, .62, dict(mat='nham', mieng='noi'))], noi=[(0, 'Dán kín là êm rồi, để tui lo!', dict(o=(.32, .27), n=2)), (1, 'Vậy tui đi ngủ nghen.', dict(o=(.76, .34), n=2))]),
  dict(boi='tuy', chu='Xoang sát tủy', vtchu='br', duoi=lambda o: R(o.x - 9, o.Y(.51), o.w + 18, o.h * .08, 0, '#F4C95D', INK, 5), nv=[('lot', .76, .41, .54, dict(mat='gian', mieng='noi', tay='len')), ('nbn', .24, .82, .68, dict(mat='lolang', mieng='noi')), ('nbn', .5, .84, .6, dict(mat='cuoi', mieng='cuoito'))], noi=[(1, 'Trần nhà mỏng quá anh ơi!', dict(o=(.25, .17), n=2)), (0, 'Đừng sợ, có tui che rồi.', dict(o=(.76, .16), n=2))]),
  dict(boi='pk1', nv=[('men', .24, .68, .84, dict(mat='lolang', mieng='noi', tay='cam2')), ('tuy', .78, .67, .84, dict(mat='cuoi', mieng='noi', tay='xuoi'))], noi=[(0, 'Vậy đống nệm này em làm gì đây cô?', dict(o=(.26, .19), n=2)), (1, 'Cất vô tủ. Chừng nào cần mới lấy ra.', dict(o=(.75, .19), n=2))]),
  dict(boi='mau:#CFDCEB', duoi=lambda o: nem(o, .36, .98, 3, 420, 34), nv=[('men', .27, .62, .7, dict(mat='nham', mieng='cuoi', ngh=-78, tay='xuoi', lat=False)), ('nga', .83, .69, .8, dict(mat='lim', mieng='noi', tay='khoanh'))], sfx=[('Khò… khò…', .34, .17, 50, '#2F6C96', -5)], noi=[(1, 'Biết ngay mà.', dict(o=(.8, .2), n=1))]),
])
