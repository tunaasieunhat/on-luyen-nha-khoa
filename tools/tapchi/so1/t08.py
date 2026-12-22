# 8. Thi chạy trạm
from m import *
SO, NHAN, HOI, PHU, VAT = 8, '8 · Ở trường', ['Lần đầu', '*thi chạy trạm*'], 'Sao học thuộc rồi mà vô trạm quên sạch?', 'dongho'
MAU = dat_(SO); VATS = 2.0; VATY = 60
A = ([(1.0, [1]), (1.0, [1, 1.1], 12)], [
  dict(boi='dem', chu='Đêm trước ngày thi', nv=[('men', .24, .62, .86, dict(mat='cuoi', mieng='noi', tay='cam', do='so')), ('nga', .74, .63, .84, dict(mat='liec', mieng='noi', tay='chong'))],
    noi=[(0, 'Tui đọc mười lần rồi, thuộc làu luôn!', dict(o=(.27, .25), n=2)), (1, 'Vậy ông nói ra miệng được lần nào chưa?', dict(o=(.62, .2), n=2))]),
  dict(boi=KEM, duoi=lambda o: cua(o, .82, 'Trạm 1', .2, 150), nv=[('men', .36, .7, .9, dict(mat='soc', mieng='nghien', tay='nhun', them=('mohoi',), lat=False))], sfx=[('Reng!', .32, .15, 64, D0, -6)]),
  dict(boi='mau:#F2D3D8', chu='Trong đầu Men lúc đó', nv=[('nbn', .27, .74, .72, dict(mat='soc', mieng='o')), ('c', .7, .64, .84, dict(mat='chong', mieng='noi', tay='xuong', mau='#C9A2D9'))], noi=[(1, 'Ai tắt đèn trong đây rồi?', dict(o=(.48, .25), n=2))]),
])
B = ([(1.05, [1]), (1.0, [1.1, 1], 12), (1.05, [1.15, 1], 12)], [
  dict(boi='pk1', nv=[('tuy', .22, .66, .82, dict(mat='thuong', mieng='noi', tay='cam', do='dongho')), ('men', .74, .67, .82, dict(mat='xiet', mieng='noi', tay='omdau'))],
    noi=[(0, 'Em còn năm phút. Em làm gì trước tiên?', dict(o=(.24, .19), n=2)), (1, 'Em nhớ mà cô! Nó nằm ở trang bốn mươi hai, góc bên phải!', dict(o=(.72, .19), n=2))]),
  dict(boi=HONG, nv=[('tuy', .5, .69, .92, dict(mat='nham', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Đọc lại thì thấy quen. Mà thấy quen đâu phải là nhớ được.')]),
  dict(boi=XANHN, nv=[('nga', .5, .7, .92, dict(mat='gian', mieng='noi', tay='cam', do='dongho', lat=False))], noi=[(0, 'Lại đây, tui làm giám khảo, tui bấm giờ cho.')]),
  dict(boi='pk2', chu='Lần thi lại', nv=[('men', .27, .72, .8, dict(mat='cuoi', mieng='noi', tay='dua')), ('tu', .8, .75, .7, dict(mat='thuong', mieng='cuoi'))], noi=[(0, 'Dạ con chào cô. Con tên Men, sinh viên Răng Hàm Mặt.', dict(o=(.42, .24), n=2))]),
  dict(boi=TIMN, nv=[('men', .26, .73, .76, dict(mat='cuoi', mieng='cuoito', tay='nhun')), ('nga', .78, .73, .76, dict(mat='lim', mieng='noi', tay='khoanh'))], noi=[(0, 'Tui đậu rồi!', dict(o=(.26, .22), n=1)), (1, 'Ừ, mà lúc ra ông chào luôn cái ghế.', dict(o=(.72, .24), n=3))]),
])
HINH = {}
GIAI = '''
> Đọc lại nhiều lần làm bài trông **quen**, chứ chưa chắc **tự nhớ ra** được. Vô trạm, bạn phải tự nhớ và nói thành lời, trong lúc hồi hộp. Muốn làm được thì phải tập đúng y như vậy.
# Hồi hộp có làm rớt không?
!so Lo nhất | thi chạy trạm (OSCE) làm sinh viên nha lo hơn các kiểu thi khác[1,2] || Không | mức lo không dự đoán được điểm || Có | chuẩn bị kỹ và tin mình làm được thì điểm cao hơn[1]
# Đổi cách ôn
|Thay vì|Hãy|
|Đọc lại mười lần|Gấp sách, **nói lại** từng bước, rồi mở ra dò|
|Học một mình trong đầu|Nhờ bạn đóng bệnh nhân, bấm giờ đúng số phút|
|Ôn dồn đêm cuối|Chia nhỏ, cách ngày ôn lại, ngủ đủ đêm trước thi|
# Khung dùng được cho gần như mọi trạm
1) Đọc đề **hai lần** trước cửa, gạch chân việc phải làm.
2) Chào, giới thiệu tên và vai trò. Rửa tay.
3) Hỏi đúng tên, tuổi bệnh nhân. Giải thích và **xin phép**.
4) Làm, vừa làm vừa **nói to** điều mình đang làm và vì sao.
5) Tóm tắt cho bệnh nhân, hỏi họ có thắc mắc không, cảm ơn.
!noi nga:thuong:noi | Bí thì thở ra một hơi dài, rồi quay lại bước vừa làm.
!nn Quen mắt không phải là nhớ. // Tập bằng miệng, có người nghe, có bấm giờ. // Chào, rửa tay, xin phép: điểm dễ lấy nhất.
'''
