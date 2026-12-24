from mt import *
SO, MAU = 8, '#C8388B'
HOI = ['Lỡ có sự cố,', '*làm gì trước*?']
TUA = 'Cây trâm gãy'
def h_nam():
    s = nen(250); W_ = 178
    for i, (t, a, b, m) in enumerate((('DỪNG', 'buông tay khoan,', 'đừng làm tiếp', '#F2BDB2'), ('NHÌN NGƯỜI', 'thở, đau, chảy', 'máu, có nuốt gì', '#F9DCC4'), ('GỌI', 'thầy cô tới', 'ngay tại ghế', '#FBE6B3'), ('NÓI THẬT', 'chuyện gì xảy ra,', 'xin lỗi, làm gì tiếp', '#CFE7DE'), ('GHI', 'giờ, việc, phim,', 'ai có mặt', '#CFE3EC'))):
        x = 12 + i * 199; s += R(x, 30, W_, 188, 18, m, INK, 5) + C(x + W_ / 2, 72, 27, '#fff', INK, 5) + f'<text class="to" x="{x+W_/2}" y="85" font-size="36" text-anchor="middle" fill="{INK}">{i+1}</text>' + L(t, x + W_ / 2, 132, 22.5, 'middle', dam=800) + L(a, x + W_ / 2, 166, 18.5, 'middle', dam=600) + L(b, x + W_ / 2, 191, 18.5, 'middle', dam=600) + (mui(x + W_ + 2, 124, 17, 0, D0, 7) if i < 4 else '')
    return 1000, 242, s
def h_ba_noi():
    s = nen(290); W_ = 270
    for i, (t, m) in enumerate((('Bệnh án, thư giới thiệu', '#E9EEF6'), ('Phim, đúng chiều', '#2B3550'), ('Trong miệng, đếm lại', '#F6CFC6'))):
        x = 24 + i * 340; s += R(x, 24, W_, 168, 14, m, INK, 5) + L(t, x + W_ / 2, 226, 22, 'middle', dam=800) + (L('=', x + W_ + 35, 122, 56, 'middle', D0, 800) if i < 2 else '')
        if i == 0: s += L('Nhổ răng', x + 30, 72, 22, 'start', dam=600) + f'<text class="to" x="{x+W_/2}" y="142" font-size="66" text-anchor="middle" fill="#C8402F">14</text>'
        elif i == 1: s += ''.join(chop(x + 46 + k * 60, 50, 118, 21, sw=3.5, mau='#E9EEF6' if k != 1 else '#F7D98A', chan='#B9C4D6' if k != 1 else '#E3BE6A') for k in range(4))
        else: s += P(f'M{x+3},27 H{x+W_-3} V70 H{x+3} Z', NUOU, K0, 0) + hangtruoc(x + 20, 66, 27, 92, 4, 1, {}, False, {1: '#F7D98A'}, 4) + mui(x + 104, 186, 0, -22, D0, 7)
    return 1000, 284, s + L('Ba nơi khớp nhau, đọc to số răng, người bệnh gật đầu, rồi mới nhổ', 500, 266, 22, 'middle', '#8E2560', 800)
