from chung import *
SO, MAU, MAU2 = 1, CAM, '#FFF0E2'
HOI = ['Vì sao *ngà* ê', 'mà *men* không ê?']
TUA = 'Ly trà đá định mệnh'
# ---------- giải thích ----------
from giai import L, dan
def h_ong():
    s = R(0, 0, 1000, 420, 0, '#FFF9EA', K0, 0) + R(0, 0, 170, 420, 0, '#E3F1FF', K0, 0) + P('M170,0 V420', K0, INK, 5) + R(170, 0, 600, 420, 0, '#F9DF9C', K0, 0) + R(770, 0, 230, 420, 0, '#FFB9BD', K0, 0)
    s += P('M170,96 L780,70 V206 L170,166 Z', '#CFEBFF', '#C99B3F', 5) + P('M170,276 L780,252 V388 L170,348 Z', '#CFEBFF', '#C99B3F', 5)
    for y in (138, 320):
        s += P(f'M900,{y-46} C830,{y-52} 800,{y-40} 780,{y-30} L560,{y-8} L560,{y+4} L780,{y+34} C800,{y+46} 830,{y+54} 900,{y+46} Z', '#C79BEF', INK, 4) + C(868, y, 20, '#7C4FB0', INK, 3)
        s += P(f'M1000,{y+66} C930,{y+66} 900,{y+58} 820,{y+40} S 720,{y+22} 690,{y+20}', K0, INK, 10) + P(f'M1000,{y+66} C930,{y+66} 900,{y+58} 820,{y+40} S 720,{y+22} 690,{y+20}', K0, VANG, 6)
    s += mui(440, 131, -190, 0, '#1F5EFF', 10) + mui(300, 312, 190, 0, '#E0322B', 10)
    s += bando(82, 126, 1.3, '#1F5EFF') + G('translate(82,312)', P('M0,30 C-34,20 -26,-14 -6,-34 C-6,-18 8,-18 6,-40 C34,-14 32,20 0,30 Z', '#FF7A1A', INK, 5))
    s += L('Lạnh, khô,', 85, 184, 23, 'middle') + L('ngọt', 85, 210, 23, 'middle') + L('Nóng', 85, 374, 23, 'middle') + L('dịch chảy ra ngoài', 236, 74, 23, f='#1F4FD8') + L('dịch chảy vào trong', 196, 258, 23, f='#C62F22')
    s += L('Ngà', 196, 40, 26) + L('Tủy', 926, 40, 26) + L('Ống ngà', 330, 218, 23) + dan(438, 208, 480, 178) + L('Đuôi nguyên bào ngà', 500, 236, 23) + dan(620, 214, 630, 146) + L('Sợi Aδ', 846, 236, 23, dam=800) + dan(842, 228, 790, 176)
    return 1000, 420, s
def h_matdo():
    s = R(0, 0, 1000, 330, 0, '#FFF9EA', K0, 0); rd = random.Random(4)
    for i, (n, r, t, d, k) in enumerate(((20, 9, 'Sát men', '20.000 ống/mm²', '0,9 µm'), (30, 12, 'Giữa ngà', '29.500 ống/mm²', '1,2 µm'), (45, 25, 'Sát tủy', '45.000 ống/mm²', '2,5 µm'))):
        x0 = 30 + i * 325; s += R(x0, 24, 290, 196, 10, '#F9DF9C', INK, 5); c = 9 if n > 40 else 6 if n < 25 else 8; h = math.ceil(n / c)
        for q in range(n):
            a, b = q % c, q // c; s += C(x0 + 12 + 266 * (a + .5 + (.22 if b % 2 else -.05)) / (c + .2), 30 + 184 * (b + .5) / h, r * .5, '#5AA9E6', '#2F6FA8', 2)
        s += L(t, x0 + 145, 256, 25, 'middle', dam=800) + L(d, x0 + 145, 286, 23, 'middle') + L(f'đường kính {k}', x0 + 145, 314, 22, 'middle', dam=500)
    return 1000, 330, s
