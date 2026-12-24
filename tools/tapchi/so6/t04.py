from ts import *
SO, MAU = 4, CAM
HOI = ['Siết càng mạnh,', 'răng chạy *càng lẹ*?']
TUA = 'Xin siết thêm trước Tết'
def h_luc():
    s = nen(400); W_ = 480
    for i, (t, p) in enumerate((('Lực nhẹ', 'tiêu xương ngay mặt trước'), ('Lực quá mạnh', 'mô chết chắn đường, phải đào từ phía sau'))):
        x = 14 + i * 492; nd = R(x - 6, 6, W_ + 12, 330, 0, '#F1DFB2', K0, 0); r = random.Random(5 + i)
        nd += ''.join(E(x + 40 + 190 * r.random(), 30 + 280 * r.random(), 13, 8, '#E3C98C', '#CDAE6B', 3) for _ in range(9))
        xb = x + 276; g = 46 if not i else 24
        nd += P(f'M{xb},0' + (lom_(xb, 0, 336, -24, 5, 1) if not i else ' V340') + f' H{xb+g+40} V0 Z', '#F6CFC9', '#B8955A', 5) + P(f'M{xb+g},0 V340 H{x+W_+10} V0 Z', '#F3E2B8', INK, 6) + P(f'M{xb+g+24},0 V340', K0, '#DCC58E', 5)
        if not i:
            nd += ''.join(C(xb + 26, y, 9, '#D9574E', INK, 3) for y in (60, 150, 240, 300)) + nho_(xb - 34, 104, 28) + nho_(xb - 34, 232, 28) + L('mạch máu còn thông', x + 16, 54, 22, 'start', dam=800) + dan(x + 236, 48, xb + 18, 60) + L('hủy cốt bào', x + 60, 176, 23, 'start', dam=800) + dan(x + 190, 168, xb - 48, 120)
        else:
            nd += R(xb - 4, 86, g + 6, 160, 10, '#EDE9E2', '#8C8390', 4) + ''.join(P(f'M{xb+4},{y} l14,14 m0,-14 l-14,14', K0, '#8C8390', 3.4) for y in (104, 140, 176, 212)) + P(f'M{xb-100},92 q-40,30 0,60 q-40,30 0,60 q-30,20 6,34', '#F6CFC9', '#B8955A', 5) + nho_(xb - 112, 122, 26) + nho_(xb - 112, 190, 26) + mui(xb - 78, 156, 46, 0, D0, 8) + nh('vùng hyalin hóa', x + 130, 44, 180, 22) + dan(x + 222, 52, xb + 6, 100) + L('hủy cốt bào', x + 24, 282, 23, 'start', dam=800) + dan(x + 100, 262, xb - 126, 208)
        nd += L('chân răng', x + W_ - 14, 300, 23, 'end', dam=800) + mui(x + W_ - 30, 170, -80 if not i else -100, 0, X0, 9 if not i else 17)
        s += o4(x, 12, W_, 312, nd) + L(t, x + W_ / 2, 356, 26, 'middle', dam=800) + L(p, x + W_ / 2, 386, 21, 'middle', dam=600)
    return 1000, 400, s
def h_tocdo():
    s = nen(330); x0, x1 = 250, 960; X = lambda v: x0 + (x1 - x0) * v / .6
    for k in range(7): v = k / 10; s += P(f'M{X(v):.0f},36 V262', K0, '#D8CFBF', 3) + L(f'{v:.1f}'.replace('.', ','), X(v), 288, 21, 'middle', dam=600)
    for i, (t, a, b) in enumerate((('Dưới 100 cN', .23, .44), ('100–150 cN', .16, .47), ('150–250 cN', .10, .46), ('250–400 cN', .34, .49))):
        y = 48 + i * 54; m = '#8CC6AE' if i == 0 else '#F2C48C' if i < 3 else '#E7998C'; s += L(t, 232, y + 28, 24, 'end', dam=800) + R(X(a), y, X(b) - X(a), 38, 9, m, INK, 4) + L(f'{a:.2f}–{b:.2f}'.replace('.', ','), X(b) + 12, y + 27, 21, 'start', dam=700)
    return 1000, 330, s + L('mm mỗi tuần', (x0 + x1) / 2, 318, 22, 'middle', dam=800)
