from rk import *
SO, MAU = 9, TIM
HOI = ['Nhổ xong, sao má', '*sưng một cục*?']
TUA = 'Không nhận ra khuôn mặt'
def h_viem():
    s = nen(300)
    for i, (t, u) in enumerate((('Bình thường', 'mạch hẹp, thành kín'), ('Sau mổ', 'mạch giãn, dịch tràn ra'), ('Xẹp dần', 'bạch huyết đưa dịch về'))):
        x = 20 + i * 325; IDC[0] += 1; c = f'q{IDC[0]}'; g = (24, 40, 28)[i]; o = R(x, 16, 310, 206, 12, '#F8D4CE', K0, 0) + loang(x, 16, 310, 206, '#EFA9A2', 4, .3)
        o += P(f'M{x-6},{150} H{x+320}', K0, INK, g * 2 + 10) + P(f'M{x-6},{150} H{x+320}', K0, '#D9574E', g * 2, '' if i != 1 else '')
        o += ''.join(E(x + 26 + k * 52, 150 + (-9 if k % 2 else 9), 13, 8, '#B83C36', K0, 0) for k in range(6))
        if i == 1: o += ''.join(R(x + 40 + k * 78, 150 - g - 8, 20, 12, 0, '#F8D4CE', K0, 0) for k in range(4)) + ''.join(G(f'translate({x+50+k*78},{74-(k%2)*18}) scale(.3)', P(GIOT, '#BFE0F2', INK, 13)) + mui(x + 50 + k * 78, 112, 0, -14, '#2F6C96', 6) for k in range(4)) + C(x + 90, 60, 15, '#E9E3F6', INK, 4) + C(x + 238, 74, 15, '#E9E3F6', INK, 4)
        if i == 2: o += P(f'M{x-6},{54} C{x+100},{40} {x+200},{70} {x+320},{50}', K0, INK, 28) + P(f'M{x-6},{54} C{x+100},{40} {x+200},{70} {x+320},{50}', K0, '#BFE0F2', 20) + mui(x + 120, 96, 0, -18, '#2F6C96', 6) + mui(x + 206, 100, 0, -18, '#2F6C96', 6)
        s += f'<clipPath id="{c}"><rect x="{x+2}" y="18" width="306" height="202" rx="11"/></clipPath><g clip-path="url(#{c})">{o}</g>' + R(x, 16, 310, 206, 12, K0, INK, 4) + L(t, x + 155, 254, 26, 'middle', dam=800) + L(u, x + 155, 282, 20.5, 'middle', dam=500)
    return 1000, 300, s
def h_dothi():
    s = nen(360); X = lambda d: 110 + d * 118; Y = lambda v: 290 - v * 240
    s += P(f'M{X(0)},{Y(1.05)} V{Y(0)} H{X(7.2)}', K0, INK, 5) + ''.join(P(f'M{X(d)},{Y(0)} v9', K0, INK, 4) + L(('Mổ' if d == 0 else f'Ngày {d}'), X(d), 326, 22, 'middle', dam=600) for d in range(8)) + L('nhiều', 98, 62, 21, 'end', dam=600) + L('ít', 98, 286, 21, 'end', dam=600)
    def cong(pt, m): 
        d = f'M{X(pt[0][0]):.0f},{Y(pt[0][1]):.0f}'
        for (a, b), (c, e_) in zip(pt, pt[1:]): h = (X(c) - X(a)) * .45; d += f' C{X(a)+h:.0f},{Y(b):.0f} {X(c)-h:.0f},{Y(e_):.0f} {X(c):.0f},{Y(e_):.0f}'
        return P(d, K0, INK, 13) + P(d, K0, m, 8)
    s += R(X(2), Y(1.0), X(3) - X(2), Y(0) - Y(1.0), 0, '#E9E0FB', K0, 0) + cong([(0, .05), (.25, .92), (1, .62), (2, .45), (3, .33), (5, .14), (7, .05)], '#D9574E') + cong([(0, .02), (1, .55), (2.4, .95), (4, .6), (5.5, .26), (7, .07)], '#7A5AF8')
    s += L('Đau', X(.45), Y(.93), 27, f='#B83C36', dam=800) + L('Sưng', X(2.9), Y(.99), 27, f='#5B3FD0', dam=800) + L('Sơ đồ minh họa hướng thay đổi, không phải số đo', 960, 352, 19, 'end', dam=500)
    return 1000, 360, s
