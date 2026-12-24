from ts import *
SO, MAU = 8, XANH
HOI = ['*Mấy tuổi* thì', 'niềng được?']
TUA = 'Cả xóm xin niềng'
def h_tuoi():
    s = nen(330); x0, x1 = 40, 970; X = lambda t: x0 + (x1 - x0) * (t / 6 * .16 if t <= 6 else .16 + (t - 6) / 6 * .3 if t <= 12 else .46 + (t - 12) / 6 * .26 if t <= 18 else .72 + (t - 18) / 32 * .28)
    for a, b, m, t, p, q in ((0, 6, '#F6D9D3', 'Răng sữa', 'giữ răng sữa', 'cho lành'), (6, 12, '#FBE6B3', 'Răng hỗn hợp', 'khám khoảng 7 tuổi,', 'chặn sớm vài kiểu lệch'), (12, 18, '#CFE7DE', 'Răng vĩnh viễn', 'xương còn lớn: niềng', 'và chỉnh hàm'), (18, 50, '#C9DDEB', 'Người lớn', 'răng vẫn chạy được,', 'xương hàm đã xong')):
        s += R(X(a) + 3, 74, X(b) - X(a) - 6, 130, 12, m, INK, 4); c = (X(a) + X(b)) / 2; w = X(b) - X(a); s += L(t, c, 108, 24 if w > 180 else 21, 'middle', dam=800) + L(p, c, 148, 20 if w > 180 else 19, 'middle', dam=600) + L(q, c, 176, 20 if w > 180 else 19, 'middle', dam=600)
    for t in (0, 6, 12, 18): s += P(f'M{X(t):.0f},212 v18', K0, INK, 4) + L(str(t), X(t), 256, 24, 'middle', dam=800)
    s += L('tuổi', x1 - 6, 256, 24, 'end', dam=800) + P(f'M{X(10):.0f},52 C{X(11.4):.0f},52 {X(11.4):.0f},16 {X(12.6):.0f},16 C{X(13.8):.0f},16 {X(14):.0f},52 {X(15.6):.0f},52', K0, D0, 7) + L('đỉnh lớn dậy thì', X(15.2), 40, 22, 'start', dam=800) + L('Nữ thường sớm hơn nam khoảng hai năm. Mốc tuổi chỉ là gần đúng.', 505, 304, 22, 'middle', dam=600)
    return 1000, 330, s
def h_giucho():
    s = nen(390); W_ = 480; ym = 150
    for i, (t, p) in enumerate((('Còn răng 75', 'mầm răng 35 có chỗ mọc lên'), ('Mất răng 75 quá sớm', 'răng 36 đổ ra trước, 35 bị kẹt'))):
        x = 14 + i * 492; nd = hamduoi(x - 6, ym, W_ + 12, 200, 24); a = x + 196; b = x + 366
        mam = lambda cx, cy, q: G(f'translate({cx},{cy}) rotate({q})', C(0, 0, 46, '#F6E3E0', '#B98A83', 4) + P('M-26,22 C-32,-6 -26,-24 -14,-26 L0,-16 L14,-26 C26,-24 32,-6 26,22 C10,14 -10,14 -26,22 Z', '#FFFDF6', INK, 4.5) + L('35', 0, 12, 21, 'middle', dam=800))
        nd += cuarang(x + 60, ym, 38, 92, 5) + L('34', x + 60, ym - 36, 23, 'middle', dam=800)
        if i == 0: nd += rmol(a, ym, .62, 0, '#FFF3D6', '75') + rmol(b, ym, .84, 0, '#FFFDF6', '36') + mam(a, ym + 122, 0)
        else: nd += mam(x + 184, ym + 104, -12) + rmol(b - 74, ym - 4, .84, -17, '#FFFDF6', '36') + mui(x + 440, 52, -86, 0, D0, 9)
        s += o4(x, 12, W_, 304, nd) + L(t, x + W_ / 2, 350, 26, 'middle', dam=800) + L(p, x + W_ / 2, 380, 21, 'middle', dam=600)
    return 1000, 390, s
