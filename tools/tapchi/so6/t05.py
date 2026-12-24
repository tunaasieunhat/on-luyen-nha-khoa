from ts import *
SO, MAU = 5, '#3B4392'
HOI = ['Nhổ răng khỏe để', 'niềng, *có uổng* không?']
TUA = 'Băng ghế bảy người ngồi'
def h_cho():
    s = nen(400); T_ = (('Trước', 'thiếu chỗ, răng nanh bị đẩy ra'), ('Nhổ 14 và 24', 'mỗi bên trống khoảng 7 mm'), ('Sau khi kéo', 'đủ chỗ, khép hết khoảng'))
    for i, (t, p) in enumerate(T_):
        c = 176 + i * 324; z = 4.7
        if i == 0: g, _ = cung(c, 250, z, lech={'13': (22, 6, 12), '23': (24, -4, -10), '12': (-12, 0, -20), '22': (-13, 4, 18), '11': (4, 0, 8)}, co=.9, mau={'13': '#FFF1C9', '23': '#FFF1C9'})
        elif i == 1: g, _ = cung(c, 250, z, bo=('14', '24'), mo=('14', '24'), lech={'12': (-10, 0, -16), '22': (-10, 4, 14), '13': (12, 0, 8), '23': (12, 0, -8)}, co=.92, mau={'13': '#FFF1C9', '23': '#FFF1C9'})
        else: g, _ = cung(c, 250, z, bo=('14', '24'), co=1.0, mau={'13': '#FFF1C9', '23': '#FFF1C9'}, a=26 * z * .98, b=43 * z * .93)
        s += vomcung(c, 250, z * .9) + g + L(t, c, 344, 26, 'middle', dam=800) + L(p, c, 376, 21, 'middle', dam=600)
    return 1000, 400, s
def h_mat():
    s = nen(400); W_ = 480
    def matngang(x, lui, mau='#F2C9A6', net=INK, day=0):
        a, b = lui; d = f'M{x+96},14 C{x+102},44 {x+118},54 {x+112},74 C{x+116},104 {x+150},122 {x+172},150 C{x+176},164 {x+160},172 {x+134},176 C{x+126},186 {x+130},194 {x+134-a*.5:.0f},200 C{x+156-a:.0f},204 {x+164-a:.0f},218 {x+154-a:.0f},228 C{x+144-a:.0f},234 {x+134-a:.0f},236 {x+126-a:.0f},238 C{x+140-b:.0f},240 {x+156-b:.0f},246 {x+152-b:.0f},260 C{x+144-b:.0f},274 {x+124},276 {x+120},290 C{x+122},304 {x+134},312 {x+128},330 C{x+118},348 {x+80},350 {x+40},346'
        return d
    for i, (t, l) in enumerate((('Trước khi niềng', (0, 0)), ('Sau khi nhổ và kéo lui', (9, 12)))):
        x = 14 + i * 492; k = x + 40; d = matngang(k, l); nd = P(d + f' V420 H{x-10} V0 H{k+96} Z', '#F0C7A3', K0, 0) + P(d, K0, INK, 6)
        a, b = l; nd += P(f'M{k+128-a:.0f},202 C{k+156-a:.0f},204 {k+164-a:.0f},218 {k+154-a:.0f},228 C{k+144-a:.0f},234 {k+134-a:.0f},236 {k+124-a:.0f},238 C{k+140-b:.0f},240 {k+156-b:.0f},246 {k+152-b:.0f},260 C{k+144-b:.0f},272 {k+128-b:.0f},274 {k+122-b:.0f},274 C{k+112-b:.0f},262 {k+104-b:.0f},250 {k+112-a:.0f},238 C{k+110-a:.0f},222 {k+116-a:.0f},210 {k+128-a:.0f},202 Z', '#E0908A', INK, 4.5) + P(f'M{k+112-a:.0f},238 H{k+128-a:.0f}', K0, INK, 4) + E(k + 62, 96, 9, 12, INK, K0, 0) + P(f'M{k+40},74 q22,-14 44,0', K0, INK, 6)
        if i: nd += P(f'M{k+134},200 C{k+156},204 {k+164},218 {k+154},228 C{k+144},234 {k+134},236 {k+126},238 C{k+140},240 {k+156},246 {k+152},260 C{k+144},274 {k+124},276 {k+120},290', K0, D0, 5, 'stroke-dasharray="9 7"')
        nd += P(f'M{k+181},128 L{k+124},356', K0, X0, 5, 'stroke-dasharray="14 7"') + (L('đường thẩm mỹ', x + 262, 60, 24, 'start', dam=800) + L('(E-line): nối đỉnh', x + 262, 90, 22, 'start', dam=600) + L('mũi với cằm', x + 262, 118, 22, 'start', dam=600) + dan(x + 256, 108, k + 176, 146) + L('môi nằm trước', x + 262, 226, 23, 'start', dam=700) + L('đường này', x + 262, 254, 23, 'start', dam=700) if not i else L('môi trên lùi', x + 252, 192, 23, 'start', dam=700) + L('khoảng 2–3 mm', x + 252, 220, 23, 'start', dam=800) + L('môi dưới lùi', x + 252, 264, 23, 'start', dam=700) + L('khoảng 2–4,5 mm', x + 252, 292, 23, 'start', dam=800))
        s += o4(x, 12, W_, 336, nd, '#E6EEF2') + L(t, x + W_ / 2, 384, 26, 'middle', dam=800)
    return 1000, 400, s
