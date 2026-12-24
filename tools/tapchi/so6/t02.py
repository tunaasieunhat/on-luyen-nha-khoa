from ts import *
SO, MAU = 2, BACHA
HOI = ['Răng nằm trong xương,', 'sao *chạy* được?']
TUA = 'Dời nhà trong xương'
def h_epcang():
    s = nen(470); y0, yb = 150, 440; r = random.Random(3)
    s += R(20, y0, 960, 306, 0, '#F1DFB2', K0, 0)
    for _ in range(60):
        x, y = 40 + 900 * r.random(), y0 + 176 + 110 * r.random()
        if x < 330 or x > 740: s += E(x, y, 13, 8, '#E3C98C', '#CDAE6B', 3)
    tr_, ph = bez((384, y0 - 4), (382, y0 + 110), (420, y0 + 230), (480, 436), 20), bez((610, y0 - 4), (610, y0 + 110), (570, y0 + 230), (526, 436), 20)
    ep = [(a - 13 - (15 if k % 4 == 2 else 7 if k % 2 else 0), b) for k, (a, b) in enumerate(tr_)]; cg = [(a + 46, b) for a, b in ph]
    s += P(tr2(ep) + f' Q503,462 {cg[-1][0]:.0f},{cg[-1][1]:.0f} ' + tr2(cg[::-1]).replace('M', 'L', 1) + ' Z', '#F6CFC9', '#B8955A', 5) + P(tr2(cg) + ' ' + tr2([(a + 24, b) for a, b in cg[::-1]]).replace('M', 'L', 1) + ' Z', '#FFF8E2', '#B8955A', 4)
    s += P(f'M20,{y0} H352 C370,{y0-34} 378,{y0-40} 384,{y0-38} V{y0+6} H20 Z', NUOU, INK, 4) + P(f'M980,{y0} H670 C650,{y0-34} 632,{y0-40} 622,{y0-38} V{y0+6} H980 Z', NUOU, INK, 4)
    s += P(' '.join(f'M{a-6:.0f},{b:.0f} L{a+46:.0f},{b-16:.0f}' for a, b in ph[2:19:2]), K0, '#C78A5A', 5) + P(' '.join(f'M{a:.0f},{b:.0f} q-7,8 -13,0' for a, b in tr_[2:19:2]), K0, '#C78A5A', 4)
    s += P(f'M384,{y0-4} C382,{y0+110} 420,{y0+230} 480,436 C500,452 512,452 526,436 C570,{y0+230} 610,{y0+110} 610,{y0-4} Z', '#F3E2B8', INK, 5) + P(f'M384,{y0-2} C372,90 372,50 392,22 H602 C622,50 622,90 610,{y0-2} C560,{y0-26} 440,{y0-26} 384,{y0-2} Z', '#FFFDF6', INK, 5) + mcv(497, 78, 1.9)
    s += mui(790, 78, -140, 0, D0, 13) + L('lực đặt vào', 800, 66, 26, 'start', dam=800) + L('răng đi hướng này', 330, 66, 24, 'end', dam=800) + mui(330, 88, -110, 0, X0, 10)
    s += nho_(338, 236, 26) + nho_(356, 326, 26) + ''.join(tcb_(a + 90, b) for a, b in ph[5:17:3])
    s += nh('BÊN ÉP', 150, 196, 150, 26) + L('dây chằng bị ép hẹp,', 150, 240, 23, 'middle') + L('hủy cốt bào', 150, 270, 23, 'middle', dam=800) + L('dọn bớt xương', 150, 300, 23, 'middle') + dan(222, 262, 306, 242)
    s += nh('BÊN CĂNG', 850, 196, 180, 26) + L('dây chằng bị kéo giãn,', 850, 240, 23, 'middle') + L('tạo cốt bào', 850, 270, 23, 'middle', dam=800) + L('đắp xương mới', 850, 300, 23, 'middle') + dan(778, 262, 716, 258)
    return 1000, 470, s
