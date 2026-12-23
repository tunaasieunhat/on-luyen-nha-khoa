from nc import *
SO, MAU = 5, '#C8388B'
HOI = ['*Viêm nướu*, *nha chu*:', 'khác nhau chỗ nào?']
TUA = 'Cây thước nhỏ xíu'
def cay(x, y0, y1, sau, mm):   # cây đo túi, vạch từng mm
    s = P(f'M{x},{y0} V{y1}', K0, INK, 10) + P(f'M{x},{y0} V{y1}', K0, '#EEF3F7', 5)
    return s + ''.join(P(f'M{x-5},{y1-k*mm:.0f} h10', K0, INK, 3.4) for k in range(1, int((y1 - y0) / mm)))
def h_ba():
    s = nen(410)
    for i, (t, u, v, ym, tui, yx, sau) in enumerate((('Nướu khỏe', 'túi 2 mm, xương nguyên', 0, 120, 26, 186, '2 mm'), ('Viêm nướu', 'túi 3 mm, xương nguyên', .8, 110, 38, 186, '3 mm'), ('Viêm nha chu', 'túi 6 mm, xương tiêu', 1, 118, 78, 262, '6 mm'))):
        x = 14 + i * 327; w = 318; T_ = Rang(x + 116, 30, 124, 400, 80); y1 = 344; nd = T_.mo(-1, x - 6, y1, ym, tui, yx, v) + T_.mo(1, x + w + 6, y1, ym, tui, yx, v) + T_.ve(5)
        if v: nd += T_.mang(1, 90, ym + tui * .6, .09)
        if i == 2: nd += T_.voi(1, 128, 184, .15)
        xx = x + 116 + T_.r(ym + tui) + 11; nd += cay(xx, 22, ym + tui, sau, 13)
        s += o4(x, 14, w, 326, nd) + R(xx + 22, 40, 92, 42, 10, '#fff', INK, 3.4) + L(sau, xx + 68, 69, 24, 'middle', dam=800, f='#A32A70') + L(t, x + w / 2, 370, 26, 'middle', dam=800) + L(u, x + w / 2, 397, 20.5, 'middle', dam=500)
    return 1000, 410, s
def h_cal():
    s = nen(330)
    for i, (t, ym, yc, yd, a, b) in enumerate((('Nướu tụt 2 mm', 128, 80, 224, '4', '6'), ('Nướu sưng, phủ lên men 2 mm', 62, 110, 182, '5', '3'))):
        x = 20 + i * 490; w = 470; T_ = Rang(x + 78, -70, yc, 440, 84); nd = T_.mo(1, x + w + 6, 280, ym, yd - ym, 246, .7, mach=False) + T_.mo(-1, x - 6, 280, ym, yd - ym, 246, .7, mach=False) + T_.ve(5, tuy=False); X = x + 214
        s += o4(x, 14, w, 256, nd) + P(f'M{x+60},{yc} H{x+w-14}', K0, D0, 3.6, 'stroke-dasharray="9 7"') + P(f'M{x+150},{ym} H{X+16}', K0, X0, 3.6, 'stroke-dasharray="9 7"') + P(f'M{x+150},{yd} H{x+w-14}', K0, INK, 3.6, 'stroke-dasharray="9 7"')
        s += R(x + w - 190, yc - 30, 180, 26, 6, '#fff', D0, 2.4) + L('nối men – xê măng', x + w - 100, yc - 10, 17.5, 'middle', f=D0, dam=800) + L('đáy túi', x + w - 12, yd + 24, 19.5, 'end', dam=700)
        for q, y0, m, u in ((X, ym, X0, f'túi {a} mm'), (x + 372, yc, D0, f'CAL {b} mm')):
            k = TAY.w(u, 26) + 26; my = (y0 + yd) / 2; s += P(f'M{q},{y0+2} V{yd-2} M{q-9},{y0+2} h18 M{q-9},{yd-2} h18', K0, m, 6) + R(q - k / 2, my - 18, k, 36, 9, '#fff', m, 3.4) + L(u, q, my + 8, 21.5, 'middle', f=m, dam=800)
        s += L(t, x + w / 2, 306, 25, 'middle', dam=800)
    return 1000, 330, s
