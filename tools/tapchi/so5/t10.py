from ic import *
SO, MAU = 10, TIM
HOI = ['Trồng răng rồi, xài', 'được *bao lâu*?']
TUA = 'Bảo hành trọn đời'
def h_cot():
    s = nen(430); ds = [('Cầu răng', 'thường', 93.8, 89.2), ('Cầu đèo', '(một trụ)', 91.4, 80.3), ('Cầu dán', '(mài rất ít)', 91.4, 82.9), ('Mão đơn', 'trên implant', 94.5, 89.4), ('Cầu răng', 'trên implant', 95.2, 86.7)]
    Y = lambda v: 330 - v * 2.7; s += ''.join(P(f'M92,{Y(v)} H980', K0, '#E8DDC4', 3) + L(f'{v}%', 84, Y(v) + 8, 21, 'end', dam=600) for v in (25, 50, 75, 100)) + P('M92,44 V330 H984', K0, INK, 5)
    for i, (a, b, u, v) in enumerate(ds):
        x = 118 + i * 174
        for j, (q, m) in enumerate(((u, '#BFB3DC'), (v, TIM))): s += R(x + j * 70, Y(q), 62, 330 - Y(q), 4, m, INK, 4) + L(str(q).replace('.', ','), x + j * 70 + 31, Y(q) + 32, 22, 'middle', dam=800).replace(f'fill="{INK}"', f'fill="{INK if not j else "#fff"}"')
        s += L(a, x + 66, 360, 23, 'middle', dam=800) + L(b, x + 66, 384, 20, 'middle', dam=500)
    return 1000, 430, s + R(300, 400, 26, 22, 4, '#BFB3DC', INK, 3) + L('sau 5 năm', 336, 419, 21, dam=700) + R(520, 400, 26, 22, 4, TIM, INK, 3) + L('sau 10 năm', 556, 419, 21, dam=700)
HINH = dict(cot=h_cot)
GIAI = '''
> Không ai bảo đảm được trọn đời. Số liệu gộp cho thấy sau **10 năm**, khoảng **8–9 trong 10** cầu răng và răng trên implant vẫn còn dùng được. “Còn dùng” không có nghĩa là chưa từng trục trặc. Bền tới đâu tùy nhiều vào chải răng và tái khám.
# Coi con số cho rõ
!hinh cot | Hình 1. Tỷ lệ phục hình còn trong miệng, số liệu gộp từ nhiều nghiên cứu[1]. Riêng cầu dán lấy theo tổng quan 2017[2]. | 61
Bản thân **trụ implant** thì bền hơn cái răng gắn trên nó: 96,4% còn sau 10 năm. Nếu tính cả những người bỏ theo dõi thì còn khoảng 93%[3]. Theo dõi tới **20 năm**, khoảng **4 trong 5** trụ vẫn còn[4].
!noi bay:to:noi | Vậy mười người thì có một người xui hả cô?
!noi tuy:cuoi:noi | Không hẳn là xui đâu chú. Có phần do lực cắn, có phần do… cái bàn chải.
===
# “Còn” khác với “êm”
Trong nghiên cứu người ta tách ra hai chữ. **Tồn tại** (survival) là răng vẫn còn trong miệng, dù có thể đã phải sửa. **Thành công** (success) là vừa còn vừa không gặp trục trặc gì.
!so 66% | cầu sứ – kim loại trên implant không gặp trục trặc nào sau 5 năm[5] || 39% so với 16% | người gặp trục trặc trong 5 năm: cầu trên implant so với cầu răng thường[1]
Vậy đồ trên implant **còn nhiều nhưng hay phải sửa vặt**. Cầu răng thường ít sửa vặt hơn, nhưng khi hư thì hay hư ngay răng trụ.
|Loại|Hay gặp chuyện gì?|Sửa sao?|
|**Cầu răng thường**|Sâu, chết tủy răng trụ, sút cầu|Thường phải cắt cầu, làm lại|
|**Mão trên implant**|Ốc hoặc trụ nối lỏng: 12,7% sau 5 năm. Mẻ sứ: 4,5%[6]|Siết hoặc thay ốc, vá hay thay mão|
|**Trụ implant**|Viêm quanh implant|Câu hỏi 8|
|**Hàm tháo lắp**|Lỏng, gãy nền, mòn răng|Đệm, vá, làm mới (câu hỏi 9)|
# Điều gì làm răng giả mau hư?
- **Nghiến răng** mà không đeo máng nhai ban đêm.
- Cắn đá, khui nắp chai, nhai xương, nhai mía.
- Hút thuốc, đường huyết cao, từng bị nha chu nặng.
- Không tái khám. Ốc lỏng sớm mà siết liền thì nhẹ. Để lâu có thể **gãy ốc**.
!nn Sau 10 năm, khoảng 8–9 trong 10 cái còn dùng được. // Trụ implant bền hơn cái răng gắn ở trên. // Tồn tại khác thành công.
===
!vd Ca ngắn: Một phòng khám ghi “bảo hành implant trọn đời”. Bạn của chú Bảy hỏi có nên tin không. // **Đọc kỹ bốn chỗ:** bảo hành **phần nào** (trụ, trụ nối hay mão), **điều kiện** gì (tái khám mấy tháng một lần, có loại trừ hút thuốc không), **chi phí** làm lại ai trả, phòng khám **đóng cửa** thì sao. // **Xin giấy tờ:** hãng implant, số lô, kích thước. Sau này đi đâu sửa cũng cần. // **Trả lời gọn:** bảo hành là lời hứa thay đồ, không phải lời hứa răng sẽ bền trọn đời.
# Lịch bảo trì
1) **Mỗi ngày:** chải hai lần, làm sạch kẽ và gầm cầu.
2) **Mỗi 3–6 tháng, năm đầu:** coi nướu, đo túi, coi ốc, coi khớp cắn.
3) **Sau đó** 6–12 tháng một lần, ngắn hơn nếu nguy cơ cao.
4) **Phim:** chụp lúc gắn răng, sau một năm, rồi theo nhu cầu.
# Khi nào phải quay lại ngay?
- Răng **lúc lắc, xoay**, hoặc cắn thấy cộm lên.
- Sứ mẻ có cạnh bén. Cầu sút một đầu.
- Nướu chảy máu, có mủ, có mùi.
# Hiểu lầm hay gặp
!sai Mắc tiền thì khỏi giữ. => Càng mắc tiền càng nên giữ. Cách giữ thì giống hệt răng thật.
!sai Răng sữa của bé rụng thì cắm implant cho đẹp. => Răng vĩnh viễn sẽ mọc lên thay. Trẻ mất răng vĩnh viễn cũng phải **chờ hết lớn** mới tính implant.
!noi be:cuoi:cuoito | Răng con miễn phí thiệt hả cô? Vậy con giữ kỹ nghen!
'''