HINH = dict(nam=h_nam, ba=h_ba_noi)
GIAI = '''
> **Dừng tay, nhìn người bệnh, gọi thầy cô.** Ba việc này đi trước mọi suy nghĩ “để mình ráng sửa”. Sau đó nói thật với người bệnh và ghi vào hồ sơ. Sự cố nào cũng nhẹ hơn khi được báo sớm. Giấu thì nó lớn lên.
# Năm việc, đúng thứ tự
!hinh nam | Hình 1. Chụp trang này lại, dán ở nắp hộp đồ. | 35
# Giỏi cũng gặp, vì vậy phải có quy trình
!so 69% | trường nha ở Anh được khảo sát từng có sinh viên làm nhầm răng[1] || 12% | nha sĩ, trị liệu viên ở xứ Wales từng nhổ nhầm răng[2]
Hai con số này không để hù. Nó nói rằng lỗi hay nằm ở **cách làm việc** (vội, mỏi, đếm nhầm, không kiểm lại), không chỉ ở tay nghề. Tổng quan Cochrane ghi nhận: ở một bệnh viện Đài Loan, có huấn luyện thì số ca nhổ nhầm **giảm xuống**[3].
!noi men:lolang:noi | Em tưởng chỉ có em mới làm gãy trâm.
!noi tuy:cuoi:noi | Cô gãy cây đầu tiên năm hai mươi hai tuổi. Nhớ tới giờ.
!noi be:to:noi | Cô Tủy mà cũng từng làm gãy hả? Vậy con đỡ lo rồi!
===
# Từng sự cố, việc đầu tiên
|Chuyện gì|Làm liền|Đừng làm|
|**Gãy trâm trong ống tủy**|Ngừng, giữ khúc còn lại để đo, chụp phim|Khoan mò để móc ra|
|**Thủng sàn tủy**|Ngừng, **không bơm rửa tiếp**, cầm máu, che lại theo chỉ dẫn|Bơm natri hypoclorit qua lỗ thủng|
|**Nhổ nhầm răng**|Dừng, giữ răng **ẩm**, mời thầy cô: có khi cắm lại được|Nhổ tiếp răng đúng cho xong|
|**Dụng cụ rớt vào họng**|Cho cúi người, ho ra. Không tìm thấy thì **đi chụp phim**|Cho về vì “chắc nuốt rồi”|
|**Khoan trúng lưỡi, má**|Ép gạc, coi vết sâu, mời thầy cô|Trám tiếp cho kịp giờ|
|**Kim đâm tay mình**|Rửa nước và xà phòng, báo ngay (số 1, trang 46)|Nặn máu, im lặng|
Khó thở, tím tái, mất ý thức: **gọi 115** và làm theo quy trình cấp cứu của phòng khám.
# Trâm gãy rồi thì răng có bỏ không?
Không hẳn. Tổng hợp năm 2010 cho thấy trâm gãy nằm lại trong ống tủy **không làm tỷ lệ lành giảm rõ**[4]. Quan trọng là lúc gãy, ống tủy đã **sạch tới đâu**. Vì vậy phải ghi: gãy ở giai đoạn nào, cỡ trâm, vị trí trên phim.
# Chặn chuyện nhổ nhầm răng
Nhầm nhiều nhất là khi có răng đã mất, răng chưa mọc, hoặc thư ghi khác cách đếm của mình.
!hinh ba | Hình 2. Răng tô vàng là răng phải nhổ. | 41
===
# Nói với người bệnh ra sao?
1) **Chuyện gì đã xảy ra**, bằng lời thường: “Đầu cây dũa bị gãy, còn một mẩu trong chân răng”.
2) **Xin lỗi**, không đổ thừa dụng cụ hay người bệnh cử động.
3) **Làm gì tiếp**: hôm nay, và mấy tháng tới theo dõi ra sao.
4) **Liên lạc ai** nếu đau hoặc sưng.
Nói khi có thầy cô bên cạnh. Chỉ nói điều **đã chắc**. Chưa rõ thì nói chưa rõ, hẹn trả lời.
!vd Ca ngắn: Thư chỉnh nha ghi “nhổ răng 14”. Người bệnh 16 tuổi, răng 13 còn ngầm chưa mọc. Bạn đếm từ răng cửa vào, thấy “cái thứ tư” và đặt kềm lên đó. // **Bẫy:** thiếu răng 13 nên cái thứ tư là **răng 15**. // **Chặn được nhờ:** so thư, phim và miệng, đọc to: “răng 14, răng cối nhỏ thứ nhất hàm trên bên phải”, rồi mời thầy cô xác nhận **trước khi đặt kềm**.
# Hiểu lầm hay gặp
!sai Xin lỗi là nhận tội, đừng nói. => Người bệnh cần sự thật và một kế hoạch. Im lặng rồi họ tự phát hiện mới mất hết lòng tin.
!sai Ghi vô hồ sơ là tự hại mình. => Hồ sơ thật giúp người chữa tiếp theo, và **bảo vệ cả bạn**. Hồ sơ bị giấu, bị sửa thì không bảo vệ được ai.
!nn Dừng – nhìn người – gọi – nói thật – ghi. // Đọc to số răng, khớp ba nơi rồi mới nhổ. // Không tự xử một mình.
!noi ship:cuoi:noi | Giao lộn địa chỉ còn đổi được. Nhổ lộn răng thì đổi sao, em?
'''
