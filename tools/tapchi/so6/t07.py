from ts import *
SO, MAU = 7, VANG
HOI = ['Niềng mà lười chải', 'thì *sao*?']
TUA = 'Mấy ô vuông trắng'
def cuarangn(cx, yt, a, h, mau='#FFFDF6'): return G(f'translate({cx},{yt}) scale(1,-1)', cuarang(0, 0, a, h, 6, mau))
KEMR = '#F3E4BE'
def h_vung():
    s = nen(400); W_ = 318
    for i, (t, p) in enumerate((('Chỗ mảng bám nằm lại', 'quanh đế và sát nướu'), ('Tháo mắc cài ra', 'ô vuông sạch, viền trắng đục'), ('Nếu để lâu hơn', 'men sụp, thành lỗ sâu'))):
        x = 14 + i * 327; c = x + W_ / 2; nd = P(f'M{x-6},6 H{x+W_+6} V74 Q{c},30 {x-6},74 Z', NUOU, INK, 5) + cuarangn(c - 196, 62, 88, 232, KEMR) + cuarangn(c + 196, 62, 88, 232, KEMR) + cuarangn(c, 56, 92, 244, KEMR)
        if i == 0: nd += P(f'M{c-66},84 C{c-30},74 {c+30},74 {c+66},84 C{c+64},112 {c+30},118 {c},116 C{c-30},118 {c-64},112 {c-66},84 Z', '#E6D27F', INK, 4) + P(f'M{c-64},140 C{c-40},128 {c+40},128 {c+64},140 V214 C{c+40},226 {c-40},226 {c-64},214 Z', '#E6D27F', INK, 4) + P(f'M{x-6},176 H{x+W_+6}', K0, INK, 13) + P(f'M{x-6},176 H{x+W_+6}', K0, '#C6D0DB', 7) + mcv(c, 176, 2.5)
        else:
            nd += P(f'M{c-68},120 C{c-40},104 {c+40},104 {c+68},120 V228 C{c+40},242 {c-40},242 {c-68},228 Z M{c-40},142 H{c+40} V208 H{c-40} Z', '#FFFFFF', '#CFC4AE', 5, 'fill-rule="evenodd"') + P(f'M{c-56},128 l8,-6 M{c-56},150 l10,-8 M{c+48},150 l10,-8 M{c+48},210 l10,-8 M{c-56},218 l10,-8 M{c-20},230 l10,-8 M{c+16},230 l10,-8 M{c-14},126 l10,-8 M{c+20},126 l10,-8', K0, '#D9CFBB', 4)
            if i == 2: nd += P(f'M{c-52},212 C{c-30},204 {c+4},208 {c+10},220 C{c+4},238 {c-34},240 {c-52},230 Z', '#8A5A3A', INK, 5) + P(f'M{c-40},218 q16,-6 30,2', K0, '#5E3B24', 4)
        s += o4(x, 12, W_, 312, nd, '#7E3A48') + L(t, c, 356, 25, 'middle', dam=800) + L(p, c, 386, 21, 'middle', dam=600)
    return 1000, 400, s
def h_chai():
    s = nen(350); W_ = 318
    for i, (t, p) in enumerate((('1. Phía trên mắc cài', 'lông nghiêng về viền nướu'), ('2. Phía dưới mắc cài', 'lông hất ngược lên'), ('3. Dưới dây cung', 'bàn chải kẽ luồn dọc'))):
        x = 14 + i * 327; c = x + W_ / 2; nd = P(f'M{x-6},6 H{x+W_+6} V70 Q{c+80},48 {c},68 Q{c-80},48 {x-6},70 Z', NUOU, INK, 5) + cuarangn(c - 80, 58, 76, 190) + cuarangn(c + 80, 58, 76, 190) + P(f'M{x-6},160 H{x+W_+6}', K0, INK, 13) + P(f'M{x-6},160 H{x+W_+6}', K0, '#C6D0DB', 7) + mcv(c - 80, 160, 1.7) + mcv(c + 80, 160, 1.7)
        if i == 0: nd += G(f'translate({c-78},104) rotate(-20)', R(-34, -10, 68, 34, 8, '#4DA48C', INK, 5) + R(26, -2, 240, 18, 8, '#4DA48C', INK, 5) + R(-28, -38, 56, 32, 3, '#fff', INK, 4) + P('M-14,-36 V-8 M0,-36 V-8 M14,-36 V-8', K0, '#8FB7C9', 4))
        elif i == 1: nd += G(f'translate({c-78},216) rotate(14)', R(-34, -4, 68, 34, 8, '#4DA48C', INK, 5) + R(26, 4, 240, 18, 8, '#4DA48C', INK, 5) + R(-28, -32, 56, 32, 3, '#fff', INK, 4) + P('M-14,-30 V-2 M0,-30 V-2 M14,-30 V-2', K0, '#8FB7C9', 4))
        else: nd += P(f'M{c},84 V244', K0, INK, 8) + ''.join(P(f'M{c-18},{y} L{c+18},{y-8}', K0, '#4DA48C', 5) for y in range(96, 222, 11)) + R(c - 13, 236, 26, 60, 10, '#E9A84C', INK, 5) + mui(c + 46, 246, 0, -60, D0, 8)
        s += o4(x, 12, W_, 262, nd, '#7E3A48') + L(t, c, 306, 25, 'middle', dam=800) + L(p, c, 336, 21, 'middle', dam=600)
    return 1000, 350, s
