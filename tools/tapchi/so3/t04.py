from rk import *
SO, MAU = 4, SAN
HOI = ['Răng khôn có *xô*', 'răng cửa chen chúc?']
TUA = 'Phiên tòa hàm dưới'
def h_cung():
    s = nen(400)
    def cung(cx, w, h, chen, mau8, bo8=False):
        o = ''; n = 16
        pt = [(cx + w * math.cos(math.pi * t), 60 + h * math.sin(math.pi * t)) for t in [i / 400 for i in range(401)]]; L_ = [0]
        for i in range(1, 401): L_.append(L_[-1] + math.dist(pt[i], pt[i - 1]))
        rong = [44, 46, 46, 32, 31, 31, 25, 24]; rong = rong + rong[::-1]; tong = sum(rong); u = 0
        o += P('M' + ' L'.join(f'{a:.0f},{b:.0f}' for a, b in pt[::10]), K0, '#F2AAB1', 74)
        for i, r in enumerate(rong):
            q = (u + r / 2) / tong * L_[-1]; u += r; j = next(k for k in range(401) if L_[k] >= q); a, b = pt[j]; g = math.degrees(math.atan2(pt[min(j + 3, 400)][1] - pt[max(j - 3, 0)][1], pt[min(j + 3, 400)][0] - pt[max(j - 3, 0)][0]))
            k = i if i < 8 else 15 - i; z = L_[-1] / tong * r * .5; loi = {6: 9, 7: -8}.get(k, 0) * (1 if i < 8 else -1 if k == 7 else 1) if chen else 0; xoay = {5: 8, 6: -22, 7: 24}.get(k, 0) * (1 if i < 8 else -1) if chen else 0
            if bo8 and k == 0: continue
            nx, ny = -math.sin(math.radians(g)), math.cos(math.radians(g)); a, b = a + nx * loi, b + ny * loi
            o += G(f'translate({a:.0f},{b:.0f}) rotate({g+xoay:.0f})', E(0, 0, z * .98, (23 if k < 3 else 18 if k < 5 else 16 if k == 5 else 12), mau8 if k == 0 else '#fff', INK, 4) + (P(f'M{-z*.5:.0f},0 h{z:.0f} M0,-9 v18', K0, '#D3C7B4', 3) if k < 3 else ''))
        return o
    s += cung(250, 190, 250, False, VANGR) + cung(750, 176, 240, True, '#fff', True)
    s += L('Tuổi 18, còn răng khôn', 250, 386, 25, 'middle', dam=800) + L('Tuổi 40, đã nhổ răng khôn từ lâu', 750, 386, 25, 'middle', dam=800) + mui(462, 180, 66, 0, '#5FB79C', 10) + L('Răng cửa', 750, 180, 23, 'middle', dam=700) + L('vẫn có thể chen', 750, 208, 23, 'middle', dam=700) + dan(750, 220, 750, 268)
    return 1000, 400, s
