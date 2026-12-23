from nc import *
SO, MAU = 4, '#1398C7'
HOI = ['Cạo vôi rồi', 'răng có *yếu đi* không?']
TUA = 'Bức tường giả'
RCUA = 'M-36,-72 C-30,-84 30,-84 36,-72 C41,-32 36,0 25,20 C20,60 10,104 0,108 C-10,104 -20,60 -25,20 C-36,0 -41,-32 -36,-72 Z'
def h_kehai():
    s = nen(330)
    for i, (t, u) in enumerate((('Trước khi cạo', 'cao răng lấp kín kẽ, nướu sưng che thêm'), ('Vài tuần sau khi cạo', 'nướu xẹp xuống, kẽ hở có sẵn lộ ra'))):
        x = 20 + i * 490; w = 470; k = 118; X = [x + w / 2 + (j - 1.5) * k for j in range(4)]; nd = R(x, 84, w, 150, 0, '#8A4A55', K0, 0) + ''.join(G(f'translate({a:.0f},146) scale(1.62,1.42)', P(RCUA, '#FFFDF6', INK, 3.4)) for a in X)
        yb, yn = (150, 196) if i == 0 else (186, 214)
        d = f'M{x-6},{yb+6} L{X[0]-k/2:.0f},{yb} ' + ' '.join(f'C{a-k*.3:.0f},{yn+14} {a+k*.3:.0f},{yn+14} {a+k/2:.0f},{yb}' for a in X) + f' L{x+w+6},{yb+6} V300 H{x-6} Z'
        nd += P(d, NVIEM if i == 0 else NUOU, INK, 5)
        if i == 0: nd += ''.join(P(f'M{a+k/2-30:.0f},126 l10,-14 l12,8 l12,-12 l12,8 l12,16 l4,34 l-12,14 l-14,-4 l-12,8 l-14,-10 l-10,-20 Z', VOI, INK, 4.5) for a in X[:3])
        s += o4(x, 16, w, 246, nd) + L(t, x + w / 2, 292, 26, 'middle', dam=800) + L(u, x + w / 2, 319, 20.5, 'middle', dam=500)
    return 1000, 330, s
def h_dauc():
    s = nen(300)
    for i, (t, u) in enumerate((('Đúng', 'áp cạnh bên, nhẹ tay, luôn di chuyển'), ('Sai', 'chĩa mũi nhọn, ấn mạnh, đứng một chỗ'))):
        x = 20 + i * 490; w = 470; T_ = Rang(x + 96, -10, 96, 560, 110); nd = T_.mo(1, x + w + 6, 260, 150, 24, 214, 0) + T_.mo(-1, x - 6, 260, 150, 24, 214, 0) + T_.ve(5, tuy=False) + (T_.voi(1, 84, 146, .16) if i == 0 else P(f'M{x+190},104 l12,6 l-10,8 l12,8 l-10,6', K0, D0, 5))
        tay = P('M0,0 C10,-40 34,-52 62,-58 L190,-96', K0, INK, 20) + P('M0,0 C10,-40 34,-52 62,-58 L190,-96', K0, '#D5DCE5', 11) + P('M96,-70 L230,-108', K0, INK, 40) + P('M98,-70 L230,-108', K0, '#8CC3C9', 30)
        nd += G(f'translate({x+(212 if i==0 else 204)},{(150 if i==0 else 116)}) rotate({-14 if i==0 else 52})', tay) + (mui(x + 262, 176, 0, -40, '#5FB79C', 7) if i == 0 else '')
        s += o4(x, 16, w, 216, nd) + C(x + w - 38, 50, 21, '#5FB79C' if i == 0 else D0, INK, 4) + (P(f'M{x+w-48},50 l8,9 l14,-18', K0, '#fff', 6) if i == 0 else P(f'M{x+w-46},42 l16,16 M{x+w-30},42 l-16,16', K0, '#fff', 6)) + L(t, x + w / 2, 262, 26, 'middle', dam=800) + L(u, x + w / 2, 288, 20.5, 'middle', dam=500)
    return 1000, 300, s
