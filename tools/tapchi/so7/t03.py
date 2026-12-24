from mt import *
SO, MAU = 3, BACHA
HOI = ['Ca nào nên nhận,', 'ca nào *nên nhường*?']
TUA = 'Ca ngon của Men'
def h_loc():
    s = nen(330); W_ = 302
    for i, (t, m, ds) in enumerate((('1. NGƯỜI BỆNH', '#F6D9D3', ('Bệnh nền ổn chưa?', 'Thuốc, dị ứng gì?', 'Huyết áp hôm nay?', 'Tới được mấy lần?')), ('2. CÁI RĂNG', '#FBE6B3', ('Có thật sự cần làm?', 'Chân răng trên phim?', 'Há miệng đủ rộng?', 'Răng còn giữ được?')), ('3. BẢN THÂN MÌNH', '#CFE7DE', ('Đã làm mô hình chưa?', 'Hôm nay ai kèm?', 'Có đủ thời gian?', 'Hỏng thì ai cứu?')))):
        x = 14 + i * 336; s += R(x, 18, W_, 284, 18, m, INK, 5) + L(t, x + W_ / 2, 58, 25, 'middle', dam=800) + P(f'M{x+20},76 h{W_-40}', K0, INK, 3) + ''.join(R(x + 20, 98 + j * 48, 22, 22, 4, '#fff', INK, 4) + L(q, x + 52, 116 + j * 48, 20.5, 'start', dam=600) for j, q in enumerate(ds))
        if i < 2: s += mui(x + W_ + 3, 160, 26, 0, D0, 8)
    return 1000, 320, s
def h_aae():
    s = nen(260); X = lambda v: 60 + 880 * v / 60
    for a, b, m, t, p, q in ((0, 20, '#BFE4D2', 'Dưới 20', 'Sinh viên làm được', 'giám sát theo trình độ'), (20, 40, '#FBE3A8', '20–40', 'Sinh viên khá, kèm thật sát', 'hoặc chuyển ca'), (40, 60, '#F2BDB2', 'Trên 40', 'Không phải ca sinh viên', 'chuyển chuyên khoa')): s += R(X(a), 40, X(b) - X(a), 128, 0, m, INK, 5) + L(t, (X(a) + X(b)) / 2, 78, 28, 'middle', dam=800) + L(p, (X(a) + X(b)) / 2, 116, 20.5, 'middle', dam=700) + L(q, (X(a) + X(b)) / 2, 144, 20.5, 'middle', dam=600)
    for v in (0, 20, 40): s += P(f'M{X(v):.0f},168 v16', K0, INK, 5) + L(str(v), X(v), 210, 23, 'middle', dam=800)
    return 1000, 246, s + L('tổng điểm độ khó của ca nội nha', 500, 236, 21, 'middle', dam=700)