HINH = dict(cung=h_cung)
GIAI = '''
> Bằng chứng hiện có **chưa đủ để buộc tội** răng khôn. Tòa tha vì chưa đủ chứng cứ, không phải vì đã chứng minh vô tội. Răng cửa dưới chen dần là chuyện hay gặp, kể cả ở người không có răng khôn. Không nên nhổ răng khôn **chỉ để** phòng răng cửa chen chúc.
# Vì sao nghe rất có lý?
Răng khôn mọc ở tuổi 17–26. Răng cửa dưới cũng chen rõ dần ở tuổi đó. Hai chuyện tới cùng lúc nên người ta dễ nghĩ cái này gây ra cái kia. Muốn kết luận thì phải **so sánh** người có và người không có răng khôn.
# Nghiên cứu nói gì?
|Nghiên cứu|Kết quả|
|Thử nghiệm ngẫu nhiên ở Anh: 164 người, theo dõi được 77 người sau 5 năm[1]|Nhổ hay để răng khôn, mức chen chúc không khác nhau rõ. Nguy cơ sai lệch cao|
|Tổng quan 12 nghiên cứu, 2014[2]|Không đủ bằng chứng xem răng khôn là nguyên nhân|
|Tổng quan 10 nghiên cứu, 2023[3]|Đa số không thấy liên quan. Không đủ căn cứ để nhổ phòng ngừa|
|Phân tích gộp 13 nghiên cứu quan sát, 2023[4]|Nhóm **không có** răng khôn ít chen hơn. Các nghiên cứu có nguy cơ sai lệch vừa tới cao|
Như vậy câu hỏi **chưa khép lại hẳn**. Nếu răng khôn có góp phần thì phần đó có vẻ nhỏ, và chưa ai chứng minh được nhổ đi sẽ giữ răng cửa thẳng.
# Muốn nói A gây ra B thì cần gì?
1) **So sánh** hai nhóm giống nhau, chỉ khác có hay không có A.
2) **Theo dõi** theo thời gian: A phải có trước, B theo sau.
3) **Bỏ A đi** thì B phải bớt. Đây là lý do thử nghiệm ngẫu nhiên có giá trị nhất.
!vd Ví dụ dễ nhớ: Mùa hè người ta ăn kem nhiều, và số vụ đuối nước cũng tăng. Kem không làm ai đuối nước. Cả hai cùng tăng vì **trời nóng**. Ở đây “trời nóng” chính là **tuổi đôi mươi**: răng khôn mọc và cung răng thay đổi cùng lúc.
===
# Vậy điều gì làm răng cửa chen?
Khoảng 60% người trong một nghiên cứu cộng đồng có răng trước hàm dưới chen chúc[5]. Nhiều yếu tố góp vào:
- **Cung răng thay đổi theo tuổi**: chiều dài và bề ngang cung răng dưới giảm từ từ sau khi mọc đủ răng.
- **Răng cửa dưới ngả vào trong** khi hàm dưới còn xoay ở cuối tuổi lớn[5].
- **Răng to so với hàm** ngay từ đầu.
- **Lực nhai** có một phần đẩy răng về phía trước.
- **Bỏ hàm duy trì** sau chỉnh nha.
- **Bệnh nha chu**: mất xương nâng đỡ, răng dễ xê dịch.
!hinh cung | Hình 1. Cung răng dưới nhìn từ trên xuống. Hình minh họa ý chính, không vẽ theo một bệnh nhân. | 58
# Khi nào bác sĩ chỉnh nha vẫn cho nhổ răng khôn?
Khi cần **chỗ để làm việc**, không phải để chặn lực xô. Ví dụ: cần kéo lùi các răng cối ra sau, cần dựng lại răng 7 đang nghiêng, hoặc răng khôn đã có bệnh.
# Gặp người than “răng cửa mới chen” thì hỏi gì?
|Hỏi hoặc khám|Để tìm|
|Trước đây có niềng không, còn đeo hàm duy trì không?|Răng chạy lại sau chỉnh nha|
|Chen từ bao giờ, nhanh hay chậm?|Chen nhanh trong vài tháng là bất thường|
|Nướu chảy máu, răng lung lay không?|Bệnh nha chu làm răng di lệch|
|Có mất răng sau, nghiến răng không?|Thay đổi lực nhai|
===
!vd Ca ngắn: Nữ 21 tuổi, tháo niềng ba năm trước, bỏ hàm duy trì sau sáu tháng. Răng cửa dưới lệch lại khoảng 2 mm. Bốn răng khôn còn trong xương, không có bệnh. Bệnh nhân xin nhổ cả bốn “để răng khỏi chạy nữa”. // **Phân tích:** lý do dễ thấy nhất là ngưng duy trì quá sớm. Bốn răng khôn không bệnh, lại chưa có bằng chứng nhổ sẽ giữ được răng cửa. // **Tư vấn:** nhổ không làm răng cửa thẳng lại. Muốn thẳng thì chỉnh nha lại, rồi **duy trì lâu dài**. Răng khôn thì theo dõi như câu hỏi 5.
# Trả lời bệnh nhân sao cho gọn?
1) Công nhận điều họ thấy: “Đúng là răng cửa có lệch hơn trước.”
2) Nói rõ: “Người không có răng khôn cũng bị.”
3) Tìm lý do thật: hàm duy trì, thói quen, nha chu.
4) Bàn riêng chuyện răng khôn, dựa trên **bệnh của chính nó**.
# Hiểu lầm hay gặp
!sai Nhổ răng khôn thì răng cửa tự thẳng lại. => Răng đã lệch không tự quay về. Phải chỉnh nha mới thẳng.
!sai Tháo niềng xong đeo hàm duy trì vài tháng là đủ. => Răng có xu hướng xê dịch nhiều năm. Thời gian đeo do bác sĩ chỉnh nha quyết định, nhiều người cần rất lâu.
!sai Răng cửa chen chỉ xấu thôi, không hại gì. => Chỗ chen khó chải, dễ đọng mảng bám và cao răng.
!nn Đi cùng lúc chưa chắc là nguyên nhân. // Không nhổ răng khôn chỉ để phòng răng cửa chen. // Sau chỉnh nha, thứ giữ răng thẳng là hàm duy trì.
'''
