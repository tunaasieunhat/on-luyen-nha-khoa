# Hai ca khó đoán: trang truyện + trang hồ sơ
from chung import *
gio_ = lambda o: ''.join(P(f'M{o.X(.02+i*.13)},{o.Y(.3+(i%3)*.2)} q30,-16 60,0 t60,0', K0, '#fff', 8) for i in range(8))
def ranglup(o): X, Y = o.X(.5), o.Y(.62); return li('rang', X, Y, 1.25, 'to', 'o', None, tram='ama', ngh=1)[0] + P(f'M{X+30},{Y-86} l15,38 l-12,32 l15,34', K0, INK, 6) + C(X + 37, Y - 36, 60, K0, INK, 10) + P(f'M{X+82},{Y+8} l52,52', K0, INK, 21) + P(f'M{X+82},{Y+8} l52,52', K0, '#E5853F', 11)
CA1 = ([(1.05, [1]), (1.05, [1, 1.35], 12), (1.05, [1.35, 1], 12)], [
  dict(boi='quan', nv=[('tu', .28, .66, .8, dict(mat='thuong', mieng='noi', tay='cam', do='che')), ('bay', .77, .68, .8, dict(mat='to', mieng='noi'))], noi=[(0, 'Lạ ghê chú Bảy. Tui nhai thịt bò không sao, mà vừa nhả ra thì…', dict(o=(.32, .23), n=2)), (1, 'Thì sao cô Tư?', dict(o=(.78, .25), n=1))]),
  dict(boi='tia:#8FA8D8,#B4C6E8', nv=[('tu', .5, .69, .95, dict(mat='xiet', mieng='hela', tay='omma', them=('nhoi',), lat=False))], sfx=[('Nhói!', .5, .13, 64, '#C8402F', -4)]),
  dict(boi='pk1', nv=[('men', .25, .69, .8, dict(mat='thuong', mieng='noi', tay='cam', do='phim')), ('nga', .77, .7, .78, dict(mat='lolang', mieng='noi', tay='suynghi'))], noi=[(0, 'Phim bình thường mà. Miếng trám mười năm vẫn khít.', dict(o=(.31, .19), n=3)), (1, 'Vậy đau ở đâu ra ta?', dict(o=(.77, .21), n=2))]),
  dict(boi='pk3', nv=[('tuy', .26, .69, .8, dict(mat='thuong', mieng='noi', tay='cam', do='bong', gang=True)), ('tu', .77, .73, .74, dict(mat='xiet', mieng='noi'))], noi=[(0, 'Cô cắn que này ở từng múi răng, rồi nhả ra từ từ nha.', dict(o=(.31, .19), n=3)), (1, 'Đó đó, ngay chỗ đó!', dict(o=(.77, .2), n=2))]),
  dict(boi='mau:#EFE0EC', chu='Có một chỗ mà phim không thấy được…', rchu=.98, duoi=ranglup)])
