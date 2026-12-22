from chung import *
from giai import L, dan
SO, MAU = 3, '#1398C7'
HOI = ['Vì sao dính *nước bọt*', 'là phải làm lại?']
TUA = 'Vị khách không mời'
def giotbot(o, ds): return ''.join(P(f'M{o.X(a):.0f},{o.Y(b)-r*1.5:.0f} q{r},{r*1.4} 0,{r*2.1} q{-r},{-r*.7} 0,{-r*2.1} Z', '#A9E4DE', INK, 4.5) for a, b, r in ds)
def h_mang():
    s = R(0, 0, 1000, 300, 0, '#fff', K0, 0)
    for i in (0, 1):
        x = 20 + i * 490; s += R(x, 16, 470, 226, 10, '#EAF4FC', INK, 5) + R(x + 2.5, 176, 465, 64, 0, '#F4C95D', K0, 0)
        d = f'M{x+2},178 ' + ' '.join(f'l14,-26 l14,26' for _ in range(16)) + f' V182 H{x+2} Z'
        if i == 0:
            s += R(x + 2.5, 84, 465, 100, 0, '#FF9F5A', K0, 0) + P(d, '#F4C95D', INK, 4) + ''.join(P(f'M{x+30+j*28*2},{150} v24', K0, '#fff', 5) for j in range(8))
        else:
            s += R(x + 2.5, 84, 465, 40, 0, '#FF9F5A', K0, 0) + P(d, '#F4C95D', INK, 4) + P(f'M{x+2.5},150 q30,-14 60,0 t60,0 t60,0 t60,0 t60,0 t60,0 t60,0 t45,0 V124 q-22,10 -45,0 t-60,0 t-60,0 t-60,0 t-60,0 t-60,0 t-60,0 t-60,0 Z', '#7CCFC6', INK, 4)
        s += R(x + 2.5, 18.5, 465, 66, 0, '#A9D4FF', K0, 0) + P(f'M{x},84 h470', K0, INK, 4)
        s += L('composite', x + 16, 58, 23) + L('keo dán', x + 16, 112, 23) + L('ngà / men đã xoi mòn', x + 16, 226, 22)
    s += L('màng protein', 968, 114, 22, 'end', dam=800) + dan(890, 120, 860, 138) + L('Sạch: keo chảy kín vào vi rãnh', 255, 278, 25, 'middle', '#0C7A5A', 800) + L('Nhiễm: màng protein ngăn cách', 745, 278, 25, 'middle', '#C62F22', 800)
    return 1000, 300, s
def h_de():
    s = R(0, 0, 1000, 330, 0, '#FFF3F2', K0, 0)
    s += P('M0,210 Q250,180 500,196 T1000,204 V330 H0 Z', '#FF9FAA', INK, 5)
    for x, k in ((230, 0), (500, 1), (770, 0)): s += G(f'translate({x},170) scale({1.1 if k else 1.0})', P(RANG, '#fff', INK, 5))
    s += P('M0,236 Q190,222 330,214 L402,196 Q500,176 598,196 L670,214 Q810,222 1000,236', K0, INK, 19) + P('M0,236 Q190,222 330,214 L402,196 M598,196 L670,214 Q810,222 1000,236', K0, '#2FA36B', 12)
    s += P('M408,188 Q400,150 388,120 M592,188 Q600,150 612,120', K0, INK, 15) + P('M408,188 Q400,150 388,120 M592,188 Q600,150 612,120', K0, '#C8D3E0', 8) + P('M388,120 Q500,40 612,120', K0, INK, 15) + P('M388,120 Q500,40 612,120', K0, '#C8D3E0', 8)
    s += ''.join(P(f'M{a},{b} q12,18 0,28 q-12,-10 0,-28 Z', '#8FD9E8', INK, 3.5) for a, b in ((90, 262), (150, 284), (330, 272), (640, 246), (850, 266), (930, 288)))
    s += R(456, 90, 88, 40, 10, '#A9D4FF', INK, 4) + L('vùng làm việc khô', 500, 34, 25, 'middle', dam=800) + dan(500, 44, 500, 86) + L('móc giữ', 640, 52, 24) + dan(664, 60, 606, 112) + L('tấm đê', 40, 176, 24) + dan(90, 186, 120, 224) + L('nước bọt nằm phía dưới', 584, 318, 24)
    return 1000, 330, s
