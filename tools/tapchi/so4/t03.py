from nc import *
SO, MAU = 3, VANG
HOI = ['*Cao răng*', 'ở đâu ra?']
TUA = 'Cục đá sau răng cửa'
def h_buoc():
    s = nen(310); r = random.Random(4)
    for i, (t, u) in enumerate((('Màng thụ đắc', 'vài phút'), ('Mảng bám', 'vài giờ tới vài ngày'), ('Bắt đầu lắng khoáng', 'từ 24–72 giờ'), ('Cao răng', 'trung bình 12 ngày'))):
        x = 20 + i * 243; w = 230; nd = R(x, 176, w, 70, 0, '#FFFDF6', INK, 5) + P(f'M{x+20},{206} h50 M{x+110},{220} h70', K0, '#DDE7EF', 5) + R(x - 4, 166, w + 8, 12, 0, '#F3C6B8', INK, 3)
        def bang(m, h, n=5): return P(f'M{x-4},168 V{168-h*.7:.0f} ' + ' '.join(f'Q{x+w*(k+.5)/n:.0f},{168-h*(1.25 if k%2 else 1):.0f} {x+w*(k+1)/n:.0f},{168-h*.7:.0f}' for k in range(n)) + f' V168 Z', m, INK, 4.5)
        if i == 0: nd += ''.join(P(f'M{x+20+k*36},{120+r.randint(-14,14)} q8,-10 16,0 t16,0', K0, '#C98A7A', 5) for k in range(6)) + ''.join(mui(x + 50 + k * 64, 130, 0, 18, '#E59A86', 5) for k in range(3))
        if i == 1: nd += bang('#EBDD9A', 62) + ''.join(vk_(x + 28 + k * 34, 138 - (k % 2) * 22, .72, ('#7BC950', '#E0B34A', '#8C6BB1')[k % 3]) for k in range(6))
        if i == 2: nd += bang('#E6D27F', 74) + ''.join(vk_(x + 34 + k * 48, 134 - (k % 2) * 18, .6) for k in range(4)) + ''.join(P(f'M{x+22+k*30},{152-(k*17)%34} l7,-9 l7,9 l-7,9 Z', '#fff', INK, 2.6) for k in range(7)) + ''.join(mui(x + 74 + k * 52, 34, 0, 26, '#5EA9DC', 6) for k in range(2)) + L('Ca, P', x + w - 12, 60, 21, 'end', dam=800, f=X0)
        if i == 3: nd += P(f'M{x-4},168 V100 l26,-18 l22,12 l30,-22 l28,16 l34,-14 l26,20 l34,-12 l40,18 V168 Z', VOI, INK, 5) + P(f'M{x+34},{140} l18,-14 M{x+92},{126} l20,12 M{x+156},{144} l16,-14', K0, '#A5854A', 4) + bang('#EBDD9A', 0) + ''.join(vk_(x + 34 + k * 54, 74 - (k % 2) * 6, .62, ('#7BC950', '#8C6BB1')[k % 2]) for k in range(4))
        s += o4(x, 16, w, 226, nd, '#EAF4F8') + C(x + 26, 42, 17, INK, K0, 0) + L(str(i + 1), x + 26, 50, 22, 'middle', '#fff', 800) + L(t, x + w / 2, 272, 22.5, 'middle', dam=800) + L(u, x + w / 2, 298, 20, 'middle', dam=500)
    return 1000, 310, s
def h_td():
    T_ = Rang(500, 24, 142, 520, 110); y1 = 330; nd = T_.mo(-1, 14, y1, 138, 24, 212, .7) + T_.mo(1, 986, y1, 130, 118, 288, .9) + T_.ve(5) + T_.voi(-1, 84, 150, .2) + G('', T_.voi(1, 152, 238, .17).replace(diu(VOI), '#6B5140'))
    return 1000, 350, nen(350) + o4(20, 14, 960, 322, nd) + dan(316, 84, 396, 116) + L('Cao răng trên nướu', 32, 52, 24, dam=800) + L('vàng nhạt, khoáng từ nước bọt', 32, 80, 20.5, dam=500) + dan(716, 84, 612, 196) + L('Cao răng dưới nướu', 968, 46, 24, 'end', dam=800) + L('nâu đen, khoáng từ dịch nướu', 968, 74, 20.5, 'end', dam=500)