CA2 = ([(1.05, [1]), (1.05, [1, 1.05], 12), (1.05, [1.35, 1], 12)], [
  dict(boi='mau:#CFDCEB', chu='Mùa gió chướng', vtchu='tr', duoi=gio_, nv=[('ship', .27, .67, .82, dict(mat='xiet', mieng='meo', tay='omma2', them=('mohoi',))), ('bay', .77, .69, .8, dict(mat='thuong', mieng='noi'))], noi=[(0, 'Ê ẩm hết hàm trên bên trái luôn chú ơi. Hắt xì!', dict(o=(.3, .18), n=2)), (1, 'Có phải răng mới trám bữa trước không?', dict(o=(.75, .27), n=2))]),
  dict(boi='mau:#CFE3E6', nv=[('ship', .52, .7, .86, dict(mat='xiet', mieng='nghien', tay='omma2', ngh=30, them=('nhoi',), lat=False))], noi=[(0, 'Cúi xuống cột dây giày là nặng mặt, đau hơn nữa.')]),
  dict(boi='pk3', nv=[('men', .5, .71, .92, dict(mat='gian', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Răng 26 mới trám xong, chắc tại miếng trám chớ gì.')]),
  dict(boi='pk2', nv=[('nga', .25, .7, .78, dict(mat='to', mieng='noi', tay='cam', do='so')), ('ship', .77, .71, .78, dict(mat='nham', mieng='mim'))], noi=[(0, 'Mà gõ răng 25, 26, 27 thì răng nào cũng hơi đau hết.', dict(o=(.36, .19), n=3))]),
  dict(boi='mau:#EFE0EC', nv=[('tuy', .5, .72, .9, dict(mat='thuong', mieng='noi', tay='suynghi', lat=False))], noi=[(0, 'Một miếng trám mà làm đau ba răng? Hai đứa nghĩ lại coi.')])])
HS1 = '''
!vd Hồ sơ cô Tư: Nữ 45 tuổi, bán chè. Than nhói răng hàm dưới bên phải khi nhai đồ dai, **nhất là lúc nhả ra**, đã ba tháng. Uống lạnh ê thoáng qua. Không chỉ được chính xác răng nào.
|Khám|Kết quả|
|Răng 46|Miếng trám amalgam lớn phía gần – nhai – xa, đặt 10 năm, bờ còn khít|
|Gõ dọc|Không đau|
|Thử lạnh|Nhói hơn răng chứng một chút, hết sau 2 giây|
|Thử cắn từng múi|Nhói ở múi xa ngoài, rõ nhất khi nhả|
|Đo túi nha chu|2–3 mm quanh răng|
|Phim quanh chóp|Không thấy bất thường|
|Giấy cắn|Các điểm chạm đều|
# Bạn nghĩ sao?
1) Chẩn đoán nào phù hợp nhất? Dựa vào ba dữ kiện nào trong bảng?
<div class="ke"></div><div class="ke"></div>
2) Vì sao đau rõ lúc nhả ra? Dùng lại kiến thức ở câu hỏi 1.
<div class="ke"></div><div class="ke"></div>
3) Vì sao phim không thấy gì?
<div class="ke"></div><div class="ke"></div>
4) Việc cần làm ngay hôm nay là gì? Khi nào mới phải nội nha?
<div class="ke"></div><div class="ke"></div>
!noi nga:thuong:noi | Viết ra giấy rồi hãy lật tới trang 77 coi đáp án nha!
'''
HS2 = '''
!vd Hồ sơ anh Shipper: Nam 27 tuổi, giao hàng. Trám composite răng 26 mười ngày trước. Một tuần nay nghẹt mũi, chảy mũi đặc. Bốn ngày nay ê ẩm hàm trên bên trái, **cúi người hoặc chạy xe xóc thì đau hơn**.
|Khám|Kết quả|
|Răng 26|Miếng trám xoang I nông, bờ khít, giấy cắn đều|
|Gõ dọc|Răng 25, 26, 27 đều hơi đau|
|Thử lạnh|Cả ba răng đáp ứng giống bên phải|
|Ấn vùng má trái|Tức, nặng|
|Nướu|Không sưng, không có lỗ dò|
|Toàn thân|Mệt nhẹ, không sốt|
# Bạn nghĩ sao?
1) Dữ kiện nào cho thấy thủ phạm khó là miếng trám răng 26?
<div class="ke"></div><div class="ke"></div><div class="ke"></div>
2) Cấu trúc giải phẫu nào nằm ngay trên chóp các răng cối trên?
<div class="ke"></div>
3) Nếu vội lấy tủy răng 26 thì chuyện gì xảy ra?
<div class="ke"></div><div class="ke"></div>
4) Bạn chuyển bệnh nhân đi đâu, dặn dấu hiệu nguy hiểm nào?
<div class="ke"></div><div class="ke"></div>
!noi men:chong:meo | Em lỡ nói “tại miếng trám” rồi… Cho em rút lại được không?
'''