HINH = dict(luc=h_luc, tocdo=h_tocdo)
GIAI = '''
> Không. Lực mạnh hơn **không cho răng chạy lẹ hơn bao nhiêu**, mà đau hơn và dễ mòn chóp chân răng hơn. Mức vừa đủ khoảng **50–100 cN** (chừng 50–100 g) cho việc kéo lui một răng[1]. Muốn xong sớm thì **đúng hẹn, giữ mắc cài, đeo thun đủ giờ**.
# Siết mạnh thì chuyện gì xảy ra?
Một cN (centinewton) xấp xỉ sức nặng của **1 gam**. Vậy 50–100 cN chỉ cỡ **một, hai quả trứng gà** treo lên răng.
!hinh luc | Hình 1. Bên ép của chân răng, nhìn thật gần. Mũi tên xanh: lực đè chân răng vào xương. | 57
- **Lực nhẹ**: dây chằng bị ép mà máu còn chạy. Hủy cốt bào tới được ngay mặt xương, gọi là **tiêu xương trực tiếp** (frontal resorption). Răng đi đều.
- **Lực quá mạnh**: mạch máu bị bịt, tế bào chết, dây chằng chỗ đó thành một khối trong như kính, gọi là **vùng hyalin hóa**. Hủy cốt bào phải đào từ **phía sau** lại, gọi là **tiêu xương ngầm** (undermining resorption). Răng đứng yên vài tuần rồi mới nhích.
!noi ship:to:noi | Giống kẹt xe đó: đạp ga mạnh cỡ nào cũng đứng yên, còn hao xăng!
!noi tuy:cuoi:noi | Ví dụ hay đó. Muốn đi thì phải chờ người ta dọn đường.
===
# Số đo nói gì?
!hinh tocdo | Hình 2. Tốc độ kéo răng theo từng mức lực trong các thử nghiệm được tổng hợp[1]. | 47
Bốn thanh **chồng lên nhau** gần hết. Tăng lực gấp mấy lần mà tốc độ chỉ nhích thêm chút xíu. Trong khi đó lực 50 cN **ít đau hơn** 150 cN ở mốc 24 giờ[1]. Tác giả xếp độ mạnh của bằng chứng ở mức yếu tới vừa.
# Mỗi kiểu dời răng cần lực khác nhau
|Kiểu|Lực thường dạy trong sách|Dễ nhớ|
|Nghiêng, xoay, trồi|35–60 g[2]|Nhẹ|
|Tịnh tiến|70–120 g[2]|Nặng hơn, vì cả chân răng cùng đi|
|Dựng chân răng|50–100 g[2]|Vừa|
|**Lún**|**10–20 g**[2]|Nhẹ nhất, vì lực dồn hết vào **chóp**|
Dây hợp kim **NiTi siêu đàn hồi** (superelastic nickel-titanium) dùng ở giai đoạn đầu vì nó cho lực **nhẹ và gần như đều**, dù răng lệch nhiều hay ít.
!noi men:to:noi | Lún chỉ 10 g thôi hả cô? Con ruồi đậu lên cũng gần bằng!
!noi tuy:liec:noi | Con ruồi của em ăn gì mà nặng dữ vậy?
# Rung, laser, đèn LED có giúp chạy lẹ?
Tổng quan Cochrane 2023 coi các cách **không phẫu thuật** như máy rung và ánh sáng: bằng chứng **độ tin cậy thấp tới rất thấp**, chưa thấy lợi ích rõ trên người bệnh[3]. Quảng cáo “nhanh gấp đôi” là đi trước bằng chứng.
===
# Muốn xong sớm, làm gì là có ích?
1) **Tới đúng hẹn**, thường 4–8 tuần một lần. Lỡ hẹn là dây hết lực.
2) **Đừng làm rớt mắc cài**: tránh nhai đá, xương, mía, kẹo dẻo. Trái cây cứng thì cắt nhỏ.
3) **Đeo thun liên hàm đủ giờ** bác sĩ dặn. Đeo bữa có bữa không thì răng ê hoài mà không đi.
4) **Chải sạch**: nướu sưng thì bác sĩ phải ngừng kéo.
# Ê sau khi siết, xử trí sao?
Ê thường bắt đầu sau vài giờ, nhiều nhất khoảng **một ngày**, rồi giảm dần trong tuần. Ăn mềm vài bữa. Cần thì uống thuốc giảm đau: **paracetamol và ibuprofen** đều giúp, chưa thấy loại nào hơn rõ[4]. Ai có bệnh dạ dày, bệnh thận, hen, đang mang thai hay đang uống thuốc khác thì **hỏi trước khi dùng**.
!vd Ca ngắn: Nam 19 tuổi, sắp đi du học, xin bác sĩ “siết hết cỡ” để xong trong sáu tháng. // **Nói với bạn ấy:** kéo mạnh làm răng khựng lại và mòn chóp, không rút được thời gian. // **Chọn cách khác:** thu hẹp mục tiêu (chỉ làm đều nhóm răng trước, nếu khớp cắn cho phép), hoặc **chuyển hồ sơ** cho bác sĩ ở nơi mới. Đừng bắt đầu rồi bỏ dở.
!sai Không thấy ê là dây không có tác dụng. => Lực nhẹ vẫn làm răng đi. **Ê không phải thước đo**.
!sai Tự lấy kềm siết thêm ở nhà cho lẹ. => Dây bị bẻ sẽ kéo **sai hướng**, và mắc cài dễ bong. Dây đâm má thì lấy **sáp nha khoa** che lại rồi báo bác sĩ.
!nn Nhẹ và đều hơn là mạnh và ngắt quãng. // Lực mạnh gây hyalin hóa: răng khựng, đau, dễ mòn chóp. // Xong sớm nhờ đúng hẹn, không nhờ siết mạnh.
!noi nga:cuoi:nieng | Tết này em cười có đèn trong miệng luôn, khỏi mua đèn nháy!
'''
