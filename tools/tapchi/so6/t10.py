from ts import *
SO, MAU = 10, TIM
HOI = ['Tháo niềng rồi, sao', 'răng *chạy về*?']
TUA = 'Răng nhớ nhà'
def h_soi():
    s = nen(390); W_ = 480; ym, yx = 118, 172
    for i, (t, p) in enumerate((('Vừa xoay răng xong', 'sợi trên mào xương bị kéo xéo'), ('Được giữ yên đủ lâu', 'sợi sắp xếp lại theo chỗ mới'))):
        x = 14 + i * 492; c = x + W_ / 2; nd = P(f'M{x-6},{ym+16} ' + ' '.join(f'Q{k:.0f},{ym-26} {k+76:.0f},{ym+16}' for k in (c - 152 + 0, c, c + 152)) .replace(f'{c-152+76:.0f}', f'{c-76:.0f}') + f' L{x+W_+6},{ym+16} V330 H{x-6} Z', NUOU, INK, 5) + P(f'M{x-6},{yx+8} C{c-120},{yx-8} {c-100},{yx-4} {c-76},{yx} C{c-40},{yx+8} {c+40},{yx-8} {c+76},{yx} C{c+100},{yx+4} {c+130},{yx-6} {x+W_+6},{yx+6} V330 H{x-6} Z', '#F1DFB2', '#B8955A', 5)
        for k in (-152, 0, 152): nd += chop(c + k, 30, 262, 44, tl=.36)
        for a in (c - 76, c + 76):
            for j in range(4):
                y = ym + 14 + j * 11; nd += P((f'M{a-40},{y+(12 if a < c else -12)} C{a-14},{y+10} {a+14},{y-10} {a+40},{y-(12 if a < c else -12)}' if i == 0 else f'M{a-42},{y} Q{a},{y+3} {a+42},{y}'), K0, '#C23B52' if i == 0 else '#A8605A', 6 if i == 0 else 4.5)
        if i == 0: nd += P(f'M{c-26},80 C{c-14},56 {c+14},56 {c+26},76 m-2,-15 l3,16 l-16,0', K0, D0, 7) + nh('căng', c + 152, 268, 80, 22) + dan(c + 140, 254, c + 84, 150)
        else: nd += nh('hết căng', c + 152, 268, 110, 22) + dan(c + 140, 254, c + 84, 150)
        s += o4(x, 12, W_, 304, nd) + L(t, c, 350, 26, 'middle', dam=800) + L(p, c, 380, 21, 'middle', dam=600)
    return 1000, 390, s
def h_lau():
    s = nen(240); x0, x1 = 330, 960; X = lambda t: x0 + (x1 - x0) * t / 12
    for m in range(0, 13, 2): s += P(f'M{X(m):.0f},20 V178', K0, '#D8CFBF', 3) + L(str(m), X(m), 204, 21, 'middle', dam=600)
    for i, (t, a, b, m) in enumerate((('Dây chằng quanh chân răng', 3, 4, '#8CC6AE'), ('Sợi keo ở nướu', 4, 6, '#F2C48C'), ('Sợi đàn hồi trên mào xương', 7, 12, '#E7998C'))): y = 30 + i * 50; s += L(t, 314, y + 26, 22, 'end', dam=800) + R(X(0), y, X(a) - X(0), 36, 8, m, INK, 4) + R(X(a), y, X(b) - X(a), 36, 8, m, INK, 4, 'fill-opacity=".4"')
    return 1000, 240, s + L('tháng sau khi tháo niềng', (x0 + x1) / 2, 230, 21, 'middle', dam=700)
def h_ham():
    s = nen(355)
    for i, (t, p) in enumerate((('Khay trong', 'ôm hết mặt răng, tháo được'), ('Hàm Hawley', 'nền nhựa và cung kim loại'), ('Dây dán mặt trong', 'cố định, không ai thấy'))):
        c = 176 + i * 324; z = 4.4; g, ra = cung(c, 240, z, so=False); s += vomcung(c, 240, z * .93)
        if i == 1: s += P(f'M{c-78},270 C{c-88},190 {c-66},110 {c-34},92 C{c-10},84 {c+10},84 {c+34},92 C{c+66},110 {c+88},190 {c+78},270 C{c+60},276 {c+50},262 {c+44},240 C{c+34},200 {c-34},200 {c-44},240 C{c-50},262 {c-60},276 {c-78},270 Z', '#8FCBB4', INK, 5)
        s += g
        if i == 0: s += P(f'M{c-26*z-26},{252+20} C{c-26*z-34},{150} {c-26*z+16},{34} {c},{30} C{c+26*z-16},{34} {c+26*z+34},{150} {c+26*z+26},{272} L{c+26*z-26},{272} C{c+26*z-22},{180} {c+48},{84} {c},{82} C{c-48},{84} {c-26*z+22},{180} {c-26*z+26},{272} Z', '#BFE3F2', '#4E93B5', 5, 'fill-opacity=".6"')
        elif i == 1: s += P(f'M{c-78},176 C{c-108},160 {c-104},116 {c-84},92 C{c-50},34 {c+50},34 {c+84},92 C{c+104},116 {c+108},160 {c+78},176', K0, INK, 11) + P(f'M{c-78},176 C{c-108},160 {c-104},116 {c-84},92 C{c-50},34 {c+50},34 {c+84},92 C{c+104},116 {c+108},160 {c+78},176', K0, '#C6D0DB', 6)
        else:
            q = [ra[k] for k in ('13', '12', '11', '21', '22', '23')]; q = [(a + (c - a) * .13, b + (240 - b) * .1) for a, b in q]; s += P(tr2(q), K0, INK, 11) + P(tr2(q), K0, '#C6D0DB', 6) + ''.join(C(a, b, 7, '#FFF1C9', INK, 3) for a, b in q)
        s += L(t, c, 306, 26, 'middle', dam=800) + L(p, c, 338, 21, 'middle', dam=600)
    return 1000, 355, s
