from chung import *
from giai import L, dan
SO, MAU = 8, '#E0322B'
HOI = ['Vì sao uống không đau,', '*cắn mới đau?*']
TUA = 'Lần này là êm'
def rangtren(x, y, s, mat, mieng, **k): return li('rang', x, y, s, mat, mieng, None, ngh=180, **k)
MO = dict(boi='tia:#E0322B,#EC5A54,.5,.62', nv=[('bay', .5, .53, 2.3, dict(mat='xiet', mieng='hela', tay=((-120, 180), (30, 128)), do='banhmi', them=('nhoi',)))], sfx=[('CỤP!', .19, .4, 120, '#FFE45C', -12), ('Á!', .85, .44, 100, '#fff', 10)])
def lx2(o, x, y, k=0): return ''.join(P(f'M{o.X(x)-86+i*26:.0f},{o.Y(y)+40:.0f} l{(-12,12)[i%2]},22 l{(24,-24)[i%2]},18 l{(-12,12)[i%2]},22', K0, '#FF9EAE', 8) for i in range(0, 7) if i in (0, 1, 5, 6))
T1 = ([(1.05, [1]), (1.1, [1, 1.1], 18), (1.1, [1])], [
  dict(boi='quan', chu='Một ngày sau khi trám răng 46', nv=[('bay', .36, .68, 1.02, dict(mat='cuoi', mieng='cuoito', tay=((-92, 232), (112, 140)), do='banhmi')), ('ship', .8, .7, .92, dict(mat='thuong', mieng='cuoito', tay='nhun'))],
    noi=[(0, 'Uống đá *hết ê* rồi. Giờ tới lượt ổ bánh mì!'), (1, 'Bánh mì nóng giòn luôn chú!')]),
  dict(boi='mau:#FFD98F', nv=[('bay', .5, .62, 1.3, dict(mat='nham', mieng='cuoito', tay='an', do='banhmi'))], sfx=[('CỤP!', .5, .14, 88, '#E0322B', -5)]),
  dict(boi='tia:#E0322B,#EC5A54', nv=[('bay', .5, .64, 1.35, dict(mat='soc', mieng='hela', tay='omma', them=('nhoi', 'mohoi')))], sfx=[('Á Á Á!', .5, .15, 88, '#fff', 6)]),
  dict(boi='pk2', nv=[('bay', .18, .74, .92, dict(mat='lolang', mieng='mim', tay='omma')), ('men', .5, .73, .92, dict(mat='gian', mieng='hela', tay='gio')), ('tuy', .82, .72, .92, dict(mat='gian', mieng='noi', tay='gio', lat=True))],
    noi=[(1, 'Đau khi cắn là *viêm tủy!* Khoan lấy tủy liền!', dict(o=(.36, .17), n=2)), (2, '*Khoan đã*, đừng khoan!', dict(o=(.82, .16)))]),
])
T2 = ([(1.25, [1]), (1.05, [1.05, 1], 16), (.95, [1, 1.25], 14)], [
  dict(boi='mau:#B9364B', phong=1.0, duoi=lambda o: P(f'M{o.x-9},{o.Y(.8)} Q{o.X(.5)},{o.Y(.74)} {o.x+o.w+9},{o.Y(.8)} V{o.y+o.h+9} H{o.x-9} Z', '#FF9FAA', INK, 6) + P(f'M{o.x-9},{o.Y(.12)} Q{o.X(.5)},{o.Y(.18)} {o.x+o.w+9},{o.Y(.12)} V{o.y-9} H{o.x-9} Z', '#FF9FAA', INK, 6), nv=[('rang', .22, .27, 1.0, dict(mat='gian', mieng='noi', nguoc=True)), ('rang', .22, .72, 1.0, dict(mat='xiet', mieng='meo', tram='cao', them=('mohoi',))), ('rang', .82, .24, .95, dict(mat='nham', mieng='cuoi', nguoc=True)), ('rang', .82, .79, .95, dict(mat='nham', mieng='cuoi'))],
    noi=[(0, 'Sao bữa nay mày *cao* dữ vậy? Đụng tao hoài!', dict(o=(.52, .2), n=2)), (1, 'Tại hôm qua người ta đội cho em cái *mũ*…', dict(o=(.53, .78), n=2))], nhan=[('răng 16', .07, .3), ('răng 46', .07, .72), ('miếng trám cao', .47, .5, .27, .505)]),
  dict(boi='mau:#FFE3E0', nv=[('lx', .26, .5, .95, dict(mat='xiet', mieng='hela')), ('lx', .52, .58, .95, dict(mat='chong', mieng='meo')), ('lx', .78, .52, .95, dict(mat='lolang', mieng='mim'))], nhan=[('dây chằng nha chu', .5, .92)], noi=[(0, 'Bữa nào cũng bị *giã*, chịu hết nổi!')]),
  dict(boi='pk3', nv=[('tuy', .33, .71, .95, dict(mat='thuong', mieng='noi', tay='cam', do='giaycan', gang=True))], noi=[(0, 'Cắn nhẹ nha chú… Thấy chưa, giấy in một chấm *đậm* ngay đây.')]),
  dict(boi='mau:#FFF6DF', duoi=lambda o: li('rang', o.X(.5), o.Y(.66), 1.1, 'nham', 'cuoi', None, tram='com')[0] + P(f'M{o.X(.86)},{o.Y(.12)} L{o.X(.61)},{o.Y(.32)}', K0, INK, 26) + P(f'M{o.X(.86)},{o.Y(.12)} L{o.X(.61)},{o.Y(.32)}', K0, '#C8D3E0', 17) + C(o.X(.58), o.Y(.345), 14, '#8E9BB0', INK, 5), sfx=[('RÈ RÈ…', .3, .2, 56, '#1398C7', -6)]),
  dict(boi='tia:#17B794,#35C9A8', nv=[('bay', .33, .72, .95, dict(mat='cuoi', mieng='cuoito', tay=((-92, 232), (112, 140)), do='banhmi')), ('nga', .8, .76, .8, dict(mat='cuoi', mieng='cuoito', tay='nhun'))], noi=[(0, 'Hết *ê*, giờ chỉ còn *êm*!')]),
])
def h_cao():
    s = R(0, 0, 1000, 350, 0, '#fff', K0, 0)
    for i in (0, 1):
        x = 250 + i * 500; s += R(x - 232, 14, 464, 270, 10, '#FFF3F2', INK, 5) + P(f'M{x-230},206 H{x+230} V281 H{x-230} Z', '#F7D9A6', K0, 0) + P(f'M{x-230},196 H{x+230} V212 H{x-230} Z', '#FF9FAA', K0, 0)
        for k in (-1, 1):
            X = x + k * 98; sc = .82; Y = 190
            s += G(f'translate({X},{Y}) scale({sc})', P(RANG, K0, '#FF9EAE', 24) + P(RANG, '#fff', INK, 6))
            s += G(f'translate({X},{Y}) scale({sc})', P('M-46,-90 C-34,-58 34,-58 46,-90 C30,-96 24,-88 20,-86 C6,-78 -6,-78 -20,-86 C-26,-90 -32,-94 -46,-90 Z' if i or k > 0 else 'M-46,-88 C-44,-124 44,-124 46,-88 C30,-60 -30,-60 -46,-88 Z', '#A9D4FF', INK, 5) if k < 0 else '')
            yt = 38 if i else 8
            s += '' 
        yy = 82 if i == 0 else 108
        s += P(f'M{x-190},{14} V{yy-22} Q{x-98},{yy} {x},{yy-20} Q{x+98},{yy} {x+190},{yy-22} V14 Z', '#EAF1FF', INK, 5)
        if i == 0: s += mui(x - 98, 30, 0, 44, '#E0322B', 11)
        else: s += mui(x - 98, 40, 0, 40, '#0C7A5A', 8) + mui(x + 98, 40, 0, 40, '#0C7A5A', 8)
        s += L(('Trám cao: một răng gánh hết lực', 'Đã chỉnh: lực chia đều')[i], x, 318, 25, 'middle', ('#C62F22', '#0C7A5A')[i], 800)
    s += L('hở', 456, 100, 22, 'middle', dam=800) + dan(438, 94, 352, 94) + L('răng đối', 250, 44, 21, 'middle')
    return 1000, 334, s