HINH = dict(ba=h_ba, cal=h_cal)
GIAI = '''
> **Viêm nướu** chỉ ở phần nướu. Xương và dây chằng còn nguyên, chữa là **lành lại**. **Viêm nha chu** thì đã **mất bám dính và tiêu xương**, chữa để dừng bệnh chứ khó mọc lại đủ. Muốn phân biệt phải **đo túi và chụp phim**.
# Ba tình trạng nhìn cạnh nhau
!hinh ba | Hình 1. Cùng một cái răng ở ba tình trạng. Mỗi vạch trên cây đo là 1 mm. | 57
# Cây đo túi cho mình biết gì?
- **Độ sâu túi** (probing depth): từ **bờ nướu** tới đáy túi.
- **Mất bám dính lâm sàng** (clinical attachment loss, CAL): từ **đường nối men – xê măng** tới đáy túi. Con số này mới cho biết đã mất bao nhiêu mô nâng đỡ.
!hinh cal | Hình 2. Túi sâu hơn chưa chắc mất bám dính nhiều hơn. | 46
===
# Vì sao người viêm nướu hoài mà không thành nha chu?
Mảng bám mở đầu câu chuyện. Nhưng mô bị phá phần lớn do **phản ứng viêm của chính cơ thể**: bạch cầu tiết men tiêu mô, tín hiệu viêm gọi **hủy cốt bào** (tế bào tiêu xương) tới. Mỗi người phản ứng mạnh nhẹ khác nhau.
- **Hút thuốc** và **đái tháo đường kiểm soát kém** là hai yếu tố nguy cơ lớn, và thay đổi được.
- **Di truyền** cũng góp phần, nên cần hỏi trong nhà có ai rụng răng sớm không.
- Túi càng sâu càng ít oxy, càng hợp cho **vi khuẩn kỵ khí** và càng khó làm sạch.
!so Hơn 1 tỷ người | có nha chu nặng, năm 2021[2] || 12,5% | tỷ lệ toàn cầu, đã chuẩn hóa theo tuổi[2]
# Bốn giai đoạn (phân loại 2018)
|Giai đoạn|Mất bám dính ở kẽ răng|Tiêu xương trên phim|Mất răng do nha chu|
|**I**, mới bắt đầu|1–2 mm|Dưới 15% chiều dài chân|Chưa|
|**II**, trung bình|3–4 mm|15–33%|Chưa|
|**III**, nặng|Từ 5 mm|Tới giữa chân răng hoặc sâu hơn|Tối đa 4 răng|
|**IV**, rất nặng|Từ 5 mm|Tới giữa chân răng hoặc sâu hơn|Từ 5 răng, hoặc cần phục hồi phức tạp|
Có túi từ **6 mm** thì xếp ít nhất giai đoạn III. Kèm theo là **độ A, B, C** để nói bệnh chạy chậm hay nhanh. Hút từ 10 điếu mỗi ngày hoặc HbA1c từ 7% trở lên thì xếp độ C[1].
!nn Viêm nướu lành lại được, nha chu thì phải giữ cho đứng yên. // Mất bám dính tính từ đường nối men – xê măng. // Giai đoạn: đã mất bao nhiêu. Độ: mất nhanh cỡ nào.
===
!vd Ca ngắn: Cô Tư đo túi toàn hàm. Phần lớn 2–3 mm, có chảy máu. Kẽ răng 16–17 và 46–47: túi 5 mm, mất bám dính 3–4 mm. Phim thấy tiêu xương ngang khoảng 20% chiều dài chân răng. Chưa mất răng nào do nha chu. // **Chẩn đoán:** viêm nha chu khu trú, giai đoạn II, trên nền viêm nướu toàn hàm. // **Nói với cô:** hai chỗ này giữ được, miễn là làm sạch và tái khám đều.
# Bốn bước điều trị theo hướng dẫn châu Âu 2020[3]
1) **Bước 1:** chỉ cách làm sạch, lấy mảng bám và cao răng trên nướu, bỏ thuốc lá, ổn định đường huyết.
2) **Bước 2:** làm sạch **dưới nướu** ở chỗ có túi.
3) **Đo lại** sau khoảng ba tháng. Chỗ còn túi từ 4 mm kèm chảy máu, hoặc từ 6 mm, thì qua **bước 3**: làm sạch lại hoặc phẫu thuật.
4) **Bước 4:** duy trì suốt đời, 3–12 tháng gặp một lần.
# Hiểu lầm hay gặp
!sai Nha chu là bệnh của người già. => Người trẻ cũng bị. Người lớn tuổi thấy nhiều vì mất mô cộng dồn qua nhiều năm.
!sai Uống kháng sinh là hết nha chu. => Kháng sinh khó thấm vào màng mảng bám. Phải làm sạch cơ học trước, thuốc chỉ thêm ở ca chọn lọc.
!sai Không đau là không có nha chu. => Nha chu thường im lặng tới khi răng lung lay hoặc nổi áp xe.
!noi men:to:noi | Vậy giai đoạn là đã mất bao nhiêu, còn độ là chạy nhanh cỡ nào.
!noi nga:cuoi:cuoito | Lâu lâu ông nói một câu nghe được ghê!
'''
