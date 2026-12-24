from mt import *
SO, MAU = 5, '#3B4392'
HOI = ['Bệnh án viết sao để', '*khỏi bị trả về*?']
TUA = 'Tờ giấy đi ba vòng'
def h_ba():
    s = nen(560) + R(24, 16, 610, 528, 10, '#fff', INK, 5) + R(24, 16, 610, 40, 8, '#D9DCEF', INK, 4) + L('BỆNH ÁN (mẫu tập viết, tên giả)', 329, 44, 21, 'middle', dam=800)
    ds = (('Lý do tới', '“Uống nước đá là buốt răng dưới bên trái.”'), ('Bệnh sử', 'Buốt 2 tuần nay, vài giây rồi hết. Không đau tự phát.'), ('Toàn thân', 'Không bệnh nền, không dị ứng. HA 118/76, mạch 78.'), ('Khám', '36: xoang sâu mặt nhai, đáy ngà mềm. Gõ không đau.'), ('', 'Thử lạnh: đáp ứng nhanh, hết sau 3 giây.'), ('Phim', 'Thấu quang tới nửa trong ngà, chưa thông tủy,'), ('', 'quanh chóp bình thường.'), ('Chẩn đoán', 'Sâu ngà sâu 36, viêm tủy có hồi phục.'), ('Phân biệt', 'Viêm tủy không hồi phục, nứt răng.'), ('Kế hoạch', 'Lấy mô sâu, che tủy nếu cần, trám composite.'), ('Đồng ý', 'Đã giải thích, người bệnh đồng ý. Ký tên.'), ('Giảng viên', '.................... ngày ..../..../......'))
    for i, (a, b) in enumerate(ds): y = 90 + i * 38.6; s += L(a, 40, y, 18, 'start', '#3B4392', 800) + L(b, 148, y, 17.4, 'start', dam=600) + (P(f'M40,{y+11:.0f} H620', K0, '#D5DAE6', 2.4) if i < len(ds) - 1 and ds[i + 1][0] else '')
    for y, t, p, ty in ((40, 'Lời người bệnh, để trong ngoặc', 'không dịch thành chữ chuyên môn', 84), (142, 'Có số đo thì ghi số', '“bình thường” không phải là số', 162), (244, 'Ghi cả cái KHÔNG thấy', 'âm tính giúp loại bệnh', 200), (346, 'Chẩn đoán phải suy ra được', 'từ các dòng bên trên', 354), (448, 'Có kế hoạch, có đồng ý', 'rồi mới có chữ ký', 470)): s += R(668, y, 316, 78, 12, '#EEF0FA', INK, 4) + L(t, 826, y + 34, 18.6, 'middle', dam=800) + L(p, 826, y + 60, 17.4, 'middle', dam=600) + dan(668, y + 40, 636, ty)
    return 1000, 558, s
