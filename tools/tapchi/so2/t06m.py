# Câu 6, truyện
from chung import *
from t06 import *
def bodem(o):  # bờ miếng trám cắt dọc, có khe
    return R(o.X(.68), o.y - 9, o.w * .5, o.h + 18, 0, '#8FB9E6', INK, 6) + R(o.x - 9, o.Y(.74), o.w * .56, o.h, 0, '#D9BE7A', INK, 6) + P(f'M{o.X(.56)-14},{o.Y(.74)} H{o.X(.68)} V{o.y+o.h+9} H{o.X(.56)-6} l12,{-o.h*.12} l-14,{-o.h*.1} Z', '#2B2333', INK, 5)
A = ([(1.0, [1]), (1.0, [1, 1.12], 12)], [
  dict(boi='mau:#5B6399', chu='Nửa đêm, ở bờ miếng trám', duoi=bodem, nv=[('vl', .44, .56, .98, dict(mat='liec', mieng='noi', tay='chi', nhan='vi lậu')), ('vk', .22, .62, .72, dict(mat='lap', mieng='cuoito', tay='xuong')), ('vk', .08, .63, .62, dict(mat='cuoi', mieng='cuoi'))],
    nhan=[('miếng trám', .85, .2), ('răng', .2, .9), ('khe hở', .8, .66, .62, .79)], noi=[(0, 'Có khe rồi nè. Vô lẹ đi mấy đứa!', dict(o=(.42, .2), n=2)), (1, 'Dạ, đại ca!', dict(o=(.18, .36), n=1))]),
  dict(boi='mau:#EBD9A8', duoi=lambda o: KHE(o, .8, .36), nv=[('vl', .62, .56, .8, dict(mat='cuoi', mieng='noi', tay='chong')), ('vk', .24, .74, .62, dict(mat='cuoi', mieng='cuoito', tay='len'))], noi=[(0, 'Khe rộng mấy micromet lận, đi thoải mái!', dict(o=(.42, .17), n=2))]),
  dict(boi='pk3', chu='Sáng hôm sau', vtchu='tr', nv=[('men', .27, .66, .86, dict(mat='gian', mieng='noi', tay='cam', do='guong', gang=True)), ('nga', .78, .68, .84, dict(mat='to', mieng='o', tay='suynghi'))], noi=[(0, 'Bờ miếng trám này đen thui bà ơi.', dict(o=(.34, .23), n=2))]),
])
B = ([(1.0, [1]), (1.05, [1.12, 1], 12), (1.05, [1])], [
  dict(boi='mau:#F3D6CF', nv=[('men', .5, .68, .8, dict(mat='gian', mieng='noi', tay=((-104, 246), (140, 150)), gang=True, lat=True)), ('vl', .19, .66, .9, dict(mat='lolang', mieng='meo', tay='len')), ('nga', .84, .69, .78, dict(mat='cuoi', mieng='cuoito', tay='nhun'))], sfx=[('Tóm!', .1, .14, 56, '#C8402F', -6)],
    noi=[(1, 'Bắt được tui rồi, mà còn thằng em tui thì sao?', dict(o=(.35, .17), n=2)), (0, 'Em nào?', dict(o=(.63, .24), n=1))]),
  dict(boi='mau:#EFC08E', chu='Trong lớp lai, chỗ không có khe nào', rchu=.9, duoi=lambda o: MI(o, 6) + R(o.x - 9, o.Y(.84), o.w + 18, o.h, 0, '#F4C95D', INK, 6), nv=[('sl', .32, .64, .84, dict(mat='liec', tay='day', nhan='siêu lậu')), ('cola', .8, .6, .78, dict(mat='to', mieng='noi', h=116))],
    noi=[(1, 'Ủa, ai mới chạy ngang vậy ta?', dict(o=(.7, .28), n=2)), (0, 'Suỵt…', dict(o=(.2, .34), n=1))]),
  dict(boi='mau:#EFC08E', duoi=lambda o: MI(o, 5), nv=[('vk', .3, .7, .84, dict(mat='xiet', mieng='nghien')), ('sl', .78, .68, .72, dict(mat='lim', tay='chong'))], noi=[(0, 'Ui da, kẹt rồi!', dict(o=(.25, .17), n=1)), (1, 'Lỗ nhỏ xíu hà. Chỉ nước với ion qua được thôi.', dict(o=(.66, .24), n=3))]),
  dict(boi='mau:#D9B08C', chu='Mấy năm sau', nv=[('giot', .16, .62, .7, dict(mat='nham', mieng='cuoi')), ('cola', .4, .64, .9, dict(mat='nham', mieng='noi', h=130, mau='#CDB48A', ngh=-10)), ('cola', .76, .68, .9, dict(mat='chong', mieng='noi', h=116, mau='#CDB48A', ngh=14))],
    noi=[(1, 'Ngâm nước riết, lưng tui mục hết trơn.', dict(o=(.42, .19), n=2)), (2, 'Tui đứt mấy khúc rồi đây nè.', dict(o=(.78, .22), n=2))]),
])
C_ = ([(1.08, [1]), (1.0, [1.2, 1], 12), (1.05, [1])], [
  dict(boi='lop', nv=[('vl', .5, .34, .56, dict(mat='nham', mieng='mim', nhan='vi lậu')), ('sl', .76, .35, .62, dict(mat='lim', nhan='siêu lậu')), ('tuy', .2, .69, .82, dict(mat='thuong', mieng='noi', tay='chingang'))], noi=[(2, 'Vi lậu đi qua khe hở. Siêu lậu nằm trong lớp lai, không cần khe.', dict(o=(.66, .81), n=2))]),
  dict(boi='pk1', nv=[('nga', .24, .71, .78, dict(mat='thuong', mieng='noi', tay='suynghi')), ('tuy', .76, .7, .8, dict(mat='nham', mieng='noi', tay='xuoi'))], noi=[(0, 'Vậy thằng em có làm răng ê không cô?', dict(o=(.26, .2), n=3)), (1, 'Chưa chắc đâu. Ê thì cứ tìm khe hở trước.', dict(o=(.74, .2), n=3))]),
  dict(boi='mau:#CFE3E6', nv=[('men', .5, .72, .9, dict(mat='cuoi', mieng='cuoito', tay='chi', lat=False))], noi=[(0, 'Em nhớ rồi: vi là vi khuẩn, siêu là siêu nhỏ!')]),
  dict(boi='dem', nv=[('men', .24, .69, .84, dict(mat='gian', mieng='noi', tay='cam', do='guong')), ('nga', .74, .7, .82, dict(mat='lim', mieng='noi', tay='chong'))], noi=[(0, 'Đêm nay tui ngồi canh thằng em.', dict(o=(.25, .19), n=2)), (1, 'Canh bằng mắt hả? Phải soi kính hiển vi điện tử lận ông ơi.', dict(o=(.68, .2), n=3))]),
])
