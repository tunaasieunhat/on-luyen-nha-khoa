from rk import *
SO, MAU = 1, CAM
HOI = ['Vì sao gọi là', '*răng khôn*?']
TUA = 'Bé Na đòi mọc khôn'
def h_vitri():
    s = nen(210); a = 50
    for j, (l, r) in enumerate((((1, range(8, 0, -1)), (2, range(1, 9))), ((4, range(8, 0, -1)), (3, range(1, 9))))):
        y = 44 + j * 66; X = 82
        for q, ds in (l, r):
            for n in ds: s += R(X, y, a, 56, 13, '#F6C978' if n == 8 else '#fff', INK, 5 if n == 8 else 3.6) + L(f'{q}{n}', X + a / 2, y + 37, 24, 'middle', dam=800 if n == 8 else 500); X += a + 2
            X += 6
    return 1000, 210, s + P('M500,30 V178', K0, '#B4561B', 5) + L('Bên phải bệnh nhân', 290, 30, 22, 'middle', dam=600) + L('Bên trái bệnh nhân', 710, 30, 22, 'middle', dam=600) + L('hàm trên', 940, 80, 0.1) + L('Bốn ô vàng là bốn răng khôn: 18, 28, 38, 48', 500, 200, 23, 'middle', dam=800)
def h_lich():
    s = nen(330); X = lambda t: 160 + t * 31
    for t in range(0, 27, 2): s += P(f'M{X(t)},34 V262', K0, '#E3D8C4', 2.5) + L(str(t), X(t), 290, 21, 'middle', dam=600)
    s += L('tuổi', 984, 318, 21, 'end', dam=600)
    for i, (ten, a, b, c, d, e_, m) in enumerate((('Răng 6', 0, 3, 6, 7, 10, '#9CC9E6'), ('Răng 7', 2.7, 7.5, 11, 13, 15, '#9ED3BE'), ('Răng 8', 8, 14, 17, 21, 25, '#F6C978'))):
        y = 50 + i * 70; s += L(ten, 24, y + 33, 26, dam=800) + R(X(a), y, X(b) - X(a), 46, 10, m, INK, 4) + R(X(b), y + 12, X(e_) - X(b), 22, 0, '#fff', INK, 3.5) + R(X(c), y - 5, X(d) - X(c) if d - c > 1.2 else 40, 56, 10, '#E77A6E', INK, 4.5)
    s += ''.join(R(x, 303, 26, 17, 4, m, INK, 3) + L(t, x + 34, 318, 20, dam=600) for x, m, t in ((160, '#F6C978', 'tạo thân răng'), (380, '#E77A6E', 'mọc vào miệng'), (600, '#fff', 'tạo chân răng')))
    return 1000, 330, s
