from chung import *
from giai import L, dan
SO, MAU = 2, BACHA
HOI = ['Vì sao *thổi khô*', 'ngà lại hỏng?']
TUA = 'Sợi mì hết nước'
def hoi_(o, x0, y0, x1, n=4, cach=34): return ''.join(P(f'M{o.X(x0):.0f},{o.Y(y0)+i*cach:.0f} Q{o.X((x0+x1)/2):.0f},{o.Y(y0)+i*cach-24:.0f} {o.X(x1):.0f},{o.Y(y0)+i*cach:.0f}', K0, '#fff', 9, 'opacity=".9" stroke-dasharray="60 22"') for i in range(n))
def h_baam():
    s = R(0, 0, 1000, 330, 0, '#fff', K0, 0)
    for i, (t, m) in enumerate((('Quá khô', '#C62F22'), ('Ẩm vừa đủ', '#0C7A5A'), ('Quá ướt', '#C62F22'))):
        x = 20 + i * 327; s += R(x, 14, 306, 210, 10, '#FF9F5A', INK, 5) + R(x, 14, 306, 60, 10, '#A9D4FF', INK, 5) + R(x + 2.5, 94, 301, 86, 0, '#FFE3C2' if i != 1 else '#FFB57E', K0, 0) + R(x, 180, 306, 44, 8, '#F4C95D', INK, 5)
        if i == 0:
            s += R(x + 2.5, 112, 301, 68, 0, '#D9EEFF', K0, 0)
            for j in range(7): s += P(f'M{x+14+j*32},{164-(j%3)*9} q18,-8 36,2 t30,2', K0, '#B9803A', 8)
        else:
            for j in range(8): s += P(f'M{x+24+j*37},180 q-12,-22 0,-42 t0,-38', K0, '#B9803A', 8)
        if i == 2: s += ''.join(C(x + a, b, r, '#CFEBFF', '#2F6FA8', 3) for a, b, r in ((50, 104, 15), (112, 128, 20), (176, 98, 13), (226, 136, 22), (274, 108, 14), (152, 156, 12)))
        s += L(t, x + 153, 258, 27, 'middle', m, 800) + L(('lưới xẹp, nhựa không vào', 'nhựa ôm quanh từng sợi', 'giọt nước chen vào nhựa')[i], x + 153, 292, 22, 'middle', dam=500)
    s += L('composite', 34, 53, 21) + L('keo dán', 34, 90, 17) + L('ngà còn khoáng', 34, 210, 21)
    return 1000, 312, s
def h_lai():
    s = R(0, 0, 1000, 300, 0, '#fff', K0, 0) + R(0, 0, 620, 74, 0, '#A9D4FF', K0, 0) + R(0, 74, 620, 40, 0, '#FF9F5A', K0, 0) + R(0, 114, 620, 62, 0, '#FFC79A', K0, 0) + R(0, 176, 620, 124, 0, '#F4C95D', K0, 0)
    for j in range(17): s += P(f'M{18+j*36},176 q-10,-14 0,-28 t0,-28', K0, '#B9803A', 6)
    for j in range(6): s += P(f'M{52+j*102},112 L{44+j*102},176 L{48+j*102},262 Q{54+j*102},274 {60+j*102},262 L{64+j*102},176 L{56+j*102},112 Z', '#FF9F5A', '#C9641F', 3)
    s += P('M0,74 H620 M0,114 H620 M0,176 H620 M620,0 V300', K0, INK, 4)
    for t, y, yy in (('Composite', 44, 40), ('Lớp keo dán', 98, 94), ('Lớp lai: nhựa + collagen', 152, 146), ('Đuôi nhựa trong ống ngà', 224, 226), ('Ngà còn khoáng', 280, 282)): s += dan(664, y, 600 if 'Đuôi' not in t else 562, yy) + L(t, 674, y + 8, 25)
    return 1000, 300, s
