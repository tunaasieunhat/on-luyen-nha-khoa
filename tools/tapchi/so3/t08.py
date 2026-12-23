from rk import *
SO, MAU = 8, '#E0322B'
HOI = ['Có một cái răng, sao', 'phải *cắt mấy khúc*?']
TUA = 'Cái tủ kẹt cửa'
def _khung(x, w, y, h, trong): IDC[0] += 1; c = f'q{IDC[0]}'; return f'<clipPath id="{c}"><rect x="{x+2}" y="{y+2}" width="{w-4}" height="{h-4}" rx="11"/></clipPath><g clip-path="url(#{c})">{trong}</g>' + R(x, y, w, h, 12, K0, INK, 4)
def h_buoc():
    s = nen(300)
    for i, (t, u) in enumerate((('1. Lật vạt', 'thấy xương rõ'), ('2. Mở xương', 'phía ngoài, phía xa'), ('3. Chia răng', 'từng phần nhỏ'), ('4. Lấy ra, khâu', 'rửa sạch trước khi khâu'))):
        x = 20 + i * 243; o = R(x, 16, 230, 210, 12, '#F8E9E3', K0, 0) + (xh(x, 84, 230, 160, 18) if i == 0 else P(f'M{x-4},{84} H{x+92} L{x+80},{106} H{x-4} Z', '#F2AAB1', INK, 4.5) + P(f'M{x-4},{104} H{x+96}' + (f' C{x+104},{140} {x+120},{152} {x+140},{150} C{x+190},{146} {x+206},{120} {x+236},{104}' if i else f' H{x+236}') + f' V{240} H{x-4} Z', '#F1DFB2', '#C9A96A', 4.5))
        if i == 0: o = R(x, 16, 230, 210, 12, '#F8E9E3', K0, 0) + P(f'M{x-4},{84} H{x+92} L{x+80},{106} H{x-4} Z', '#F2AAB1', INK, 4.5) + P(f'M{x-4},{104} H{x+236} V240 H{x-4} Z', '#F1DFB2', '#C9A96A', 4.5) + P(f'M{x+236},{104} C{x+206},{60} {x+176},{40} {x+140},{44} C{x+166},{56} {x+186},{80} {x+196},{104} Z', '#F2AAB1', INK, 4.5) + P(f'M{x+92},84 L{x+86},{150}', K0, '#C8402F', 4, 'stroke-dasharray="9 7"')
        o += rs(x + 50, 108, .56, 0, '#fff', '7')
        if i < 3: o += rs(x + 142, 128, .56, -46, VANGR, '8' if i < 2 else '')
        if i == 1: o += G(f'translate({x+196},{100}) rotate(24) scale(.62)', P('M-8,-22 V-150 H8 V-22 Z', '#D5DCE5', INK, 7) + C(0, 0, 25, '#B9C4D2', INK, 7))
        if i == 2: o += P(f'M{x+112},{94} L{x+174},{162}', K0, '#C8402F', 7) + P(f'M{x+142},{170} L{x+128},{150}', K0, '#C8402F', 6)
        if i == 3: o += P(f'M{x+92},{86} C{x+130},{80} {x+180},{92} {x+236},{84} V{108} C{x+200},{106} {x+150},{112} {x+88},{108} Z', '#F2AAB1', INK, 4.5) + ''.join(P(f'M{x+112+k*34},{78} v34 m-7,-34 h14', K0, INK, 4) for k in range(3)) + P(f'M{x+100},{112} C{x+104},{150} {x+124},{168} {x+146},{166} C{x+184},{164} {x+200},{140} {x+206},{110} Z', '#C2413A', INK, 4)
        s += _khung(x, 230, 16, 210, o) + L(t, x + 115, 256, 25, 'middle', dam=800) + L(u, x + 115, 282, 20.5, 'middle', dam=500)
    return 1000, 300, s
def h_chia():
    s = nen(280)
    for i, (t, q, cat) in enumerate((('Nghiêng gần', -45, 'M-10,-104 L18,60 '), ('Nằm ngang', -88, 'M-96,30 H96 M0,30 V124'), ('Thẳng đứng', 0, 'M0,-104 V70'), ('Nghiêng xa', 36, 'M-96,26 H96'))):
        x = 20 + i * 243; o = R(x, 16, 230, 200, 12, '#F8E9E3', K0, 0) + xh(x, 78, 230, 160, 16) + rs(x + 52, 100, .54, 0, '#fff', '7') + G(f'translate({x+148+(6 if i==3 else 0)},{110}) rotate({q}) scale(.56)', P(RANG, VANGR, INK, 10) + P(cat, K0, '#C8402F', 13, 'stroke-dasharray="20 14"'))
        s += _khung(x, 230, 16, 200, o) + L(t, x + 115, 250, 25, 'middle', dam=800)
    return 1000, 280, s