HINH = dict(tuoi=h_tuoi, giu=h_giucho)
GIAI = '''
> Răng chạy được ở **mọi tuổi**, miễn là nướu và xương khỏe. Trẻ nên **khám lần đầu khoảng 7 tuổi** để phát hiện sớm, đa số chưa cần niềng. Chỉ có việc **chỉnh xương hàm** là phải canh lúc còn đang lớn.
# Mỗi tuổi một việc
!hinh tuoi | Hình 1. Các giai đoạn răng và việc thường làm. | 47
Hội Chỉnh nha Hoa Kỳ (AAO) khuyên khám chỉnh nha lần đầu **không muộn hơn 7 tuổi**[1]. Lúc này răng cối lớn thứ nhất và răng cửa vĩnh viễn đã mọc, nên bác sĩ thấy được hai hàm cắn vào nhau ra sao. **Khám** thôi, không phải **niềng**.
# Khi nào nên can thiệp sớm?
|Thấy gì ở trẻ|Vì sao đừng chờ|
|**Cắn ngược răng cửa**|Răng va nhau, nướu tụt, hàm dưới bị dẫn ra trước|
|**Cắn chéo răng sau, hàm lệch một bên**|Trẻ nhai lệch lâu ngày, xương lớn không đều|
|**Răng cửa chìa nhiều**|Dễ gãy khi té: 30% còn 19% nếu chữa sớm[2]|
|**Mút tay, đẩy lưỡi** kéo dài|Gây **cắn hở**, phải bỏ thói quen trước|
|**Mất răng sữa quá sớm**|Mất chỗ của răng vĩnh viễn|
!noi be:cuoi:noi | Con hết mút tay rồi. Giờ con mút kem thôi!
===
# Răng sữa giữ chỗ cho răng vĩnh viễn
!hinh giu | Hình 2. Hàm dưới bên trái, răng trước ở bên trái hình. | 56
Răng cối sữa thứ hai (răng 55, 65, 75, 85) đứng chắn trước răng cối lớn vĩnh viễn. Nhổ nó sớm thì răng số 6 **trôi ra trước**, răng 5 hết đường mọc. Vì vậy phải trám để giữ. Nếu buộc phải nhổ thì hỏi bác sĩ về **khí cụ giữ khoảng** (space maintainer).
# Chỉnh răng khác chỉnh xương
- **Răng**: dời được suốt đời.
- **Xương hàm** (nong khẩu cái, khí cụ chức năng, kéo hàm trên ra trước): chỉ hiệu quả khi xương **còn lớn**. Kéo hàm trên thường làm trước khoảng 10 tuổi, khí cụ chức năng làm quanh **đỉnh lớn dậy thì**[3].
- Hết lớn mà xương hàm lệch nhiều: phải **niềng kết hợp phẫu thuật**, hoặc chấp nhận bù trừ bằng răng.
# Lần khám đầu tiên, bác sĩ coi gì?
1) Răng nào mọc rồi, răng nào **trễ**, có răng thừa hay răng ngầm không.
2) Hai hàm cắn vào nhau: chìa, ngược, chéo, hở.
3) Khép miệng thì hàm dưới có bị **trượt** sang bên không.
4) Thói quen: mút tay, đẩy lưỡi, thở miệng.
!sai Chờ thay hết răng sữa rồi mới đi khám. => Lúc đó có thể **qua mất** thời gian chỉnh xương hàm và chặn cắn ngược.
!sai Răng sữa đằng nào cũng thay, sâu thì nhổ. => Răng cối sữa là **người giữ chỗ**. Nhổ sớm là răng sau mọc kẹt.
===
# Người lớn thì khác gì?
- Lúc đầu răng khởi động **chậm hơn** một chút. Sau đó vẫn chạy.
- Hay có sẵn mão, cầu, implant, răng mất, **nha chu**: phải phối hợp nhiều chuyên khoa.
- Hỏi kỹ **thuốc**: thuốc chống hủy xương (như bisphosphonate) làm răng chạy chậm.
!so Nướu ổn trước | không còn túi 5 mm có chảy máu, không còn túi từ 6 mm[4] || Vẫn niềng được | người từng nha chu nặng, đã chữa ổn, mô nha chu thay đổi rất ít khi niềng[5]
!vd Ca ngắn: Nữ 45 tuổi, từng viêm nha chu, nay túi sâu nhất 4 mm, không chảy máu. Răng cửa dưới chen, muốn niềng để dễ chải. // **Niềng được**, vì viêm đã kiểm soát. // **Cách làm:** lực **nhẹ hơn** thường lệ, mục tiêu gọn, tái khám nha chu **mỗi 3 tháng**. // **Dừng lại khi:** chảy máu trở lại hoặc túi sâu thêm.
# Hiểu lầm hay gặp
!sai Ngoài ba mươi là hết niềng được. => Không có tuổi chặn trên. Có **điều kiện**: nướu, xương và chải răng.
!nn Khám khoảng 7 tuổi, không phải niềng lúc 7 tuổi. // Răng dời suốt đời, xương hàm chỉ chỉnh khi còn lớn. // Người lớn: chữa nướu trước, niềng sau.
!noi tam:cuoi:noi | Vậy là tui đủ điều kiện hết, chỉ thiếu có răng!
'''
