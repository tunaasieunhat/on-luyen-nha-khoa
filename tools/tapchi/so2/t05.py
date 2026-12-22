from chung import *
from giai import L, dan
SO, MAU = 5, XANH
HOI = ['Vì sao *chiếu đèn*', 'qua loa là hư?']
TUA = 'Bánh nướng chưa chín'
def chum(o, x, y, x2, y2, r=60, m='#8FE0FF'): return P(f'M{o.X(x):.0f},{o.Y(y):.0f} L{o.X(x2)-r:.0f},{o.Y(y2):.0f} L{o.X(x2)+r:.0f},{o.Y(y2):.0f} Z', m, K0, 0, 'opacity=".75"')
def baanh(o, x, y, s=1):
    return G(f'translate({o.X(x):.0f},{o.Y(y):.0f}) scale({s})', E(0, 74, 150, 22, '#fff', INK, 5) + P('M-120,60 V0 Q-124,-62 0,-64 Q124,-62 120,0 V60 Q0,80 -120,60 Z', '#F6E2B0', INK, 6) + P('M-120,4 Q-124,-62 0,-64 Q124,-62 120,4 Q92,20 64,4 T0,6 T-64,4 T-120,4 Z', '#C9782B', INK, 5) + ''.join(C(a, b, 5, '#E0C27E', K0, 0) for a, b in ((-70, 40), (-20, 50), (30, 36), (80, 46))))
def h_sau():
    s = R(0, 0, 1000, 330, 0, '#fff', K0, 0)
    for i, (t, mm) in enumerate((('Đắp một lớp 4 mm', 4), ('Hai lớp 2 mm, chiếu từng lớp', 2))):
        x = 60 + i * 490; s += R(x - 34, 96, 360, 180, 0, '#F4C95D', INK, 5)
        if i == 0:
            for j, c in enumerate(('#2F7BE0', '#5E9DEB', '#93BFF3', '#C6DDF8', '#E9F1FA', '#F8F6EE')): s += R(x + 30, 96 + j * 26, 232, 26.5, 0, c, K0, 0)
        else:
            for k in (0, 1):
                for j, c in enumerate(('#2F7BE0', '#4C90E7', '#6FA8EE')): s += R(x + 30, 96 + k * 78 + j * 26, 232, 26.5, 0, c, K0, 0)
            s += P(f'M{x+30},174 h232', K0, INK, 4)
        s += R(x + 30, 96, 232, 156, 0, K0, INK, 5) + P(f'M{x+112},20 h68 v56 h-68 Z', '#fff', INK, 5) + P(f'M{x+112},76 L{x+84},94 H{x+208} L{x+180},76 Z', '#8FE0FF', K0, 0)
        s += L(t, x + 146, 310, 25, 'middle', '#C62F22' if i == 0 else '#0C7A5A', 800)
    s += L('đủ sáng: chín', 206, 128, 23, 'middle', '#fff', 800) + L('thiếu sáng: còn sống', 206, 236, 21, 'middle', dam=800) + L('chín', 696, 142, 24, 'middle', '#fff', 800) + L('chín', 696, 222, 24, 'middle', '#fff', 800)
    return 1000, 330, s
def h_dauden():
    s = R(0, 0, 1000, 300, 0, '#EAF1FF', K0, 0)
    for i, (t, k, mau) in enumerate((('Sát, thẳng góc', 0, '#0C7A5A'), ('Nhấc xa vài mm', 1, '#C62F22'), ('Nghiêng, bị bóng che', 2, '#C62F22'))):
        x = 170 + i * 330; y = 70 if k != 1 else 34
        a = 26 if k == 2 else 0
        r1 = 44 if k == 0 else 96 if k == 1 else 70
        s += (P(f'M{x-32},{y+34} L{x-r1},150 H{x+r1} L{x+32},{y+34} Z', '#8FE0FF', K0, 0, f'opacity="{(.95,.42,.6)[k]}"') if k != 2 else P(f'M{x-66},{y+38} L{x-40},150 H{x+40} L{x-8},{y+58} Z', '#8FE0FF', K0, 0, 'opacity=".6"'))
        s += G(f'translate({x},{y+36}) rotate({a})' if k != 2 else f'translate({x-36},{y+44}) rotate(-28)', R(-32, -90, 64, 90, 6, '#fff', INK, 5) + E(0, 0, 32, 8, '#5EC1FF', INK, 4))
        s += P(f'M{x-120},150 H{x-48} V206 H{x+48} V150 H{x+120} V244 H{x-120} Z', '#F4C95D', INK, 5) + R(x - 46, 152, 92, 52, 0, ('#4C90E7', '#BBD6F6', '#93BFF3')[k], K0, 0)
        if k == 2: s += P(f'M{x+8},152 H{x+46} V204 H{x+24} Z', '#E9F1FA', K0, 0)
        s += L(t, x, 280, 25, 'middle', mau, 800)
    return 1000, 298, s
