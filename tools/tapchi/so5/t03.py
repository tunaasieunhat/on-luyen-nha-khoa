from ic import *
SO, MAU = 3, VANG
HOI = ['Làm cầu răng, *mài*', 'răng kế có uổng không?']
TUA = 'Mượn vai hàng xóm'
def h_cau():
    s = nen(410); ym = 224; x, w = 14, 560; a, b, c = x + 104, x + 284, x + 462
    nd = hamduoi(x - 6, ym, w + 12, 190, 26)
    for z in (a, c): nd += rmol(z, ym, .86) + R(z - 92, ym - 130, 184, 122, 0, '#F8E9E3', K0, 0) + P(f'M{z-54},{ym-4} L{z-38},{ym-82} C{z-18},{ym-92} {z+18},{ym-92} {z+38},{ym-82} L{z+54},{ym-4} Z', '#F3E2B8', INK, 5)
    nd += R(a + 40, ym - 84, c - a - 80, 40, 6, SU, INK, 5)
    for z in (a, c): nd += trong(mao_(z, ym - 2, 78, 128, 5, SU), .5)
    nd += mao_(b, ym - 12, 80, 118, 5, SUV)
    s += o4(x, 14, w, 344, nd) + L('Cầu răng ba đơn vị (nhìn từ bên má)', x + w / 2, 390, 24, 'middle', dam=800)
    s += L('mão', a, 58, 23, 'middle', dam=800) + dan(a, 64, a, 96) + L('nhịp cầu', b, 58, 23, 'middle', dam=800) + dan(b, 64, b, 104) + L('mão', c, 58, 23, 'middle', dam=800) + dan(c, 64, c, 96) + L('cùi răng', a, 186, 22, 'middle', dam=800) + L('cùi răng', c, 186, 22, 'middle', dam=800)
    s += dan(b + 66, 316, b + 40, 222) + nh('gầm cầu: luồn chỉ vô đây', b, 334, 300, 21)
    x = 590; w = 396; nd = ''
    for i, z in enumerate((x + 72, x + 198, x + 324)): nd += cuarang(z, 214, 56, 142, 5, SUV if i == 1 else '#FFFDF6')
    nd += P(f'M{x+214},{112} C{x+240},{98} {x+300},{94} {x+344},{104} C{x+362},{120} {x+360},{164} {x+340},{176} C{x+306},{186} {x+246},{178} {x+214},{164} Z', '#C6D0DB', INK, 5) + P(f'M{x-6},{214} C{x+30},{250} {x+110},{250} {x+134},{206} C{x+150},{252} {x+244},{252} {x+262},{206} C{x+286},{250} {x+370},{250} {x+w+6},{214} V400 H{x-6} Z', NUOU, INK, 5)
    s += o4(x, 14, w, 344, nd) + L('Cầu dán (nhìn từ phía lưỡi)', x + w / 2, 390, 24, 'middle', dam=800) + dan(x + 306, 56, x + 300, 112) + L('cánh dán', x + 306, 50, 23, 'middle', dam=800) + dan(x + 176, 56, x + 192, 92) + L('răng mất', x + 158, 50, 23, 'middle', dam=800) + nh('chỉ tựa một răng, mài rất ít', x + w / 2, 314, 296, 21)
    return 1000, 410, s
