from rk import *
SO, MAU = 6, '#3B4392'
HOI = ['Sao chưa nhổ', 'đã dặn *tê môi*?']
TUA = 'Tờ giấy hai trang'
def _o(x, w, y=16, h=246): IDC[0] += 1; c = f'q{IDC[0]}'; return f'<clipPath id="{c}"><rect x="{x+2}" y="{y+2}" width="{w-4}" height="{h-4}" rx="11"/></clipPath><g clip-path="url(#{c})">', '</g>' + R(x, y, w, h, 12, K0, INK, 4)
def h_dauhieu():
    s = nen(330)
    CH = 'M-40,-120 C-44,-40 -40,20 -24,64 C-14,80 14,80 24,64 C40,20 44,-40 40,-120 Z'
    for i, (t, u) in enumerate((('Chân răng sậm màu', 'ở chỗ ống đi ngang'), ('Mất đường trắng', 'viền ống bị đứt'), ('Ống đổi hướng', 'bẻ cong quanh chân'), ('Ống hẹp lại', 'thắt ở chỗ bắt chéo'))):
        x = 20 + i * 243; a, b = _o(x, 230); X = x + 115; s += a + R(x, 16, 230, 246, 12, '#4A505C', K0, 0) + loang(x, 16, 230, 246, '#7A828F', 5, .35)
        y1, y2 = 150, 194
        def duong(yy, dut=False, k=0, hep=0):
            sg = 1 if yy == y1 else -1
            d = f'M{x-6},{yy} C{x+60},{yy} {x+76},{yy+k+sg*hep} {X},{yy+k+sg*hep} S{x+170},{yy} {x+240},{yy}'
            if dut: return P(f'M{x-6},{yy} H{X-40}', K0, '#F5F7FA', 6) + P(f'M{X+40},{yy} H{x+240}', K0, '#F5F7FA', 6)
            return P(d, K0, '#F5F7FA', 6)
        k = 44 if i == 2 else 0; hep = 14 if i == 3 else 0
        r = G(f'translate({X},{150 if i != 2 else 122})', P(CH, '#C9D0DA', '#F5F7FA', 5))
        if i == 0: r += P(f'M{X-35},{y1} L{X+35},{y1} C{X+32},{y2-8} {X+26},{y2+14} {X+16},{y2+24} L{X-16},{y2+24} C{X-26},{y2+14} {X-32},{y2-8} {X-35},{y1} Z', '#6A717E', K0, 0)
        s += r + duong(y1, i == 1, k, hep) + (duong(y2, i == 1, k, hep)) + b + L(t, x + 115, 292, 24, 'middle', dam=800) + L(u, x + 115, 318, 21, 'middle', dam=500)
    return 1000, 330, s
def h_corono():
    s = nen(330)
    for i, (t, u) in enumerate((('Trước mổ', 'chân răng sát ống'), ('Cắt và lấy thân răng', 'mặt cắt thấp hơn bờ xương'), ('Sau vài tháng', 'chân răng có thể nhích lên'))):
        x = 20 + i * 325; a, b = _o(x, 310, 16, 246); s += a + R(x, 16, 310, 246, 12, '#F8E9E3', K0, 0) + xh(x, 84, 310, 190, 18) + onghk(x - 6, 222, 330, 26)
        q = G(f'translate({x+190},{132 - (10 if i == 2 else 0)}) rotate(-14) scale(.76)', P(RANG, VANGR, INK, 8)); s += rs(x + 78, 104, .64, 0, '#fff', '7')
        if i == 0: s += q
        else:
            IDC[0] += 1; c = f'q{IDC[0]}'; yy = 128 - (10 if i == 2 else 0); s += f'<clipPath id="{c}"><rect x="{x+100}" y="{yy}" width="200" height="120"/></clipPath><g clip-path="url(#{c})">{q}</g>' + P(f'M{x+146},{yy} H{x+240}', K0, INK, 6)
            if i == 1: s += P(f'M{x+142},{60} C{x+150},{96} {x+150},{110} {x+148},{126} L{x+240},{126} C{x+244},{108} {x+250},{90} {x+262},{60}', '#F3C9C4', '#C96F6A', 4)
        s += b + L(t, x + 155, 292, 25, 'middle', dam=800) + L(u, x + 155, 318, 21, 'middle', dam=500)
    return 1000, 330, s