HINH = dict(sau=h_sau, dau=h_dauden)
GIAI = '''
> Ánh sáng yếu dần khi đi sâu vào composite. Chiếu thiếu thời gian, để đèn xa hoặc đắp quá dày thì mặt trên cứng còn phần đáy vẫn sống. Phần sống dán kém, mòn nhanh và còn monome dư.
# Đèn làm gì với composite?
Composite chứa **chất khởi đầu quang trùng hợp**, thường gặp nhất là camphorquinone. Chất này hấp thu mạnh ánh sáng xanh quanh **470 nm**, rồi sinh gốc tự do để nối monome.
Điều quyết định là **tổng năng lượng** nhận được trên mỗi cm²:
!so J/cm² | năng lượng = cường độ (W/cm²) × thời gian (giây) || 470 nm | vùng ánh sáng mà camphorquinone hấp thu mạnh || 2 mm | độ dày tối đa mỗi lớp của composite thường
!vd Tính thử: Hãng yêu cầu 16 J/cm² cho một lớp 2 mm. Đèn đo được 800 mW/cm², tức 0,8 W/cm². // Thời gian = 16 : 0,8 = **20 giây**. Đèn cũ chỉ còn 400 mW/cm² thì phải chiếu **40 giây**.
# Càng xuống sâu càng tối
Hạt độn và chất màu tán xạ, hấp thu bớt ánh sáng. Màu đậm và màu đục cản sáng nhiều hơn màu trong. Lớp đáy vì vậy nhận ít năng lượng hơn lớp mặt rất nhiều.
!hinh sau | Hình 1. Xanh càng đậm là càng đủ ánh sáng. Chia hai lớp thì đáy lớp nào cũng gần đèn. | 40
===
# Ba thói quen làm mất ánh sáng
Bản đồng thuận về chiếu đèn (Halifax, 2014) nhắc rằng composite trong miệng thường nhận **ít năng lượng hơn** ta tưởng[1]. Nguyên nhân hay gặp là cách cầm đèn[2]:
!hinh dau | Hình 2. Cùng một đèn, cùng số giây, nhưng đáy xoang nhận năng lượng khác nhau. | 40
- **Để đèn cách xa** vài milimet, hay gặp ở đáy xoang II răng cối.
- **Cầm nghiêng** hoặc bị khuôn trám, múi răng che bóng.
- **Đầu đèn dơ, xước**: composite dính đầu đèn chặn ánh sáng.
# Không chín thì hại ở đâu?
|Vấn đề|Vì sao|Bệnh nhân thấy|
|Đáy mềm|Ít liên kết giữa các chuỗi|Ê hoặc đau khi cắn|
|Dán kém|Lớp keo và đáy composite không đủ cứng|Ê lạnh, rơi miếng trám|
|Đổi màu|Nhựa hút nước và chất màu nhiều|Ố vàng sớm|
|Monome dư|Phân tử không được nối, thôi ra ngoài|Có thể kích thích tủy khi ngà còn mỏng|
# Gõ thấy cứng thì sao vẫn chưa chắc?
Dùng thám trâm thử độ cứng bề mặt **không cho biết** đáy đã chín hay chưa[1]. Cách tốt hơn: đo đèn định kỳ, và làm mẫu thử dày 2 mm rồi cạo thử mặt dưới.
!noi men:to:noi | Đèn mạnh 3.000 mW/cm² chiếu 3 giây được không cô?
!noi tuy:thuong:noi | Nhân ra 9 J/cm². Nhưng không phải composite nào cũng chín được trong 3 giây. Xem hãng có cho phép không.
===
!vd Ca ngắn: Xoang II răng 16, hộp bên sâu 6 mm. Sinh viên đặt đèn ở mặt nhai, chiếu lớp đầu tiên 10 giây. Ba tháng sau chụp phim thấy khe ở thành nướu, bệnh nhân ê lạnh. // **Phân tích:** đáy hộp cách đầu đèn khoảng 6 mm, lại bị khuôn trám che. Lớp dán và lớp composite đầu tiên nhận quá ít năng lượng. // **Đáng lẽ phải:** kéo dài thời gian chiếu cho lớp đầu, tháo khuôn rồi chiếu bổ sung từ mặt ngoài và mặt trong.
# Chiếu đèn đúng trong 6 bước
1) Kiểm tra đầu đèn sạch, đo cường độ định kỳ.
2) Đeo kính hoặc dùng tấm chắn màu cam **rồi nhìn vào vùng chiếu** để giữ đèn đúng chỗ.
3) Đặt đầu đèn sát và thẳng góc với mặt composite.
4) Chiếu đủ giây theo hướng dẫn của **composite**, không chỉ của đèn.
5) Đáy xa, màu đậm hoặc bị che: chiếu thêm.
6) Chiếu nhiều lần liên tiếp thì nghỉ vài giây hoặc thổi hơi, để tủy không bị nóng.
# Hiểu lầm hay gặp
!sai Chiếu dư cho chắc, càng lâu càng tốt. => Đèn mạnh sinh nhiệt. Chiếu quá lâu ở xoang sát tủy có thể làm nóng tủy.
!sai Liếc đi chỗ khác thì khỏi cần kính. => Ánh sáng phản xạ vẫn vào mắt. Quay đi còn làm lệch đèn. Đeo kính cam và nhìn vào mới đúng.
!nn Năng lượng = cường độ × thời gian. // Sát, thẳng góc, đủ giây, đầu đèn sạch. // Mặt trên cứng không chứng minh đáy đã chín. // Luôn dùng kính chắn màu cam.
'''
