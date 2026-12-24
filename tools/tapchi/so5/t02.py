from ic import *
SO, MAU = 2, BACHA
HOI = ['Trồng răng', 'có *mấy cách*?']
TUA = 'Thực đơn ba món'
def h_ba():
    s = nen(392); ym = 176
    for i, (t, u) in enumerate((('Hàm tháo lắp', 'tựa lên nướu và răng, tháo ra được'), ('Cầu răng', 'tựa lên hai răng kế, dán cố định'), ('Implant', 'trụ riêng cắm trong xương'))):
        x = 12 + i * 328; w = 320; a, b, c = x + 58, x + 160, x + 262; nd = hamduoi(x - 6, ym, w + 12, 180, 24)
        if i == 0:
            nd += rmol(a, ym, .5) + rmol(c, ym, .5) + mao_(b, ym - 6, 44, 74, 4, SUV) + P(f'M{b-54},{ym-4} C{b-30},{ym-26} {b+30},{ym-26} {b+54},{ym-4} C{b+44},{ym+8} {b-44},{ym+8} {b-54},{ym-4} Z', '#E98B96', INK, 4)
            for sg, z in ((-1, a), (1, c)): d = f'M{b+sg*46},{ym-10} C{b+sg*62},{ym-34} {z-sg*18},{ym-34} {z+sg*26},{ym-22}'; nd += P(d, K0, INK, 11) + P(d, K0, '#C6D0DB', 5.5)
        elif i == 1:
            for z in (a, c): nd += rmol(z, ym, .5, 0) + R(z - 50, ym - 80, 100, 74, 0, '#F8E9E3', K0, 0) + P(f'M{z-32},{ym-2} L{z-22},{ym-50} C{z-10},{ym-56} {z+10},{ym-56} {z+22},{ym-50} L{z+32},{ym-2} Z', '#F3E2B8', INK, 4)
            nd += R(a + 26, ym - 46, c - a - 52, 22, 4, SU, INK, 4)
            for z, m in ((a, SU), (c, SU)): nd += trong(mao_(z, ym - 2, 47, 76, 4, m), .55)
            nd += mao_(b, ym - 8, 46, 70, 4, SUV)
        else: nd += rmol(a, ym, .5) + rmol(c, ym, .5) + rangimp(b, ym, ym + 26, 19, 96, 45, 76)
        s += o4(x, 14, w, 318, nd) + L(t, x + w / 2, 358, 26, 'middle', dam=800) + L(u, x + w / 2, 384, 19.5, 'middle', dam=500)
        if i == 0: s += dan(x + 90, 54, x + 106, 146) + L('móc', x + 88, 48, 21, 'middle', dam=800) + dan(x + 214, 252, x + 176, 178) + nh('nền nhựa', x + 222, 270, 106, 20)
        if i == 1: s += dan(x + 160, 54, x + 160, 98) + L('nhịp cầu', x + 160, 46, 21, 'middle', dam=800) + dan(x + 100, 262, x + 66, 160) + nh('răng trụ đã mài', x + 142, 280, 160, 20)
        if i == 2: s += dan(x + 206, 50, x + 176, 100) + L('mão sứ', x + 214, 46, 21, dam=800) + dan(x + 226, 252, x + 178, 238) + nh('trụ titan', x + 262, 268, 96, 20)
    return 1000, 392, s
