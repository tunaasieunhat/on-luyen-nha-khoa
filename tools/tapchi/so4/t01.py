from nc import *
SO, MAU = 1, '#E0322B'
HOI = ['Đánh răng', 'sao *ra máu*?']
TUA = 'Bọt kem màu hồng'
def h_khe():
    s = nen(390)
    for i, (t, u, v) in enumerate((('Nướu khỏe', 'bờ mỏng, ôm sát răng', 0), ('Nướu viêm', 'mạch giãn, bờ nướu phù, đụng là chảy máu', 1))):
        x = 20 + i * 490; w = 470; T_ = Rang(x + 126, 34, 128, 460, 84); y1 = 340
        nd = T_.mo(-1, x - 6, y1, 122, 20 + 8 * v, 196, v) + T_.mo(1, x + w + 6, y1, 122 - 6 * v, 20 + 14 * v, 196, v) + T_.ve(5)
        if v: nd += T_.mang(1, 84, 146, .1) + T_.mang(-1, 88, 140, .09) + giot(x + 236, 74, 1.25) + giot(x + 258, 102, .9)
        s += o4(x, 16, w, 306, nd) + L(t, x + w / 2, 350, 27, 'middle', dam=800) + L(u, x + w / 2, 378, 21.5, 'middle', dam=500)
        X = x + 304
        if not v: s += dan(X - 6, 70, x + 208, 128) + L('Khe nướu', X, 66, 23, dam=800) + L('nông, 1–3 mm', X, 92, 20, dam=500) + dan(X - 6, 214, x + 198, 178) + L('Chỗ nướu', X + 2, 222, 21, dam=700) + L('dính vào răng', X + 2, 246, 21, dam=700)
        else: s += dan(X + 6, 46, x + 208, 104) + L('Mảng bám', X + 12, 52, 23, dam=800) + dan(X + 40, 176, x + 296, 200) + R(X + 14, 150, 118, 34, 8, '#fff', INK, 3) + L('Mạch giãn', X + 73, 174, 20, 'middle', dam=800)
    return 1000, 390, s
HINH = dict(khe=h_khe)
GIAI = '''
> Nướu khỏe thì chải không chảy máu. Nướu **viêm** thì mạch máu giãn, lớp biểu mô lót khe nướu mỏng và loét, nên lông bàn chải chạm nhẹ là máu ra. Nguyên nhân thường gặp nhất là **mảng bám** nằm lâu ở bờ nướu.
# Khe nướu là chỗ nào?
Giữa răng và nướu có một rãnh nông gọi là **khe nướu** (gingival sulcus). Đáy khe là chỗ biểu mô nướu dính vào răng. Mảng bám đọng ở miệng khe thì nằm sát nướu nhất.
!hinh khe | Hình 1. Răng cắt dọc. Lớp vàng ở cổ răng bên phải là mảng bám. | 56
# Từ mảng bám tới giọt máu
1) Mảng bám đọng ở bờ nướu. Vi khuẩn thả chất kích thích vào khe.
2) Chỉ sau **2–4 ngày**, mạch máu ngay dưới biểu mô đã bắt đầu viêm[2].
3) Mạch **giãn** và thấm dịch, bạch cầu đi ra. Nướu đỏ và phù lên.
4) Biểu mô lót khe mỏng đi, có chỗ loét. Mao mạch nằm sát ngay bên dưới.
5) Lông bàn chải, thức ăn cứng hay cây đo túi chạm vào thì **chảy máu**.
Như vậy chảy máu là chuyện xảy ra **sau cùng**. Lúc thấy máu thì nướu đã viêm ít nhất vài ngày rồi.
===
# Thí nghiệm nổi tiếng: ngưng chải răng
Năm 1965, nhóm của Löe nhờ những người trẻ có nướu khỏe **ngưng làm sạch răng** rồi theo dõi.
!so 10–21 ngày | thì ai cũng bị viêm nướu[1] || Khoảng 1 tuần | chải kỹ trở lại thì nướu lại khỏe[1] || 50–90% | người lớn ở Anh và Mỹ có viêm nướu, tùy nghiên cứu[3]
Thí nghiệm này cho biết hai điều. Một là mảng bám **gây ra** viêm nướu. Hai là viêm nướu **lành lại được** khi hết mảng bám.
# Nhìn nướu, biết được gì?
|Dấu hiệu|Nướu khỏe|Nướu viêm|
|Màu|Hồng, có thể có đốm nâu do sắc tố|Đỏ hoặc đỏ bầm|
|Bờ nướu|Mỏng, ôm sát răng|Phù, tròn bờ|
|Bề mặt|Săn, có thể lấm tấm như vỏ cam|Bóng, mất lấm tấm|
|Khi đo túi|Không chảy máu|**Chảy máu** sau vài giây|
Bác sĩ đo quanh từng răng rồi tính **tỷ lệ chỗ chảy máu** (bleeding on probing, viết tắt BOP). Từ **10%** số chỗ trở lên thì gọi là viêm nướu, nếu túi không sâu và xương còn nguyên[4].
!noi men:to:noi | Vậy chảy máu là dấu hiệu, chưa phải tên bệnh hả cô?
!noi tuy:cuoi:noi | Đúng. Nó nói cho em biết chỗ đó đang viêm. Viêm vì cái gì thì phải khám tiếp.
!nn Nướu khỏe chải không chảy máu. // Mảng bám gây viêm, viêm làm mạch giãn và biểu mô mỏng. // Hết mảng bám thì viêm nướu lành lại.
===
!vd Ca ngắn: Cô Tư, 45 tuổi, chảy máu khi chải răng một tuần nay. Không sốt, không bầm da, không uống thuốc chống đông. Mảng bám dày ở bờ nướu, nướu đỏ, chảy máu khi thăm ở nhiều chỗ. // **Nhận định:** viêm nướu do mảng bám. // **Hôm nay:** làm sạch, chỉ cách chải, hẹn coi lại sau vài tuần. // **Còn phải làm:** đo túi toàn hàm để coi có nha chu đi kèm không (câu hỏi 5).
# Hỏi sáu câu trước khi kết luận
1) Chảy máu **khi chải** hay **tự chảy**?
2) Bao lâu rồi? Một chỗ hay nhiều chỗ?
3) Có sốt, bầm da, xanh xao, sụt cân không?
4) Đang uống thuốc gì? Hỏi kỹ thuốc chống đông, thuốc huyết áp.
5) Có thai, đái tháo đường, bệnh gan, bệnh máu không?
6) Có hút thuốc không? Người hút thuốc ít chảy máu dù bệnh nặng (câu hỏi 6).
# Hiểu lầm hay gặp
!sai Chảy máu là tại bàn chải cứng. => Lông quá cứng có thể làm trầy nướu một chỗ. Chảy máu nhiều chỗ, nhiều ngày thì nghĩ tới viêm trước.
!sai Chảy máu là do nóng trong người. => “Nóng trong” không phải là chẩn đoán. Nhìn sát bờ nướu sẽ thấy mảng bám.
!sai Thiếu vitamin C, uống viên C là hết. => Thiếu vitamin C nặng đúng là gây chảy máu nướu, nhưng ít gặp. Viên C không lấy được mảng bám.
!noi be:cuoi:noi | Vậy từ nay con soi bọt kem mỗi sáng!
'''