HINH = dict(cho=h_cho, mat=h_mat)
GIAI = '''
> Không uổng, **nếu đo đạc cho thấy thiếu chỗ nhiều hoặc môi chìa**. Hàm giống băng ghế: ghế ngắn, người đông, ai cũng ngồi thẳng thì phải bớt người hoặc làm ghế dài ra. Có nhiều cách lấy chỗ. Nhổ răng là **một** cách, không phải cách mặc định.
# Nhổ răng thì được gì?
!hinh cho | Hình 1. Cung răng trên nhìn từ mặt nhai. Răng nanh tô vàng. | 57
Răng hay được chọn là **răng cối nhỏ** (premolar). Có ba lý do: nó nằm **giữa** nhóm răng trước và răng cối lớn nên lấy chỗ cho cả hai phía, hai răng kế nó khép lại tiếp xúc tốt, và sức nhai chính nằm ở **răng cối lớn**.
- Ở hàm trên thường là răng **14 và 24**, hàm dưới là **34 và 44**. Có ca chỉ nhổ hai răng ở một hàm.
- Răng sâu lớn hay chết tủy thì ưu tiên nhổ **răng đó**, giữ răng lành.
- **Răng nanh** được giữ lại: chân dài, nằm ở góc cung răng, dẫn hướng khi đưa hàm sang bên.
!noi bay:lolang:noi | Vậy răng tui bể, đem đi niềng cho khép lại được không?
!noi tuy:thuong:noi | Có khi được đó chú. Mà phải coi xương, răng khôn và khớp cắn đã.
===
# Thiếu bao nhiêu chỗ thì mới tính nhổ?
|Thiếu chỗ ở một hàm|Hướng thường nghĩ tới|
|**Dưới 4 mm**|Hiếm khi cần nhổ[1]|
|**5–9 mm**|Ở ranh giới, tùy môi, xương, nha chu và khớp cắn[1]|
|**Từ 10 mm**|Thường phải nhổ[1]|
# Các cách lấy chỗ khác
|Cách|Lấy được từ đâu|Giới hạn|
|**Mài kẽ** (interproximal reduction)|Mài mỏng men ở mặt bên|Mỗi kẽ chỉ vài phần mười mm|
|**Nong hàm**|Mở rộng cung răng|Tốt nhất khi khớp giữa khẩu cái **chưa liền**|
|**Dời răng sau về sau**|Dùng khay hoặc vít nhỏ|Cần đủ xương phía sau, hay phải nhổ răng khôn|
|**Đẩy răng trước ra**|Làm cung răng dài thêm|Môi chìa thêm, nướu mỏng dễ tụt|
# Nhổ xong mặt có hóp không?
!hinh mat | Hình 2. Nét đứt đỏ: môi lúc đầu. Nét đứt xanh: đường thẩm mỹ nối đỉnh mũi với cằm. | 57
Sau khi nhổ bốn răng cối nhỏ, môi trên lùi khoảng **2–3,2 mm**, môi dưới **2–4,5 mm**[2]. So với không nhổ, môi dưới lùi thêm khoảng 2 mm, góc mũi – môi mở thêm khoảng 4 độ[3].
===
# Vậy ai hợp, ai phải cân nhắc?
- **Hợp**: hai môi chìa, khép môi phải gồng cằm, răng chen nhiều.
- **Cân nhắc kỹ**: môi đã mỏng, mặt nhìn nghiêng phẳng, góc mũi – môi đã mở.
- Chuyện “hóp má, già trước tuổi” do nhổ răng cối nhỏ thì **chưa có bằng chứng chắc**. Mặt còn thay đổi theo tuổi và cân nặng.
# Trước khi gật đầu nhổ răng, hỏi bốn câu
1) Em thiếu **bao nhiêu mm** chỗ? Đo ở đâu?
2) Nếu **không nhổ** thì kết quả khác ra sao?
3) Môi em sẽ đổi thế nào? Có **phim sọ nghiêng** để coi không?
4) Khoảng trống khép trong bao lâu, giữ **neo chặn** bằng gì?
!vd Ca ngắn: Nữ 23 tuổi, răng chen nhẹ, thiếu 3 mm, môi mỏng, mặt nghiêng phẳng. Có nơi báo nhổ bốn răng cối nhỏ. // **Nghĩ lại:** thiếu ít, môi không chìa. Nhổ sẽ dư chỗ và kéo môi lùi thêm. // **Hướng khác:** mài kẽ, dời răng sau. Xin **ý kiến thứ hai** là chuyện bình thường.
!sai Niềng không nhổ răng mới là bác sĩ giỏi. => Giỏi là chọn **đúng ca**. Thiếu 10 mm mà cố giữ thì răng bị đẩy ra khỏi xương.
!sai Nhổ răng rồi mà không niềng tiếp cũng được. => Bỏ đó thì răng kế **đổ vào** lung tung. Nhổ rồi là phải theo tới cùng.
!nn Đo thiếu chỗ và nhìn môi rồi mới quyết. // Dưới 4 mm: hiếm khi nhổ. Từ 10 mm: thường phải nhổ. // Môi lùi vài mm: tốt cho môi chìa, dở cho môi mỏng.
!noi nga:to:niengnoi | Em hỏi đủ bốn câu, cô trả lời đủ bốn câu. Vậy em chịu!
'''