HINH = dict(cau=h_cau)
GIAI = '''
> Uổng hay không là tùy hai răng kế. Răng **còn nguyên** mà mài làm trụ thì mất nhiều men ngà, có nguy cơ chết tủy về sau. Răng **đã trám lớn, cần bọc mão sẵn** thì làm cầu lại hợp lý. Răng cửa còn một cách nhẹ tay hơn là **cầu dán**.
# Một cái cầu gồm những gì?
!hinh cau | Hình 1. Trái: cầu thường, vẽ mão trong suốt để thấy cùi răng bên trong. Phải: cầu dán ở răng cửa. | 60
- **Răng trụ** (abutment): răng thật đã mài nhỏ, phần còn lại gọi là **cùi răng**.
- **Nhịp cầu** (pontic): cái răng giả lấp chỗ mất, không có chân.
- **Phần nối** (connector): chỗ nối nhịp với mão. Chỗ này chịu lực nhiều nên phải đủ dày.
# Ba kiểu cầu
|Kiểu|Tựa vào|Còn dùng được sau 10 năm|
|**Cầu thường**|Trụ ở hai đầu|89,2%[1]|
|**Cầu đèo**|Trụ ở một đầu, nhịp thò ra ngoài|80,3%[1]|
|**Cầu dán**|Cánh dán vào mặt trong răng kế|82,9%[2]|
# Tại sao phải mài?
Mão sứ hay kim loại đều cần **chỗ dày** để không gãy, và hai cùi phải **song song** thì cầu mới đặt vào được.
===
# Cái giá của việc mài răng
Mài răng làm mão lấy đi hết lớp men quanh thân răng và một phần ngà. Lớp ngà còn lại mỏng, tủy ở gần hơn. Phần lớn răng trụ vẫn sống khỏe, nhưng **chết tủy** và **sâu ở cổ răng trụ** là hai chuyện hay làm cầu hỏng nhất[1].
Nhịp cầu không có chân, nên lực nhai của nó dồn sang hai răng trụ. Vì vậy trụ phải **chắc**. Người ta hay nhớ bằng **luật Ante**: diện tích chân răng trụ nằm trong xương ít nhất phải bằng diện tích chân của răng mất. Luật này là kinh nghiệm, không phải định luật cứng.
# Cầu dán: mài ít, mà dễ bong hơn
|Tiêu chí|Cầu thường|Cầu dán|
|Mài răng|Nhiều, hết thân răng|Rất ít, ở mặt trong|
|Giữ nhờ|Hình dạng cùi và xi măng|Keo dán vào **men răng**|
|Hợp nhất với|Răng sau, răng kế đã hư|**Răng cửa**, răng kế còn nguyên|
|Còn dùng được sau 5 năm|93,8%[1]|91,4%[2]|
|Kiểu hỏng hay gặp|Sâu, chết tủy răng trụ|**Bong ra**, thường dán lại được|
Cầu dán tựa **một** răng và cầu dán khung **zirconia** có tỷ lệ tồn tại cao nhất trong nhóm cầu dán[2]. Nghe ngược đời: tựa một răng lại bền hơn tựa hai. Lý do là hai răng nhúc nhích khác nhau nên giật qua giật lại, dễ bong một đầu mà không ai hay, rồi sâu ở dưới.
!noi men:to:noi | Vậy bong ra là hên, còn dính một nửa mới là xui hả cô?
!noi tuy:cuoi:noi | Em nói vậy mà đúng. Bong hẳn thì biết liền, bong một đầu thì sâu âm thầm.
!nn Răng kế lành: tránh mài nếu có cách khác. // Răng kế cần bọc sẵn: cầu răng hợp lý. // Răng cửa, răng kế nguyên: nghĩ tới cầu dán.
===
!vd Ca ngắn: Nữ 28 tuổi, mất răng 12 do tai nạn. Răng 11 và 13 còn nguyên, khớp cắn không sâu, cô chưa muốn phẫu thuật. // **Cầu thường 11–13:** phải mài hai răng lành ở người trẻ, tủy còn rộng. Không nên chọn trước. // **Cầu dán tựa răng 11 hoặc 13:** mài rất ít, sau này vẫn chuyển sang implant được. // **Implant:** cũng tốt nếu đủ xương và cô đồng ý phẫu thuật.
# Trước khi mài răng làm cầu, coi đủ sáu điều
1) Răng trụ còn **sống tủy** không? Có tổn thương quanh chóp không?
2) Đo **túi nha chu**, độ lung lay, coi mức xương trên phim.
3) Thân răng trụ còn đủ cao để giữ mão không?
4) Hai răng trụ có **quá nghiêng** không? Nghiêng nhiều thì khó song song.
5) Khoảng mất dài mấy răng? Cầu càng dài càng dễ võng và gãy.
6) Người bệnh có **làm sạch được gầm cầu** không?
# Dặn người bệnh sau khi gắn cầu
- Mỗi tối luồn **chỉ có đầu cứng** (superfloss) hoặc bàn chải kẽ dưới nhịp cầu.
- Thấy cầu **nhúc nhích**, có **mùi** hay vị lạ ở một răng trụ: đi khám liền, đừng đợi rớt.
# Hiểu lầm hay gặp
!sai Bọc sứ rồi thì răng bên trong hết sâu. => Mão không sâu, nhưng **cổ răng thật** ngay dưới bờ mão vẫn sâu.
!sai Mài răng xong lúc nào cũng phải lấy tủy. => Không. Chỉ lấy tủy khi tủy bệnh, hoặc khi cần đặt chốt.
!noi be:to:noi | Con thu tiền qua cầu bằng kẹo nghen. À quên, bằng chỉ nha khoa!
'''