HINH = dict(ba=h_ba)
GIAI = '''
> Bệnh án hay bị trả về vì **chẩn đoán không suy ra được từ những gì đã ghi**. Viết sao cho một bác sĩ chưa gặp người bệnh đọc vào là hiểu: người này là ai, đau gì, khám thấy gì, vì sao nghĩ ra bệnh đó, sẽ làm gì. Thiếu một mắt xích là đứt.
# Một trang mẫu
!hinh ba | Hình 1. Mẫu để tập viết. Mẫu thật thì theo biểu mẫu của khoa bạn. | 74
Đọc như đọc truyện: **lời kể, dấu hiệu, bằng chứng, kết luận, kế hoạch**.
# Thiếu dòng nào thì kẹt ở đâu?
|Thiếu|Thầy cô sẽ hỏi ngay|
|Thời gian, kiểu đau|“Vậy tủy còn hồi phục hay không?”|
|Bệnh nền, thuốc|“Gây tê, nhổ có an toàn không?”|
|Thử tủy, gõ|“Dựa vào đâu mà nói tủy sống?”|
|Chẩn đoán phân biệt|“Còn bệnh nào giống vậy nữa?”|
!noi men:xiet:noi | Bốn câu này em bị hỏi đủ ba vòng luôn!
===
# Sửa câu dở thành câu dùng được
|Hay bị khoanh đỏ|Viết lại|
|“Đau răng”|“Đau răng 46 khi nhai từ 3 ngày nay, không tự đau”|
|“Tiền sử: không”|“Không dị ứng thuốc, không bệnh tim, huyết áp, tiểu đường. Không uống thuốc gì”|
|“Phim bình thường”|“Phim quanh chóp 46: khe dây chằng đều, xương quanh chóp bình thường”|
|“Sâu răng”|“Sâu ngà sâu mặt xa 46, tủy sống”|
|“Trám răng”|“Trám composite loại II mặt xa – nhai 46, màu A3, có đặt đê cao su”|
Câu viết lại luôn trả lời được ba chữ: **răng nào, ra sao, từ khi nào**.
# Khung S.O.A.P cho mỗi lần hẹn
- **S** (subjective): người bệnh kể gì từ hôm trước tới nay.
- **O** (objective): khám, đo, phim hôm nay thấy gì.
- **A** (assessment): đánh giá, chẩn đoán, tiến triển.
- **P** (plan): hôm nay làm gì, lần sau làm gì, dặn gì.
!noi men:cuoi:noi | S là ổng nói, O là tui thấy, A là tui nghĩ, P là tui làm!
!noi tuy:cuoi:noi | Vậy là em khỏi photo rồi đó.
# Số đo nào phải có trước khi đụng vô răng?
**Huyết áp, mạch**. Người có tiểu đường thì thêm **đường huyết** nếu có máy. Có sốt, sưng thì thêm **nhiệt độ**. Đo xong ghi liền kèm giờ đo, vì lát nữa có chuyện thì cần số này để so.
# Ghi khi nào?
**Ngay sau ca**, khi còn nhớ. Đợi tới tối thì ba ca trộn thành một. Loại thuốc tê, số ống, số đo chiều dài làm việc, chỗ bị vướng đều phải ghi liền.
===
# Đồng ý điều trị không phải chỉ là chữ ký
Người bệnh phải **hiểu** rồi mới đồng ý được. Nói đủ năm ý bằng lời thường: bệnh gì, làm cách nào, **còn cách nào khác**, rủi ro gì, không làm thì sao. Rồi nhờ họ nói lại: “Cô kể con nghe thử, lát nữa mình làm gì?”
# Lỡ viết sai thì sửa sao?
1) **Gạch một đường** qua chữ sai, vẫn đọc được chữ cũ.
2) Viết chữ đúng bên cạnh, **ký tên, ghi ngày giờ**.
3) Không tẩy xóa, không xé trang, **không ghi lùi ngày**.
Luật Khám bệnh, chữa bệnh 2023 quy định hồ sơ bệnh án phải được lập và **giữ bí mật**[1]. Không chụp bệnh án có tên người bệnh gửi nhóm lớp.
!vd Ca ngắn: Tuần trước bạn quên ghi số ống thuốc tê. Hôm nay thầy hỏi, bạn định điền “1 ống” cho xong. // **Dừng lại:** đoán mà ghi như thật là làm sai hồ sơ. // **Làm đúng:** ghi bổ sung, đề ngày hôm nay: “Ghi thêm: lần hẹn trước không ghi số ống thuốc tê, không nhớ chính xác”. Rồi báo thầy.
!sai Viết càng dài càng ít bị trả. => Bị trả vì **thiếu ý**, không vì thiếu chữ. Mỗi dòng phải giúp cho chẩn đoán.
!sai Chép mẫu của bạn cho lẹ. => Chép mẫu thì chép luôn cái sai, có khi chép nhầm **răng của người khác**.
!nn Răng nào, ra sao, từ khi nào. // Ghi cả dấu hiệu không có. // Sai thì gạch một đường, ký, ghi ngày.
!noi tu:liec:noi | Còn tuổi của cô thì gạch hai đường cho chắc!
'''
