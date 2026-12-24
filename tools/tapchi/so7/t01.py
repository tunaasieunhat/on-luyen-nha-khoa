from mt import *
SO, MAU = 1, CAM
HOI = ['Chỉ tiêu để làm gì,', 'đủ số là *giỏi chưa*?']
TUA = 'Cuốn sổ một trăm ô'
def h_thap():
    s = nen(400); ds = (('LÀM THẬT', 'mỗi ngày, trên người bệnh', '#F2B36B'), ('LÀM CHO THẦY COI', 'thi chạy trạm, mô hình', '#F6CF98'), ('BIẾT CÁCH LÀM', 'kể được các bước', '#FBE3BF'), ('BIẾT', 'thuộc bài', '#FDF1DE'))
    x0, y0, W_, H_ = 330, 20, 560, 340
    for i, (t, p, m) in enumerate(ds):
        a, b = H_ * i / 4, H_ * (i + 1) / 4; wa, wb = (W_ * (.16 + .84 * v / H_) for v in (a, b)); s += P(f'M{x0-wa/2:.0f},{y0+a:.0f} H{x0+wa/2:.0f} L{x0+wb/2:.0f},{y0+b:.0f} H{x0-wb/2:.0f} Z', m, INK, 5)
        yy = y0 + (a + b) / 2; s += L(t, x0, yy + (4 if i else 12), (20, 21, 25, 25)[i], 'middle', dam=800) + (L(p, x0, yy + 30, 20, 'middle', dam=600) if i else '')
    s += L(ds[0][1], x0 + 150, y0 + 44, 21, 'start', dam=600) + dan(x0 + 142, y0 + 38, x0 + 74, y0 + 46)
    s += R(664, 96, 316, 118, 14, '#fff', INK, 4.5) + L('Chỉ tiêu lâm sàng', 822, 132, 24, 'middle', dam=800) + L('đưa bạn lên hai bậc này,', 822, 162, 22, 'middle', dam=600) + L('nhưng không tự chấm điểm', 822, 190, 22, 'middle', dam=600) + dan(664, 150, 434, 128)
    s += R(664, 246, 316, 88, 14, '#fff', INK, 4.5) + L('Lý thuyết, tiền lâm sàng', 822, 282, 22, 'middle', dam=800) + L('lo hai bậc dưới', 822, 311, 22, 'middle', dam=600) + dan(664, 290, 548, 270)
    return 1000, 385, s
def h_cong():
    s = nen(360); x0, y0 = 90, 296; X = lambda t: x0 + 850 * t; Y = lambda v: y0 - 250 * v
    a = [(X(t / 30), Y(.12 + .82 * (1 - math.exp(-3.1 * t / 30)))) for t in range(31)]; b = [(X(t / 30), Y(.12 + .36 * (1 - math.exp(-6 * t / 30)) - (.05 * max(0, t / 30 - .5)))) for t in range(31)]
    s += R(x0, Y(.78), 850, Y(.66) - Y(.78), 0, '#CFE7DE', K0, 0) + L('mức làm được một mình', X(.02), Y(.7), 21, 'start', dam=700)
    for p, m in ((b, '#C8733F'), (a, '#2E8B6B')): s += P(tr2(p), K0, INK, 13) + P(tr2(p), K0, m, 7)
    s += L('làm xong, xin góp ý, sửa ở ca sau', X(.5), Y(1.0) + 6, 23, 'start', '#1F6B4E', 800) + L('làm cho đủ số', X(.62), Y(.34), 23, 'start', '#A9552A', 800)
    s += P(f'M{x0},24 V{y0} H{x0+870}', K0, INK, 5) + L('số ca đã làm', X(.5), 332, 23, 'middle', dam=700) + G('translate(56,170) rotate(-90)', L('tay nghề', 0, 0, 23, 'middle', dam=700))
    return 1000, 350, s