def h_pha():
    s = nen(330); x0, y0 = 90, 264
    for x1, x2, m, t, p in ((x0, 190, '#CFE7DE', 'Pha đầu', '1–2 ngày'), (190, 470, '#F6D9D3', 'Pha chờ', 'vài tuần'), (470, 960, '#FBE6B3', 'Pha chạy đều', 'tới lần siết sau')): s += R(x1, 34, x2 - x1, y0 - 34, 0, m, K0, 0) + L(t, (x1 + x2) / 2, 64, 25 if x1 > 100 else 22, 'middle', dam=800) + L(p, (x1 + x2) / 2, 92, 21, 'middle', dam=600)
    s += P(f'M{x0},{y0} C110,{y0-20} 150,{y0-60} 190,{y0-62} C300,{y0-66} 400,{y0-64} 470,{y0-72} C600,{y0-92} 800,{y0-130} 950,{y0-158}', K0, INK, 13) + P(f'M{x0},{y0} C110,{y0-20} 150,{y0-60} 190,{y0-62} C300,{y0-66} 400,{y0-64} 470,{y0-72} C600,{y0-92} 800,{y0-130} 950,{y0-158}', K0, D0, 7)
    s += P(f'M{x0},24 V{y0} H972', K0, INK, 5) + L('thời gian sau khi đặt lực', 530, 306, 23, 'middle', dam=700) + G('translate(56,150) rotate(-90)', L('răng đi được', 0, 0, 23, 'middle', dam=700))
    s += L('răng gần như đứng yên', 330, 238, 21, 'middle', dam=600) + L('xương tiêu – bồi nhịp nhàng', 715, 238, 21, 'middle', dam=600)
    return 1000, 330, s
def h_kieudi():
    s = nen(330); W_ = 186
    for i, (t, dx, dy, q) in enumerate((('Nghiêng', 0, 0, 14), ('Tịnh tiến', 34, 0, 0), ('Dựng chân răng', 0, 0, 0), ('Lún', 0, 26, 0), ('Trồi', 0, -26, 0))):
        x = 14 + i * 196.5; c = x + W_ / 2; nd = xh(x - 6, 128, W_ + 12, 200, 20)
        if i == 2: nd += G(f'translate({c},86) rotate(13)', chop(0, -14, 184, 27)) + G(f'translate({c},86) rotate(-6)', bong(0, -14, 184, 27)) + mui(c + 26, 246, -58, 0, D0, 9)
        elif i == 0: nd += chop(c, 66, 184, 27, q=q) + bong(c, 66, 184, 27) + mui(c + 8, 44, 56, 0, D0, 9)
        else: nd += chop(c + dx - (14 if i == 1 else 0), 66 + dy, 184, 27) + bong(c - (14 if i == 1 else 0), 66, 184, 27) + (mui(c - 20, 40, 60, 0, D0, 9) if i == 1 else mui(c + 62, 60, 0, 52, D0, 9) if i == 3 else mui(c + 62, 112, 0, -52, D0, 9))
        s += o4(x, 12, W_, 272, nd) + L(t, c, 316, 24, 'middle', dam=800)
    return 1000, 330, s
