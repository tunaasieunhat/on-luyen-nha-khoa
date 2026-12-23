from nc import *
SO, MAU = 7, CAM
HOI = ['*Tiểu đường* dính gì', 'tới nướu?']
TUA = 'Chén chè thứ ba'
def h_vong():
    s = nen(380)
    def hop(x, y, w, h, m, t, u): return R(x + 5, y + 6, w, h, 22, INK, K0, 0) + R(x, y, w, h, 22, m, INK, 5) + ''.join(L(a, x + w / 2, y + 44 + i * 34, 29, 'middle', dam=800) for i, a in enumerate(t)) + L(u, x + w / 2, y + h - 18, 20, 'middle', dam=500)
    s += P('M250,128 C300,34 690,34 746,122', K0, INK, 15) + P('M250,128 C300,34 690,34 746,122', K0, '#E5853F', 9) + mui(738, 108, 12, 24, '#E5853F', 9)
    s += P('M746,252 C690,346 300,346 250,256', K0, INK, 15) + P('M746,252 C690,346 300,346 250,256', K0, '#5E86C9', 9) + mui(258, 272, -12, -24, '#5E86C9', 9)
    s += hop(40, 130, 300, 124, '#FCE3CF', ['Đường huyết', 'cao kéo dài'], '') + hop(660, 130, 300, 124, '#F6D3D6', ['Viêm nha chu', 'nặng'], '')
    s += R(318, 26, 364, 92, 14, '#fff', INK, 3.6) + ''.join(L(a, 500, 54 + i * 26, 20.5, 'middle', dam=700 if i == 0 else 500) for i, a in enumerate(('Chiều thứ nhất', 'AGE đọng trong mô, bạch cầu', 'lệch nhịp, mạch nhỏ tổn thương')))
    return 1000, 380, s + R(318, 268, 364, 92, 14, '#fff', INK, 3.6) + ''.join(L(a, 500, 296 + i * 26, 20.5, 'middle', dam=700 if i == 0 else 500) for i, a in enumerate(('Chiều thứ hai', 'chất viêm vào máu, tế bào', 'kém nghe lời insulin')))
HINH = dict(vong=h_vong)
GIAI = '''
> Có liên quan, và đi **hai chiều**. Đường huyết cao làm nướu dễ viêm, lâu lành, mất xương nhanh hơn. Ngược lại, nha chu nặng làm đường huyết khó kiểm soát hơn. Chữa nha chu giúp đường huyết giảm **một chút**, không thay được thuốc.
# Con đường hai chiều
!hinh vong | Hình 1. Đái tháo đường và nha chu kéo nhau nặng thêm. | 54
# Chiều thứ nhất: đường cao hại nướu
- Đường dư gắn vào protein, tạo ra **AGE** (sản phẩm đường hóa bền vững). AGE đọng trong mô nha chu và kích tế bào tiết chất viêm[1].
- **Bạch cầu trung tính** làm việc lệch nhịp: chống vi khuẩn kém hiệu quả, lại nán lại lâu nên phá mô nhiều hơn[1].
- **Mạch máu nhỏ** bị tổn thương, mô được nuôi kém nên vết thương lâu lành.
!so Khoảng 3 lần | là mức tăng nguy cơ nha chu ở người đái tháo đường[1] || Càng cao càng nặng | đường huyết càng cao, nha chu càng dễ nặng[1]
!noi nga:thuong:noi | Vậy chú Bảy chải răng kỹ mà đường huyết cao hoài thì nướu vẫn khổ.
===
# Chiều thứ hai: nha chu nặng làm đường khó xuống
Trong túi nha chu có viêm kéo dài. Chất viêm như **TNF-α** và **IL-6** đi vào máu, làm tế bào giảm đáp ứng với insulin. Tình trạng này gọi là **kháng insulin**: insulin có mặt mà đường vẫn khó vào tế bào.
# Vậy chữa nha chu thì đường xuống bao nhiêu?
Người ta đo bằng **HbA1c**, con số cho biết đường huyết trung bình trong khoảng ba tháng gần đây.
!so 0,43 điểm % | là mức HbA1c giảm thêm sau 3–4 tháng[2] || 0,30 điểm % | là mức giảm sau 6 tháng[2] || 30 thử nghiệm | với 2.443 người cho ra con số ở mốc 3–4 tháng[2]
Ví dụ, HbA1c từ 7,43% xuống còn khoảng 7%[2]. Mức giảm này có ý nghĩa, nhưng chỉ là **phần cộng thêm** vào thuốc, ăn uống và vận động.
# Dấu hiệu ở miệng gợi ý nên thử đường huyết
- Nướu sưng, **áp xe nha chu** nhiều chỗ hoặc tái đi tái lại.
- Nha chu nặng mà tuổi còn trẻ, hoặc nặng hơn nhiều so với lượng mảng bám.
- **Khô miệng**, nấm Candida, vết nhổ lâu lành.
- Kèm khát nhiều, tiểu nhiều, sụt cân không rõ lý do.
!noi men:to:noi | Vậy phòng nha cũng phát hiện được đái tháo đường hả cô?
!noi tuy:cuoi:noi | Nghi ngờ được thôi. Muốn chẩn đoán phải xét nghiệm máu ở cơ sở y tế.
!nn Hai bệnh kéo nhau nặng thêm. // Chữa nha chu: HbA1c giảm thêm khoảng 0,4 điểm %. // Vừa chữa nướu, vừa uống thuốc.
===
!vd Ca ngắn: Chú Bảy, 60 tuổi, đái tháo đường típ 2 tám năm, HbA1c 8,6%, hay quên thuốc. Nướu đỏ phù, túi 5–7 mm nhiều răng, có chỗ chảy mủ. Đường huyết đo tại ghế 11,2 mmol/L sau khi ăn chè. // **Chẩn đoán:** viêm nha chu giai đoạn III, độ C. // **Kế hoạch:** làm sạch trên và dưới nướu, gửi thư cho bác sĩ nội tiết, dặn uống thuốc đều, đo lại túi và HbA1c sau ba tháng.
# Hẹn người đái tháo đường tới ghế nha
1) Hẹn **buổi sáng**, sau khi đã ăn sáng và dùng thuốc như bác sĩ dặn.
2) Hỏi lần đo đường gần nhất và HbA1c gần nhất.
3) Để sẵn **đường hoặc nước ngọt** trong phòng.
4) **Hạ đường huyết** (run, vã mồ hôi, đói cồn cào, lơ mơ): còn tỉnh thì cho uống khoảng 15 g đường, đo lại sau 15 phút. Không tỉnh thì **không đổ nước vào miệng**, gọi 115.
5) Tái khám khoảng ba tháng một lần.
# Hiểu lầm hay gặp
!sai Chữa nướu xong thì bỏ được thuốc tiểu đường. => Không. Tự bỏ thuốc rất nguy hiểm.
!sai Bị tiểu đường thì không được cạo vôi, nhổ răng. => Làm được khi đường huyết tương đối ổn. Chính nhóm này lại cần chữa nướu hơn.
!sai Nướu đau thì ăn chè cho mềm. => Mềm mà nhiều đường thì đường huyết lên, mảng bám cũng thích. Chọn cháo, trứng, đậu hũ.
!noi bay:liec:noi | Còn chè đậu ít đường thì sao cô? Hỏi giùm… cái lưỡi tui.
'''
