from rk import *
SO, MAU = 2, BACHA
HOI = ['Vì sao răng khôn', 'hay *mọc lệch*?']
TUA = 'Chuyến xe hết chỗ'
def h_winter():
    s = nen(300)
    for i, (t, q, dx, dy) in enumerate((('Nghiêng gần', -42, 6, 0), ('Thẳng đứng', 0, 6, 0), ('Nằm ngang', -88, 6, 8), ('Nghiêng xa', 34, 12, 0))):
        x = 20 + i * 243; IDC[0] += 1; c = f'w{IDC[0]}'
        s += R(x, 16, 230, 226, 12, '#fff', INK, 4) + f'<clipPath id="{c}"><rect x="{x+2}" y="18" width="226" height="222" rx="11"/></clipPath><g clip-path="url(#{c})">' + xh(x, 100, 230, 150, 18) + rs(x + 62, 118, .62, 0, '#fff', '7') + rs(x + 158 + dx, 124 + dy, .6, q, VANGR, '8') + '</g>' + R(x, 16, 230, 226, 12, K0, INK, 4) + L(t, x + 115, 276, 26, 'middle', dam=800)
    return 1000, 300, s
def h_pell():
    s = nen(560)
    for i, (t, g, dy) in enumerate((('Vị trí A', 'ngang mặt nhai răng 7', -6), ('Vị trí B', 'giữa mặt nhai và cổ răng 7', 34), ('Vị trí C', 'dưới cổ răng 7', 88))):
        x = 20 + i * 325; IDC[0] += 1; c = f'w{IDC[0]}'; s += f'<clipPath id="{c}"><rect x="{x+2}" y="18" width="306" height="196" rx="11"/></clipPath><g clip-path="url(#{c})">' + R(x, 16, 310, 200, 12, '#F8E9E3', K0, 0) + xh(x, 84, 310, 140, 16) + rs(x + 84, 92, .6, 0, '#fff', '7') + rs(x + 212, 98 + dy, .58, -6, VANGR, '8') + P(f'M{x+20},{36} H{x+296}', K0, '#D9574E', 3.5, 'stroke-dasharray="10 8"') + P(f'M{x+20},{96} H{x+296}', K0, '#2F6C96', 3.5, 'stroke-dasharray="10 8"') + '</g>' + R(x, 16, 310, 200, 12, K0, INK, 4) + L(t, x + 155, 246, 26, 'middle', dam=800) + L(g, x + 155, 272, 21, 'middle', dam=500)
    for i, (t, g, w) in enumerate((('Loại I', 'đủ chỗ cho bề rộng thân răng 8', 292), ('Loại II', 'chỗ hẹp hơn thân răng 8', 226), ('Loại III', 'thân răng nằm trong cành lên', 150))):
        x = 20 + i * 325; IDC[0] += 1; c = f'w{IDC[0]}'; X = x + w
        s += f'<clipPath id="{c}"><rect x="{x+2}" y="298" width="306" height="196" rx="11"/></clipPath><g clip-path="url(#{c})">' + R(x, 296, 310, 200, 12, '#F8E9E3', K0, 0) + xh(x, 372, 310, 140, 16) + P(f'M{X-12},{400} C{X-4},{370} {X+6},{330} {X+26},{290} H{x+330} V{520} H{X-12} Z', '#E9D49C', INK, 5) + rs(x + 84, 382, .6, 0, '#fff', '7') + rs(x + 212, 392 + (18 if i == 2 else 0), .58, -6, VANGR, '8', ) + '</g>' + R(x, 296, 310, 200, 12, K0, INK, 4) + L(t, x + 155, 526, 26, 'middle', dam=800) + L(g, x + 155, 552, 21, 'middle', dam=500)
    return 1000, 560, s
