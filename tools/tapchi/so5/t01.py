from ic import *
SO, MAU = 1, '#E0322B'
HOI = ['Mất một răng,', '*kệ* được không?']
TUA = 'Xóm răng có nhà bỏ trống'
def h_ba():
    s = nen(430)
    for i, (t, u) in enumerate((('Mới mất răng 46', 'hai bên còn đứng thẳng'), ('Vài năm sau, nếu bị nhiều', 'răng 47 nghiêng, răng 16 trồi, xương tiêu'))):
        x = 16 + i * 492; w = 476; ym, yt = 262, 98; xs = [x + 62, x + 176, x + 318, x + 424]
        nd = hamtren(x - 6, yt, w + 12, 140, 22) + rtrenv(x + 70, yt, .58) + rtrenv(x + 226 + 14, yt + (0 if not i else 34), .62, 0, '#FFFDF6' if not i else '#FFE9C9') + rtrenv(x + 410, yt, .58)
        if not i: nd += hamduoi(x - 6, ym, w + 12, 140, 22) + P(f'M{x+196},{ym+2} C{x+204},{ym+44} {x+276},{ym+44} {x+284},{ym+2}', '#E2858E', INK, 4)
        else:
            nd += P(f'M{x-6},{ym} H{x+126} C{x+176},{ym+4} {x+176},{ym+42} {x+246},{ym+42} C{x+306},{ym+40} {x+316},{ym} {x+358},{ym} H{x+w+6} V{ym+150} H{x-6} Z', NUOU, INK, 4.5) + P(f'M{x-6},{ym+22} H{x+124} C{x+170},{ym+28} {x+176},{ym+66} {x+246},{ym+66} C{x+304},{ym+64} {x+316},{ym+24} {x+364},{ym+22} H{x+w+6} V{ym+150} H{x-6} Z', XUONG, '#C9A96A', 4)
        nd += rmol(x + 376, ym, .58, 0, '#FFFDF6', '45') + rmol(x + 100 + (26 if i else 0), ym + (4 if i else 0), .62, 17 if i else 0, '#FFFDF6' if not i else '#FFE9C9', '47')
        s += o4(x, 14, w, 356, nd) + L(t, x + w / 2, 396, 26, 'middle', dam=800) + L(u, x + w / 2, 421, 21, 'middle', dam=500)
        s += L('16', x + 240, yt + (30 if not i else 64), 24, 'middle', dam=800)
        if i: s += mui(x + 306, 104, 0, 34, D0, 8) + mui(x + 172, 226, 34, 0, D0, 8) + nh('trồi', x + 356, 130, 58, 21) + nh('nghiêng', x + 226, 262, 90, 20) + nh('xương tiêu', x + 230, 350, 120, 21)
        else: s += nh('chỗ trống', x + 240, 336, 112, 21)
    return 1000, 430, s
