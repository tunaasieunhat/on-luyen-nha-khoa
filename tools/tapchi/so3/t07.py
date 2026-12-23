from rk import *
SO, MAU = 7, VANG
HOI = ['Nhổ răng hàm trên', 'có *mù mắt* không?']
TUA = 'Chú Bảy đeo kính đen'
def h_giaiphau():
    s = nen(470, '#F1DFB2') + ''.join(E(20 + 960 * random.Random(i).random(), 20 + 420 * random.Random(i + 90).random(), 9, 6, '#DDC48A', K0, 0) for i in range(24))
    s += P('M210,40 C120,50 60,90 60,130 C62,176 140,200 230,196 C340,190 470,150 640,128 V84 C480,70 330,26 210,40 Z', '#F7D3C9', '#C9A96A', 5)
    s += P('M250,118 C360,140 460,112 660,100', K0, INK, 26) + P('M250,118 C360,140 460,112 660,100', K0, '#F3C95B', 17) + C(190, 116, 62, '#fff', INK, 5) + C(146, 116, 28, '#7A5237', INK, 4) + C(138, 116, 13, INK, K0, 0)
    s += P('M150,250 C160,214 240,208 330,210 C430,212 500,226 512,262 C520,300 480,336 430,344 C390,350 350,338 300,340 C240,342 150,300 150,250 Z', '#CDE9F4', INK, 5)
    s += P('M-9,416 H1009 V480 H-9 Z', '#F8E9E3', K0, 0) + P('M-9,392 C200,384 400,400 1009,390 V420 H-9 Z', '#F2AAB1', INK, 4.5)
    for x, q, m, t in ((262, 1, '#fff', '6'), (372, -1, '#fff', '7'), (482, 3, VANGR, '8')): s += G(f'translate({x},394) scale(.56,-.56) rotate({q})', P(RANG, m, INK, 9)) + L(t, x, 424, 26, 'middle', dam=800)
    s += P('M700,196 C620,220 570,236 548,262 C530,290 520,310 506,334 M548,262 C500,300 420,352 392,344 M560,250 C470,200 330,196 270,330', K0, INK, 9) + P('M700,196 C620,220 570,236 548,262 C530,290 520,310 506,334 M548,262 C500,300 420,352 392,344 M560,250 C470,200 330,196 270,330', K0, '#8FC7A6', 4.5)
    s += L('Thần kinh thị giác (II)', 712, 78, 22.5, dam=800) + L('việc nhìn, đi lên não', 712, 106, 21, dam=500) + L('Thần kinh hàm trên', 712, 190, 22.5, dam=800) + L('(V2), cảm giác răng trên', 712, 218, 21, dam=500) + L('Xoang hàm', 330, 282, 25, 'middle', dam=800) + L('Hốc mắt', 330, 74, 23, 'middle', dam=700) + L('Chân răng 7, 8 nằm', 600, 334, 23, dam=700) + L('sát sàn xoang', 600, 362, 23, dam=700) + dan(594, 330, 500, 340)
    return 1000, 470, s
def h_thong():
    s = nen(300)
    for i, (t, u) in enumerate((('Lỗ nhỏ', 'cục máu đông đậy lại, thường tự lành'), ('Lỗ lớn', 'không khí, nước, vi khuẩn qua lại được'))):
        x = 20 + i * 490; IDC[0] += 1; c = f'q{IDC[0]}'; w = 470; a = 15 if i == 0 else 40
        s += f'<clipPath id="{c}"><rect x="{x+2}" y="18" width="{w-4}" height="206" rx="11"/></clipPath><g clip-path="url(#{c})">' + R(x, 16, w, 210, 12, '#CDE9F4', K0, 0) + P(f'M{x-6},110 H{x+w+6} V196 H{x-6} Z', '#F1DFB2', '#C9A96A', 5) + P(f'M{x-6},178 H{x+w+6} V204 H{x-6} Z', '#F2AAB1', INK, 4.5) + R(x, 202, w, 40, 0, '#F8E9E3', K0, 0)
        X = x + w / 2; s += P(f'M{X-58},210 C{X-56},160 {X-44},134 {X-a},{104} L{X+a},{104} C{X+44},134 {X+56},160 {X+58},210 Z', '#C2413A' if i == 0 else '#F8E9E3', INK, 5)
        if i: s += mui(X, 196, 0, -120, '#2F6C96', 9) + P(f'M{X-90},70 q20,-18 40,0 t40,0', K0, '#8DB8CE', 6)
        s += L('xoang hàm', x + 24, 62, 23, dam=700) + L('xương', x + 24, 152, 22, dam=600) + '</g>' + R(x, 16, w, 210, 12, K0, INK, 4) + L(t, X, 256, 26, 'middle', dam=800) + L(u, X, 284, 22, 'middle', dam=500)
    return 1000, 300, s