HINH = dict(winter=h_winter, pell=h_pell)
GIAI = '''
> Răng khôn hay mọc lệch chủ yếu vì **thiếu chỗ**. Nó mọc cuối cùng, ở góc hàm chật nhất, lúc xương hàm gần như đã ngừng dài ra. Nguyên nhân đầy đủ vẫn chưa rõ, có cả di truyền lẫn cách ăn nhai.
!so 36,9% | người có ít nhất một răng khôn kẹt, tính chung thế giới[1] || 43,1% | tại châu Á, cao nhất các vùng[1] || 24,5% | tại châu Âu, thấp nhất[1]
Một phân tích gộp năm 2016 cho con số thấp hơn, 24,4%[2]. Mỗi nghiên cứu định nghĩa “kẹt” một kiểu và chọn người chụp phim khác nhau, nên con số chênh nhau là dễ hiểu.
# Ba lý do khiến hàm thiếu chỗ
1) **Tới sau cùng.** Răng 6 và răng 7 đã ngồi trước nhiều năm.
2) **Góc hàm mở ra ít.** Hàm dưới có thêm chỗ phía sau nhờ xương ở bờ trước cành lên tiêu dần. Tiêu ít thì khoảng sau răng 7 ngắn.
3) **Hàm nhỏ, răng không nhỏ theo.** So sánh các quần thể người, nhóm sống bằng nông nghiệp có xương hàm dưới ngắn và rộng hơn nhóm săn bắt hái lượm[3]. Cách giải thích thường dùng là đồ ăn mềm làm hàm ít chịu lực nhai lúc đang lớn. Đây là dữ liệu của quần thể, không dùng để đoán cho từng người.
# Bốn kiểu nghiêng (phân loại Winter)
Lấy **trục dọc răng 8 so với trục răng 7**. Nghiêng gần là kiểu kẹt hay gặp nhất, và hàm dưới kẹt nhiều hơn hàm trên[2].
!hinh winter | Hình 1. Phân loại Winter ở hàm dưới. Phía trước (phía gần) nằm bên trái hình. | 45
===
# Sâu bao nhiêu, còn chỗ bao nhiêu? (Pell và Gregory)
Phân loại này trả lời hai câu: răng nằm **sâu** cỡ nào (A, B, C) và phía sau răng 7 **còn chỗ** bao nhiêu (I, II, III).
!hinh pell | Hình 2. Hàng trên: độ sâu, so với mặt nhai (đỏ) và cổ răng 7 (xanh). Hàng dưới: khoảng cách tới bờ trước cành lên. | 77
# Phân loại để làm gì?
Để **đoán độ khó** trước khi nhổ và để hai người đọc cùng một hồ sơ hiểu giống nhau.
|Dễ hơn|Khó hơn|Vì sao khó|
|Vị trí A|Vị trí C|Phải mở xương sâu, gần ống răng dưới|
|Loại I|Loại III|Thân răng bị cành lên che|
|Nghiêng gần, đứng|Nghiêng xa, nằm ngang|Đường ra hướng vào xương hoặc vào răng 7|
|Chân chụm, thuôn|Chân dang, cong, dùi trống|Chân móc vào xương|
Phân loại chỉ là điểm bắt đầu. Tuổi, độ há miệng, xương đặc hay xốp cũng làm ca nhổ khó lên.
!noi nga:thuong:noi | Răng của Men nghiêng gần, vị trí B, loại II. Nghe như tọa độ vậy đó.
===
!vd Ca ngắn: Phim toàn cảnh của Men, 22 tuổi. Răng 48 nghiêng về phía gần khoảng 45 độ. Điểm cao nhất của thân răng nằm giữa mặt nhai và cổ răng 47. Khoảng từ mặt xa răng 47 tới bờ trước cành lên hẹp hơn bề rộng thân răng 48. // **Ghi hồ sơ:** răng 48 kẹt, nghiêng gần, vị trí B, loại II. // **Bước tiếp theo:** xem mặt xa răng 47 có sâu không, chân răng 48 có sát ống răng dưới không, rồi mới bàn nhổ hay để.
# Đọc phim một răng khôn trong sáu bước
1) **Trục** nghiêng kiểu gì? (Winter)
2) **Sâu** tới đâu? (A, B, C)
3) **Phía sau** còn chỗ không? (I, II, III)
4) **Chân răng**: mấy chân, thẳng hay cong, đã đóng chóp chưa?
5) **Răng 7**: có sâu mặt xa, tiêu chân răng, tiêu xương không?
6) **Hàng xóm**: ống răng dưới (hàm dưới) hoặc xoang hàm (hàm trên).
# Hiểu lầm hay gặp
!sai Răng khôn lệch thì phải nhổ gấp. => Lệch là vị trí, chưa phải bệnh. Nhổ hay để thì đọc câu hỏi 5.
!sai Cứ chờ, rồi nó tự đứng thẳng lên. => Răng có thể xoay chuyển ít nhiều ở tuổi đôi mươi. Khi chân đã đóng chóp thì đừng trông chờ.
!sai Răng khôn hàm trên cũng hay kẹt như hàm dưới. => Hàm dưới kẹt nhiều hơn rõ[2].
!nn Lệch vì thiếu chỗ: tới trễ, góc hàm ngắn, hàm nhỏ. // Winter nói về độ nghiêng. Pell và Gregory nói về độ sâu và chỗ phía sau. // Nghiêng gần gặp nhiều nhất. Vị trí C, loại III là khó nhất.
'''