HINH = dict(buoc=h_buoc, chia=h_chia)
GIAI = '''
> Răng khôn kẹt giống cái tủ to hơn khung cửa: đường ra bị răng 7 và xương chặn lại. Có hai cách. Một là **mở cửa rộng ra** (lấy bớt xương). Hai là **tháo tủ ra** (chia răng). Chia răng giúp lấy ít xương hơn và dùng lực nhẹ hơn.
# Bốn bước của một ca nhổ phẫu thuật
!hinh buoc | Hình 1. Các bước nhổ răng khôn dưới kẹt nghiêng gần (sơ đồ). | 48
1) **Rạch và lật vạt.** Thường dùng vạt bao hoặc vạt tam giác ở phía ngoài. Không rạch vào phía trong vì có **thần kinh lưỡi**.
2) **Mở xương** phía ngoài và phía xa, vừa đủ thấy đường cổ răng.
3) **Chia răng** bằng mũi khoan trụ. Không khoan xuyên hết tới bản xương trong. Chừa lại một lớp mỏng rồi dùng cây bẩy tách cho răng tự nứt.
4) **Lấy từng phần**, bơm rửa, kiểm tra ổ răng rồi khâu.
# Vì sao chia răng lại nhẹ cho bệnh nhân hơn?
|Không chia, cố bẩy cả răng|Chia răng rồi lấy từng phần|
|Phải mở nhiều xương|Mở ít xương|
|Lực lớn, dễ gãy chân răng, nặng thì gãy xương hàm|Lực nhỏ, có kiểm soát|
|Thân răng 8 đè vào răng 7|Lấy thân ra trước, răng 7 được giải phóng|
|Chân răng có thể quay ép xuống ống răng dưới|Từng chân đi ra theo hướng cong của nó|
===
# Chia theo kiểu nào?
Kiểu chia đi theo **chỗ đang bị kẹt**. Hỏi câu này trước khi khoan: “Phần nào ra được thì phần còn lại hết kẹt?”
!hinh chia | Hình 2. Đường chia thường dùng cho bốn kiểu nghiêng (nét đỏ). | 37
# Vì sao khoan phải có nước?
Khoan sinh nhiệt. Xương nóng khoảng **47 °C trong một phút** là đã có thể tổn thương[1]. Nước muối làm mát và rửa mạt xương.
Không dùng tay khoan nha khoa thông thường có luồng hơi thổi ra đầu mũi. Hơi có thể chui vào mô mềm gây **tràn khí dưới da**.
# Có cần kháng sinh dự phòng không?
!so 19 người | cần dùng kháng sinh để tránh một ca nhiễm trùng[2] || 46 người | để tránh một ca khô ổ răng[2]
Đó là số liệu ở **người khỏe mạnh** nhổ răng khôn bằng phẫu thuật, mức chắc chắn của bằng chứng còn thấp[2]. Nghĩa là 18 trong 19 người uống mà không được thêm lợi ích đó, lại chịu nguy cơ tiêu chảy, dị ứng và kháng thuốc. Vì vậy không kê theo thói quen. Người suy giảm miễn dịch hoặc có bệnh nền thì tính riêng.
!vd Khi nào nhổ thường là đủ?: Răng khôn mọc thẳng, thân răng lộ hết, chân chụm và thuôn: thường chỉ cần cây bẩy và kềm. Đã bẩy đúng cách mà răng không nhúc nhích thì **dừng lại, chuyển sang chia răng**, đừng tăng lực.
!noi ship:cuoi:noi | Giống giao tủ: tháo ra thì lâu hơn chút, mà khỏi đền cái cửa.
===
!vd Ca ngắn: Răng 48 của Men kẹt nghiêng gần, vị trí B, loại II, chân gần ống răng dưới. // **Trình tự:** gây tê, vạt tam giác phía ngoài, mở xương ngoài và xa. Tách phần thân răng, sau đó tách chân gần khỏi chân xa. Lấy theo thứ tự: thân răng, chân xa, chân gần. // **Tổng cộng:** ba mảnh, 35 phút, hai mũi khâu.
# Năm điều kiểm trước khi khâu
1) **Đủ mảnh chưa?** Ráp các mảnh lại trên khay, xem chóp từng chân có nguyên không.
2) **Răng 7** có lung lay, có bể miếng trám không?
3) **Bờ xương** còn nhọn không? Giũa cho nhẵn.
4) Còn **mô viêm, nang quanh thân răng** không? Mô bất thường thì gửi giải phẫu bệnh.
5) **Cầm máu** tốt chưa, đã bơm rửa kỹ dưới vạt chưa?
# Bệnh nhân hay hỏi: nhổ bốn cái một lần được không?
Được với một số người khỏe mạnh, nhưng sưng và khó ăn cả hai bên. Nhiều bác sĩ chọn làm **từng bên** (trên và dưới cùng bên), để còn một bên mà nhai.
# Hiểu lầm hay gặp
!sai Phải cắt răng là do bác sĩ yếu tay. => Chia răng là kỹ thuật chuẩn. Cố bẩy cả răng mới nguy hiểm.
!sai Khâu càng nhiều, càng kín thì càng mau lành. => Khâu đủ để vạt nằm đúng chỗ. Kín quá thì dịch viêm khó thoát.
!sai Thấy rung và ép nghĩa là tê chưa đủ. => Thuốc tê không chặn hết cảm giác ép. Đau nhói mới cần tê thêm.
!nn Kẹt thì chia răng, đừng cố bẩy. // Tránh phía trong vì có thần kinh lưỡi. // Khoan có nước, đếm đủ mảnh, rửa rồi mới khâu.
'''
