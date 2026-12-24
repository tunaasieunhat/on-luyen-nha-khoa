from ic import *
SO, MAU = 9, XANH
HOI = ['Hàm tháo lắp sao', 'cứ *lỏng* hoài?']
TUA = 'Hàm răng biết bay'
def _hamcat(cx, y, k, imp=False):   # cắt ngang sống hàm dưới có hàm giả úp lên; k = mức tiêu
    a = 78; h = 118 * (1 - .52 * k); yb = y + 178; tp = yb - 48 - h; u, v = a * (1 - .2 * k), 52 * (1 - .15 * k)
    def nu(f, m, st, sw): return P(f'M{cx-190},{yb+90} V{yb-34+f} C{cx-124},{yb-36+f} {cx-u+f*.8:.0f},{yb-52+f} {cx-v+f:.0f},{tp+22+f*.6:.0f} C{cx-40+f*.8:.0f},{tp+f:.0f} {cx+40-f*.8:.0f},{tp+f:.0f} {cx+v-f:.0f},{tp+22+f*.6:.0f} C{cx+u-f*.8:.0f},{yb-52+f} {cx+124},{yb-36+f} {cx+190},{yb-34+f} V{yb+90} Z', m, st, sw)
    s = nu(0, NUOU, INK, 5) + nu(22, XUONG, '#B8955A', 5)
    t0 = yb - 172 if not imp else tp - 10; tn = yb - 172; e = 0 if not imp else 1
    d = f'M{cx-112},{yb-36} C{cx-92},{yb-44} {cx-(a+6 if not e else u+8):.0f},{yb-56} {cx-(56 if not e else v+5):.0f},{t0+(20 if not e else 24):.0f} C{cx-42},{t0-4:.0f} {cx+42},{t0-4:.0f} {cx+(56 if not e else v+5):.0f},{t0+(20 if not e else 24):.0f} C{cx+(a+6 if not e else u+8):.0f},{yb-56} {cx+92},{yb-44} {cx+112},{yb-36} C{cx+128},{yb-70} {cx+112},{tn-26} {cx+62},{tn-50} H{cx-62} C{cx-112},{tn-26} {cx-128},{yb-70} {cx-112},{yb-36} Z'
    return s, P(d, '#E98B96', INK, 5) + mao_(cx, tn - 34, 56, 78, 5, SU), tp, t0
def h_ham():
    s = nen(420)
    for i, (t, u, k) in enumerate((('Hàm khít', 'màng nước bọt mỏng giữ hàm', 0), ('Sống hàm tiêu', 'hở nhiều, hàm bập bênh', 1), ('Hàm phủ trên implant', 'hai nút bấm giữ hàm', 1))):
        x = 12 + i * 328; w = 320; cx = x + 160; a, b, tp, t0 = _hamcat(cx, 172, k, i == 2); nd = R(x - 5, 0, w + 10, 460, 0, '#F8E9E3', K0, 0)
        if i == 2: pass
        elif i != 1: nd += P(f'M{cx-108},{316} C{cx-90},{306} {cx-82},{290} {cx-56},{t0+16} C{cx-42},{t0-8} {cx+42},{t0-8} {cx+56},{t0+16} C{cx+82},{290} {cx+90},{306} {cx+108},{316} V{360} H{cx-108} Z', '#8CC3E6' if i == 0 else '#F6DCD8', K0, 0)
        else: nd += P(f'M{cx-108},{316} C{cx-90},{306} {cx-82},{290} {cx-56},{t0+16} C{cx-42},{t0-8} {cx+42},{t0-8} {cx+56},{t0+16} C{cx+82},{290} {cx+90},{306} {cx+108},{316} V{360} H{cx-108} Z', '#8A4452', K0, 0)
        nd += a + (G(f'rotate(-5 {cx} 300)', b) if i == 1 else b)
        if i == 2: nd += fix(cx, tp + 14, 118, 20, 4) + P(f'M{cx-30},{tp-4:.0f} V{tp-30:.0f} C{cx-30},{tp-56:.0f} {cx+30},{tp-56:.0f} {cx+30},{tp-30:.0f} V{tp-4:.0f} Z', '#C6D0DB', INK, 4) + R(cx - 9, tp - 16, 18, 32, 4, '#E6C15C', INK, 4) + C(cx, tp - 24, 15, '#E6C15C', INK, 4)
        s += o4(x, 14, w, 340, nd) + L(t, cx, 384, 25, 'middle', dam=800) + L(u, cx, 409, 19.5, 'middle', dam=500)
        if i == 0: s += dan(x + 84, 62, x + 96, 150) + L('nền hàm', x + 22, 54, 20, dam=800) + nh('nước bọt', x + 262, 70, 90, 19) + dan(x + 262, 78, cx + 62, 188)
        if i == 1: s += nh('khoảng hở', x + 252, 68, 104, 19) + dan(x + 252, 76, cx + 16, 196)
        if i == 2: s += nh('nút bấm', x + 262, 68, 88, 19) + dan(x + 262, 76, cx + 14, 218) + nh('implant', x + 262, 326, 84, 19) + dan(x + 224, 318, cx + 22, 296)
    return 1000, 420, s