HINH = dict(thap=h_thap, cong=h_cong)
GIAI = '''
> Chỉ tiêu bảo đảm bạn **được làm đủ nhiều** để có cơ hội giỏi. Nó không chứng nhận bạn đã giỏi. Đủ số ca chỉ là điều kiện. Đích thật là **làm đúng, an toàn, mà thầy cô khỏi nhắc**. Mỗi ca xong phải rút được một điều để sửa ở ca sau.
# Chỉ tiêu nằm ở đâu trong việc học nghề?
**Chỉ tiêu lâm sàng** (clinical requirement) là số thủ thuật tối thiểu phải làm trên người bệnh thật, có thầy cô theo dõi và ký xác nhận.
!hinh thap | Hình 1. Bốn bậc năng lực theo Miller[1]. Lên bậc trên không có nghĩa là bỏ bậc dưới. | 55
**Năng lực** (competence) là làm được việc đó một cách an toàn, tự mình ra quyết định đúng. Số ca là đường đi. Năng lực mới là chỗ tới.
# Vậy vì sao trường vẫn đặt con số?
- Để ai cũng **gặp đủ loại ca**, không chỉ ca mình thích.
- Để thầy cô thấy sớm bạn nào đang **thiếu cơ hội** mà giúp.
- Con số thì công bằng, dễ kiểm tra. Đổi lại, nó **không đo được chất lượng**.
!noi men:lolang:noi | Vậy sổ đủ một trăm ô mà em vẫn run thì sao cô?
!noi tuy:cuoi:noi | Thì cô thấy em trung thực. Mình làm thêm vài ca nữa.
===
# Làm nhiều có giỏi hơn không?
|Nghiên cứu|Thấy gì|
|81 sinh viên nha khoa, so số ca với điểm thi năng lực[2]|Có liên quan, mà chỉ ở mức **yếu tới vừa**|
|Sinh viên năm cuối nhổ răng[3]|Nhổ nhiều hơn thì năng lực **tốt hơn**|
|15 trường ở Anh và Ireland[4]|6 trường không đặt con số cho răng trám. 9 trường còn lại đặt từ **50 tới 160**|
Đọc ba dòng này cùng lúc thì hiểu: **số ca có ích**, nhưng không có con số thần kỳ. Trường nào cũng phải tự đặt ngưỡng của mình.
# Vì sao cùng số ca mà người giỏi, người không?
!hinh cong | Hình 2. Sơ đồ minh họa, không phải số đo thật. Làm mà không sửa thì đường đi ngang rất sớm. | 50
Đường đi lên cần **luyện tập có chủ đích** (deliberate practice)[5]: chọn **một** điểm yếu, làm chậm điểm đó, có người góp ý, rồi làm lại. Làm hoài một kiểu thì tay quen luôn cả cái sai.
# Xin góp ý sao cho thầy cô dễ trả lời?
|Hỏi chung chung|Hỏi cho trúng|
|“Cô thấy em làm được không?”|“Thành bên của em đã đủ rộng cho cây nhồi chưa cô?”|
|“Em còn sai gì không?”|“Nếu làm lại, cô sửa bước nào trước?”|
!noi nga:cuoi:noi | Ca trước cô nói em mài xoang bén quá. Ca này em chỉ lo đúng chuyện đó.
===
# Tuần đầu nhận sổ, hỏi cho rõ sáu điều
1) Một ca được tính khi **hoàn tất** hay tính **từng bước**?
2) Ca làm lại, ca phụ bạn có tính không?
3) **Ai được ký**, ký ngay hay cuối buổi?
4) Hạn nộp ngày nào, có nộp giữa kỳ không?
5) Thiếu ca vì bệnh nhân bỏ hẹn thì xử lý ra sao?
6) Mất sổ thì làm sao? **Chụp hình sổ mỗi tuần** để phòng thân.
# Bảng theo dõi của bạn (chép ra sổ tay)
|Môn|Cần|Đã xong|Đã có bệnh nhân|Hạn|
|Trám răng|........|........|........|........|
|Cạo vôi|........|........|........|........|
|Nội nha|........|........|........|........|
|Nhổ răng|........|........|........|........|
|Phục hình|........|........|........|........|
!vd Ca ngắn: Hai bạn cùng xong 20 ca trám. Bạn A ghi sau mỗi ca một dòng: “tiếp xúc hở, lần sau chèn chêm trước khi đặt khuôn”. Bạn B chỉ đếm ô. // **Cuối kỳ:** thầy đưa một ca xoang loại II khó. Bạn A nói được mình hay sai chỗ nào và đề phòng ra sao. Bạn B phải làm lại. // **Bài học:** một dòng ghi sau ca đáng giá hơn một ca nữa làm y như cũ.
!nn Chỉ tiêu là điều kiện, năng lực là đích. // Sau mỗi ca hỏi một câu: ca sau em sửa chỗ nào? // Hỏi rõ cách tính ca ngay tuần đầu.
!noi be:nham:noi | Chú Men nhớ chụp hình sổ nghen. Con làm mất vé số của ngoại một lần rồi!
'''
