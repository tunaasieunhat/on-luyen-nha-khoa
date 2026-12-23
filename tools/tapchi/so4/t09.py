from nc import *
SO, MAU = 9, XANH
HOI = ['*Tụt nướu* rồi', 'có mọc lại không?']
TUA = 'Ngà chải siêng quá'
RCUA = 'M-36,-72 C-30,-84 30,-84 36,-72 C41,-32 36,0 25,20 C20,60 10,104 0,108 C-10,104 -20,60 -25,20 C-36,0 -41,-32 -36,-72 Z'
def h_tut():
    s = nen(370)
    for i, (t, u, ym, yx) in enumerate((('Bình thường', 'nướu phủ sát cổ răng', 118, 168), ('Tụt nướu', 'chân răng lộ ra ngoài', 184, 236), ('Sau khi ghép', 'mô ghép che lại chân răng', 126, 236))):
        x = 14 + i * 327; w = 318; T_ = Rang(x + 108, 26, 126, 420, 76); y1 = 306; nd = T_.mo(-1, x - 6, y1, 118, 20, 168, 0) + T_.mo(1, x + w + 6, y1, ym, 18 if i < 2 else 24, yx, 0) + T_.ve(5)
        if i == 2: nd += P(f'M{x+184},{140} C{x+206},{134} {x+226},{150} {x+232},{176} C{x+234},{204} {x+206},{222} {x+176},{218} C{x+176},{190} {x+180},{160} {x+184},{140} Z', '#F7C98B', INK, 3.6, 'stroke-dasharray="10 7"') + dan(x + 232, 74, x + 212, 166) + L('mô liên kết', x + 197, 44, 18, dam=800) + L('ghép vào', x + 197, 65, 18, dam=800)
        if i == 1: nd += dan(x + 226, 92, x + 180, 156) + L('Chân răng', x + 190, 58, 20, dam=800) + L('không men', x + 190, 81, 19, dam=500)
        if i == 0: nd += dan(x + 226, 84, x + 178, 126) + L('Nối men –', x + 200, 52, 20, dam=800) + L('xê măng', x + 200, 75, 20, dam=800)
        s += o4(x, 14, w, 286, nd) + L(t, x + w / 2, 332, 26, 'middle', dam=800) + L(u, x + w / 2, 359, 20, 'middle', dam=500)
    return 1000, 370, s
def h_rt():
    s = nen(330)
    for i, (t, u, kn, kg) in enumerate((('RT1', 'nướu kẽ còn nguyên', 128, 0), ('RT2', 'nướu kẽ mất ít hơn mặt ngoài', 156, 0), ('RT3', 'nướu kẽ mất nhiều hơn', 206, 0))):
        x = 14 + i * 327; w = 318; k = 104; X = [x + w / 2 + (j - 1) * k for j in range(3)]; g = 192; nd = R(x, 60, w, 230, 0, '#8A4A55', K0, 0) + ''.join(G(f'translate({a:.0f},{132}) scale(1.42,1.5)', P(RCUA, '#FFFDF6', INK, 3.4) + P('M-29,12 C-24,24 -20,52 -13,84 M29,12 C24,24 20,52 13,84', K0, K0, 0)) for a in X)
        nd += G(f'translate({X[1]:.0f},{132}) scale(1.42,1.5)', P('M-29,10 C-10,22 10,22 29,10 C24,24 20,60 0,106 C-20,60 -24,24 -29,10 Z', CHAN, INK, 3))
        nd += P(f'M{x-6},{kn+4} C{X[0]-k*.3:.0f},{max(kn+38,168)} {X[0]+k*.3:.0f},{max(kn+38,168)} {X[0]+k/2:.0f},{kn} C{X[1]-k*.3:.0f},{g+18 if i<2 else 214} {X[1]+k*.3:.0f},{g+18 if i<2 else 214} {X[1]+k/2:.0f},{kn} C{X[2]-k*.3:.0f},{max(kn+38,168)} {X[2]+k*.3:.0f},{max(kn+38,168)} {x+w+6},{kn+4} V300 H{x-6} Z', NUOU, INK, 5)
        s += o4(x, 14, w, 246, nd) + L(t, x + w / 2, 292, 27, 'middle', dam=800) + L(u, x + w / 2, 319, 20, 'middle', dam=500)
    return 1000, 330, s