def h_giay():
    s = R(0, 0, 1000, 250, 0, '#fff', K0, 0); rd = random.Random(3)
    for i, (t, m) in enumerate((('Đều: nhiều chấm nhỏ', '#0C7A5A'), ('Cao: một mảng đậm, tâm trắng', '#C62F22'), ('Sang bên: vệt kéo dài', '#A66A00'))):
        x = 168 + i * 332; s += P(f'M{x-120},40 Q{x-150},110 {x-118},180 Q{x},208 {x+118},180 Q{x+150},110 {x+120},40 Q{x},14 {x-120},40 Z', '#fff', INK, 5) + P(f'M{x-92},110 Q{x-40},92 {x},112 T{x+92},108 M{x-4},40 Q{x+8},112 {x},186', K0, '#C9D3E2', 6)
        s += P(f'M{x-70},76 Q{x},54 {x+70},76 Q{x+88},112 {x+64},146 Q{x},164 {x-64},146 Q{x-88},112 {x-70},76 Z', '#CFE4FF', '#8FB6E6', 4)
        if i == 0: s += ''.join(C(x + a, b, 8, '#2B3FBF', K0, 0) for a, b in ((-94, 74), (-96, 140), (92, 76), (96, 142), (-30, 76), (34, 142), (4, 110)))
        if i == 1: s += E(x - 24, 92, 30, 22, '#2B3FBF', K0, 0) + E(x - 24, 92, 12, 8, '#fff', K0, 0) + C(x + 96, 142, 4, '#9AA6E8', K0, 0)
        if i == 2: s += P(f'M{x-20},84 q34,22 70,22', K0, '#E0322B', 15) + C(x - 94, 140, 7, '#2B3FBF', K0, 0) + C(x + 92, 76, 7, '#2B3FBF', K0, 0) + C(x - 22, 84, 8, '#2B3FBF', K0, 0)
        s += L(t, x, 236, 22.5, 'middle', m, 800)
    return 1000, 250, s