HINH = dict(buoc=h_buoc, td=h_td)
GIAI = '''
> Cao răng (vôi răng) là **mảng bám đã hóa đá**. Mảng bám nằm lâu sẽ hút **canxi và phốt phát** từ nước bọt rồi cứng lại. Bàn chải lấy được mảng bám mềm, không lấy được cao răng.
# Bốn bước thành đá
!hinh buoc | Hình 1. Từ mặt răng sạch tới cao răng. Trên mặt cao răng luôn có một lớp mảng bám sống. | 45
1) Răng vừa sạch thì protein trong nước bọt phủ lên một lớp màng mỏng, gọi là **màng thụ đắc**.
2) Vi khuẩn bám vào màng, nhân lên thành **mảng bám**.
3) Nước bọt có nhiều canxi và phốt phát hơn mức hòa tan được. Đây là lực đẩy cho khoáng **lắng vào mảng bám**[1].
4) Các tinh thể canxi phốt phát lớn dần, dính vào nhau thành **cao răng**.
Mốc 24–72 giờ và 12 ngày là số trung bình trong sách[3]. Mỗi người nhanh chậm khác nhau nhiều.
# Vì sao hay đóng ở mặt trong răng cửa dưới?
Vì **ống tuyến nước bọt dưới hàm** đổ ra ngay đó. Chỗ thứ hai là **mặt ngoài răng cối lớn trên**, đối diện lỗ ống tuyến mang tai. Hai chỗ này có nhiều nước bọt mới, nhiều khoáng nhất[2].
!noi bay:cuoi:noi | Vậy là nước bọt tui giàu canxi, cũng đáng mừng chớ!
!noi nga:lim:noi | Mừng gì chú. Lát cô Tủy cạo nửa tiếng.
===
# Trên nướu và dưới nướu
!hinh td | Hình 2. Hai loại cao răng nằm ở hai chỗ khác nhau. | 50
|So sánh|Trên nướu|Dưới nướu|
|Nhìn thấy không?|Thấy bằng mắt|Nằm trong túi, phải thăm dò hoặc coi phim|
|Màu|Vàng nhạt tới trắng, dễ ngả màu trà, thuốc lá|Nâu sẫm tới đen|
|Khoáng từ đâu?|Nước bọt|Dịch nướu và dịch viêm|
|Lấy ra|Dễ hơn|Cứng, bám chắc, khó hơn|
# Cao răng có tự gây viêm không?
Bản thân cục đá không phải thủ phạm chính. Thủ phạm là **lớp mảng bám sống** luôn phủ trên mặt nó[2]. Mặt cao răng xù xì nên mảng bám mới đậu rất nhanh, lại nằm ngay sát nướu. Vì vậy phải lấy cao răng đi thì nướu mới có cơ hội lành.
!nn Mảng bám + khoáng của nước bọt = cao răng. // Hay gặp ở mặt trong răng cửa dưới, mặt ngoài răng cối lớn trên. // Cao răng là chỗ ở của mảng bám.
===
!vd Ca ngắn: Cô Tư thấy “cục cứng” sau răng cửa dưới. Khám: mảng vàng nhạt nối liền mặt trong răng 33 tới 43, sát nướu, cây thăm gõ nghe cứng. Nướu bên dưới đỏ. // **Phân biệt với răng mọc thêm:** cao răng không có hình răng, bám vòng theo cổ răng, mặt nhám. // **Xử trí:** cạo vôi, đánh bóng, chỉ cách đặt bàn chải **dựng đứng** cho mặt trong răng cửa dưới.
# Làm sao cho cao răng chậm đóng lại?
- **Lấy mảng bám mỗi ngày.** Không có mảng bám thì khoáng không có chỗ lắng.
- Kem đánh răng **ngừa cao răng** có pyrophosphat hoặc muối kẽm, giúp chậm tạo cao răng mới **trên nướu**[1]. Kem không làm tan cao răng cũ.
- Để ý hai chỗ hay đóng khi tự soi gương.
# Bệnh nhân hay hỏi: tự cạo ở nhà được không?
Không nên. Đầu cạo nhọn dễ trượt vào nướu, làm xước chân răng. Tự cạo cũng chỉ lấy được phần nhìn thấy. Phần nằm dưới nướu, chỗ quan trọng hơn, vẫn còn.
# Hiểu lầm hay gặp
!sai Uống nhiều canxi nên bị cao răng. => Cao răng cần mảng bám để đóng vào. Chế độ ăn đủ canxi không phải nguyên nhân.
!sai Ngậm chanh hay giấm cho tan cao răng. => Axit hòa tan cả **men răng**. Răng mòn và ê, cao răng vẫn còn.
!sai Cao răng là lớp bảo vệ răng. => Nó giữ mảng bám sát nướu, làm nướu viêm hoài.
!noi be:to:noi | Mai con khoe ở lớp: răng mình cũng biết làm đá!
'''
