# Câu 2, truyện: 3 trang liền mạch
from chung import *
from t02 import *
gioi = lambda o: hoi_(o, -.02, .24, .95, 5, 46)
A = ([(1.0, [1]), (1.0, [1.08, 1], 12)], [
  dict(boi='lab', chu='Giờ thực tập dán răng', tren=lambda o: banlab(o, .88, (('rang', .5), ('lo', .58), ('khay', .4))), nv=[('nga', .24, .6, .86, dict(mat='thuong', mieng='noi', tay='cam', do='so')), ('men', .77, .6, .88, dict(mat='cuoi', mieng='cuoito', tay='gio', do='xit', gang=True))],
    noi=[(0, 'Rửa axit xong rồi đó. Giờ mình làm gì tiếp ta?', dict(o=(.27, .17))), (1, 'Để tui thổi cho khô queo, vậy keo mới dính chắc!', dict(o=(.73, .17)))]),
  dict(boi='mau:#F3DDB8', duoi=lambda o: hoi_(o, .62, .52, 1.04, 4, 36), nv=[('men', .36, .62, 1.05, dict(mat='gian', mieng='nghien', tay=((-104, 246), (120, 120)), do='xit', gang=True, lat=False))], sfx=[('Xì… xì… xììì…', .52, .14, 54, '#2F6C96', -4)]),
  dict(boi='mau:#F3D6CF', nv=[('nga', .5, .66, 1.05, dict(mat='liec', mieng='meo', tay='suynghi', lat=False))], noi=[(0, 'Sao tui thấy sai sai á…')]),
])
B = ([(1.05, [1]), (1.05, [1.15, 1], 12), (1.05, [1])], [
  dict(boi='lai', chu='Cùng lúc đó, trên mặt ngà', nv=[('cola', .2, .54, .92, dict(mat='cuoi', mieng='cuoi', h=150)), ('cola', .5, .56, .92, dict(mat='thuong', mieng='noi', h=146)), ('giot', .74, .62, .74, dict(mat='cuoi', mieng='cuoito', tay='chao')), ('cola', .91, .54, .9, dict(mat='nham', mieng='cuoi', h=150))],
    noi=[(1, 'Axit lấy hết khoáng rồi, may mà còn nước đỡ lưng tụi mình.', dict(o=(.38, .19), n=2)), (2, 'Cứ dựa vô tui, khỏi lo!', dict(o=(.8, .19), n=2))]),
  dict(boi='lai', duoi=gioi, nv=[('cola', .27, .62, .9, dict(mat='soc', mieng='hela', h=116, ngh=12, tay='len')), ('giot', .7, .7, .74, dict(mat='xiet', mieng='hela', tay='len', ngh=28))], noi=[(0, 'Nước ơi, đừng có đi mà!', dict(o=(.32, .15), n=1)), (1, 'Gió mạnh quá, tui bay mất!', dict(o=(.72, .33), n=2))]),
  dict(boi='lai', nv=[('cola', .28, .72, .86, dict(mat='chong', mieng='meo', h=150, ngh=-80)), ('cola', .62, .62, .86, dict(mat='nham', mieng='mim', h=140, ngh=-72))], sfx=[('Xẹp…', .74, .16, 62, '#A8682E', 6)], noi=[(0, 'Thôi xong, tui đứng hết nổi rồi.', dict(o=(.3, .25), n=2))]),
  dict(boi='lai', nv=[('moi', .16, .54, .86, dict(mat='gian', mieng='noi', tay='chi', nhan='keo dán')), ('mono', .34, .56, .72, dict(mat='lolang', mieng='mim', nhan='nhựa')), ('cola', .58, .76, .8, dict(mat='nham', mieng='meo', h=150, ngh=-84)), ('cola', .8, .68, .84, dict(mat='chong', mieng='noi', h=140, ngh=-78))],
    noi=[(0, 'Cho tụi tui chui vô với!', dict(o=(.2, .15), n=1)), (3, 'Tụi tui dính chùm hết rồi, còn chỗ đâu mà vô!', dict(o=(.74, .2), n=2))]),
])
C_ = ([(1.05, [1]), (1.0, [1.1, 1], 12), (1.05, [1, 1.15], 12)], [
  dict(boi='lab', tren=lambda o: banlab(o, .89, (('rang', .5), ('lo', .4))), nv=[('tuy', .24, .62, .84, dict(mat='thuong', mieng='noi', tay='chong')), ('men', .77, .63, .84, dict(mat='to', mieng='noi', tay='cam', do='xit', gang=True))],
    noi=[(0, 'Em vừa thổi ngà khô queo đúng không?', dict(o=(.27, .18), n=2)), (1, 'Dạ… sao cô biết hay vậy?', dict(o=(.75, .2), n=2))]),
  dict(boi='mau:#CFE3E6', nv=[('tuy', .5, .68, .92, dict(mat='cuoi', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Sợi collagen cũng như sợi mì vậy đó, hết nước là dính cục.')]),
  dict(boi='mau:#F3DDB8', nv=[('men', .5, .7, .9, dict(mat='lolang', mieng='noi', tay='cam2', lat=False))], noi=[(0, 'Vậy em phải xoi mòn lại từ đầu hả cô?')]),
  dict(boi='lai', chu='Chấm nước lại, chờ nửa phút, rồi thấm cho ẩm bóng', rchu=.98, vtchu='tl', nv=[('cola', .26, .6, .9, dict(mat='lap', mieng='cuoito', h=140, tay='len')), ('giot', .53, .68, .62, dict(mat='cuoi', mieng='cuoito', tay='len')), ('cola', .8, .62, .86, dict(mat='cuoi', mieng='cuoito', h=134, tay='len'))],
    noi=[(0, 'Nước về rồi, đứng dậy đi bây ơi!', dict(o=(.5, .29), n=1))]),
  dict(boi='mau:#EFE0EC', nv=[('men', .24, .7, .8, dict(mat='chong', mieng='noi', tay='omdau')), ('nga', .78, .71, .8, dict(mat='lim', mieng='nhech', tay='chong'))], noi=[(0, 'Hèn chi mì tui nấu bữa nào cũng dính cục.', dict(o=(.29, .19), n=3)), (1, 'Cái đó là tại ông nấu dở.', dict(o=(.76, .2), n=2))]),
])
