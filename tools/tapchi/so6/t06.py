from ts import *
SO, MAU = 6, '#1398C7'
HOI = ['Mắc cài hay khay trong,', 'cái nào *hơn*?']
TUA = 'Khay niềng đi lạc'
def h_hai():
    s = nen(370); W_ = 480
    for i, t in enumerate(('Mắc cài: dây kéo răng', 'Khay trong: khay ép răng')):
        x = 14 + i * 492; nd = P(f'M{x-6},6 H{x+W_+6} V92 ' + ' '.join(f'Q{x+24+72*(k+.5):.0f},{66} {x+24+72*k:.0f},96' for k in range(5, -1, -1)) + f' L{x-6},92 Z', NUOU, INK, 5) + hangtruoc(x + 24, 84, 35, 150, 6, 1, {}, not i, sw=5)
        if i: nd += P(f'M{x+12},112 C{x+8},170 {x+8},230 {x+14},252 H{x+468} C{x+474},230 {x+474},170 {x+470},112 ' + ' '.join(f'Q{x+24+72*(k+.5):.0f},{88} {x+24+72*k:.0f},112' for k in range(5, -1, -1)) + ' Z', '#BFE3F2', '#4E93B5', 5, 'fill-opacity=".55"') + ''.join(R(x + 24 + 72 * k + 24, 150, 24, 38, 4, '#FFF1C9', INK, 4) for k in (1, 4)) + nh('nút dán (attachment)', x + 240, 292, 240, 22) + dan(x + 170, 278, x + 134, 188) + dan(x + 300, 278, x + 348, 188)
        else: nd += nh('dây cung', x + 110, 292, 116, 22) + dan(x + 108, 278, x + 96, 163) + nh('mắc cài', x + 330, 292, 110, 22) + dan(x + 336, 278, x + 347, 178)
        s += o4(x, 12, W_, 306, nd, '#7E3A48') + L(t, x + W_ / 2, 356, 26, 'middle', dam=800)
    return 1000, 370, s
def h_gio():
    s = nen(150); w = 39.5
    for k in range(24): m = '#9CD0E6' if k not in (7, 12) else '#F2C48C'; s += R(24 + k * w + (0), 24, w - 5, 54, 7, m, INK, 4)
    return 1000, 150, s + L('22 giờ: khay ở trong miệng', 40, 118, 25, 'start', dam=800) + L('2 giờ: ăn và chải răng', 960, 118, 25, 'end', dam=800) + R(12, 98, 20, 20, 4, '#9CD0E6', INK, 3) + R(646, 98, 20, 20, 4, '#F2C48C', INK, 3)