HINH = dict(baam=h_baam, lai=h_lai)
GIAI = '''
> Sau khi xoi mòn bằng axit, mặt ngà chỉ còn một lưới sợi collagen mềm, được nước nâng đỡ. Thổi khô thì nước bay đi, lưới xẹp xuống và nhựa dán không chui vào được. Kết quả là dán yếu và răng dễ ê.
# Axit đã làm gì với ngà?
Axit phosphoric 35–37% hòa tan lớp mùn ngà và lấy khoáng ở vài micromet ngà trên cùng. Chỗ khoáng vừa mất được nước lấp vào. Còn lại là các **sợi collagen** treo trong nước, giống sợi mì trong tô.
Mục tiêu của dán ngà là thay phần nước đó bằng nhựa. Nhựa bọc quanh từng sợi rồi đông cứng, tạo thành **lớp lai** (hybrid layer).
# Thổi khô thì chuyện gì xảy ra?
1) Nước bay hơi, các sợi collagen mất chỗ dựa và dính vào nhau.
2) Lưới xẹp, khe giữa các sợi hẹp lại. Primer và nhựa bị chặn ở phía trên.
3) Bên dưới còn một vùng collagen trần ngậm nước. Dịch ngà vẫn di chuyển được ở đó nên răng ê.
4) Về lâu dài, vùng collagen không được nhựa bảo vệ bị enzym và nước phá hủy dần.
!hinh baam | Hình 1. Ngà đã xoi mòn ở ba mức ẩm. Chỉ mức giữa cho nhựa thấm hết lưới collagen. | 46
# Còn men thì sao?
Men gần như không có collagen nên thổi khô thoải mái. Men xoi mòn đúng sẽ có màu **trắng đục như phấn** khi khô. Xoang có cả men và ngà thì lấy ngà làm chuẩn: nhìn men trắng đục, ngà ẩm bóng.
===
# Lớp lai nằm ở đâu?
!hinh lai | Hình 2. Các lớp từ composite xuống ngà. Lớp lai chỉ dày vài micromet nhưng quyết định độ kín của miếng trám. | 42
# Keo nào sợ khô, keo nào đỡ sợ?
|Hệ dán|Với ngà bị thổi khô|Ghi nhớ|
|Xoi mòn và rửa, dung môi **acetone**|Bất lợi: acetone đuổi nước, không làm lưới nở lại|Càng cần giữ ngà ẩm|
|Xoi mòn và rửa, dung môi **cồn/nước**|Đỡ nhạy hơn: có nước nên lưới nở lại được một phần[1]|Vẫn nên giữ ẩm|
|**Tự xoi mòn**|Không rửa axit trên ngà nên không có bước làm xẹp lưới|Chà keo chủ động đủ thời gian|
|**Keo đa năng** (universal)|Tùy sản phẩm, có loại bị ảnh hưởng rõ bởi độ ẩm[2]|Đọc hướng dẫn của hãng|
Kết quả phòng thí nghiệm không đồng nhất. Một nghiên cứu năm 2016 thử ba keo, chỉ một keo khác biệt rõ giữa thổi khô và thấm ẩm[1]. Vì vậy hãy theo hướng dẫn của từng sản phẩm.
# Ướt quá cũng không được
Nước đọng làm loãng keo. Phần nhựa kỵ nước tách ra, để lại giọt nước, lớp lai bị rỗ.
!noi men:lolang:noi | Vậy đổi sang keo tự xoi mòn là hết ê hả cô?
!noi tuy:thuong:noi | Chưa chắc. Gộp 13 thử nghiệm lâm sàng ở răng sau thì hai cách dán không khác nhau về ê sau trám[3]. Làm đúng bước quan trọng hơn chọn loại keo.
===
!vd Ca ngắn: Sinh viên trám xoang I răng 46 bằng keo hai bước, dung môi acetone. Sau khi rửa axit, bạn thổi hơi mạnh 10 giây cho khô hẳn. Hai ngày sau, bệnh nhân ê khi uống lạnh, hết ngay khi ngưng. Khớp cắn bình thường. // **Phân tích:** theo cơ chế, keo acetone trên ngà khô là cặp bất lợi. Lớp lai có thể không kín, dịch ngà còn di chuyển. // **Xử trí:** ê nhẹ và giảm dần thì theo dõi 2–4 tuần. Không giảm thì tháo ra dán lại đúng cách. Tủy vẫn cần được thử lạnh để có mốc so sánh.
# Giữ ẩm đúng trong 5 bước
1) Xoi mòn men trước, ngà sau. Ngà không quá 15 giây.
2) Rửa nước ít nhất bằng thời gian xoi mòn.
3) Lấy nước đọng bằng viên gòn ẩm hoặc đầu hút. Nếu thổi thì thổi nhẹ, gián tiếp, 1–2 giây.
4) Nhìn: men trắng đục, ngà ẩm bóng, không có vũng nước.
5) Lỡ khô rồi thì **chấm nước lại** bằng cọ, chờ khoảng 30 giây rồi thấm. Đừng bôi keo lên ngà khô.
# Hiểu lầm hay gặp
!sai Keo nào cũng cần bề mặt khô mới dính. => Đúng với men và sứ. Ngà đã xoi mòn axit cần ẩm.
!sai Thổi khô rồi thì phải xoi mòn lại từ đầu. => Chỉ cần làm ẩm lại, lưới collagen sẽ nở ra. Xoi mòn thêm làm ngà mất khoáng sâu hơn mức nhựa thấm tới.
!nn Ngà xoi mòn axit: ẩm bóng, không vũng, không khô. // Collagen đứng thẳng nhờ nước. Mất nước là xẹp, nhựa không vào. // Keo không chứa nước (như loại acetone) càng cần ngà ẩm. // Lỡ khô: chấm nước lại, đừng xoi mòn lại.
'''
