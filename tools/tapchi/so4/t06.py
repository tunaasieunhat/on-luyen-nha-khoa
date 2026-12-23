from nc import *
SO, MAU = 6, '#5F6B7E'
HOI = ['Hút thuốc mà nướu', '*không chảy máu*?']
TUA = 'Cái chuông bị tắt'
def h_mach():
    s = nen(360)
    for i, (t, u) in enumerate((('Không hút thuốc', 'viêm lộ ra ngoài: đỏ, phù, chảy máu'), ('Hút thuốc', 'viêm bị che: nướu nhạt, săn, không chảy máu'))):
        x = 20 + i * 490; w = 470; T_ = Rang(x + 118, 26, 112, 470, 84); y1 = 292; ym, tui, yx = (104, 58, 206) if i == 0 else (104, 100, 256)
        nd = T_.mo(-1, x - 6, y1, ym, tui, yx, 1 - i, mau=None if i == 0 else '#E7C3BF') + T_.mo(1, x + w + 6, y1, ym, tui, yx, 1 - i, mau=None if i == 0 else '#E7C3BF', mach=False) + T_.ve(5) + T_.mang(1, 78, ym + tui * .7, .09)
        X = lambda d: x + 118 + d
        if i == 0: nd += P(f'M{X(360)},{250} C{X(270)},{226} {X(180)},{214} {X(108)},{150} M{X(250)},{222} q-40,-8 -70,-46 M{X(300)},{234} q-10,-34 -60,-62', K0, INK, 15) + P(f'M{X(360)},{250} C{X(270)},{226} {X(180)},{214} {X(108)},{150} M{X(250)},{222} q-40,-8 -70,-46 M{X(300)},{234} q-10,-34 -60,-62', K0, '#D3313A', 9) + giot(X(112), 66, 1.2) + giot(X(140), 88, .85) + ''.join(C(X(a), b, 9, '#E9E3F6', INK, 3) + C(X(a) - 2, b, 3.4, '#9C88C9', K0, 0) for a, b in ((116, 186), (150, 160), (196, 186), (172, 214)))
        else: nd += P(f'M{X(360)},{250} C{X(270)},{232} {X(190)},{226} {X(118)},{168} M{X(260)},{234} q-40,-10 -60,-40', K0, '#A8484A', 4.5) + C(X(210), 214, 9, '#E9E3F6', INK, 3) + C(X(208), 214, 3.4, '#9C88C9', K0, 0) + G(f'translate({X(268)},{84}) scale(.62)', P('M-58,34 C-84,30 -82,-8 -56,-10 C-58,-44 -20,-60 -2,-42 C16,-66 58,-52 52,-20 C80,-20 82,20 58,30 C52,52 22,50 12,38 C0,54 -30,54 -36,38 C-44,44 -54,42 -58,34 Z', '#B9B5BD', INK, 7))
        s += o4(x, 14, w, 276, nd) + L(t, x + w / 2, 320, 27, 'middle', dam=800) + L(u, x + w / 2, 347, 20.5, 'middle', dam=500)
        if i: s += R(x + 268, 158, 168, 34, 8, '#fff', INK, 3) + L('túi sâu, ít máu', x + 352, 182, 20, 'middle', dam=800) + P(f'M{x+268},176 L{x+208},178', K0, INK, 3)
        else: s += R(x + 300, 158, 140, 34, 8, '#fff', INK, 3) + L('mạch giãn', x + 370, 182, 20, 'middle', dam=800) + P(f'M{x+340},192 L{x+322},208', K0, INK, 3)
    return 1000, 360, s
def h_bop():
    s = nen(250); X = lambda v: 330 + v * 15.5
    for v in (0, 10, 20, 30, 40): s += P(f'M{X(v)},36 V196', K0, '#E3D8C4', 3) + L(f'{v}%', X(v), 224, 20, 'middle', dam=600)
    for k, (t, v, m) in enumerate((('Lúc còn hút', 16, '#A9B0BC'), ('Bỏ được 4–6 tuần', 32, '#D9574E'))): y = 48 + k * 74; s += L(t, 312, y + 36, 23, 'end', dam=800) + R(X(0), y, X(v) - X(0), 54, 10, m, INK, 4.5) + L(f'{v}%', X(v) + 14, y + 37, 27, dam=800)
    return 1000, 250, s + P(f'M{X(0)},32 V200', K0, INK, 5)