HINH = dict(hai=h_hai, gio=h_gio)
GIAI = '''
> Không có cái nào hơn trong mọi ca. **Lệch nhẹ tới vừa** thì hai cách đều làm được. **Ca khó** (nhổ răng, xoay nhiều, dựng chân răng) thì mắc cài kiểm soát tốt hơn. Khay trong gọn, dễ chải, nhưng chỉ chạy **khi có đeo**. Bác sĩ theo dõi quan trọng hơn món đồ.
# Hai cách đẩy răng
!hinh hai | Hình 1. Hàm trên nhìn từ trước. Nút dán bằng composite giúp khay có chỗ bám. | 53
- **Mắc cài** (bracket) dán cố định trên răng. **Dây cung** (archwire) bị cong theo răng lệch, nó muốn thẳng lại nên kéo răng theo.
- **Khay trong** (clear aligner) là một chuỗi khay. Mỗi khay làm lệch sẵn chừng **0,25 mm** so với răng, đeo **1–2 tuần** rồi đổi khay kế.
- Khay ép bằng nhựa nên có việc khó làm: xoay răng tròn, kéo răng trồi, đưa cả chân răng đi. Vì vậy mới cần **nút dán**.
# Một cuộc niềng đi qua mấy chặng?
1) **Làm đều**: dây mềm, lực nhẹ, đưa răng về thẳng hàng.
2) **Khép khoảng**: kéo răng vào chỗ trống nếu có nhổ, chỉnh răng chìa.
3) **Hoàn thiện**: dựng chân răng, chỉnh cho hai hàm cắn khít.
4) **Duy trì**: tháo mắc cài, đeo hàm giữ răng, coi câu 10.
!noi men:cuoi:noi | Của tui mỗi khay một phần tư li. Đi kiểu này tới bao giờ mới tới chợ?
===
# Đặt lên bàn cân
|Tiêu chí|Mắc cài|Khay trong|
|**Lệch nhẹ – vừa**|Làm tốt|Làm tốt. Chưa thấy khác rõ về thời gian[1]|
|**Ca nhổ răng**|Xong sớm hơn, dựng chân răng tốt hơn[2]|Làm được, khó hơn|
|**Khớp cắn lúc xong**|Hai hàm chạm nhau khít hơn[3]|Ít điểm chạm hơn[3]|
|**Chải răng**|Khó, tốn thời gian|Dễ hơn. Ít mảng bám hơn lúc đầu, bằng chứng còn yếu[4]|
|**Ăn uống**|Phải kiêng đồ cứng, dẻo|Tháo ra ăn, chải rồi đeo lại|
|**Sự cố hay gặp**|Rớt mắc cài, dây đâm má|**Quên đeo**, mất khay|
# Con số quyết định của khay
!hinh gio | Hình 2. Một ngày của người đeo khay. Mỗi ô là một giờ. | 21
Các hãng và bác sĩ thường dặn đeo **20–22 giờ mỗi ngày**. Đeo thiếu thì răng chưa tới chỗ mà khay kế đã tới lượt, khay sẽ **hở** ra ở rìa cắn. Dấu hiệu đó gọi là **khay không khít** (lack of tracking).
# Mắc cài cũng có nhiều loại
- **Kim loại**: bền, nhỏ, rẻ nhất. **Sứ**: gần màu răng, giòn hơn, dày hơn.
- **Mặt trong**: giấu hết, khó chải, dễ vướng lưỡi, chi phí cao.
- **Tự buộc**: có nắp trượt giữ dây, khỏi cần thun buộc. Đừng chọn chỉ vì quảng cáo “nhanh gấp đôi”.
!sai Khay trong không đau. => Vẫn **ê** một, hai ngày đầu của mỗi khay mới, vì vẫn là lực ép lên dây chằng.
!noi nga:nham:niengnoi | Tui hai mươi bốn giờ, khỏi đếm. Tháo có được đâu mà đếm!
===
# Chọn cho mình bằng năm câu hỏi
1) Ca của em **khó hay dễ**? Có nhổ răng không?
2) Em có đeo nổi **22 giờ một ngày** không, kể cả lúc đi chơi?
3) Em **ăn vặt** nhiều không? Mỗi lần ăn là một lần tháo và chải.
4) Công việc có cần nói nhiều, có cần giấu mắc cài không?
5) **Bác sĩ này** quen làm loại nào? Ai theo dõi mỗi lần hẹn?
# Mất khay thì làm gì?
- Đeo lại **khay liền trước** để giữ răng, rồi gọi bác sĩ ngay trong ngày.
- **Đừng tự nhảy** sang khay kế nếu chưa hỏi.
- Tháo ra là bỏ vào **hộp cứng**. Không gói khăn giấy, không ngâm nước nóng vì nhựa cong.
!vd Ca ngắn: Nữ 30 tuổi, bán hàng online, uống trà sữa rải rác cả ngày, răng chen nhẹ. Cô muốn khay vì đẹp. // **Về chuyên môn:** ca nhẹ, khay làm được. // **Về thói quen:** uống ngọt suốt ngày thì hoặc khay nằm trong hộp, hoặc đường nằm trong khay. // **Cách nói:** “Chị chọn khay thì phải bỏ được kiểu uống rải rác. Chưa bỏ được thì mắc cài chạy chắc hơn.”
!sai Khay thì khỏi cần bác sĩ, tự đổi là xong. => Vẫn phải khám: coi khay khít chưa, nướu ra sao, chân răng đi đúng chưa.
!nn Ca nhẹ: cả hai. Ca khó: nghiêng về mắc cài. // Khay chỉ chạy khi nằm trong miệng, 22 giờ một ngày. // Mất khay: đeo khay trước, gọi bác sĩ.
!noi tam:cuoi:noi | Hàm tui cũng tháo ra lắp vô, mà nó đâu có đi đâu!
'''