HINH = dict(cao=h_cao, giay=h_giay)
GIAI = '''
> Miếng trám nhô cao hơn mặt nhai chừng vài chục micromet là răng đó chạm trước và gánh phần lớn lực nhai. Dây chằng nha chu bị quá tải, viêm lên và đau mỗi khi cắn. Tủy có thể vẫn bình thường.
# Răng “biết” mình bị cao bằng cách nào?
Răng không gắn chết vào xương. Nó treo trong ổ răng nhờ **dây chằng nha chu**: một lớp sợi collagen chỉ dày khoảng 0,2 mm, có mạch máu và nhiều **thụ thể cơ học**[1]. Các thụ thể này rất nhạy. Người bình thường nhận ra được một vật mỏng vài chục micromet kẹp giữa hai răng, cỡ sợi tóc.
Khi có **điểm chạm sớm**, răng đó tiếp xúc trước các răng còn lại. Mỗi lần nhai, dây chằng bị ép mạnh ở cùng một chỗ.
!hinh cao | Hình 1. Trái: miếng trám cao làm răng bên cạnh bị hở. Phải: sau khi chỉnh, các răng chạm cùng lúc. | 47
# Dấu hiệu gợi ý trám cao
- Bệnh nhân nói “thấy cộm”, “răng này chạm trước”.
- Đau khi cắn hoặc khi hai hàm khít lại, uống lạnh bình thường.
- Gõ dọc hơi đau, không đau tự phát.
- Xuất hiện ngay sau khi hết thuốc tê, không giảm theo ngày.
!noi men:lolang:noi | Lúc trám xong em có hỏi rồi, chú Bảy nói “hết cộm” mà cô!
!noi tuy:lim:noi | Lúc đó chú còn tê. Môi tê, hàm tê thì cắn đâu có đúng. Vì vậy phải hẹn kiểm tra lại khớp cắn.
===
# Đau khi cắn sau trám: bốn thủ phạm
|Thủ phạm|Đau kiểu gì|Thử thế nào|Hướng xử trí|
|**Trám cao**|Chạm vào là đau, cảm giác cộm|Giấy cắn: chấm đậm trên miếng trám|Mài chỉnh điểm chạm|
|**Bong đáy** do co hoặc dán kém|Nhói khi nhai trúng một điểm, nhả là hết|Ấn lên giữa miếng trám thì nhói, khớp đã đúng|Tháo ra, dán lại|
|**Nứt răng**|Nhói khi cắn hoặc khi nhả, kèm ê lạnh|Cắn từng múi, nhuộm màu, chiếu sáng xuyên|Cố định, bọc múi hoặc mão|
|**Viêm quanh chóp**|Đau cả khi gõ nhẹ, đau âm ỉ|Thử tủy, phim quanh chóp|Điều trị theo tình trạng tủy|
Thứ tự nghĩ tới: **khớp cắn trước**, vì dễ kiểm tra nhất và chỉnh ít xâm lấn nhất. Rồi mới tới vật liệu, vết nứt và tủy.
# Đọc giấy cắn
!hinh giay | Hình 2. Ba kiểu dấu trên mặt nhai răng 36 đã trám. Mảng có tâm trắng là nơi chạm mạnh. | 36
Dấu **to** chưa chắc là dấu **mạnh**. Giấy dày hoặc răng ướt làm dấu loang ra. Dấu đậm có tâm trắng, trùng với chỗ bệnh nhân thấy cộm, đáng tin hơn.
# Bỏ mặc thì sao?
- Dây chằng tiếp tục viêm, răng lung lay nhẹ, bệnh nhân né nhai một bên.
- Lực dồn vào một điểm làm mẻ miếng trám hoặc nứt múi răng.
- Phim có thể thấy khoảng dây chằng rộng hơn, dễ nhầm với bệnh lý tủy.
# Chỉnh xong bao lâu thì hết đau?
Dây chằng cần vài ngày để dịu viêm. Đau giảm dần là đúng hướng. Sau 1–2 tuần vẫn đau như cũ thì quay lại bảng trên, tìm thủ phạm khác.
===
!vd Ca ngắn: Nam 52 tuổi, trám xoang II răng 36 ba ngày trước. Uống lạnh bình thường, không đau tự phát, nhưng cắn vào là đau và phải nhai bên kia. Gõ dọc đau nhẹ. Phim không thấy bất thường. // **Phân tích:** tủy đáp ứng bình thường, đau chỉ khi có lực. Giấy cắn in một chấm đậm tâm trắng trên miếng trám, răng 35 không có dấu. Đây là trám cao. // **Xử trí:** mài chỉnh điểm chạm, kiểm tra cả khi đưa hàm sang bên, hẹn 1 tuần. Chưa có lý do lấy tủy.
# Chỉnh khớp trong 6 bước
1) Lau khô mặt nhai cả hai hàm. Răng ướt thì giấy không in.
2) Hỏi và xem các răng **bên cạnh** có chạm đều không.
3) Giấy mỏng, cắn khít nhiều lần: in các điểm chạm chính.
4) Đổi giấy màu khác, đưa hàm sang phải, sang trái, ra trước.
5) Mài điểm đậm **trên miếng trám**, mỗi lần một ít, bằng mũi hạt mịn. Không mài răng đối diện để chữa cho miếng trám cao.
6) Đánh bóng, dặn bệnh nhân gọi lại nếu còn cộm khi hết tê.
# Hiểu lầm hay gặp
!sai Nhai vài bữa nó mòn xuống là vừa. => Composite và sứ mòn rất chậm. Trong lúc chờ, dây chằng tiếp tục bị quá tải, răng có thể nứt.
!sai Đau khi cắn là phải lấy tủy. => Thử lạnh bình thường, không đau tự phát thì kiểm tra khớp cắn trước.
!nn Uống được mà cắn đau: nghĩ khớp cắn trước. // Dây chằng nha chu báo đau, không phải tủy. // Tin dấu đậm tâm trắng, đừng chỉ nhìn dấu to. // Còn tê thì cắn chưa đúng: hẹn kiểm tra lại.
'''
