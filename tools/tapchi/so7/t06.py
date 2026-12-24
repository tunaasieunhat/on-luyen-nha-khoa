from mt import *
SO, MAU = 6, VANG
HOI = ['Trình ca với thầy cô', '*sao cho gọn*?']
TUA = 'Sáu mươi giây'
def h_60():
    s = nen(300); X = lambda v: 24 + 952 * v / 60
    for a, b, m, t, p in ((0, 10, '#FBE3A8', 'Ai, đau gì', 'tên, tuổi, lý do'), (10, 25, '#CFE7DE', 'Khám thấy gì', 'chỉ những điều có ích'), (25, 40, '#CFE3EC', 'Em nghĩ là gì', 'và vì sao không phải bệnh kia'), (40, 50, '#F6D9D3', 'Chưa chắc gì', 'một điểm thôi'), (50, 60, '#E2DBF0', 'Xin làm gì', 'bước kế tiếp')):
        s += R(X(a) + 2, 52, X(b) - X(a) - 4, 116, 10, m, INK, 4.5); c, w = (X(a) + X(b)) / 2, X(b) - X(a); z = 21 if w > 200 else 19; s += L(t, c, 104, z, 'middle', dam=800); q = p.split(' '); n = (len(q) + 1) // 2; s += (L(p, c, 136, 17.5, 'middle', dam=600) if w > 200 and len(p) < 24 else L(' '.join(q[:n]), c, 130, 17, 'middle', dam=600) + L(' '.join(q[n:]), c, 151, 17, 'middle', dam=600))
    for v in (0, 10, 25, 40, 50, 60): s += P(f'M{X(v):.0f},176 v14', K0, INK, 4) + L(f'{v}', min(max(X(v), 36), 960), 216, 21, 'middle', dam=800)
    return 1000, 250, s + L('giây', 500, 242, 20, 'middle', dam=700)