HINH = dict(soi=h_soi, lau=h_lau, ham=h_ham)
GIAI = '''
> Tháo mắc cài chỉ là hết phần **kéo**, chưa hết phần **giữ**. Sợi nướu còn căng, xương quanh răng chưa đặc, lưỡi và môi vẫn đẩy. Không giữ thì răng lệch lại, gọi là **tái phát** (relapse). Vì vậy phải đeo **hàm duy trì**, lúc đầu gần như cả ngày, sau đó mỗi tối, lâu dài.
# Cái gì kéo răng về?
!hinh soi | Hình 1. Răng giữa vừa được xoay. Các sợi nối răng với răng trên mào xương bị kéo căng. | 56
!hinh lau | Hình 2. Mô quanh răng cần bao lâu để ổn định (số gần đúng, theo sách[1] và hướng dẫn[2]). | 34
1) **Sợi trên mào xương** (supracrestal fibres) đàn hồi như dây thun, ổn định chậm nhất. Răng **từng xoay** dễ quay về vì vậy.
2) **Lưỡi, môi, thói quen** đẩy lưỡi còn đó thì răng còn bị đẩy.
3) **Tuổi tác**: cung răng dưới hẹp dần theo năm tháng, **kể cả người chưa từng niềng**.
===
# Ba loại hàm duy trì
!hinh ham | Hình 3. Hàm trên nhìn từ mặt nhai. | 51
|Loại|Được|Mất|
|**Khay trong**|Đẹp, gọn, dễ làm|Mòn, nứt, phải thay. Uống ngọt là sâu|
|**Hawley**|Bền, chỉnh được chút ít, răng sau cắn khít tự nhiên|Lộ dây, nói đớt lúc đầu|
|**Dây dán**|Khỏi nhớ đeo|Khó luồn chỉ, bong một chỗ mà không hay|
Tổng quan Cochrane 2023 gom **47 nghiên cứu, 4.377 người**: chưa kết luận chắc được loại nào giữ tốt nhất[3]. Vậy chọn loại mà người đó **chịu đeo và chải được**.
# Không giữ thì sao?
!so Chỉ 10% | răng cửa dưới còn đều ở mức chấp nhận được, 20 năm sau khi ngừng duy trì (31 ca nhổ răng)[4] || 88% | còn chấp nhận được sau hơn 10 năm, trong nhóm 42 người; còn dây dán thì giữ tốt hơn[5]
Hai nghiên cứu khác nhóm người nên **không so thẳng với nhau được**. Nhưng cả hai cùng nói một ý: giữ thì còn, bỏ thì dễ mất.
!noi be:to:noi | Vậy ban đêm răng dì Ngà trốn đi chơi, hàm duy trì đứng canh cổng!
===
# Lịch đeo thường dặn
1) **Vài tháng đầu**: gần như cả ngày, tháo ra lúc ăn và chải.
2) **Sau đó**: mỗi tối. Lịch chỉnh theo từng ca.
3) **Lâu dài**: vài tối một tuần hoặc mỗi tối, chừng nào còn muốn răng đều.
Mỗi năm mang hàm đi khám một lần. Hàm nứt, lỏng thì **làm lại liền**, đừng chờ.
# Quên đeo thì làm sao?
- Đeo vô thấy **chật mà vẫn xuống hết**: đeo lại cả ngày trong vài ngày, rồi quay về lịch cũ.
- **Không xuống hết**, hở ở rìa: đừng cắn ép cho lọt. Đi khám trong tuần để làm hàm mới hoặc chỉnh lại.
- Dây dán **bong một đầu**: răng đó có thể tự chạy hay tự xoay. Đi dán lại sớm.
!vd Ca ngắn: Nam 26 tuổi, tháo niềng ba năm, có dây dán mặt trong hàm dưới. Răng 33 đang xoay ra ngoài, nướu tụt. Anh nói “dây còn nguyên mà”. // **Phải coi từng điểm dán:** dây bong hoặc bị cong thì trở thành **khí cụ có lực**, đẩy răng đi sai. // **Xử trí:** lấy dây ra, làm khay tạm để giữ, chuyển chỉnh nha đánh giá.
!sai Đeo đủ một năm là răng yên luôn. => Sau một năm răng **bớt** đòi về, không phải hết.
!sai Răng chạy lại là do răng khôn đẩy. => Bằng chứng không ủng hộ. Số 3 đã nói kỹ chuyện này.
!nn Kéo xong mới được nửa đường, nửa còn lại là giữ. // Răng từng xoay, từng thưa kẽ: dễ chạy về nhất. // Chật thì đeo lại ngay, không vừa thì đi khám.
!noi nga:lim:noi | Từ nay hàm duy trì ngủ chung giường với em luôn.
'''
