from nc import *
SO, MAU = 8, '#3B4392'
HOI = ['Răng *lung lay* rồi', 'còn giữ được không?']
TUA = 'Sợi chỉ của bé Na'
def h_do():
    s = nen(370)
    for i, (t, u, q, yx) in enumerate((('Độ 1', 'ngang dưới 1 mm', 3, 200), ('Độ 2', 'ngang hơn 1 mm', 8, 236), ('Độ 3', 'ngang và lún dọc', 11, 286))):
        x = 14 + i * 327; w = 318; cx = x + w / 2; y1 = 306; T_ = Rang(cx, 34, 128, 352, 66); ym = 138 + i * 8; nd = T_.mo(-1, x - 6, y1 + 80, ym, 30 + i * 14, yx, .5 + .25 * i) + T_.mo(1, x + w + 6, y1 + 80, ym, 30 + i * 14, yx, .5 + .25 * i)
        nd += f'<g opacity=".4" transform="rotate({-q} {cx} 300)">{T_.ve(4, tuy=False)}</g><g transform="rotate({q} {cx} 300)">{T_.ve(5, tuy=False)}</g>' + mui(cx - 84, 60, -34, 0, D0, 8) + mui(cx + 84, 60, 34, 0, D0, 8) + (mui(cx, 40, 0, 44, X0, 9) if i == 2 else '')
        s += o4(x, 14, w, 286, nd) + L(t, cx, 332, 27, 'middle', dam=800) + L(u, cx, 359, 20.5, 'middle', dam=500)
    return 1000, 370, s
def h_nep():
    s = nen(250); X = [150 + i * 140 for i in range(6)]; R_ = 'M-36,-72 C-30,-84 30,-84 36,-72 C41,-32 36,0 25,20 C20,60 10,104 0,108 C-10,104 -20,60 -25,20 C-36,0 -41,-32 -36,-72 Z'
    nd = R(20, 60, 960, 150, 0, '#8A4A55', K0, 0) + ''.join(G(f'translate({a},128) scale(1.86,1.3)', P(R_, '#FFFDF6' if i not in (2, 3) else '#FFF1C9', INK, 3.2)) for i, a in enumerate(X))
    nd += 'M' and P('M14,176 L80,168 ' + ' '.join(f'C{a-34},{208} {a+34},{208} {a+70},{168}' for a in X) + ' L986,176 V260 H14 Z', NUOU, INK, 5)
    nd += P(f'M{X[0]-40},86 H{X[-1]+40}', K0, INK, 13) + P(f'M{X[0]-38},86 H{X[-1]+38}', K0, '#D5DCE5', 7) + ''.join(R(a - 34, 70, 68, 32, 12, '#F4EBD2', INK, 3.4) for a in X)
    return 1000, 250, s + o4(20, 14, 960, 222, nd) + R(690, 184, 270, 34, 8, '#fff', INK, 3) + L('chừa kẽ để làm sạch', 825, 208, 21, 'middle', dam=800) + P('M760,184 L642,150', K0, INK, 3) + C(640, 149, 5, INK, K0, 0)