HINH = dict(mang=h_mang, de=h_de)
GIAI = '''
> Nước bọt chứa protein và glycoprotein. Chúng bám thành một màng mỏng trên men, ngà hoặc lớp keo. Thổi khô chỉ làm bay nước, màng protein vẫn nằm lại và ngăn nhựa bám vào răng.
# Trong nước bọt có gì mà phá dữ vậy?
!so 99% | là nước, làm loãng keo dán || ~1% | là protein, muối, enzym, vi khuẩn || vài giây | đủ để protein bám lên mặt răng
Phần 1% mới là rắc rối. **Glycoprotein** (protein gắn đường, như mucin) rất dính. Nó phủ lên các vi rãnh mà axit vừa tạo ra. Mặt răng đang dễ thấm ướt trở nên khó thấm, keo không chảy vào rãnh được.
!hinh mang | Hình 1. Bề mặt sạch và bề mặt nhiễm nước bọt, nhìn phóng đại. | 43
!noi nga:to:noi | Vậy nước từ tay xịt thì không sao hả cô?
!noi tuy:thuong:noi | Nước sạch thì không. Nhưng dầu từ máy nén khí lẫn trong hơi xịt cũng phủ lên mặt răng giống vậy. Xịt thử vào gương trước.
# Nhiễm ở lúc nào thì tệ hơn?
Tổng quan năm 2024 cho thấy nước bọt làm giảm độ bền dán ở hệ **xoi mòn và rửa** nhiều hơn ở hệ tự xoi mòn[1]. Lý do hợp lý là monome axit trong keo tự xoi mòn hòa tan được một phần màng protein. “Ít hơn” không có nghĩa là “không sao”: keo tự xoi mòn một bước cũng giảm độ bền dán khi nhiễm nước bọt[2].
===
# Lỡ dính rồi: xử lý theo từng thời điểm
|Dính lúc nào|Làm gì|
|Vừa rửa axit xong, **chưa bôi keo**|Rửa nước 10–30 giây, thấm lại cho ẩm bóng, rồi bôi keo|
|Đã bôi keo, **chưa chiếu đèn**|Rửa nước, thấm hoặc thổi khô, bôi keo lại từ đầu|
|**Đã chiếu đèn** lớp keo|Rửa nước, thổi khô, bôi keo lại. Với cách xoi mòn và rửa, xoi mòn lại rồi mới bôi keo cho độ bền cao nhất[3]|
|**Giữa hai lớp composite**|Rửa nước, thổi khô, bôi một lớp keo mỏng, chiếu đèn, đắp tiếp|
|Dính **máu**|Cầm máu trước, rửa kỹ, làm lại bước dán. Đừng dán khi còn rỉ máu|
Điểm chung của cả bảng: **rửa bằng nước, rồi bôi keo lại**. Bước rửa 10–30 giây có thể phục hồi độ bền dán sau khi nhiễm nước bọt và máu[1].
!noi men:liec:noi | Nếu em chỉ lau bằng gòn khô thì sao cô?
!noi tuy:gian:noi | Lau là trét protein cho đều thêm. Phải có nước rửa trôi.
# Đê cao su: chặn từ gốc
!hinh de | Hình 2. Đê cao su tách răng cần trám khỏi nước bọt, hơi thở ẩm, lưỡi và má. | 45
===
!vd Ca ngắn: Trám xoang II răng 47 bằng gòn cuộn và ống hút. Lúc sắp đắp lớp composite cuối, bệnh nhân nuốt, nước bọt tràn vào bờ nướu phía xa. Bạn thổi khô rồi đắp tiếp. Sáu tháng sau bờ xa đổi màu nâu và giắt thức ăn. // **Phân tích:** lớp cuối không dính vào lớp dưới và vào bờ men phía xa. Khe hở ở đó dẫn dịch, vi khuẩn và chất màu. // **Đáng lẽ phải:** rửa nước, thổi khô, bôi keo mỏng, chiếu đèn rồi mới đắp. Tốt hơn nữa là đặt đê từ đầu.
# Không đặt được đê thì sao?
1) Dùng gòn cuộn hai bên, thay ngay khi ướt.
2) Dùng ống hút mạnh, đầu hút sát răng đang làm.
3) Trám xoang II thì khuôn trám và chêm cũng góp phần chắn dịch nướu.
4) Bờ xoang nằm dưới nướu, rỉ máu liên tục: cân nhắc vật liệu chịu ẩm hơn như GIC hoặc GIC lai nhựa cho phần đáy.
# Hiểu lầm hay gặp
!sai Đê cao su chỉ dùng khi chữa tủy. => Mọi bước dán đều hưởng lợi từ đê. Bệnh nhân cũng đỡ nuốt nước và vụn vật liệu.
!sai Nước bọt là nước, khô là hết. => Nước hết nhưng protein còn. Phải rửa rồi bôi keo lại.
!sai Hơi thở không ảnh hưởng gì. => Hơi thở ẩm làm mặt răng đọng sương. Đó là một lý do nữa để đặt đê.
!nn Thổi khô không loại được protein. // Công thức cứu: rửa nước → thấm → bôi keo lại. // Hệ xoi mòn và rửa nhạy với nước bọt hơn hệ tự xoi mòn. // Không cách ly được là lý do chính đáng để đổi vật liệu.
'''