def h_snapps():
    s = nen(330); W_, H_ = 314, 144
    for i, (c, t, p, q) in enumerate((('S', 'Summarize', 'Tóm tắt bệnh sử', 'và dấu hiệu chính'), ('N', 'Narrow', 'Thu hẹp còn 2–3', 'chẩn đoán'), ('A', 'Analyze', 'So sánh vì sao', 'nghiêng về cái này'), ('P', 'Probe', 'Hỏi thầy cô chỗ', 'mình chưa chắc'), ('P', 'Plan', 'Đề nghị kế hoạch', 'cho người bệnh'), ('S', 'Select', 'Chọn một điều', 'về nhà đọc thêm'))):
        x, y = 14 + (i % 3) * 329, 14 + (i // 3) * 158; hot = i == 3; s += R(x, y, W_, H_, 16, '#F6D9D3' if hot else '#FFF6DF', INK, 5) + C(x + 48, y + H_ / 2, 34, D0 if hot else '#E9AE3E', INK, 5) + f'<text class="to" x="{x+48}" y="{y+H_/2+17}" font-size="46" text-anchor="middle" fill="{"#fff" if hot else INK}">{c}</text>' + L(t, x + 98, y + 42, 23, 'start', dam=800) + L(p, x + 98, y + 78, 21, 'start', dam=600) + L(q, x + 98, y + 106, 21, 'start', dam=600)
    return 1000, 330, s
HINH = dict(giay=h_60, snapps=h_snapps)
GIAI = '''
> Trình ca là giúp thầy cô **ra quyết định cùng mình**, không phải kể lại buổi sáng của người bệnh. Trong 60 giây nói năm ý: ai và đau gì, khám thấy gì, em nghĩ là bệnh gì, **em chưa chắc chỗ nào**, em xin làm gì. Ý thứ tư là ý thầy cô chờ nhất.
# Chia sáu mươi giây ra sao?
!hinh giay | Hình 1. Thời gian chỉ để dễ hình dung. Ca khó thì nói dài hơn, vẫn đúng thứ tự này. | 36
# Nghe thử hai cách trình cùng một ca
!vd Dài mà thiếu: “Dạ thưa thầy, cô này bán chè, cô nói răng cô ê, hôm bữa cô uống nước đá, hôm qua cô không uống, cô có người má 72 tuổi…” // **Thầy hỏi:** vậy răng nào?
!vd Gọn mà đủ: “Cô Tư, 45 tuổi, khỏe mạnh, buốt răng dưới bên trái khi uống lạnh hai tuần nay. Răng 36 có xoang sâu mặt nhai, thử lạnh đáp ứng nhanh rồi hết sau 3 giây, gõ không đau, quanh chóp bình thường. Em nghĩ là **viêm tủy có hồi phục**, vì không đau tự phát và hết ngay khi ngừng kích thích. Em **chưa chắc** có cần che tủy. Em xin gây tê, lấy mô sâu rồi mời thầy coi đáy xoang.”
!noi be:cuoi:noi | Con nghe cái thứ hai, con cũng biết răng nào!
===
# Khung SNAPPS: sinh viên cầm lái
!hinh snapps | Hình 2. Sáu bước SNAPPS[1]. Ô đỏ là bước nên tập nhiều nhất. | 45
Trình ca kiểu cũ thì thầy cô hỏi, mình trả lời. **SNAPPS** đổi lại: mình tự nói cách mình nghĩ.
|Nghiên cứu|Kết quả|
|64 sinh viên y khoa, chia nhóm ngẫu nhiên[1]|Nhóm học SNAPPS nói ra **suy luận và chỗ chưa chắc** nhiều hơn|
|60 sinh viên năm 5, so với cách “một phút” của giảng viên[2]|Suy luận ngang nhau. Nhóm SNAPPS **hỏi nhiều hơn, chủ động hơn**, mà không lâu hơn|
|Sinh viên y khoa Thái Lan[3]|Làm ở châu Á vẫn có ích|
Cả ba làm trên **sinh viên y khoa**, chưa phải nha khoa.
# Có chuyện gấp thì đổi khung: S.B.A.R
|Chữ|Nói gì|Ví dụ|
|**S** (tình huống)|Chuyện đang xảy ra|“Cô ơi, anh ở ghế 4 tái mặt rồi lịm đi”|
|**B** (bối cảnh)|Vài điều cần biết|“28 tuổi, khỏe, vừa chích tê xong”|
|**A** (đánh giá)|Em nghĩ gì|“Em nghĩ là ngất, còn thở đều”|
|**R** (đề nghị)|Em cần gì|“Em đã ngả ghế, mời cô tới liền”|
# Nói “em chưa chắc” sao cho đúng?
|Chưa đủ|Đủ|
|“Em không biết”|“Em phân vân giữa hai bệnh này, vì thử lạnh kéo dài 8 giây”|
|“Thầy coi giùm em”|“Em xin thầy coi giùm **đáy xoang**, em sợ còn mô mềm”|
===
# Thầy cô hay hỏi lại gì? Soạn sẵn đi
1) “**Bằng chứng** nào cho em nghĩ vậy?”
2) “Nếu không phải bệnh đó thì là **bệnh gì**?”
3) “Người này có **bệnh nền, thuốc** gì không?”
4) “Không làm hôm nay thì **sao**?”
5) “Làm hỏng thì em **xử trí** ra sao?”
!noi tuy:thuong:noi | Cô hỏi không phải để bắt bí. Cô hỏi để coi em đã nghĩ tới chưa.
# Trước khi giơ tay mời thầy cô
- Bệnh án mở sẵn, **phim đã chiếu lên** đúng chiều.
- Người bệnh đã được báo: “Thầy con tới coi, xin phép cô”.
- Gương, thám trâm sạch, sẵn trên khay.
- Đừng nói chuyện đáng sợ **trước mặt người bệnh** bằng chữ chuyên môn. Cần bàn riêng thì ra ngoài.
!vd Tự tập: Lấy một ca cũ, đặt đồng hồ **60 giây**, thu âm mình nói. Nghe lại và đếm: có nói số răng không, có dấu hiệu âm tính không, có câu “em chưa chắc” không? Ba lần là thấy khác liền.
!sai Nói chưa chắc là bị trừ điểm. => Giấu chỗ chưa chắc mới nguy hiểm. Người trả giá là **người bệnh**.
!nn Ai – thấy gì – nghĩ gì – chưa chắc gì – xin làm gì. // Nói số răng ngay câu đầu. // Tập bằng đồng hồ và máy thu âm.
'''
