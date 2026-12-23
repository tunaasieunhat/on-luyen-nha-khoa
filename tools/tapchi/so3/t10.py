from rk import *
SO, MAU = 10, '#C8388B'
HOI = ['Ba bữa rồi, sao', '*đau hơn* bữa đầu?']
TUA = 'Cái nắp bị thổi bay'
def h_oran():
    s = nen(330)
    for i, (t, u) in enumerate((('Ổ răng lành bình thường', 'cục máu đông che kín, mô hạt mọc vào'), ('Viêm ổ răng khô', 'xương trơ, thức ăn rớt vào, đầu thần kinh bị lộ'))):
        x = 20 + i * 490; w = 470; X = x + w / 2; IDC[0] += 1; c = f'q{IDC[0]}'
        o = R(x, 16, w, 240, 12, '#F8E9E3', K0, 0) + xh(x, 66, w, 200, 22)
        ho = f'M{X-66},{60} C{X-64},{130} {X-60},{200} {X-34},{218} C{X-14},{222} {X-12},{178} {X},{176} C{X+12},{178} {X+14},{222} {X+34},{218} C{X+60},{200} {X+64},{130} {X+66},{60} Z'
        o += P(ho, '#C2413A' if i == 0 else '#EFE6D0', INK, 6)
        if i == 0: o += P(f'M{X-50},92 C{X-20},80 {X+10},104 {X+50},86 M{X-52},126 C{X-16},112 {X+16},140 {X+52},120 M{X-46},160 C{X-20},150 {X+16},170 {X+46},156', K0, '#EFA59E', 5) + mui(X - 104, 130, 26, 0, '#5FB79C', 7) + mui(X + 104, 130, -26, 0, '#5FB79C', 7)
        else: o += ''.join(E(X + a, b, 7, 5, '#C9A96A', K0, 0) for a, b in ((-40, 110), (36, 130), (-32, 170), (30, 180), (4, 150))) + G(f'translate({X-14},{206}) scale(.8)', C(0, 0, 9, '#8A5E3B', INK, 4) + C(16, -4, 6, '#7BC950', INK, 3)) + ''.join(P(f'M{X+q*150},{170+k*22} C{X+q*110},{166+k*22} {X+q*90},{150+k*20} {X+q*62},{140+k*20}', K0, '#E0A32E', 7) + P(f'M{X+q*56},{134+k*20} l{q*-10},-6 l{q*4},10 l{q*-10},-4', K0, '#C8402F', 4) for q in (-1, 1) for k in (0, 1))
        s += f'<clipPath id="{c}"><rect x="{x+2}" y="18" width="{w-4}" height="236" rx="11"/></clipPath><g clip-path="url(#{c})">{o}</g>' + R(x, 16, w, 240, 12, K0, INK, 4) + L(t, X, 288, 26, 'middle', dam=800) + L(u, X, 316, 20.5, 'middle', dam=500)
    return 1000, 330, s
def h_dau():
    s = nen(330); X = lambda d: 110 + d * 118; Y = lambda v: 262 - v * 215
    s += P(f'M{X(0)},{Y(1.08)} V{Y(0)} H{X(7.2)}', K0, INK, 5) + ''.join(P(f'M{X(d)},{Y(0)} v9', K0, INK, 4) + L(('Nhổ' if d == 0 else f'Ngày {d}'), X(d), 296, 22, 'middle', dam=600) for d in range(8)) + L('đau', 98, 46, 21, 'end', dam=600) + L('ít đau', 98, 258, 21, 'end', dam=600)
    def cong(pt, m, them=''):
        d = f'M{X(pt[0][0]):.0f},{Y(pt[0][1]):.0f}'
        for (a, b), (c, e_) in zip(pt, pt[1:]): h = (X(c) - X(a)) * .45; d += f' C{X(a)+h:.0f},{Y(b):.0f} {X(c)-h:.0f},{Y(e_):.0f} {X(c):.0f},{Y(e_):.0f}'
        return P(d, K0, INK, 13) + P(d, K0, m, 8)
    s += cong([(0, .1), (.25, .8), (1, .55), (2, .38), (3, .25), (5, .1), (7, .04)], '#5FB79C') + cong([(1.4, .47), (2, .5), (3, .98), (4, .95), (5.4, .6), (7, .3)], '#C8388B')
    return 1000, 330, s + L('Lành bình thường', X(4.15), Y(.24), 24, f='#2F7A61', dam=800) + L('Khô ổ răng', X(4.5), Y(.92), 26, f='#A32A70', dam=800) + L('Sơ đồ minh họa hướng thay đổi, không phải số đo', 960, 322, 19, 'end', dam=500)
