from ts import *
SO, MAU = 3, '#C8388B'
HOI = ['Niềng răng có làm', '*yếu răng* không?']
TUA = 'Đêm Ngà mất ngủ'
def h_tieuchop():
    s = nen(390); W_ = 186
    for i, (n, g, t, p) in enumerate(((0, 0, 'Bình thường', 'chóp tròn đều'), (.02, 1, 'Độ 1', 'bờ chóp gồ ghề'), (.11, 1, 'Độ 2', 'mòn dưới 2 mm'), (.25, 1, 'Độ 3', '2 mm tới 1/3 chân'), (.46, 1, 'Độ 4', 'hơn 1/3 chân'))):
        x = 14 + i * 196.5; c = x + W_ / 2; nd = xh(x - 6, 116, W_ + 12, 220, 20) + bong(c, 34, 238, 34, mau='#D3313A') + chop(c, 34, 238, 34, n, gai=g)
        s += o4(x, 12, W_, 292, nd) + L(t, c, 338, 25, 'middle', dam=800) + L(p, c, 370, 21, 'middle', dam=600)
    return 1000, 390, s
def h_lunglay():
    s = nen(330); W_ = 318
    for i, (t, p, d, m) in enumerate((('Trước khi niềng', 'khe dây chằng hẹp và đều', 10, 0), ('Đang niềng', 'khe rộng, xương đang sửa', 27, 1), ('Sau khi duy trì', 'xương đặc lại, khe hẹp lại', 10, 0))):
        x = 14 + i * 327; c = x + W_ / 2; R_ = Rang(c, 22, 104, 232, 46); nd = P(f'M{x-6},112 C{x+60},106 {c-70},100 {c-R_.r(108)-4:.0f},92 L{c+R_.r(108)+4:.0f},92 C{c+70},100 {x+W_-60},106 {x+W_+6},112 V320 H{x-6} Z', NUOU, INK, 4)
        nd += P(f'M{x-6},142 H{c-R_.r(142)-d:.0f} ' + ' '.join(f'L{c-R_.r(y)-d:.0f},{y}' for y in range(150, 236, 8)) + f' Q{c},{252+d} ' + ' '.join(f'{c+R_.r(y)+d:.0f},{y} L' for y in range(230, 146, -8)) + f'{c+R_.r(142)+d:.0f},142 H{x+W_+6} V320 H{x-6} Z', '#F1DFB2' if not m else '#F6EBCB', '#B8955A', 5)
        r = random.Random(i * 7 + 2); nd += ''.join(E(a, b, 9, 6, '#E3C98C', K0, 0) for a, b in ((x + 16 + 288 * r.random(), 160 + 84 * r.random()) for _ in range(26 if not m else 12)) if abs(a - c) > 80) + R_.ve(5, tuy=False)
        if m: nd += P(f'M{c-66},44 q-16,14 0,30 M{c+66},44 q16,14 0,30', K0, D0, 6)
        s += o4(x, 12, W_, 240, nd) + L(t, c, 286, 25, 'middle', dam=800) + L(p, c, 316, 21, 'middle', dam=600)
    return 1000, 330, s