HINH = dict(ong=h_ong, matdo=h_matdo)
GIAI = '''
> Ngà có hàng chục nghìn ống nhỏ trên mỗi milimet vuông, trong ống chứa đầy dịch thông với tủy. Kích thích làm dịch này chuyển động, thần kinh ở vùng tủy nhận tín hiệu và ta thấy nhói. Men không có ống, cũng không có thần kinh.
# Men và ngà khác nhau ở đâu?
| |Men răng|Ngà răng|
|Chất vô cơ|Khoảng 96% khối lượng|Khoảng 70% khối lượng|
|Cấu trúc|Các trụ men xếp sát nhau|Ống ngà chạy từ tủy ra phía men|
|Tế bào sống|Không còn sau khi răng mọc|Đuôi nguyên bào ngà nằm trong ống|
|Thần kinh|Không có|Có ở đoạn trong của một số ống, sát tủy|
|Khi gặp lạnh|Chỉ truyền lạnh vào trong|Dịch trong ống chuyển động, gây ê|
# Thuyết thủy động: dịch chạy thì ê
**Thuyết thủy động** (hydrodynamic theory) được Brännström phát triển trong thập niên 1960. Đây là cách giải thích được chấp nhận rộng rãi nhất cho ê ngà [1]. Có ba bước:
1) Lạnh, luồng hơi, đồ ngọt hoặc đầu thám trâm tác động lên ngà hở.
2) Dịch trong ống ngà chuyển động nhanh.
3) Chuyển động này kích thích đầu tận thần kinh ở vùng ranh giới tủy – ngà, chủ yếu là **sợi Aδ**. Ta thấy đau nhói, ngắn, hết kích thích thì hết đau.
!hinh ong | Hình 1. Lạnh, khô và đồ ngọt kéo dịch ra ngoài. Nóng đẩy dịch vào trong. Dịch chạy ra ngoài thường gây đau rõ hơn. | 54
===
# Răng lành cũng có ống ngà, sao không ê?
Vì men và xê măng che kín phía ngoài. Áp lực mô tủy cao hơn áp lực trong miệng khoảng 15 cm nước, nhưng men và xê măng cản dòng chảy mạnh tới mức không có dịch thoát ra [2]. Lớp che này mất đi ở đâu thì ống ngà mở ra ở đó: sâu răng, mòn cổ, tụt nướu, hoặc khi mũi khoan mở xoang trám.
# Vậy trám rồi sao vẫn còn ê?
Miếng trám đúng kỹ thuật thay men làm việc che kín. Răng còn ê khi dịch vẫn có chỗ để chạy:
- **Lớp dán thấm chưa tới**: còn khoảng trống chứa nước ở đáy lớp lai (câu 2, 3).
- **Vật liệu co kéo**: tạo khe giữa miếng trám và răng (câu 4).
- **Ngà hở nằm ngoài miếng trám**: thường ở cổ răng, trước đó bệnh nhân không để ý.
- **Tủy đang bị kích thích** sau khi khoan: ngưỡng đau tạm thời hạ xuống.
# Vì sao xoang càng sâu càng dễ ê?
Càng gần tủy, ống ngà càng dày đặc và càng rộng [3].
!hinh matdo | Hình 2. Mật độ và đường kính ống ngà theo độ sâu (số trung bình của Garberoglio và Brännström, 1976). | 46
Đường kính quan trọng hơn số lượng. Theo định luật Poiseuille, lưu lượng tỉ lệ với **lũy thừa bốn của bán kính**. Ống rộng gấp đôi thì dịch chảy nhiều gấp 16 lần.
!noi nga:to:noi | Vậy ống chỉ cần hẹp lại một nửa là dịch chảy còn 1/16 hả cô?
!noi tuy:cuoi:cuoi | Đúng, nếu hẹp suốt chiều dài ống. Cho nên chất bịt ống không cần kín tuyệt đối vẫn đỡ ê.
===
!vd Ca ngắn: Nữ 24 tuổi, ê buốt khi uống lạnh và khi chải vùng răng 14. Răng không sâu, không có miếng trám. Nướu tụt 2 mm, lộ ngà cổ răng. Xịt hơi thì nhói, ngưng xịt là hết. // **Phân tích:** đau nhói, ngắn, chỉ xuất hiện khi có kích thích, có vùng ngà hở. Đây là ê ngà, chưa phải viêm tủy. // **Xử trí:** chải nhẹ bằng bàn chải mềm, dùng kem chống ê đều vài tuần, bôi vecni fluor tại ghế. Không đỡ thì khám lại để loại trừ nứt răng và viêm tủy.
# Thử ê sao cho đúng
1) Cách ly răng bên cạnh bằng ngón tay hoặc gòn cuộn, để hơi không thổi lan.
2) Xịt hơi khoảng 1 giây, thẳng góc và cách mặt răng khoảng 1 cm.
3) Hỏi hai điều: ê mức mấy trên thang 0–10, và ngưng xịt thì mấy giây hết.
4) So với răng đối bên. Có răng lành nào cũng ê như vậy không?
# Hiểu lầm hay gặp
!sai Ê là do thần kinh mọc ra tới mặt răng. => Thần kinh chỉ đi vào đoạn ống ngà sát tủy. Phần ngoài ê được là nhờ dịch truyền chuyển động vào trong.
!sai Kem chống ê làm tê răng như thuốc tê. => Phần lớn hoạt chất bịt bớt miệng ống ngà. Muối kali được cho là làm thần kinh khó bị kích thích hơn, cơ chế này còn bàn cãi.
!sai Hết ê nghĩa là hết bệnh. => Tủy hoại tử cũng hết ê. Đang ê nhiều rồi tự nhiên im thì phải thử tủy.
!nn Dịch trong ống ngà chạy thì ê. Bịt ống lại thì hết ê. // Ê ngà: nhói, ngắn, hết kích thích là hết. // Càng sát tủy, ống càng nhiều và càng rộng: xoang sâu dễ ê. // Vai trò của nguyên bào ngà trong việc báo đau vẫn chưa rõ hết.
'''