HINH = dict(mach=h_mach, bop=h_bop)
GIAI = '''
> Nướu không chảy máu **chưa chắc là khỏe**. Khói thuốc làm nướu ít chảy máu dù bên dưới đang viêm và mất xương. Vì vậy người hút thuốc hay được phát hiện **trễ**. Muốn biết phải **đo túi và chụp phim**.
# Khói thuốc tắt chuông báo bằng cách nào?
!hinh mach | Hình 1. Cùng một lượng mảng bám, hai kiểu phản ứng khác nhau. | 51
- **Phản ứng mạch máu yếu đi.** Nicotin gây co mạch. Ở người hút lâu năm, mạch máu trong nướu giãn ít hơn khi bị viêm.
- **Nướu dày và xơ.** Màu hồng nhạt hoặc hơi xám, nhìn tưởng khỏe.
- **Bạch cầu làm việc kém.** Vi khuẩn trong túi được yên hơn.
- **Lành chậm.** Sau khi làm sạch, túi giảm ít hơn so với người không hút.
# Ít chảy máu hơn mà bệnh nhiều hơn
!so Gần một nửa | là mức giảm odds chảy máu ở chỗ nướu lành của người hút trên 10 điếu mỗi ngày[1] || Khoảng 4 lần | là odds bị nha chu của người đang hút so với người chưa từng hút[2]
**Odds** là tỷ số giữa có và không, dùng để so hai nhóm người. Người đã bỏ thuốc thì con số thứ hai xuống còn khoảng **1,7 lần**[2].
===
# Đừng để vẻ ngoài đánh lừa
|Nhìn thấy|Dễ tưởng là|Thật ra có thể là|
|Nướu hồng, săn, không chảy máu|Nướu khỏe|Viêm bị che, phải đo túi|
|Răng dài ra, hở kẽ|Do tuổi tác|Mất xương và tụt nướu|
|Vết nâu đen trên răng|Chỉ xấu thôi|Mặt nhám, giữ mảng bám|
|Đau lại hoài sau khi chữa|Bác sĩ làm chưa kỹ|Lành chậm vì còn hút|
# Bỏ thuốc rồi nướu ra sao?
Có một nghiên cứu nhỏ theo dõi 27 người bỏ thuốc. Họ chải răng sạch hơn, vậy mà nướu lại **chảy máu nhiều hơn** trong vài tuần đầu.
!hinh bop | Hình 2. Tỷ lệ chỗ chảy máu khi đo túi, trước và sau khi bỏ thuốc[3]. | 32
Nghe thì lạ, nhưng đây là dấu hiệu **nướu phản ứng trở lại**. Phải dặn trước, nếu không bệnh nhân sẽ tưởng bỏ thuốc làm hư nướu rồi hút lại.
Về lâu dài thì có lợi. Trong một nghiên cứu kéo dài 12 tháng, người bỏ được thuốc có túi **nông đi nhiều hơn** người hút tiếp, dù cùng được chữa nha chu như nhau[4].
!noi ship:lolang:noi | Vậy thấy ra máu là em phải mừng hả cô?
!noi tuy:cuoi:noi | Mừng, rồi tới gặp cô để làm sạch. Chuông kêu là để mình đi chữa cháy.
!nn Không chảy máu chưa phải là khỏe. // Người hút thuốc luôn phải đo túi, chụp phim. // Bỏ thuốc: vài tuần đầu có thể ra máu nhiều hơn, về sau có lợi.
===
!vd Ca ngắn: Anh Shipper, 27 tuổi, hút 10 điếu mỗi ngày từ năm 17 tuổi. Không than phiền gì. Nướu hồng nhạt, săn. Chỉ 8% số chỗ chảy máu. Túi 6–7 mm ở răng 16, 26 và răng cửa dưới, mất bám dính 5–6 mm. Phim: tiêu xương tới giữa chân răng. // **Chẩn đoán:** viêm nha chu giai đoạn III, độ C. // **Bài học:** nếu chỉ nhìn nướu và hỏi “có chảy máu không” thì đã bỏ sót.
# Nói chuyện bỏ thuốc trong ba phút
1) **Hỏi:** hút mấy điếu một ngày? Ngủ dậy bao lâu thì hút điếu đầu? Từng bỏ lần nào chưa?
2) **Khuyên rõ:** “Bỏ thuốc là việc có lợi nhất anh làm được cho nướu.”
3) **Cho thấy:** đưa phim và con số túi của chính họ, đừng dọa chung chung.
4) **Giúp:** hẹn ngày bỏ, giới thiệu nơi tư vấn cai thuốc, hỏi lại ở mỗi lần tái khám.
# Hiểu lầm hay gặp
!sai Hút ít thì không sao. => Nguy cơ tăng theo số điếu[2]. Ít thì đỡ hơn nhiều, nhưng vẫn cao hơn không hút.
!sai Đổi qua thuốc lá điện tử là hết hại nướu. => Phần lớn vẫn có nicotin, và dữ liệu lâu dài còn thiếu. Đích đến là bỏ hẳn.
!sai Hút hai mươi năm rồi, bỏ cũng vậy. => Bỏ lúc nào cũng có lợi cho nướu, tim và phổi.
!nn Hỏi về thuốc lá ở mọi lần khám nha chu. // Cho xem con số của chính họ. // Dặn trước chuyện chảy máu trong vài tuần đầu.
!noi ship:cuoi:cuoito | Bỏ thuốc một tháng, em dư tiền mua ba mươi chén chè!
'''