HINH = dict(tut=h_tut, rt=h_rt)
GIAI = '''
> Nướu tụt rồi thì **không tự mọc lên lại**. Nhưng ta có thể giữ cho nó **đứng yên**. Khi cần thì **phẫu thuật ghép nướu** để che lại chân răng. Việc đầu tiên là tìm và bỏ nguyên nhân.
# Tụt nướu là gì?
**Tụt nướu** (gingival recession) là bờ nướu nằm thấp hơn đường nối men – xê măng, làm **chân răng lộ ra**. Chân răng không có men nên dễ ê, dễ mòn và dễ sâu.
!hinh tut | Hình 1. Phía bên phải mỗi răng là mặt ngoài, phía môi và má. | 53
# Vì sao nó không tự mọc lại?
Nướu trầy thì vài ngày là lành, vì phần nền bên dưới còn. Nướu tụt thì khác. **Xương mặt ngoài** đã mỏng hoặc mất, sợi bám vào chân răng đã đứt, mặt chân răng lại bị mảng bám phủ. Không còn chỗ tựa để nướu bò lên.
# Ai dễ bị tụt nướu?
- Nướu **mỏng sẵn** (kiểu hình nướu mỏng), nhìn xuyên thấy cây đo túi.
- Răng nằm **lệch ra ngoài** cung hàm, hoặc bị đẩy ra khi chỉnh nha.
- **Viêm nha chu** làm mất xương ở nhiều răng.
- Chải ngang, chải mạnh, lông cứng. Khuyên môi, khuyên lưỡi cọ vào nướu.
===
# Có chắc là do chải răng mạnh không?
Sách nào cũng nhắc chuyện này, và nhiều khảo sát thấy có liên quan. Nhưng hai tổng quan hệ thống năm 2007 và 2015 đều kết luận là bằng chứng **chưa đủ để khẳng định hay bác bỏ**[1,2]. Lý do là khó làm thử nghiệm bắt người ta chải sai nhiều năm. Trong lúc chờ, chỉnh lại cách chải vẫn hợp lý vì không mất gì.
# Ghép nướu che được tới đâu?
Tùy vào **nướu ở kẽ răng**. Nướu kẽ là chỗ tựa cho phần ghép.
!hinh rt | Hình 2. Phân loại Cairo. Răng giữa bị tụt nướu, phần vàng là chân răng lộ. | 46
|Loại|Nướu và bám dính ở kẽ răng|Khả năng che kín|
|**RT1**|Còn nguyên|Cao|
|**RT2**|Có mất, nhưng không quá mặt ngoài|Che được một phần, có khi kín|
|**RT3**|Mất nhiều hơn mặt ngoài|Khó che kín|
Tổng quan Cochrane 2018 gom **48 thử nghiệm**: phần lớn kỹ thuật đều làm nướu bớt tụt. Khi vừa muốn che chân răng vừa muốn nướu dày hơn thì **ghép mô liên kết** nhỉnh hơn một chút[3]. Mô ghép thường lấy ở vòm miệng, chỗ lấy đau chủ yếu trong tuần đầu[3].
!nn Tụt rồi không tự mọc lại, nhưng giữ đứng yên được. // Nướu kẽ còn nguyên thì ghép dễ che kín. // Ê cổ răng: xử lý chỗ lộ ngà và nguyên nhân.
===
!vd Ca ngắn: Ngà, 22 tuổi, ê răng nanh trên hai bên khi ăn kem. Chải bốn lần mỗi ngày, chải ngang, lông cứng. Răng 13 và 23 tụt nướu 2 mm mặt ngoài. Nướu kẽ còn nguyên, túi 2 mm, không chảy máu, nướu mỏng. // **Chẩn đoán:** tụt nướu RT1 răng 13, 23. // **Hôm nay:** đổi bàn chải mềm, sửa cách chải, bôi vecni fluor, **chụp hình và đo** để so. // **Ghép nướu khi:** tụt thêm, ê không đỡ, hoặc muốn cải thiện thẩm mỹ.
# Sửa cách chải trong bốn bước
1) Cầm bàn chải bằng **ba ngón tay** như cầm bút, khỏi ấn mạnh.
2) Đặt nghiêng, rung nhẹ, rồi hất **từ nướu về phía răng**.
3) Ngày hai lần, mỗi lần hai phút là đủ.
4) Lông bàn chải xòe ra sau vài tuần là đang chải quá mạnh.
# Hiểu lầm hay gặp
!sai Tụt nướu thì chải ít lại. => Chải đúng và nhẹ, không phải chải ít. Bỏ chải thì viêm làm nướu tụt thêm.
!sai Bôi dầu, xoa nướu cho nó mọc lên. => Chưa có cách bôi thoa nào làm nướu mọc lại.
!sai Răng dài ra là răng đang trồi. => Có khi răng đứng yên, nướu mới là thứ tụt xuống. Đo từ đường nối men – xê măng thì biết.
!noi men:nham:cuoito | Tui chải một lần mỗi ngày, nướu còn nguyên nè bà!
'''