HINH = dict(vung=h_vung, chai=h_chai)
GIAI = '''
> Bản thân mắc cài không làm sâu răng. **Mảng bám nằm lại quanh mắc cài** mới làm. Dấu đầu tiên là **đốm trắng đục** (white spot lesion): men bị mất khoáng. Lúc này còn cứu được một phần. Để thành lỗ thì phải trám. Đeo khay mà uống ngọt cũng y như vậy.
# Mấy ô vuông trắng từ đâu ra?
!hinh vung | Hình 1. Chỗ được đế mắc cài che thì còn nguyên màu, xung quanh trắng đục. | 57
1) Mảng bám ăn đường, thả axit. Axit thấm qua mặt men, lấy khoáng ở **lớp dưới mặt**.
2) Men có nhiều lỗ li ti chứa nước nên ánh sáng tán ra, nhìn thấy **trắng đục như phấn**.
3) Chuyện này lẹ lắm: đốm trắng có thể nhìn thấy được chỉ sau khoảng **bốn tuần** để mảng bám nằm yên[1].
!so 45,8% | mọc thêm đốm trắng trong lúc niềng[2] || 68,4% | có đốm trắng khi đếm ở người niềng[2]
# Răng nào dễ dính nhất?
- **Răng cửa bên và răng nanh hàm trên**: gần viền nướu, khoảng trống trên mắc cài hẹp.
- Người có sẵn răng sâu, hay **ăn vặt, uống ngọt**, chải qua loa.
- Người **ít nước bọt**: ngủ há miệng, đang uống một số thuốc.
===
# Chải sao cho tới?
!hinh chai | Hình 2. Hàm trên. Ba động tác, làm hết ba mới tính là một lượt. | 50
- Chải **ít nhất 2 lần mỗi ngày**, tối trước khi ngủ là lần quan trọng nhất. Ăn trưa xong mà không chải được thì súc nước cho trôi thức ăn.
- Kem có fluor **1.000–1.500 ppm**, nhổ bọt ra, **đừng súc lại** nhiều nước.
- Tăm nước giúp trôi thức ăn, không thay được bàn chải.
- Soi gương: chân mắc cài phải **sáng**, thấy rõ viền kim loại.
# Fluor giúp được tới đâu?
|Cách|Bằng chứng|
|**Súc miệng fluor**|Giảm thêm chừng 7 người bị đốm trắng trên 100 người[3]|
|**Bọt fluor đậm đặc** do bác sĩ bôi|Có thể có ích, độ tin cậy thấp[4]|
|**Kem fluor nồng độ cao** (5.000 ppm)|Có thể hơn kem thường, độ tin cậy thấp[4]. Chỉ dùng khi bác sĩ kê|
Không loại nào bù được cho việc **không chải**.
!noi be:gian:noi | Chú Men chải ba động tác chưa? Con mới đếm có hai!
!noi men:lolang:noi | Bé này sau làm thanh tra chắc luôn.
===
# Đeo khay thì ăn uống sao?
- Đang đeo khay: chỉ uống **nước lọc**. Khay giữ nước ngọt sát mặt răng và chặn nước bọt vào rửa.
- Ăn hoặc uống ngọt: **tháo ra**, xong thì chải rồi mới đeo lại.
- Rửa khay bằng nước mát và bàn chải mềm mỗi ngày.
# Lỡ có đốm trắng rồi thì sao?
1) Làm sạch và dùng fluor nồng độ thường. Nhiều đốm **mờ bớt** trong vài tháng đầu sau khi tháo mắc cài.
2) Còn thấy rõ thì hỏi bác sĩ về **thấm nhựa** (resin infiltration) hoặc **vi mài** (microabrasion).
3) **Khoan tẩy trắng.** Răng trắng lên thì đốm có khi càng nổi, và men đang yếu dễ ê.
!vd Ca ngắn: Nữ 15 tuổi, niềng 10 tháng. Nướu sưng trùm chân mắc cài, sáu răng trước có viền trắng đục. Em nói “bữa nào mệt thì khỏi chải”. // **Việc trước tiên không phải siết dây.** Lấy dây ra, làm sạch, chỉ lại cách chải trên miệng em, bôi fluor. // **Hẹn 2–4 tuần:** sạch thì kéo tiếp. Vẫn bẩn thì bàn thẳng với gia đình về **tháo sớm**. Răng hơi lệch mà lành vẫn hơn răng đều mà sâu.
!sai Đốm trắng là keo dán còn sót. => Keo thì cộm và cạo được. Đốm mất khoáng thì **nằm trong men**, thổi khô càng rõ.
!nn Trắng đục là sâu răng giai đoạn sớm. // Chải ba phía: trên, dưới, dưới dây. // Đeo khay: chỉ nước lọc.
!sai Niềng thì khỏi đi cạo vôi, chờ tháo rồi làm một lần. => Càng niềng càng phải làm sạch định kỳ. Lịch hẹn tùy từng người.
'''