HINH = dict(ham=h_ham)
GIAI = '''
> Vì **xương dưới hàm giả cứ tiêu dần, còn hàm giả thì không đổi**. Lúc mới làm, hàm khít sát nên một màng nước bọt mỏng đủ giữ. Vài năm sau có khoảng hở, màng nước bọt đứt, hàm rớt. Xử trí là **đệm hàm** hoặc làm hàm mới, có khi thêm implant.
# Cái gì giữ hàm giả đứng yên?
!hinh ham | Hình 1. Cắt ngang hàm dưới của người mất hết răng. | 60
- **Màng nước bọt** giữa nền hàm và niêm mạc. Càng mỏng càng dính, giống hai tấm kính ướt.
- **Viền hàm kín**, không khí không lọt vào.
- **Cơ môi, má, lưỡi** ép hàm lại khi biết dùng.
- **Khớp cắn đều hai bên**. Cắn lệch là hàm bật.
Hàm trên dính tốt hơn hàm dưới vì có cả vòm miệng để tựa. Hàm dưới là một vòng cung hẹp, lại bị lưỡi đẩy hoài.
# Mới mang hàm thì tập sao?
1) Tuần đầu nước bọt ra nhiều, nói hơi đớt. Đọc báo lớn tiếng mỗi ngày cho quen.
2) Cắt thức ăn nhỏ, **nhai đều hai bên**. Đừng cắn xé bằng răng cửa, hàm sẽ bật.
3) Cấn đau thì tháo ra, **hẹn chỉnh**. Mang lại vài giờ trước khi khám để bác sĩ thấy đúng chỗ cấn.
===
# Xương tiêu bao nhiêu?
Tallgren theo dõi người mang hàm toàn bộ suốt **25 năm**. Xương tiêu nhanh nhất trong năm đầu, sau đó chậm lại nhưng **không dừng**. Hàm dưới mất chiều cao nhiều gấp khoảng **bốn lần** hàm trên[5].
# Lỏng tới đâu, làm tới đó
|Cách|Là gì|Khi nào|
|**Đệm hàm** (relining)|Thêm nhựa vào mặt trong cho ôm lại|Hở ít, răng và khớp cắn còn tốt|
|**Làm hàm mới**|Lấy dấu lại từ đầu|Răng mòn, cắn lệch, hàm cũ nhiều năm|
|**Keo dán hàm**|Lớp đệm tạm|Dùng thêm, lượng ít. Phải dùng thật nhiều mới dính là lúc đi khám|
|**Hàm phủ trên implant** (overdenture)|Bấm hàm lên 2 implant|Hàm dưới lỏng hoài dù làm đúng|
Hai đồng thuận quốc tế (McGill 2002, York 2009) xem **hàm phủ trên hai implant** là lựa chọn nên nghĩ tới đầu tiên cho hàm dưới mất hết răng[4]. Rào cản lớn nhất là chi phí.
# Ban đêm có tháo ra không?
Có. Niêm mạc bị đè suốt ngày cần được nghỉ. Đeo cả đêm và chải không sạch dễ gây **viêm miệng do hàm giả** (denture stomatitis): niêm mạc đỏ đúng theo khuôn hàm, hay kèm nấm **Candida**, thường không đau. Bệnh này gặp ở **15–70%** người mang hàm, tùy nghiên cứu[2].
!so 2,4 lần | nguy cơ viêm phổi ở người từ 85 tuổi đeo hàm lúc ngủ, so với người tháo ra[1]
Đây là nghiên cứu theo dõi 524 cụ ở Nhật. Nó cho thấy **có liên quan**, chưa chứng minh được là nguyên nhân. Dù vậy, tháo hàm ra ngủ là việc dễ làm và không hại gì.
!nn Hàm lỏng vì xương tiêu, không phải vì hàm “giãn”. // Hở ít thì đệm, cũ quá thì làm mới. // Tối tháo ra, chải sạch, ngâm nước.
===
!vd Ca ngắn: Bà Tám, 72 tuổi, hàm toàn bộ 15 năm, đeo cả lúc ngủ. Cười là hàm trên rớt. Vòm miệng đỏ rực đúng hình nền hàm, không đau. Hai khóe miệng nứt. // **Nhận định:** viêm miệng do hàm giả, có thể có nấm Candida. Hàm hết khít, răng mòn làm mất chiều cao tầng mặt dưới. // **Xử trí:** tháo hàm ban đêm, chỉ cách chải hàm và chải vòm miệng, thuốc kháng nấm tại chỗ nếu cần. **Chờ niêm mạc lành rồi mới lấy dấu** làm hàm mới. Bàn thêm hai implant hàm dưới.
# Chăm hàm giả mỗi ngày[3]
1) Tháo ra rửa sau mỗi bữa ăn. Lót khăn hoặc để sẵn chậu nước, lỡ rớt không bể.
2) Mỗi tối chải hàm bằng **bàn chải và xà phòng dịu** hoặc sản phẩm riêng. Kem đánh răng có hạt mài làm trầy nhựa.
3) Chải nhẹ **nướu, vòm miệng, lưỡi**. Còn răng thật thì chải răng thật.
4) Ngâm hàm trong **nước mát** qua đêm. Không ngâm nước nóng, hàm cong.
5) Khám **mỗi năm một lần**, dù không còn cái răng nào.
# Hiểu lầm hay gặp
!sai Hết răng rồi thì khỏi đi nha sĩ. => Vẫn phải khám niêm mạc để tìm vết loét, nấm và **ung thư miệng**.
!sai Hàm cấn thì về lấy dao gọt bớt. => Đừng tự gọt. Quay lại cho bác sĩ mài đúng chỗ.
!sai Hàm làm một lần xài cả đời. => Hàm toàn bộ thường phải đệm hoặc làm lại sau khoảng 5–10 năm.
!noi be:cuoi:cuoito | Con dán nhãn rồi: “Răng bà cố. Không phải trà đá.”
'''