HINH = dict(epcang=h_epcang, pha=h_pha, kieudi=h_kieudi)
GIAI = '''
> Răng không dính liền với xương. Giữa hai bên có **dây chằng nha chu**. Kéo nhẹ và lâu thì bên bị ép tiêu xương, bên bị căng bồi xương. Cái ổ răng **dời chỗ**, răng đi theo. Dây niềng chỉ ra tín hiệu, còn **tế bào** mới là người dời răng.
# Chuyện xảy ra ở hai bên chân răng
!hinh epcang | Hình 1. Răng được kéo sang trái. Dây chằng vẽ dày hơn thật nhiều lần, bề dày thật chỉ khoảng 0,2 mm. | 67
1) **Bên ép**: mạch máu trong dây chằng hẹp lại, tế bào tiết tín hiệu gọi **hủy cốt bào** (osteoclast) tới tiêu xương.
2) **Bên căng**: sợi dây chằng bị kéo, **tạo cốt bào** (osteoblast) đắp xương mới lên thành ổ răng[1].
3) Xương đáp ứng theo hướng lực đặt vào. Nguyên tắc này trong chỉnh nha hay được gọi là **thuyết ép – căng** (pressure – tension).
!sai Xương cứng nên lớn tuổi là răng hết chạy. => Xương sống suốt đời, luôn tiêu và bồi. Người lớn vẫn niềng được, coi câu 8.
!noi be:to:noi | Vậy là đằng trước đập nhà, đằng sau xây nhà!
===
# Vì sao mới siết xong, răng lại đứng yên?
Sau mỗi lần đặt lực, răng đi theo **ba pha**[1]:
!hinh pha | Hình 2. Sơ đồ ba pha. Đường cong vẽ để dễ hình dung, thời gian thay đổi tùy người và tùy lực. | 47
- **Pha đầu**: răng xê dịch ngay trong bề rộng dây chằng. Lúc này ê nhất.
- **Pha chờ** (lag phase): chỗ bị ép quá mạnh mất tế bào, gọi là **hyalin hóa**. Cơ thể phải dọn xong thì răng mới đi tiếp.
- **Pha chạy đều**: tiêu xương và bồi xương cân nhau, răng đi đều.
!so 1–2 mm | mỗi tháng, quãng đường răng thường đi được khi lực phù hợp[2] || 19,9 tháng | thời gian trung bình của một ca mắc cài toàn hàm[3]
# Răng đi được mấy kiểu?
!hinh kieudi | Hình 3. Nét đứt: vị trí cũ. Mũi tên đỏ: hướng răng đi. | 47
**Nghiêng** thì dễ và lẹ. **Tịnh tiến** và **dựng chân răng** khó hơn vì cả chân răng phải đi trong xương. Nhìn thân răng thấy đều rồi mà bác sĩ chưa tháo, thường là vì **chân răng chưa đứng đúng**.
===
# Cái gì không chạy được?
|Vật|Vì sao đứng yên|Bác sĩ dùng để làm gì|
|**Implant**|Xương ôm sát, không có dây chằng|Cắm sau khi niềng xong, hoặc dùng làm chỗ neo|
|**Vít nhỏ** (mini-screw)|Bám cơ học vào xương|Làm **neo chặn** (anchorage) để kéo răng khác|
|**Răng dính khớp**|Chân răng dính thẳng vào xương|Không kéo được, phải đổi kế hoạch|
**Neo chặn** là chuyện quan trọng nhất trong kéo răng: kéo răng này về sau thì răng làm điểm tựa cũng bị kéo ra trước. Muốn chỉ một bên đi, bên kia phải đứng vững.
!vd Ca ngắn: Nam 24 tuổi muốn niềng, đã có một implant ở răng 36 từ năm trước. // **Phải nhớ:** implant đứng yên một chỗ suốt cuộc niềng. Các răng khác sẽ đi quanh nó. // **Hướng xử trí:** lập kế hoạch với implant 36 là **điểm cố định**. Báo trước là mão trên implant có thể phải làm lại cho khớp với vị trí răng mới. Ai định niềng thì nên hỏi chỉnh nha **trước khi** cắm implant.
# Hiểu lầm hay gặp
!sai Bỏ hẹn một tháng thì răng chỉ đi chậm lại. => Lực cũ hết, dây tuột hay mắc cài rớt thì răng có thể đi **sai hướng** mà không ai hay.
!nn Dây ra tín hiệu, tế bào dời răng. // Bên ép tiêu xương, bên căng bồi xương. // Có dây chằng mới chạy được: implant và răng dính khớp thì đứng yên.
!noi bay:cuoi:noi | Vậy cái implant của tui là đứa lì nhất hàm rồi!
'''