HINH = dict(kehai=h_kehai, dauc=h_dauc)
GIAI = '''
> Không. Cao răng **không giữ răng đứng vững**. Nó che chỗ mất nướu, mất xương **đã có từ trước**. Lấy cao răng đi ta mới thấy kẽ hở, và nướu mới lành được. Răng có thể **ê vài tuần** rồi bớt.
# Kẽ hở ở đâu ra?
!hinh kehai | Hình 1. Cùng một hàm răng cửa dưới, trước và sau khi lấy cao răng. | 47
1) Nha chu làm xương và **nhú nướu** (phần nướu hình tam giác giữa hai răng) tụt xuống. Kẽ hở có từ lúc đó.
2) Cao răng đóng vào lấp kẽ. Nướu viêm phù lên che thêm một phần.
3) Cạo xong, cao răng mất, nướu xẹp. Kẽ hở **lộ ra** chứ không phải mới sinh ra.
Răng lung lay sau khi cạo cũng vậy. Cao răng nối các răng thành một khối, che đi chuyện răng đã yếu sẵn vì mất xương.
# Vì sao cạo xong lại ê?
**Chân răng không có men.** Trước đó cao răng và mô viêm che chân răng lại. Lấy đi thì **ống ngà** hở ra. Gặp lạnh, dịch trong ống dịch chuyển và gây buốt.
!so 62,5–90% | bị ê một ngày sau khi làm sạch chân răng[1] || 52,6–55% | còn ê sau một tuần[1] || 1–3 tuần | là lúc ê nhiều nhất, sau đó giảm dần[2]
Đây là số liệu ở người **có nha chu, phải làm sạch dưới nướu**. Chỉ cạo trên nướu thì chân răng ít bị lộ hơn.
===
# Cạo vôi có làm mòn men không?
Máy siêu âm rung rất nhanh làm cao răng nứt và bong ra, nước phun làm mát và rửa trôi. Men cứng hơn cao răng nhiều. Làm đúng cách thì men gần như không mất gì đáng kể. **Chân răng** mềm hơn nên cần nhẹ tay hơn.
!hinh dauc | Hình 2. Cách đặt đầu cạo quyết định chuyện có làm xước chân răng hay không. | 43
# Bao lâu cạo một lần?
Nhiều nơi hẹn **6 tháng**. Một tổng quan Cochrane năm 2018 có kết quả đáng chú ý:
- Ở người lớn **không có nha chu nặng** và vẫn đi khám đều, cạo theo lịch định kỳ gần như **không khác** gì về viêm nướu và độ sâu túi sau 2–3 năm. Cao răng có ít hơn một chút[3].
- Kết quả này **không áp dụng** cho người có nha chu. Nhóm này cần tái khám **3 tới 12 tháng** một lần, tùy nguy cơ[4].
Vậy nên hẹn theo **nguy cơ từng người**: hút thuốc, đái tháo đường, cao răng đóng nhanh, túi sâu thì hẹn dày hơn. Giáo trình Sinh học miệng trong app ghi mốc 6 tháng. Đi thi nhớ theo bài giảng của trường.
!noi bay:lolang:noi | Vậy tui một năm cạo một lần được không cô?
!noi tuy:thuong:noi | Chú có túi sâu với tiểu đường nên ba tháng gặp con một lần nghen.
!nn Kẽ hở có sẵn, cao răng chỉ che lại. // Ê vì chân răng lộ ống ngà, vài tuần sẽ bớt. // Lịch cạo vôi tùy nguy cơ mỗi người.
===
!vd Ca ngắn: Cô Tư cạo vôi hôm qua, sáng nay uống trà đá thấy buốt răng cửa dưới, sợ răng hư. Khám: thổi hơi thấy ê vài giây rồi hết, răng không lung lay, không sâu, nướu bớt đỏ. // **Nhận định:** ê chân răng sau cạo vôi. // **Dặn:** kem cho răng nhạy cảm, bôi một lớp mỏng rồi để yên, tránh đồ quá lạnh và quá chua vài tuần, vẫn chải kỹ. // **Quay lại sớm nếu:** đau tự phát, đau về đêm, buốt kéo dài cả phút.
# Trước khi cạo, hỏi và làm gì?
1) Hỏi **thuốc chống đông**, bệnh máu, bệnh gan, đái tháo đường.
2) Hỏi **bệnh tim**: van nhân tạo hoặc từng viêm nội tâm mạc thì cần bàn với bác sĩ tim về kháng sinh dự phòng.
3) Cho súc miệng sát khuẩn, đeo kính bảo vệ, dùng ống hút mạnh để bớt hơi sương.
4) Báo trước ba chuyện: có thể **chảy máu**, có thể **ê**, có thể **thấy kẽ hở**.
# Hiểu lầm hay gặp
!sai Cạo vôi một lần là phải cạo hoài. => Cao răng đóng lại do mảng bám còn, không phải do lần cạo trước.
!sai Cạo vôi làm răng trắng ra. => Cạo vôi lấy vết dính bên ngoài. Màu thật của răng không đổi.
!sai Có thai không được cạo vôi. => Được, và nên làm khi nướu viêm. Ba tháng giữa thường dễ chịu nhất.
!noi tu:cuoi:cuoito | Biết vậy tui cạo từ hồi còn con gái rồi.
'''
