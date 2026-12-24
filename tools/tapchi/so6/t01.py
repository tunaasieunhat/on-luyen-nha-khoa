from ts import *
SO, MAU = 1, '#E0322B'
HOI = ['Răng lệch, không', 'niềng *có sao không*?']
TUA = 'Răng khểnh có duyên'
def h_kieu():
    s = nen(560); W_, H_ = 318, 206; T_ = ['Chen chúc', 'Thưa răng', 'Chìa (tăng độ cắn chìa)', 'Cắn sâu', 'Cắn hở', 'Cắn ngược răng trước']
    for i in range(6):
        x, y = 14 + (i % 3) * 327, 12 + (i // 3) * 274; c = x + W_ / 2; nu = lambda a, b: P(f'M{x-6},{y-6} H{x+W_+6} V{y+a} C{x+W_*.7:.0f},{y+a+8} {x+W_*.3:.0f},{y+a-8} {x-6},{y+a} Z', NUOU, INK, 4) + P(f'M{x-6},{y+H_+6} H{x+W_+6} V{y+b} C{x+W_*.7:.0f},{y+b-8} {x+W_*.3:.0f},{y+b+8} {x-6},{y+b} Z', NUOU, INK, 4)
        if i == 0: nd = nu(52, 170) + hangtruoc(c - 135, y + 170, 20, 66, 6, 0, {1: (4, 4, -12), 2: (-6, 0, 10), 4: (-4, 6, 12)}, False, sw=4, khoang=4) + hangtruoc(c - 140, y + 50, 23, 78, 6, 1, {0: (10, -2, 6), 1: (10, 8, 18), 2: (-2, -4, -8), 4: (-10, 6, -16), 5: (-12, -10, 4)}, False, sw=4)
        elif i == 1: nd = nu(52, 170) + hangtruoc(c - 138, y + 170, 17, 66, 6, 0, {}, False, sw=4, khoang=12) + hangtruoc(c - 146, y + 50, 19, 78, 6, 1, {2: (-5, 0, 0), 3: (7, 0, 0)}, False, sw=4, khoang=11)
        elif i == 2: nd = P(f'M{x-6},{y-6} H{c+86} C{c+92},{y+30} {c+76},{y+58} {c+44},{y+64} C{c+10},{y+66} {c-6},{y+40} {c-60},{y+44} H{x-6} Z M{x-6},{y+212} H{c-10} C{c-4},{y+190} {c-14},{y+162} {c-34},{y+156} C{c-60},{y+158} {c-90},{y+170} {x-6},{y+170} Z', NUOU, INK, 4) + cuaben(c + 86, y + 112, .56, -32) + cuaben(c - 34, y + 100, .5, 4, 0) + P(f'M{c-28:.0f},{y+140} H{c+84:.0f} M{c-28:.0f},{y+128} v24 M{c+84:.0f},{y+124} v28', K0, D0, 5) + L('độ cắn chìa', c + 76, y + 180, 23, 'middle', dam=800)
        elif i == 3: nd = nu(46, 142) + hangtruoc(c - 135, y + 142, 20, 60, 6, 0, {}, False, sw=4, khoang=4) + hangtruoc(c - 146, y + 44, 23, 94, 6, 1, {}, False, sw=4)
        elif i == 4: nd = nu(40, 178) + P(f'M{x-6},{y+30} V{y+186}', K0) + hangtruoc(c - 135, y + 178, 20, 50, 6, 0, {0: (0, -14, 0), 5: (0, -14, 0)}, False, sw=4, khoang=4) + hangtruoc(c - 146, y + 38, 23, 62, 6, 1, {0: (0, 14, 0), 5: (0, 14, 0)}, False, sw=4)
        else: nd = nu(48, 172) + hangtruoc(c - 142, y + 46, 22, 70, 6, 1, {}, False, sw=4, khoang=4) + hangtruoc(c - 135, y + 172, 20, 86, 6, 0, {}, False, sw=4, khoang=4)
        s += o4(x, y, W_, H_, nd, '#7E3A48' if i != 2 else '#F8E9E3') + L(T_[i], c, y + H_ + 34, 24, 'middle', dam=800)
    return 1000, 560, s
def h_angle():
    s = nen(330); W_ = 318
    for i, (t, ph, dx) in enumerate((('Hạng I', 'khớp đúng rãnh', 0), ('Hạng II', 'hàm dưới lùi sau', -42), ('Hạng III', 'hàm dưới ra trước', 42))):
        x, y = 14 + i * 327, 12; x0 = x + 36; nd = P(f'M{x-6},{y-6} H{x+W_+6} V{y+46} H{x-6} Z', NUOU, INK, 4) + P(f'M{x-6},{y+240} H{x+W_+6} V{y+178} H{x-6} Z', NUOU, INK, 4); a = x0 + 18 + dx
        for w, k in ((88, 2), (56, 3), (56, 3), (56, 1), (44, 3)): nd += coi(a, y + 180, w, 76, 0, k); a += w
        a = x0
        for w, k in ((80, 2), (56, 3), (56, 3), (60, 1)): nd += coi(a, y + 44, w, 80, 1, k); a += w
        nd += P(f'M{x0+18+dx+44:.0f},{y+172} V{y+106}', K0, X0, 7) + P(f'M{x0+61:.0f},{y+58} V{y+116} m-9,-13 l9,13 l9,-13', K0, D0, 7)
        s += o4(x, y, W_, 232, nd, '#7E3A48') + L(t, x + W_ / 2, y + 268, 25, 'middle', dam=800) + L(ph, x + W_ / 2, y + 300, 22, 'middle', dam=600)
    return 1000, 330, s
HINH = dict(kieu=h_kieu, angle=h_angle)
GIAI = '''
> Phần lớn trường hợp răng lệch **không phải là bệnh**, không niềng cũng không sao. Nên niềng khi răng lệch làm bạn **dễ bị thương, cắn trúng nướu, nhai lệch hàm, có răng kẹt không mọc được**, hoặc khi bạn ngại cười. Niềng để hết sâu răng hay hết đau khớp hàm thì chưa có bằng chứng.
# Răng lệch có mấy kiểu?
!hinh kieu | Hình 1. Sáu kiểu lệch hay gặp. Một người có thể có hai, ba kiểu cùng lúc. | 80
- **Sai khớp cắn** (malocclusion): tên chung cho răng mọc lệch hoặc hai hàm cắn vào nhau không khớp.
- **Độ cắn chìa** (overjet): khoảng cách trước – sau giữa răng cửa trên và răng cửa dưới, thường khoảng 2–3 mm.
- **Độ cắn phủ** (overbite): phần răng cửa trên che răng cửa dưới theo chiều đứng, cũng khoảng 2–3 mm.
- **Cắn chéo** (crossbite): răng trên cắn vào phía trong răng dưới. Ở răng trước thì gọi là cắn ngược.
===
# Bác sĩ gọi tên thế nào?
Angle phân loại theo **răng cối lớn thứ nhất**. Nhìn **múi ngoài gần** của răng 16 rơi vào đâu so với **rãnh ngoài** của răng 46.
!hinh angle | Hình 2. Nhìn từ má bên phải, răng trước ở bên phải hình. Mũi tên đỏ: múi ngoài gần răng 16. Vạch xanh: rãnh ngoài răng 46. | 47
Hạng I vẫn có thể chen chúc. Phân loại này chỉ nói về chiều **trước – sau**, không nói về chiều ngang và chiều đứng.
# Lệch cỡ nào thì nên chữa?
Chỉ số **IOTN** chia nhu cầu thành năm mức[1]. Mức 1–2 là không hoặc ít cần, mức 3 ở ranh giới, mức 4–5 là cần. Vài ví dụ:
|Mức|Ví dụ|
|**5**|Độ cắn chìa trên 9 mm, răng ngầm bị cản không mọc được|
|**4**|Độ cắn chìa trên 6 tới 9 mm, cắn sâu **chạm nướu hay vòm miệng**, cắn chéo làm hàm **trượt hơn 2 mm**|
|**2**|Lệch nhẹ, răng xê dịch 1–2 mm|
!noi men:nham:noi | Vậy răng khểnh của Ngà là mức mấy cô?
!noi tuy:cuoi:noi | Phải đo mới biết. Mà mức nào thì cũng hỏi thêm: chủ nhân cái răng muốn gì?
!noi be:cuoi:noi | Răng con lệch hai cái. Vậy con được hai mức!
===
# Niềng được gì, không được gì?
|Người ta hay nói|Bằng chứng nói|
|Răng lệch gây sâu răng, nha chu|Ngoài chấn thương, chưa chứng minh được răng lệch hay chỉnh nha làm thay đổi **sâu răng, nha chu**[2]|
|Răng chìa dễ gãy|**Đúng.** Chữa sớm trẻ có răng cửa chìa: chấn thương mới 19%, chữa một lần lúc lớn hơn: 30%[3]|
|Niềng chữa hết đau khớp hàm|Chưa cho thấy chỉnh nha **gây ra** hay **chữa hết** rối loạn thái dương hàm[4]|
|Răng đều thì tự tin hơn|Đây là lý do thật và chính đáng. Người bệnh có quyền chọn|
!vd Ca ngắn: Bé trai 9 tuổi, độ cắn chìa 9 mm, môi không khép kín, mê đá banh. Mẹ muốn chờ đủ 14 tuổi rồi niềng một lần. // **Điểm phải nói:** răng cửa chìa nhiều và môi hở là nhóm dễ gãy răng cửa. // **Hướng xử trí:** hội chẩn chỉnh nha **bây giờ** về việc kéo lui sớm, đeo **máng bảo vệ răng** khi chơi thể thao. Báo trước là sau này có thể vẫn cần niềng đợt hai.
# Hiểu lầm hay gặp
!sai Răng khểnh là răng thừa, nhổ đi là xong. => Răng khểnh thường là **răng nanh** thiếu chỗ. Đây là răng quan trọng, không nhổ tùy tiện.
!sai Không niềng thì về già rụng răng. => Mất răng chủ yếu do **sâu răng và nha chu**. Chải kỹ chỗ lệch quan trọng hơn.
!nn Lệch là khác biệt, không hẳn là bệnh. // Chìa nhiều, cắn trúng nướu, cắn chéo trượt hàm, răng ngầm: nên khám sớm. // Hết sâu là nhờ chải.
'''