HINH = dict(ba=h_ba)
GIAI = '''
> Có ba cách chính: **hàm tháo lắp**, **cầu răng** và **implant**. Ba cách khác nhau ở chỗ cái răng mới **tựa vào đâu**: vào nướu, vào răng bên cạnh hay vào xương. Không có cách nào tốt nhất cho mọi người.
# Răng mới tựa vào đâu?
!hinh ba | Hình 1. Cùng mất một răng cối dưới, ba cách phục hồi. | 57
- **Hàm tháo lắp** (removable denture): răng giả gắn trên nền nhựa hoặc khung kim loại. Người bệnh tự tháo ra mỗi ngày.
- **Cầu răng** (fixed bridge): hai răng bên cạnh được mài nhỏ làm **trụ**, răng mất là **nhịp cầu** ở giữa. Dán cố định.
- **Implant**: một trụ titan cắm vào xương thay chân răng. Trên trụ là mão răng.
# Vài tên hay nghe ở phòng khám
|Người ta gọi|Nghĩa là|
|**Hàm nhựa, hàm khung**|Hàm tháo lắp từng phần, còn mất hết răng thì gọi là **toàn hàm**. Hàm khung có sườn kim loại, tựa lên răng nên vững hơn|
|**Cầu đèo** (cantilever)|Nhịp cầu chỉ có trụ ở **một bên**, dễ gãy và lung lay trụ hơn cầu thường|
|**Cầu trên implant**|Hai implant đỡ ba, bốn răng|
|**Hàm phủ** (overdenture)|Hàm tháo lắp bấm lên implant (câu hỏi 9)|
===
# So ba cách cạnh nhau
|Tiêu chí|Tháo lắp|Cầu răng|Implant|
|Đụng tới răng kế|Ít, có móc|**Mài nhiều**|Không|
|Cần phẫu thuật|Không|Không|**Có**|
|Cần đủ xương|Không|Không|**Cần**|
|Thời gian|Vài tuần|Khoảng 1–3 tuần|Vài tháng|
|Cảm giác khi nhai|Kém nhất|Gần như răng thật|Gần như răng thật|
|Chi phí lúc đầu|Thấp|Vừa|Cao|
|Giữ xương ở chỗ mất|Không|Không|Giúp giữ một phần|
|Hỏng thì sao?|Dễ sửa, dễ làm lại|Thường phải cắt cả cầu|Sửa từng phần|
Thời gian và chi phí ở bảng này là ước lượng chung, tùy nơi và tùy ca.
# Cái nào bền hơn?
Tổng hợp nhiều nghiên cứu cho thấy cầu răng thường và răng đơn trên implant có tỷ lệ còn dùng được **sau 10 năm gần bằng nhau**, khoảng **89%**[1]. Khác nhau ở **kiểu hỏng**: cầu hay hỏng vì sâu răng trụ, implant hay gặp chuyện ốc lỏng, mẻ sứ. Chi tiết ở câu hỏi 10.
!noi bay:liec:noi | Vậy cứ bền ngang nhau thì tui chọn cái rẻ hơn hả cô?
!noi tuy:thuong:noi | Phải coi hai răng kế bên nữa chú. Răng còn nguyên mà mài thì cái giá đó không nằm trong hóa đơn.
!nn Ba cách khác nhau ở chỗ tựa: nướu, răng kế, xương. // Cầu răng mài răng kế, implant cần phẫu thuật và xương. // Mười năm: cầu răng và implant bền gần ngang nhau.
===
!vd Ca ngắn: Ba người cùng mất răng 46. // **Người A**, 35 tuổi, răng 45 và 47 còn nguyên, xương dày, không bệnh nền. **Nghiêng về implant**, vì khỏi mài hai răng lành. // **Người B**, 50 tuổi, răng 45 và 47 đều đã trám rất lớn, cần bọc mão. **Nghiêng về cầu răng**, vì đằng nào cũng phải mài. // **Người C**, 70 tuổi, mất nhiều răng, ngại phẫu thuật, tiền ít. **Nghiêng về hàm tháo lắp.** Có thể nâng cấp sau.
# Trình tự khám trước khi chọn
1) Hỏi **mong muốn, bệnh nền, thuốc đang dùng**, khả năng chi trả.
2) Chữa cho xong **sâu răng và nha chu** trước. Miệng đang viêm thì chưa trồng.
3) Coi răng kế, răng đối, khoảng trống. Lấy mẫu hàm.
4) Chụp phim. Tính implant thì cần phim **CBCT** để đo xương ba chiều.
5) Trình bày **cả ba cách**, kèm cách thứ tư là **chưa làm gì**. Ghi lại điều đã bàn.
# Coi chừng “hàm khỏi tháo, nửa tiếng là xong”
Đó là hàm nhựa **dán chết** vào răng bên cạnh, thường do người không có giấy phép hành nghề làm. Nền nhựa ép lên nướu mà không tháo ra được nên **không chải sạch được**. Nướu viêm, răng bị dán sâu và lung lay theo. Xem ca khó đoán số 1.
# Hiểu lầm hay gặp
!sai Implant là cách tốt nhất, ai cũng nên làm. => Đúng với nhiều người, không đúng với mọi người. Răng kế cần bọc sẵn thì cầu răng có khi hợp hơn.
!sai Hàm tháo lắp là đồ cổ lỗ sĩ. => Vẫn là lựa chọn tốt khi mất nhiều răng, xương thiếu hoặc không phẫu thuật được.
!noi be:nham:noi | Quán chỉ bán ba món thôi, không có món “rẻ nhất mà sang nhất”.
'''