HINH = dict(ba=h_ba)
GIAI = '''
> Không phải ai mất một răng cũng **bắt buộc** phải trồng lại. Răng bên cạnh **có thể** nghiêng, răng đối diện **có thể** trồi, xương chỗ đó tiêu dần. Nhưng mức độ mỗi người mỗi khác. Phải khám rồi mới quyết định trồng hay theo dõi.
# Chuyện gì có thể xảy ra?
!hinh ba | Hình 1. Chỗ mất răng 46 nhìn từ bên má. Bên phải là trường hợp bị nhiều, không phải ai cũng vậy. | 61
1) **Răng bên cạnh nghiêng** về chỗ trống. Kẽ răng rộng ra, dễ dắt thức ăn.
2) **Răng đối diện trồi** (overeruption). Răng luôn có xu hướng mọc tới khi chạm răng kia. Hết răng chạm thì nó đi tiếp.
3) **Xương ổ tiêu**. Xương ổ sống nhờ lực truyền từ chân răng. Hết chân răng thì cơ thể dọn bớt (câu hỏi 6).
4) **Nhai lệch bên**. Người bệnh dồn sang bên còn đủ răng.
!noi be:to:noi | Xóm răng cũng giống xóm mình hả cô? Nhà trống là có người lấn qua.
!noi tuy:cuoi:noi | Gần giống vậy. Chỉ khác là không phải xóm nào cũng lấn, và lấn nhanh hay chậm thì tùy người.
Mục 1 và 2 mà nhiều thì lúc trồng răng sẽ khó: chỗ trống vừa **hẹp** vừa **thấp**, không đủ chỗ cho cái răng mới.
===
# Có thiệt là răng sẽ chạy hết không?
Các nghiên cứu nói không giống nhau. Đọc kỹ mới thấy vì sao.
|Nghiên cứu|Thấy gì|
|Craddock và Youngson 2004[1]|**83%** răng sau mất răng đối diện có trồi, từ 0,5 tới 5,4 mm|
|Kiliaridis 2000[2]|24% trồi trên 2 mm, nhưng 18% **không trồi** chút nào|
|Shugars 2000[3]|Theo dõi nhiều năm: 99% chỉ trồi từ 1 mm trở xuống, đa số chỗ trống hẹp lại không quá 1 mm|
Nói gọn: răng trồi là chuyện **hay gặp**, nhưng trồi **nhiều** thì chỉ ở một số người. Không ai đoán chắc được mình thuộc nhóm nào, nên nếu chưa trồng thì phải **theo dõi**.
# Khi nào để vậy cũng được?
Có một khái niệm tên là **cung răng ngắn** (shortened dental arch): mất các răng cối lớn nhưng còn răng trước và răng cối nhỏ chạm nhau tốt.
!so 15 năm | theo dõi người mất hết răng cối lớn ở một hàm[4] || Như nhau | chất lượng sống giữa nhóm đeo hàm thay răng cối và nhóm để cung răng ngắn[4]
Vậy mất răng cối **cuối cùng**, nhai vẫn êm, không thấy xấu thì để yên và theo dõi là một lựa chọn đúng.
!noi nga:thuong:noi | Còn chú Bảy mất răng số 6, răng nhai chính, hai bên còn răng. Trường hợp này nên tính chuyện trồng.
!nn Răng kế nghiêng, răng đối trồi, xương tiêu: có thể xảy ra, mức độ tùy người. // Cung răng ngắn nhai êm thì có thể chỉ cần theo dõi. // Chưa trồng thì phải hẹn khám lại.
===
!vd Ca ngắn: Chú Bảy, 60 tuổi, mất răng 46 bốn tháng. Răng 45, 47 còn chắc, 47 mới nghiêng nhẹ. Răng 16 chưa trồi rõ. Chú nhai dồn bên trái và hay dắt thức ăn. // **Nhận định:** mất răng đơn lẻ, còn đủ chỗ để phục hình, có than phiền về nhai. // **Đề nghị:** nên phục hồi. Lấy mẫu hàm, chụp phim, bàn ba cách ở câu hỏi 2. // **Nếu chú chưa muốn làm:** lấy mẫu hàm hoặc quét lưu lại hôm nay, sáu tháng sau so lại.
# Năm điều cần coi trước khi khuyên
1) Mất răng **nào**, còn bao nhiêu cặp răng nhai chạm nhau?
2) Người bệnh **thấy phiền** gì: nhai, nói, thẩm mỹ, dắt thức ăn?
3) Răng bên cạnh có **sâu, nha chu, nghiêng** không?
4) Răng đối diện **trồi** chưa, còn cao bao nhiêu mm?
5) Lâu rồi hay mới nhổ? Mới nhổ thì xương còn đang tiêu nhanh.
# Hiểu lầm hay gặp
!sai Mất một răng mà không trồng là hư cả hàm. => Nói vậy là dọa. Có người bị ảnh hưởng nhiều, có người gần như không. Khám rồi mới biết.
!sai Răng trong cùng, không ai thấy, kệ nó. => Có khi kệ được, có khi không. Răng đối diện trồi xuống có thể làm cắn vướng.
!sai Đợi vài năm rồi trồng cũng như nhau. => Đợi lâu thì xương tiêu, răng kế nghiêng. Trồng vẫn được nhưng dễ phải ghép xương hoặc chỉnh răng trước.
!noi be:cuoi:noi | Còn hột me thì cất ở đâu cũng được, đừng cất trong răng!
'''