HINH = dict(dauhieu=h_dauhieu, corono=h_corono)
GIAI = '''
> Trong xương hàm dưới có một cái ống chứa **thần kinh răng dưới**. Thần kinh này cho cảm giác ở môi dưới và cằm. Chân răng khôn dưới nhiều khi nằm sát ống đó. Lúc nhổ, thần kinh có thể bị ép, kéo hoặc bầm, gây tê. **Phần lớn hồi phục**, một số ít kéo dài.
# Hai thần kinh cần nhớ
|Thần kinh|Nằm ở đâu|Bị thương thì sao|
|**Răng dưới** (inferior alveolar)|Trong ống răng dưới, gần chóp răng khôn|Tê môi dưới, cằm, răng dưới cùng bên|
|**Lưỡi** (lingual)|Mặt trong, sát bản xương trong vùng răng khôn|Tê hai phần ba trước của lưỡi cùng bên, vị giác thay đổi|
Cả hai ở đây lo **cảm giác**, nên bệnh nhân tê mà **môi vẫn cử động bình thường**.
!so 0,35–8,4% | tổn thương thần kinh răng dưới sau nhổ răng khôn dưới, theo một tổng quan[1] || 6,5% | ở nhóm nguy cơ cao, khi nhổ trọn răng[2] || 1,2% | tê vĩnh viễn ở nhóm nguy cơ cao đó[2]
# Nhìn phim toàn cảnh, tìm dấu hiệu nguy cơ
Rood và Shehab mô tả bảy dấu hiệu cho thấy chân răng và ống nằm sát nhau. Bốn dấu hiệu dưới đây hay được dùng nhất.
!hinh dauhieu | Hình 1. Hai đường trắng là viền của ống răng dưới. | 46
Thấy các dấu hiệu này, nhất là **mất đường trắng** và **chân răng sậm màu**, thì nên cân nhắc chụp phim ba chiều[3].
===
# Phim ba chiều (CBCT) cho biết thêm gì?
Phim toàn cảnh là ảnh hai chiều, các lớp chồng lên nhau. CBCT cho thấy ống nằm **phía ngoài, phía trong, bên dưới hay lọt giữa hai chân**, và còn vỏ xương ngăn cách hay không. Nhờ vậy ta chọn hướng bẩy và chỗ chia răng để tránh ép vào thần kinh.
CBCT không chụp cho mọi răng khôn. Chỉ chụp khi phim thường có dấu hiệu sát và **kết quả có thể làm đổi kế hoạch**.
# Nếu chân răng dính sát ống thì sao?
Có một lựa chọn là **cắt thân răng, chừa chân** (coronectomy). Lấy phần thân gây bệnh, để phần chân nằm yên trong xương.
!hinh corono | Hình 2. Cắt thân răng, chừa chân. Chân răng để lại phải lành, không lung lay. | 50
!so 6,53% | tổn thương thần kinh răng dưới khi nhổ trọn răng nguy cơ cao[2] || 0,56% | khi cắt thân răng, chừa chân[2]
Đổi lại, chân răng để lại hay **nhích lên** trong sáu tháng đầu[2], và có người phải mổ thêm lần nữa để lấy. Không chọn cách này khi chân răng đã nhiễm trùng, lung lay, hoặc sâu lan tới tủy.
!noi men:nham:noi | Vậy là thà để lại hai cái chân còn hơn mất cảm giác cái môi.
!noi tuy:cuoi:cuoi | Đúng, nhưng chỉ khi nó thật sự sát. Răng của em thì nhổ trọn được.
===
!vd Ca ngắn: Men, 22 tuổi. Phim toàn cảnh: chân răng 48 sậm màu, đường trắng phía trên ống bị mất. CBCT: ống nằm phía dưới và hơi lệch vào trong, còn một lớp vỏ xương mỏng. // **Nhận định:** gần nhưng chưa dính. // **Kế hoạch:** nhổ trọn, chia chân răng, bẩy ra phía ngoài, không ấn dụng cụ xuống đáy ổ răng. // **Nói trước với Men:** có thể tê môi, tê cằm vài tuần tới vài tháng, hiếm khi kéo dài.
# Năm điều phải nói trước khi bệnh nhân ký
1) Răng này **bệnh gì**, vì sao nên nhổ.
2) Sẽ làm **những bước nào**.
3) **Rủi ro** hay gặp (sưng, đau, khít hàm) và rủi ro hiếm mà nặng (tê kéo dài).
4) Còn **cách nào khác** không.
5) **Không làm** thì sẽ ra sao.
# Hôm sau môi vẫn còn tê thì làm gì?
1) Thuốc tê thường hết trong vài giờ. Qua ngày sau còn tê là phải khám.
2) Chạm nhẹ bằng gòn, **vẽ ranh giới vùng tê** lên giấy hoặc chụp hình, ghi ngày.
3) Chụp phim xem có mảnh chân răng hay mảnh xương nào ép vào ống không.
4) Hẹn đều đặn để so vùng tê có thu nhỏ không.
5) Không cải thiện thì **chuyển chuyên khoa sớm**, đừng chờ cả năm.
# Hiểu lầm hay gặp
!sai Tê môi là sẽ méo miệng. => Méo miệng do thần kinh mặt (dây số VII). Thần kinh răng dưới chỉ lo cảm giác ở môi, cằm.
!nn Chân răng khôn dưới có thể sát ống răng dưới. // Đường trắng mất, chân răng sậm: cân nhắc CBCT. // Nói rủi ro tê **trước** khi ký, không phải sau khi tê.
'''