HINH = dict(loc=h_loc, aae=h_aae)
GIAI = '''
> Nhận ca khi **người bệnh ổn, cái răng thật sự cần làm, và việc đó vừa sức mình** với người kèm hôm đó. Thiếu một trong ba thì hỏi thầy cô hoặc chuyển. Nhường ca khó không mất mặt. Nó là một kỹ năng, và thầy cô chấm điểm kỹ năng đó.
# Lọc ca qua ba cửa, đúng thứ tự
!hinh loc | Hình 1. Kẹt ở cửa nào thì dừng ở cửa đó, đừng nhảy qua cửa sau. | 46
# Dấu hiệu phải dừng ngay ở cửa thứ nhất
- Huyết áp từ **180/110 mmHg**: hoãn việc không gấp, liên hệ bác sĩ điều trị[1]. Trên 160/100: cho nghỉ, đo lại, hỏi giảng viên.
- **Đau ngực, khó thở**, đột quỵ hay nhồi máu cơ tim gần đây.
- Đang dùng **thuốc chống đông**, thuốc ảnh hưởng tới xương, hóa trị, xạ trị vùng đầu cổ.
- Tiểu đường, hen, động kinh mà **đang không ổn**.
Các mốc huyết áp này dựa nhiều vào **đồng thuận chuyên gia**, bằng chứng còn mỏng[2]. Vì vậy phải nhìn cả con người, không chỉ con số.
!noi ship:cuoi:noi | Tui 110 trên 70, khỏe như trâu nha!
!noi nga:liec:noi | Dạ, mà cái răng của anh thì không hiền.
===
# Đo độ khó bằng điểm: ví dụ nội nha
Hiệp hội Nội nha Hoa Kỳ (AAE) có phiếu đánh giá độ khó. Bản hướng dẫn cho giảng viên quy ra điểm[3]:
!hinh aae | Hình 2. Mỗi mục khó ít tính 1 điểm, khó vừa 2 điểm, khó nhiều 5 điểm. Chỉ dùng cho giảng dạy. | 35
Phiếu này nhìn cả **người bệnh** (bệnh nền, há miệng, hợp tác) lẫn **cái răng** (vị trí, độ cong, ống tủy vôi hóa, từng nội nha).
!vd Thử chấm: Nam 35 tuổi, khỏe, răng 11 chết tủy, một ống thẳng, thấy rõ trên phim. Gần hết các mục ở mức khó ít: **dưới 20 điểm**. // Cũng người đó, răng 37 chân cong, ống mờ, há miệng hạn chế, ói khi chụp phim: điểm nhảy qua **mốc 40** rất lẹ. Cùng một người, hai cái răng, hai quyết định.
# Từng món chỉ tiêu, ca nào nên nhận?
|Việc|Nên nhận|Hỏi thầy cô trước|Nên chuyển|
|**Trám**|Xoang nhỏ, răng dễ nhìn|Sâu sát tủy, xoang loại II rộng|Vỡ dưới nướu nhiều|
|**Cạo vôi**|Viêm nướu, túi nông|Túi 5 mm, đang uống chống đông|Lung lay nhiều, bệnh nền chưa ổn|
|**Nội nha**|Răng cửa, một ống thẳng|Răng cối nhỏ, chân hơi cong|Ống vôi hóa, chân cong nhiều, làm lại|
|**Nhổ răng**|Lung lay, chân đơn|Răng cối lớn còn chắc|Răng khôn ngầm, sát thần kinh hay xoang|
|**Phục hình**|Một mão, khớp cắn ổn|Cầu ngắn, răng trụ yếu|Mất nhiều răng, đau khớp hàm|
Bảng này là **gợi ý chung**. Quy định của khoa bạn luôn đứng trước.
===
# Chuyển ca sao cho người bệnh không buồn?
1) Nói **lý do nằm ở phía mình**: “Ca này cần tay nghề cao hơn em”.
2) Nói **việc kế tiếp**: chuyển cho ai, ở đâu, chừng nào.
3) Đưa **phim, bệnh án** theo, đừng để họ kể lại từ đầu.
4) **Theo dõi**: nhắn hỏi thăm một câu sau khi họ làm xong.
!vd Ca ngắn: Nam 28 tuổi, răng 48 nằm ngang, phim toàn cảnh thấy bóng ống thần kinh **cắt ngang và mất đường viền** ở chân răng. Bạn còn thiếu đúng một ca nhổ. // **Đọc phim:** đây là dấu hiệu chân răng sát ống thần kinh răng dưới. // **Quyết định:** không phải ca của sinh viên. Chuyển phẫu thuật miệng, có thể cần CBCT. // **Còn cái ô trống:** xin vào **phụ mổ** để học, rồi tìm ca nhổ khác. Coi câu 9.
# Hiểu lầm hay gặp
!sai Ca khó làm được mới giỏi. => Giỏi là **biết trước** ca nào mình làm hỏng. Chọn đúng ca là một nửa thành công.
!sai Bệnh nhân đồng ý rồi thì cứ làm. => Đồng ý không biến việc **quá sức** thành an toàn. Giảng viên cũng phải đồng ý.
!sai Nhận hết cho người ta vui. => Hẹn rồi hoãn, làm rồi bỏ dở mới làm người ta buồn.
!nn Ba cửa: người bệnh, cái răng, bản thân mình. // Từ 180/110 thì hoãn việc không gấp. // Chuyển ca: nói lý do, nói nơi tới, đưa hồ sơ, hỏi thăm.
'''