HINH = dict(viem=h_viem, dothi=h_dothi)
GIAI = '''
> Sưng là một phần bình thường của **phản ứng viêm**. Mạch máu giãn ra, thành mạch hở hơn, dịch và bạch cầu tràn vào mô mềm ở má. Dịch vào nhanh hơn dịch ra nên má phồng lên. Sưng thường **cao nhất ở ngày thứ hai, thứ ba**, rồi xẹp dần trong khoảng một tuần.
# Chuyện gì xảy ra trong má?
!hinh viem | Hình 1. Cùng một mạch máu trước mổ, sau mổ và lúc đang lành. | 45
1) Mô bị rạch, xương bị khoan nên giải phóng **histamin, prostaglandin, bradykinin**.
2) Mạch máu **giãn** và **tăng tính thấm**. Dịch giàu protein thoát ra, kéo thêm nước theo.
3) Bạch cầu tới dọn mô chết và vi khuẩn.
4) Mạch bạch huyết đưa dịch trở về máu. Việc này chậm, nên sưng xẹp từ từ.
# Vì sao hôm sau mới sưng nhiều?
!hinh dothi | Hình 2. Đau tới sớm, sưng tới trễ hơn. | 46
Sau mổ răng khôn dưới, cơn đau được cho là mạnh nhất vào khoảng **3–5 giờ** đầu[1]. Dịch thì tích lại nhiều giờ sau, nên sáng hôm sau soi gương mới giật mình.
===
# Làm gì để bớt sưng, bớt đau?
|Cách|Bằng chứng nói gì|
|**Chườm lạnh**|Phân tích gộp bốn nghiên cứu: chườm trong ngày đầu làm bớt sưng ở ngày thứ hai[2]. Một tổng quan khác nghiêng về chườm **ngắt quãng**, mỗi đợt 30 phút[3]|
|**Corticoid** một đợt ngắn|Giảm sưng, đau và khít hàm. Liều và đường dùng tốt nhất chưa rõ[4]. Bác sĩ quyết định|
|**Ibuprofen**|Ibuprofen 400 mg giảm đau tốt hơn paracetamol 1.000 mg. Viên phối hợp hai thuốc có vẻ còn tốt hơn, nhưng ít nghiên cứu[1]|
|**Nằm đầu cao, nghỉ ngơi**|Hợp lý về sinh lý, ít được nghiên cứu riêng|
|**Chườm ấm** từ ngày thứ ba|Theo kinh nghiệm, giúp dễ chịu và há miệng dễ hơn|
# Chườm lạnh cho đúng
1) Bọc đá trong khăn. **Không áp đá thẳng lên da.**
2) Chườm một đợt rồi nghỉ, lặp lại trong ngày đầu.
3) Da trắng bệch, đau rát hoặc tê buốt thì ngưng.
# Ai không nên tự uống ibuprofen?
Người có loét dạ dày, suy thận, hen nặng lên khi uống aspirin, đang uống thuốc chống đông, và phụ nữ mang thai. Phải hỏi trước khi kê.
!noi men:to:noi | Vậy uống thêm kháng sinh có bớt sưng không cô?
!noi tuy:thuong:noi | Không em. Sưng này do viêm lành thương, không phải do vi khuẩn. Kháng sinh không làm nó xẹp nhanh hơn.
!vd Đi cấp cứu ngay khi: **Khó thở**, khó nuốt nước bọt, sưng lan xuống cổ hoặc sàn miệng, sưng quanh mắt, sốt cao kèm lừ đừ.
===
# Sưng bình thường hay nhiễm trùng?
| |Sưng do viêm lành thương|Nghĩ tới nhiễm trùng|
|Lúc nào|Tăng tới ngày 2–3 rồi giảm|**Tăng lại** sau khi đã giảm, hoặc tăng tiếp sau ngày 3|
|Sờ vào|Mềm hoặc chắc nhẹ, không nóng nhiều|Cứng, nóng, đỏ, có chỗ phập phều|
|Đau|Giảm mỗi ngày|Tăng dần, đau theo nhịp mạch|
|Toàn thân|Khỏe, có thể sốt nhẹ ngày đầu|Sốt cao, lạnh run, mệt|
|Trong miệng|Vết mổ sạch|Có mủ, mùi hôi|
!vd Ca ngắn: Men, ngày thứ hai sau nhổ răng 48. Má phải sưng rõ hơn hôm qua. Đau bớt, há miệng 28 mm, không sốt, vết mổ sạch, nuốt bình thường. // **Nhận định:** sưng đúng lịch, chưa có dấu hiệu nhiễm trùng. // **Dặn dò:** uống thuốc giảm đau theo giờ, ăn mềm, chải răng nhẹ, tập há miệng từ ngày thứ ba. // **Hẹn:** khám lại sau một tuần, hoặc ngay khi có dấu hiệu ở cột bên phải.
# Hiểu lầm hay gặp
!sai Má sưng to là bác sĩ làm hư. => Mức sưng tùy độ khó, thời gian mổ và cơ địa từng người.
!sai Sưng thì phải nằm yên, đừng đụng tới răng. => Vẫn phải chải răng nhẹ và giữ miệng sạch. Dơ mới dễ nhiễm trùng.
!nn Sưng cao nhất ngày 2–3 là đúng lịch. // Chườm lạnh ngày đầu, chườm chút nghỉ chút. // Đã giảm rồi tăng lại, có sốt hoặc mủ: quay lại ngay.
'''