HINH = dict(giaiphau=h_giaiphau, thong=h_thong)
GIAI = '''
> Không. Mắt nhìn nhờ **thần kinh thị giác**. Răng trên nhận cảm giác từ **thần kinh hàm trên**. Hai đường khác nhau. Điều cần để ý ở răng khôn trên là **xoang hàm**.
# Hai sợi dây, hai công việc
|Thần kinh|Số thứ tự|Làm việc gì|Đi đường nào|
|**Thị giác**|Dây sọ số II|Đưa hình ảnh lên não|Từ nhãn cầu ra sau, qua ống thị giác|
|**Hàm trên**|Nhánh V_{2} của dây số V|Cảm giác răng trên, nướu, má|Dưới sàn hốc mắt, chia nhánh xuống các răng|
!hinh giaiphau | Hình 1. Mắt, xoang hàm và răng cối trên nhìn từ phía bên (sơ đồ, không đúng tỷ lệ). | 66
# Vậy lời đồn từ đâu ra?
**Do trùng hợp.** Người lớn tuổi hay phải nhổ răng, mà cũng hay bị đục thủy tinh thể, tăng nhãn áp. Mắt mờ sau khi nhổ răng thì dễ bị đổ cho cái răng.
**Do có chuyện thật nhưng hiếm, liên quan tới mũi thuốc tê.** Một tổng quan gom được 108 biến chứng mắt trong 65 bài báo cáo ca. Hay gặp nhất là **nhìn đôi**, hầu hết hết khi thuốc tan[1]. Y văn có ghi nhận ca cá biệt mất thị lực vĩnh viễn một mắt sau mũi tê[2].
Vì vậy nguyên tắc là **hút ngược trước khi bơm** và **bơm chậm**, để thuốc không đi lạc vào mạch máu.
===
# Hàng xóm thật của răng khôn trên: xoang hàm
**Xoang hàm** là hốc rỗng chứa không khí trong xương hàm trên, thông với mũi. Chân răng cối trên nằm ngay dưới sàn xoang, có khi chỉ cách một lớp xương rất mỏng. Nhổ răng có thể làm lớp này thủng, tạo **thông xoang miệng** (oroantral communication).
!so 5,1% | bị thông xoang, trong loạt 389 răng khôn trên nhổ tại Barcelona[3] || 50% | bị viêm xoang trong 48 giờ nếu lỗ lớn mà không xử trí[4]
!hinh thong | Hình 2. Lỗ thông nhỏ và lỗ thông lớn sau khi nhổ răng trên. | 46
Lỗ dưới 2 mm thường tự lành nhờ cục máu đông[4]. Một số tài liệu lấy mốc 5 mm[5]. Lỗ lớn hơn, hoặc người đang viêm xoang, thì cần **khâu đóng**.
# Nhận ra thông xoang bằng cách nào?
- Chóp chân răng vừa nhổ **dính một mảnh xương** mỏng.
- Bọt khí nổi lên trong ổ răng khi bệnh nhân thở.
- Súc miệng thì nước **trào lên mũi**.
Đừng thọc dụng cụ lên dò, và đừng bảo bệnh nhân bịt mũi thổi thật mạnh. Cả hai đều có thể làm lỗ rộng thêm.
# Các rủi ro khác ở răng khôn trên
- Vỡ **lồi củ** xương hàm trên khi bẩy mạnh ra sau.
- Chân răng hoặc cả răng **lọt vào xoang**.
- **Chảy máu nhiều** vì phía sau có đám rối tĩnh mạch.
Vì vậy tay kia phải luôn đỡ xương ổ, và không bẩy mạnh ra phía sau.
===
!vd Ca ngắn: Chú Bảy, 60 tuổi, nhổ răng 28 sâu. Răng ra nguyên, chóp chân ngoài gần dính một mảnh xương nhỏ. Súc miệng không trào lên mũi. // **Nhận định:** có thể đã thông xoang rất nhỏ. // **Xử trí:** đặt vật liệu cầm máu, khâu giữ cục máu đông, hẹn lại sau một tuần. // **Chuyện mắt:** chú than mắt mờ từ trước. Khuyên chú **khám mắt**, có thể là đục thủy tinh thể.
# Dặn dò trong hai tuần đầu
1) **Không hỉ mũi mạnh.** Có nước mũi thì lau nhẹ.
2) Muốn hắt hơi thì **há miệng ra**, đừng bịt mũi.
3) Không hút thuốc, không dùng ống hút, không thổi bong bóng, kèn.
4) Quay lại ngay khi nước trào lên mũi, chảy mũi đặc một bên, hoặc đau tức vùng má.
!vd Sau nhổ răng mà có dấu hiệu ở mắt: Quầng bầm quanh mắt thường là máu loang theo mô mềm, tự tan. Nhưng **nhìn mờ, nhìn đôi, đau nhức mắt, lồi mắt hoặc sưng quanh mắt kèm sốt** thì phải đi khám cấp cứu ngay. Nhiễm trùng răng hiếm khi lan tới hốc mắt, nhưng nếu lan thì rất nguy hiểm.
# Hiểu lầm hay gặp
!sai Răng trên nối với mắt nên đau răng làm mờ mắt. => Đau răng trên có thể lan lên quanh mắt, nhưng thị lực không đổi.
!sai Răng khôn trên nguy hiểm hơn răng khôn dưới. => Răng khôn trên thường dễ nhổ hơn vì xương xốp. Mỗi hàm có rủi ro riêng.
!nn Mắt dùng dây số II, răng trên dùng nhánh V_{2}. // Hàng xóm cần coi chừng là xoang hàm. // Nhìn mờ, nhìn đôi, sưng quanh mắt: đi khám ngay.
'''