HINH = dict(oran=h_oran, dau=h_dau)
GIAI = '''
> Đó thường là **viêm ổ răng khô** (alveolar osteitis, dry socket). Cục máu đông che ổ răng bị tan hoặc bong ra sớm, xương và đầu thần kinh bị lộ. Cơn đau **tăng lại** khoảng ngày 2–4, lan lên tai, kèm mùi hôi. Nó không phải là nhiễm trùng thông thường nên kháng sinh không phải cách chữa chính.
# Cục máu đông làm việc gì?
Sau khi nhổ, máu đông lại thành cái nắp. Nắp này **che xương và thần kinh**, chặn thức ăn, và làm khung cho mô hạt rồi xương non mọc vào.
!hinh oran | Hình 1. Còn nắp thì lành êm, mất nắp thì đau. | 50
# Vì sao cái nắp mất sớm?
- **Bị tan**: mô dập nát và vi khuẩn hoạt hóa **plasmin**, chất làm tan sợi fibrin của cục máu đông. Đây là giả thuyết được nhắc tới nhiều nhất.
- **Bị bong**: súc miệng mạnh, khạc nhổ, hút mạnh trong những ngày đầu.
- **Ít máu tới ổ răng**: cục máu đông hình thành không tốt.
!so 13,2% | người hút thuốc bị khô ổ răng[1] || 3,8% | người không hút thuốc[1] || Hơn 3 lần | là mức tăng nguy cơ (odds) ở người hút[1]
Một tổng quan khác, năm 2018, cho rằng hút thuốc chưa phải yếu tố được đồng thuận[2]. Số liệu gộp mới hơn nghiêng rõ về phía có liên quan. Khô ổ răng hay gặp nhất ở **răng khôn hàm dưới**[3].
===
# Nhận ra bằng đường đi của cơn đau
!hinh dau | Hình 2. Lành bình thường thì mỗi ngày mỗi bớt. Khô ổ răng thì bớt rồi đau dữ trở lại. | 43
# Phòng ngừa: điều gì có bằng chứng?
|Việc làm|Bằng chứng|
|Súc **chlorhexidine** 0,12% hoặc 0,2% trước khi nhổ, và súc lại **từ 24 giờ sau**|Có lẽ làm giảm khô ổ răng[3]|
|Đặt **gel chlorhexidine** 0,2% vào ổ răng ngay sau nhổ|Có lẽ làm giảm khô ổ răng[3]|
|**Ngưng hút thuốc** trước và sau khi nhổ|Hợp lý, vì nhóm hút thuốc bị nhiều hơn[1]|
|Kiêng ống hút, kiêng khạc nhổ|Theo kinh nghiệm. Bằng chứng trực tiếp rất ít|
|Nhổ nhẹ tay, bơm rửa kỹ|Nguyên tắc phẫu thuật chung|
Nhớ hỏi dị ứng chlorhexidine trước khi dùng.
# Điều trị: chủ yếu là làm hết đau
1) Bơm rửa **nhẹ** ổ răng bằng nước muối sinh lý ấm, lấy thức ăn rơi vào.
2) Đặt **băng thuốc** làm dịu. Alvogyl có thể đỡ đau hơn kẽm oxit eugenol, nhưng bằng chứng rất không chắc chắn[3].
3) Kê thuốc giảm đau uống đều theo giờ.
4) Hẹn thay băng tới khi hết đau. Phần lớn êm dần sau khoảng một tuần.
**Không nạo** ổ răng cho chảy máu lại. Nạo làm xương tổn thương thêm và đau hơn.
!sai Đau vậy chắc phải uống kháng sinh liều cao. => Không sốt, không mủ thì băng thuốc mới làm êm. Có giáo trình vẫn xếp bệnh này vào nhóm dùng kháng sinh, đi thi nhớ theo bài giảng của trường.
===
# Khô ổ răng hay nhiễm trùng?
| |Viêm ổ răng khô|Nhiễm trùng vết nhổ|
|Bắt đầu|Ngày 2–4|Thường trễ hơn, có thể vài ngày tới vài tuần|
|Ổ răng|Trống hoặc có mảnh máu đông xám, thấy xương|Có mủ, nướu sưng đỏ|
|Đau|Dữ dội, lan lên tai, thái dương|Đau theo nhịp mạch, ấn đau|
|Sưng má, sốt|Thường không|Thường có|
|Xử trí|Bơm rửa, băng thuốc, giảm đau|Dẫn lưu, làm sạch, có thể cần kháng sinh|
!vd Ca ngắn: Anh Shipper, ngày thứ ba sau nhổ răng 38. Bữa đầu đau ít, tối nay đau giật lên tai. Hút 10 điếu mỗi ngày, hút lại từ ngày thứ hai. Không sốt, không sưng má. Ổ răng trống, thấy xương, có mùi hôi. // **Chẩn đoán:** viêm ổ răng khô răng 38. // **Xử trí:** bơm rửa nhẹ, đặt băng thuốc, kê thuốc giảm đau, hẹn lại sau hai ngày. **Không kê kháng sinh.** Khuyên ngưng thuốc lá.
# Hiểu lầm hay gặp
!sai Đau lại sau nhổ là còn sót chân răng. => Có thể, nên xem lại phim. Nhưng ổ răng trống thì nghĩ khô ổ răng trước.
!sai Súc nước muối thật mạnh ngay tối đầu cho sạch. => Súc mạnh trong 24 giờ đầu có thể làm bong cục máu đông. Hôm sau mới súc nhẹ.
!nn Bớt đau rồi đau dữ lại ở ngày 2–4: nghĩ khô ổ răng. // Mất nắp thì đắp nắp: bơm rửa nhẹ và băng thuốc. // Ngưng thuốc lá là lời dặn đáng tiền nhất.
'''
