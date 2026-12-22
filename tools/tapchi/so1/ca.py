# Hai ca khó đoán: trang truyện + trang hồ sơ
from chung import *
CA1 = ([(1.05, [1]), (1.1, [1, 1.1], 18), (1.1, [1.1, 1], 14)], [
  dict(boi='quan', nv=[('tu', .3, .64, 1.0, dict(mat='nham', mieng='noi', tay='cam', do='che')), ('bay', .78, .7, .95, dict(mat='to', mieng='noi'))], noi=[(0, 'Lạ ghê. Tui nhai thịt bò *không sao*, mà vừa nhả ra thì…'), (1, 'Thì sao cô Tư?')]),
  dict(boi='tia:#7A5AF8,#9478FA', nv=[('tu', .5, .66, 1.12, dict(mat='xiet', mieng='hela', tay='omma', them=('nhoi',)))], sfx=[('NHÓI!', .5, .13, 74, '#FFE45C', -4)]),
  dict(boi='pk1', nv=[('men', .27, .73, .92, dict(mat='gian', mieng='noi', tay='cam', do='phim')), ('nga', .77, .75, .84, dict(mat='lolang', mieng='mim'))], noi=[(0, 'Phim *bình thường*. Miếng trám mười năm vẫn khít.')]),
  dict(boi='pk3', nv=[('tuy', .28, .72, .92, dict(mieng='noi', tay='cam', do='bong', gang=True)), ('tu', .77, .74, .82, dict(mat='thuong', mieng='ngang'))], noi=[(0, 'Cắn que gòn ở *từng múi* nha cô. Rồi nhả ra từ từ…')]),
  dict(boi='mau:#FFF6DF', duoi=lambda o: li('rang', o.X(.5), o.Y(.62), 1.35, 'to', 'o', None, tram='ama')[0] + P(f'M{o.X(.5)+34},{o.Y(.62)-92} l16,40 l-12,34 l16,36', K0, INK, 6) + C(o.X(.5) + 40, o.Y(.62) - 40, 62, 'rgba(255,255,255,.12)', INK, 9) + P(f'M{o.X(.5)+86},{o.Y(.62)+4} l52,52', K0, INK, 20) + P(f'M{o.X(.5)+86},{o.Y(.62)+4} l52,52', K0, CAM, 11), chu='Có một chi tiết mà phim không thấy…')])
CA2 = ([(1.05, [1]), (1.1, [1, 1], 16), (1.1, [1.1, 1], 14)], [
  dict(boi='mau:#CFEAF6', chu='Mùa gió chướng', duoi=lambda o: ''.join(P(f'M{o.X(.02+i*.13)},{o.Y(.3+(i%3)*.2)} q30,-16 60,0 t60,0', K0, '#fff', 8) for i in range(8)), nv=[('ship', .3, .66, 1.0, dict(mat='xiet', mieng='meo', tay='omma2', them=('mohoi',))), ('bay', .78, .7, .95, dict(mat='thuong', mieng='noi'))], noi=[(0, 'Ê ẩm *nguyên hàm trên* bên trái luôn chú ơi. Hắt xì!'), (1, 'Răng mới trám tuần trước hả?')]),
  dict(boi='mau:#E3F4F1', nv=[('ship', .5, .6, 1.0, dict(mat='xiet', mieng='nghien', tay='omma2', ngh=34, them=('nhoi',)))], noi=[(0, 'Cúi xuống cột dây giày là *nặng mặt*, đau hơn!')]),
  dict(boi='pk3', nv=[('men', .5, .72, .95, dict(mat='gian', mieng='noi', tay='chi'))], noi=[(0, 'Răng 26 vừa trám. Tại *miếng trám* chứ ai!')]),
  dict(boi='pk2', nv=[('nga', .27, .74, .88, dict(mat='to', mieng='noi', tay='cam', do='so')), ('ship', .77, .74, .86, dict(mat='nham', mieng='mim'))], noi=[(0, 'Mà gõ răng 25, 26, 27 *đều hơi đau*. Thử lạnh cả ba đều bình thường.')]),
  dict(boi='mau:#FFF6DF', nv=[('tuy', .5, .72, .98, dict(mat='thuong', mieng='noi', tay='suynghi'))], noi=[(0, 'Một miếng trám mà làm đau *ba răng*? Các em nghĩ lại coi.')])])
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