HINH = dict(vitri=h_vitri, lich=h_lich)
GIAI = '''
> Răng khôn là **răng cối lớn thứ ba**. Nó mọc sau cùng, thường trong khoảng 17–26 tuổi[2], lúc người ta đã trưởng thành. Cái tên đến từ **thời điểm mọc**, không liên quan tới trí thông minh.
# Răng khôn là răng nào?
Đó là răng số **8** của mỗi phần tư hàm. Tên Latin là *dens sapientiae*, nghĩa là “răng của sự khôn ngoan”. Nhiều ngôn ngữ cũng đặt tên theo ý này.
!hinh vitri | Hình 1. Bốn răng khôn trong sơ đồ răng FDI, nhìn như đang ngồi đối diện bệnh nhân. | 30
# Vì sao nó tới trễ nhất?
Ba răng cối lớn vĩnh viễn không thay cho răng sữa nào. Chúng nối tiếp nhau ra phía sau, và phải chờ xương hàm dài thêm mới có chỗ. Răng khôn đứng cuối hàng nên tới sau cùng.
!hinh lich | Hình 2. Lịch của ba răng cối lớn hàm dưới (số trung bình, mỗi người có thể xê dịch vài năm). | 48
Nhìn hình ta thấy một điều quan trọng: lúc răng khôn mọc, **chân của nó chưa dài hết**. Chân răng hoàn thành ở khoảng 18–25 tuổi.
===
# Sao có người không có răng khôn?
**Thiếu mầm răng** (agenesis) là khi mầm răng không hình thành ngay từ đầu. Răng khôn là răng hay thiếu mầm nhất.
!so 22,6% | người thiếu ít nhất một răng khôn, tính chung thế giới[1] || 5–56% | dao động rất rộng giữa các nghiên cứu[1] || 1–2 cái | là kiểu thiếu thường gặp nhất[1]
- Hàm trên hay thiếu mầm hơn hàm dưới[1].
- Nữ hay thiếu mầm hơn nam một chút[1].
- Tỷ lệ khác nhau nhiều giữa các vùng địa lý[1]. Điều này gợi ý di truyền có vai trò.
Thiếu răng khôn **không phải bệnh** và không cần trồng bù. Sức nhai chính nằm ở răng 6 và răng 7.
# Đừng nhầm “không có” với “chưa thấy”
|Tình trạng|Nhìn trong miệng|Nhìn trên phim|
|**Thiếu mầm**|Không thấy|Không thấy|
|**Răng ngầm** (unerupted)|Không thấy|Thấy, còn nằm trong xương hoặc dưới nướu|
|**Răng kẹt** (impacted)|Thấy một phần, hoặc không thấy|Thấy, đường mọc bị răng 7, xương hay nướu chặn|
|**Đã nhổ**|Không thấy|Không thấy, phải hỏi bệnh sử|
!noi men:to:noi | Vậy phải chụp phim mới biết chắc hả cô?
!noi tuy:cuoi:noi | Đúng. Nhìn miệng mà không thấy thì mới chỉ là chưa mọc. Muốn nói “không có” thì phải nhìn phim.
!nn Răng khôn là răng số 8, mọc sau cùng nên có tên đó. // Cứ khoảng năm người thì có một người thiếu ít nhất một cái. // Không thấy trong miệng chưa phải là không có.
===
!vd Ca ngắn: Nam 19 tuổi hỏi: “Bạn em mọc hết răng khôn rồi, sao em chưa có cái nào?”. Khám miệng: không thấy răng 8 nào. Phim toàn cảnh: thấy răng 18, 28 còn trong xương, răng 38 nghiêng về phía gần, vùng răng 48 không có gì. // **Phân tích:** ở tuổi 19, thân răng khôn đã khoáng hóa xong. Nếu có mầm thì phim phải thấy. Vậy răng 48 hoặc **thiếu mầm**, hoặc đã nhổ. Hỏi lại, bệnh nhân chưa từng nhổ răng nào. // **Trả lời bệnh nhân:** “Em có ba cái chưa mọc và một cái không có mầm. Cái 38 nằm nghiêng, mình sẽ theo dõi riêng.”
# Đếm răng khôn trên phim
1) Xem đủ **bốn góc**: vùng lồi củ hai bên hàm trên, vùng góc hàm hai bên hàm dưới.
2) Đếm từ răng 6 ra sau, đừng đoán bằng hình dáng. Răng 7 đã mất thì răng 8 có thể nghiêng vào chỗ đó và trông giống răng 7.
3) Trẻ dưới khoảng 14 tuổi mà chưa thấy mầm thì **chưa vội kết luận** thiếu, vì có mầm khoáng hóa trễ.
4) Ghi rõ vào hồ sơ: đã mọc, chưa mọc, kẹt, thiếu mầm hay đã nhổ.
# Hiểu lầm hay gặp
!sai Mọc răng khôn là thông minh hơn. => Tên gọi chỉ nói về tuổi mọc. Người không có răng khôn vẫn học giỏi như thường.
!sai Ai lớn lên cũng có đủ bốn cái. => Số lượng thay đổi từ không tới bốn. Hiếm hơn, có người còn có thêm răng cối thứ tư (răng dư).
!sai Qua ba mươi tuổi là hết mọc. => Phần lớn mọc trước 26 tuổi, nhưng răng khôn kẹt vẫn có thể ló ra trễ hơn, nhất là khi răng 7 đã mất.
!noi be:gian:noi | Vậy con không cần mọc răng khôn, con chỉ cần ngủ sớm!
'''
