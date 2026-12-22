# 13. Chích tê
from m import *
SO, NHAN, HOI, PHU, VAT = 13, '13 · Đi lâm sàng', ['Lần đầu', '*chích tê*'], 'Sao chích rồi mà bệnh nhân vẫn chưa tê?', 'chich'
MAU = dat_(SO); VATS = 1.55; VATY = 36
TE = '#8ED8BE'
A = ([(1.0, [1]), (1.0, [1, 1.05], 12)], [
  dict(boi='pk2', chu='Thực tập chích tê cho nhau', nv=[('nga', .24, .63, .86, dict(mat='lolang', mieng='noi', tay='chong')), ('men', .77, .61, .88, dict(mat='gian', mieng='cuoito', tay=((-104, 246), (120, 120)), do='chich', gang=True))],
    noi=[(0, 'Tay ông mà run là tui cắn đó nha.', dict(o=(.29, .25), n=2)), (1, 'Yên tâm, tui coi clip ba chục lần rồi!', dict(o=(.76, .18), n=2))]),
  dict(boi=TIA, nv=[('nga', .5, .67, 1.02, dict(mat='xiet', mieng='nghien', tay='nhun', lat=False))], sfx=[('Chích!', .5, .13, 64, D0, -5)]),
  dict(boi='mau:#F2D3D8', chu='Dưới lớp niêm mạc', nv=[('giot', .3, .66, .82, dict(mat='chong', mieng='noi', tay='chi', mau=TE, nhan='thuốc tê')), ('giot', .72, .72, .64, dict(mat='lolang', mieng='mim', mau=TE))], noi=[(0, 'Dây thần kinh nằm hướng nào ta?', dict(o=(.5, .28), n=2))]),
])
B = ([(1.0, [1.1, 1], 12), (1.05, [1.1, 1], 12), (1.05, [1.15, 1], 12)], [
  dict(boi='pk1', nv=[('men', .25, .7, .8, dict(mat='to', mieng='noi', tay='cam2', gang=True)), ('nga', .77, .71, .78, dict(mat='lim', mieng='noi', tay='khoanh'))], noi=[(0, 'Tê chưa? Tê chưa? Tê chưa?', dict(o=(.27, .2), n=3)), (1, 'Chưa. Ông hỏi mười lần rồi đó.', dict(o=(.75, .2), n=3))]),
  dict(boi=XANHN, nv=[('tuy', .5, .7, .92, dict(mat='nham', mieng='noi', tay='cam', do='dongho', lat=False))], noi=[(0, 'Mới có một phút. Môi tê thường phải chờ năm tới chín phút.')]),
  dict(boi='tuy', chu='Chín phút sau', nv=[('giot', .24, .62, .74, dict(mat='cuoi', mieng='noi', tay='day', mau=TE)), ('ad', .68, .62, .86, dict(mat='nham', mieng='o', tay='xuong', nhan='dây thần kinh'))], noi=[(0, 'Cho tui đóng cổng lại chút nghen.', dict(o=(.33, .24), n=2)), (1, 'Ờ… tự nhiên buồn ngủ quá…', dict(o=(.76, .24), n=3))]),
  dict(boi='pk3', nv=[('nga', .26, .71, .78, dict(mat='chong', mieng='nhech', tay='omma')), ('men', .77, .7, .78, dict(mat='cuoi', mieng='cuoito', tay='cam', do='tk', gang=True))], noi=[(0, 'Môi tui dày cộp rồi nè.', dict(o=(.26, .21), n=2)), (1, 'Vậy khoan được rồi!', dict(o=(.76, .22), n=2))]),
  dict(boi='pk1', nv=[('tuy', .24, .7, .8, dict(mat='to', mieng='noi', tay='gio')), ('men', .77, .71, .78, dict(mat='soc', mieng='o', tay='xuoi'))], noi=[(0, 'Khoan đã! Môi tê chưa chắc là tủy răng đã tê. Thử lạnh cái đã.', dict(o=(.44, .19), n=3))]),
  dict(boi='quan', chu='Giờ ăn trưa', tren=lambda o: ban8(o), nv=[('nga', .5, .72, .82, dict(mat='chong', mieng='meo', tay='cam', do='trada', lat=False))], noi=[(0, 'Ai lấy mất cái môi của tui rồi?', dict(o=(.5, .32), n=2))]),
])
HINH = {}
GIAI = '''
> Thuốc tê phải **thấm qua xương và mô** mới tới được dây thần kinh, rồi mới chặn được tín hiệu đau. Chuyện đó cần thời gian. Môi tê chỉ cho biết nhánh ra môi đã bị chặn, chưa chắc tủy răng cũng vậy.
# Chờ bao lâu sau khi gây tê thần kinh răng dưới?
!so 5–9 phút | thường thấy tê môi[1] || 15–16 phút | tủy răng thường mới tê[1] || 19–27% | răng hàm dưới tê chậm hơn 15 phút[1]
Có khoảng 5% trường hợp môi không tê dù người chích nhiều kinh nghiệm[1]. Răng đang **viêm tủy không hồi phục** còn khó hơn: tỷ lệ thất bại được báo cáo từ 44% tới 81%[2].
# Vì sao vẫn chưa tê?
|Lý do|Xử lý|
|Đặt thuốc sai chỗ|Xác định lại mốc, chích lại|
|Mô đang viêm, có tính acid|Chích xa ổ viêm, thêm kỹ thuật bổ sung|
|Có nhánh thần kinh phụ|Chích thấm bổ sung ở mặt ngoài|
**Thử trước khi khoan:** xịt chất làm lạnh lên viên gòn, đặt vào răng. Còn thấy lạnh là chưa đủ tê.
# Chích sao cho an toàn
1) Hỏi dị ứng, bệnh tim, thuốc đang dùng. Tính liều theo cân nặng.
2) Bôi tê lên niêm mạc **đã lau khô**, chờ 1–2 phút.
3) **Hút ngược** trước khi bơm. Bơm chậm, khoảng 1 mL mỗi phút.
4) Nhìn mặt bệnh nhân suốt lúc bơm, ngồi lại với họ sau đó.
!nn Tê môi không bằng tê tủy. // Chờ theo đồng hồ, thử bằng lạnh. // Hút ngược, bơm chậm. // Còn tê thì đừng nhai, kẻo cắn môi.
'''