HINH = dict(tieu=h_tieuchop, lung=h_lunglay)
GIAI = '''
> Niềng đúng cách, có theo dõi, trên nướu khỏe thì **không làm răng yếu** về lâu dài. Cái giá thật là chóp chân răng **mòn bớt một chút**. Số bị nặng ít, khoảng **1–5%** số răng, và phát hiện được bằng phim. Răng lung lay lúc đang niềng là **tạm thời**.
# Chóp chân răng mòn là sao?
Khi hủy cốt bào dọn xương, chúng cũng gặm nhầm một ít **xê măng và ngà** ở chóp. Phần nhỏ thì cơ thể vá lại bằng xê măng mới. Phần lớn thì chân răng **ngắn đi luôn**. Tên gọi: **tiêu chân răng do chỉnh nha** (orthodontically induced root resorption).
!hinh tieu | Hình 1. Các độ tiêu chóp theo Malmgren[1]. Nét đứt đỏ: chân răng lúc đầu. | 56
!so Trên 90% | răng được kéo có dấu tiêu rất nhỏ, chỉ thấy dưới kính hiển vi[2] || 48–66% | tiêu nhẹ tới vừa, dưới 2,5 mm[2] || 1–5% | tiêu nặng, từ 4 mm hoặc hơn 1/3 chân[2]
Trung bình, răng cửa trên ngắn đi khoảng **0,5 mm** ở ca không nhổ răng[3]. Chân răng cửa trên dài khoảng 12–13 mm nên mức này không ảnh hưởng tới sức nhai.
# Vì sao răng cửa hay bị nhất?
- Chân răng cửa **nhỏ và nhọn**, lực dồn về chóp nhiều hơn.
- Đây cũng là nhóm răng phải **đi xa nhất** khi kéo lui.
===
# Vì sao răng lung lay lúc niềng?
!hinh lung | Hình 2. Khe dây chằng ở ba thời điểm (vẽ phóng lớn). | 47
Răng phải lỏng ra một chút mới dời được: khe dây chằng **rộng ra**, xương quanh răng đang sửa. Khi ngừng kéo, sợi dây chằng xếp lại, xương đặc lại, răng chắc lại. Đó cũng là lý do phải **đeo hàm duy trì**, coi câu 10.
# Còn nướu và xương ổ răng?
So với người không niềng, người niềng mất thêm trung bình **0,13 mm** xương và tụt nướu **0,03 mm**[4]. Một tổng hợp khác ghi nhận bám dính mất khoảng **0,11 mm**, không khác biệt rõ rệt[5]. Trên người bệnh thì các con số này không nhận ra được.
Nhưng đó là số **trung bình**, ở người chải răng được. Hai tình huống làm hại thật sự:
- **Nướu, nha chu đang viêm mà vẫn kéo**: xương mất nhanh hơn.
- **Đẩy chân răng ra khỏi bờ xương** ở mặt ngoài: nướu mỏng sẽ tụt.
# Tạm thời hay đáng lo?
|Thấy gì|Hiểu là|
|Ê 1–3 ngày sau khi siết, vài răng nhúc nhích nhẹ|**Tạm thời**, thường tự hết trong tuần|
|Một răng lắc hẳn, đau tăng dần, đổi màu, nướu có mủ|**Đi khám liền**, đừng đợi lịch hẹn|
!noi tu:lolang:noi | Vậy tui đi nói lại với cả chợ hả trời?
!noi nga:nham:niengnoi | Dạ, nói sao nói lại vậy đó cô Tư.
===
# Ai dễ bị mòn chóp nhiều?
|Yếu tố|Bằng chứng|
|**Lực mạnh**|Làm tiêu chóp nhiều hơn, đặc biệt có hại[6]|
|**Niềng lâu, răng phải đi xa**|Hai yếu tố đi kèm rõ nhất với mức tiêu chóp[8]|
|**Chân răng nhọn, cong, ngắn sẵn**|Hay được nhắc, mà các nghiên cứu chưa thống nhất[6]|
|**Cơ địa**|Có vai trò, hiện chưa có xét nghiệm nào đoán trước cho chắc|
# Bác sĩ canh chừng thế nào?
1) Chụp phim **trước khi niềng** để coi hình dạng chân răng, xương và nang răng.
2) Chụp lại răng cửa sau **6–12 tháng**[2].
3) Thấy mòn rõ: **ngừng kéo 2–3 tháng**, cách này làm giảm mòn thêm[7]. Rồi rút gọn mục tiêu hoặc kết thúc sớm.
4) Ngừng kéo thì tiêu chóp **ngừng theo**. Răng ngắn chân vẫn dùng lâu dài được nếu nướu khỏe.
!vd Ca ngắn: Nữ 22 tuổi, niềng 9 tháng. Phim cận chóp: răng 12 và 22 ngắn đi khoảng 3 mm. Cô không đau. // **Hiểu phim:** tiêu độ 3, không triệu chứng. Nếu không chụp thì không ai biết. // **Xử trí:** báo cho cô biết, để dây **không lực** vài tháng, chụp lại, bàn lại kế hoạch. Không lấy tủy, vì đây không phải bệnh tủy.
!sai Đang niềng mà lung lay là hư rồi, tháo gấp. => Lung lay **nhẹ và đều** là bình thường. Một răng lắc nhiều, sưng, đau tăng dần thì đi khám liền.
!nn Mòn chóp nhẹ: hay gặp. Mòn nặng: ít gặp, phải chụp phim mới biết. // Lung lay lúc niềng là tạm thời. // Lực nhẹ, nướu khỏe, có phim theo dõi.
'''