HINH = dict(do=h_do, nep=h_nep)
GIAI = '''
> **Nhiều khi còn.** Răng lung lay là một dấu hiệu, chưa phải bản án. Phải tìm **vì sao** nó lung lay: mất xương, lực cắn quá mức, viêm cấp hay va đập. Chữa đúng nguyên nhân thì nhiều răng chắc lại một phần và dùng được nhiều năm nữa.
# Răng đứng vững nhờ cái gì?
Răng không dính cứng vào xương. Nó được treo bằng **dây chằng nha chu**, vô số sợi nhỏ nối chân răng với xương ổ. Vì vậy răng khỏe vẫn nhúc nhích một chút xíu mà mắt không thấy. Răng lung lay rõ khi:
- **Xương thấp xuống**: phần chân còn cắm trong xương ngắn đi, giống cây cọc cắm cạn.
- **Dây chằng bị giãn rộng**: răng chịu lực cắn quá mức lâu ngày.
- **Dây chằng đang phù**: viêm cấp, áp xe, hoặc vừa mổ xong.
!hinh do | Hình 1. Ba độ lung lay. Mức xương trong hình chỉ để minh họa. | 53
Cách chia mốc hơi khác nhau giữa các tác giả. Có bài giảng dùng thêm độ 0 hoặc độ 4. Đi thi nhớ theo bài giảng của trường.
# Chữa rồi giữ được bao lâu?
!so Khoảng 0,1 răng | là số răng mất mỗi năm ở một người chữa nha chu và tái khám đều[1] || Cao hơn 26% | là nguy cơ mất răng ở người bỏ tái khám[2]
Số 0,1 nghĩa là tính trung bình **mười năm mới mất một răng**. Răng lung lay nhiều và mất xương nhiều thì khó giữ hơn.
===
# Tìm nguyên nhân trước khi tính chuyện nhổ
|Nguyên nhân|Gợi ý|Hướng xử trí|
|**Nha chu** mất xương|Túi sâu, phim thấy tiêu xương|Làm sạch, kiểm soát nguy cơ|
|**Chấn thương khớp cắn**|Đặt ngón tay thấy răng rung khi cắn, phim thấy khoảng dây chằng rộng|Chỉnh khớp cắn, mang máng nếu nghiến|
|**Áp xe**|Đau, sưng, mới lung lay vài ngày|Dẫn lưu, hết viêm răng thường chắc lại|
|**Té, va đập**|Vừa bị chấn thương|Khám ngay, cố định răng|
|**Răng sữa sắp thay**|Trẻ khoảng 6–12 tuổi|Bình thường|
**Cảnh giác:** nhiều răng lung lay nhanh trong vài tuần, kèm **tê môi**, khối sưng hoặc loét không lành, thì phải nghĩ tới u. Chụp phim và chuyển khám sớm.
# Khi nào thì nẹp răng?
!hinh nep | Hình 2. Nẹp dán nối răng yếu (vàng) với răng chắc hai bên. | 33
Nẹp giúp **nhai êm** và đỡ sợ. Nẹp **không chữa** nha chu. Phải làm sạch và chỉnh chỗ cắn trúng trước, rồi mới nẹp.
!nn Lung lay là dấu hiệu, phải tìm nguyên nhân. // Hết viêm, hết bị cắn trúng thì răng có thể chắc lại. // Nẹp giúp nhai, không thay việc làm sạch.
===
!vd Ca ngắn: Chú Bảy, răng 31 lung lay độ 2, túi 5–6 mm, xương còn khoảng một nửa chân răng. Răng 21 gõ mạnh vào 31 khi cắn, đặt ngón tay thấy rung. Thử tủy còn sống. // **Nhận định:** nha chu kèm chấn thương khớp cắn. // **Kế hoạch:** làm sạch dưới nướu, mài chỉnh điểm chạm, nẹp 33 tới 43, ổn định đường huyết, đánh giá lại sau ba tháng. // **Chưa nhổ**, vì còn nguyên nhân sửa được.
# Khám một cái răng lung lay
1) Kẹp răng giữa **cán hai dụng cụ**, đẩy ngoài – trong rồi ấn dọc. Đừng chỉ dùng ngón tay vì ngón tay mềm.
2) **Đo túi** sáu điểm quanh răng.
3) Đặt ngón tay lên mặt ngoài, bảo cắn và đưa hàm. Răng rung gọi là **fremitus**.
4) **Thử tủy**, vì răng chết tủy cũng gây sưng và lung lay.
5) **Phim quanh chóp**: xem mức xương, khoảng dây chằng, có gãy chân không.
# Hiểu lầm hay gặp
!sai Già thì phải rụng răng. => Tuổi không làm rụng răng. Nha chu và sâu răng không chữa mới làm rụng.
!sai Nhổ sớm cho khỏi lây qua răng khác. => Bệnh ở mảng bám và túi nướu của cả hàm. Nhổ một cái không chữa được phần còn lại.
!sai Cột chỉ giựt ở nhà cho lẹ. => Răng vĩnh viễn có chân dài. Tự giựt dễ gãy chân, chảy máu nhiều, nhiễm trùng.
!noi be:to:noi | Vậy sợi chỉ của con để dành cột bong bóng!
'''
