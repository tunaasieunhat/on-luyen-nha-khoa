from ic import *
SO, MAU = 6, '#5F6B7E'
HOI = ['Thiếu xương có cắm', '*implant* được không?']
TUA = 'Nhà không có móng'
def _song(cx, yb, a, h, k):   # mặt cắt ngang sống hàm: a nửa bề ngang gốc, h cao; k mức tiêu 0..1 (phía ngoài bên trái)
    L_ = a * (1 - .95 * k); H_ = h * (1 - .34 * k); return f'M{cx-a*1.25:.0f},{yb} C{cx-a*1.2:.0f},{yb-h*.35:.0f} {cx-L_:.0f},{yb-H_*.6:.0f} {cx-L_*.86:.0f},{yb-H_*.88:.0f} C{cx-L_*.7:.0f},{yb-H_*1.04:.0f} {cx+a*.62:.0f},{yb-H_*1.06:.0f} {cx+a*.82:.0f},{yb-H_*.9:.0f} C{cx+a*1.02:.0f},{yb-H_*.6:.0f} {cx+a*1.16:.0f},{yb-h*.3:.0f} {cx+a*1.2:.0f},{yb} Z'
def h_song():
    s = nen(372); yb = 330
    for i, (t, u, k) in enumerate((('Ngày nhổ răng', 'ổ răng còn đủ vách', 0), ('Sáu tháng', 'mất ngang nhiều hơn mất cao', .55), ('Nhiều năm', 'sống hàm mỏng và thấp', 1))):
        x = 12 + i * 328; w = 320; cx = x + 160; nd = P(_song(cx, yb, 96, 236, k).replace(f'M{cx-96*1.25:.0f},{yb}', f'M{cx-96*1.25:.0f},{yb}'), NUOU, INK, 5) + G(f'translate({cx},{yb+20}) scale(.8,.92) translate({-cx},{-yb-20})', P(_song(cx, yb + 24, 96, 236, k), XUONG, '#B8955A', 5))
        if k: nd += P(_song(cx, yb, 96, 236, 0), K0, '#8E9BB0', 4, 'stroke-dasharray="12 10"')
        else: nd += P(f'M{cx-46},{yb-222} C{cx-42},{yb-120} {cx-16},{yb-60} {cx},{yb-56} C{cx+16},{yb-60} {cx+42},{yb-120} {cx+46},{yb-222} C{cx+20},{yb-232} {cx-20},{yb-232} {cx-46},{yb-222} Z', '#C8615F', INK, 4)
        s += o4(x, 14, w, 288, nd) + L(t, cx, 338, 26, 'middle', dam=800) + L(u, cx, 364, 20, 'middle', dam=500) + L('phía má', x + 14, 42, 19, dam=700) + L('phía lưỡi', x + w - 14, 42, 19, 'end', dam=700)
        if not k: s += nh('ổ răng', cx, 176, 86, 20)
        if k == .55: s += mui(cx - 108, 150, 40, 0, D0, 8)
        if k == 1: s += mui(cx - 112, 170, 56, 0, D0, 8) + mui(cx + 10, 84, 0, 46, D0, 8)
    return 1000, 372, s
def h_xoang():
    s = nen(330)
    for i, t in enumerate(('1. Xương còn 4 mm', '2. Đẩy màng xoang lên, ghép', '3. Xương mới đủ dày, cắm')):
        x = 12 + i * 328; w = 320; cx = x + 160; ys, yd, yn = 150, 186, 214
        nd = R(x - 5, 0, w + 10, 400, 0, '#CDE6F1', K0, 0) + P(f'M{x-6},{96} C{x+20},{146} {x+70},{ys} {cx},{ys} C{x+250},{ys} {x+300},{146} {x+w+6},{96} V{yd} H{x-6} Z', XUONG, '#B8955A', 5)
        if i: nd += P(f'M{x+66},{ys-2} C{x+74},{74} {x+110},{58} {cx},{58} C{x+210},{58} {x+246},{74} {x+254},{ys-2} V{ys+6} H{x+66} Z', '#F6EBCB' if i == 1 else XUONG, K0, 0) + P(f'M{x+58},{ys-4} C{x+74},{74} {x+110},{58} {cx},{58} C{x+210},{58} {x+246},{74} {x+262},{ys-4}', K0, '#C98C86', 6)
        if i == 1: r = random.Random(3); nd += ''.join(R(x + 92 + r.random() * 128, 78 + r.random() * 58, 15, 11, 3, '#E8D29A', '#B8955A', 2.4) for _ in range(18))
        nd += P(f'M{x-6},{yd} H{x+w+6} V{yn+10} C{x+220},{yn+18} {x+100},{yn+2} {x-6},{yn+10} Z', NUOU, INK, 5) + R(x - 5, yn + 14, w + 10, 90, 0, '#F8E9E3', K0, 0)
        for z in (x + 46, x + w - 46): nd += rtrenv(z, yn + 6, .46)
        if i == 2: nd += G(f'translate(0,{yd+2}) scale(1,-1)', fix(cx, 0, 108, 17, 4)) + G(f'translate(0,{yd}) scale(1,-1)', tru(cx, 0, 17, 1, 4)) + P(f'M{cx-12},{yd+2} L{cx-15},{yn+14} H{cx+15} L{cx+12},{yd+2} Z', '#D5DCE5', INK, 4) + G(f'translate(0,{yn+8}) scale(1,-1)', mao_(cx, 0, 38, 50, 4, SU))
        s += o4(x, 14, w, 268, nd) + L(t, cx, 314, 22.5, 'middle', dam=800)
        if i == 0: s += L('xoang hàm', cx, 74, 23, 'middle', dam=800) + P(f'M{cx-36},{ys+3} h20 M{cx-36},{yd-3} h20 M{cx-26},{ys+3} V{yd-3}', K0, D0, 5) + nh('4 mm', cx + 24, ys + 27, 60, 19)
        if i == 1: s += dan(x + 262, 40, x + 214, 66) + L('màng xoang', x + 188, 38, 20, dam=800)
    return 1000, 330, s
HINH = dict(song=h_song, xoang=h_xoang)
GIAI = '''
> Phần lớn là được. Thiếu xương thì có bốn hướng: **ghép thêm xương**, **nâng xoang hàm**, dùng **implant ngắn**, hoặc chọn **cầu răng, hàm tháo lắp**. Điều đáng nhớ là xương tiêu nhanh nhất ngay **3–6 tháng đầu** sau khi nhổ răng.
# Xương đi đâu mất?
Xương ổ răng hình thành cùng với răng và sống nhờ răng. Nhổ răng rồi thì dây chằng mất, không còn lực kéo vào vách ổ. **Hủy cốt bào** dọn dần phần xương không còn việc làm.
Vách phía **môi, má** mỏng nhất nên mất trước. Vì vậy sống hàm vừa thấp xuống vừa **lùi vào trong**.
!hinh song | Hình 1. Cắt ngang sống hàm dưới. Nét đứt là hình dạng lúc mới nhổ răng. | 53
!so 29–63% | bề ngang mất đi sau sáu tháng[1] || 11–22% | chiều cao mất đi sau sáu tháng[1]
Tính ra số đo thì trung bình mất khoảng **3,8 mm bề ngang** và **1,2–1,7 mm chiều cao**[1,2]. Đây là trung bình, mỗi người mỗi khác.
!nn Mất răng thì xương ổ tiêu, vách ngoài tiêu trước. // Mất bề ngang nhiều hơn mất chiều cao. // Nhanh nhất là 3–6 tháng đầu.
===
# Hàm trên phía sau còn thêm chuyện xoang hàm
**Xoang hàm** (maxillary sinus) là hốc chứa khí nằm ngay trên chân răng cối trên. Mất răng lâu, xương tiêu từ dưới lên, còn sàn xoang có thể hạ xuống. Hai phía cùng mỏng đi.
!hinh xoang | Hình 2. Nâng xoang hàm ở chỗ mất răng 26. | 47
Màng xoang được tách nhẹ khỏi xương rồi đẩy lên. Khoảng trống bên dưới được lót **vật liệu ghép**. Tạo cốt bào bò vào đó và đắp xương mới, giống thợ xây leo giàn giáo.
|Cách|Hợp khi|Cái giá|
|**Ghép xương có màng che** (GBR)|Thiếu bề ngang|Thêm phẫu thuật, chờ thêm vài tháng|
|**Nâng xoang**|Hàm trên sau, xương quá thấp|Có thể rách màng, viêm xoang|
|**Implant ngắn** (dưới 8 mm)|Xương còn đủ cho implant ngắn|Ít chỗ bám, cần chọn ca kỹ|
|**Cầu răng, tháo lắp**|Không muốn phẫu thuật thêm|Xem câu hỏi 3 và 9|
Theo dõi 5 năm, implant ngắn và implant dài có nâng xoang có tỷ lệ hỏng **tương tự nhau**[4]. Một tổng quan khác thấy nhóm nâng xoang nhỉnh hơn, nhưng khác biệt chưa đủ chắc[5].
# Ghép xương ngay lúc nhổ răng thì sao?
Cách này gọi là **bảo tồn sống hàm** (alveolar ridge preservation). Cochrane 2021 thấy nó giúp bớt mất khoảng 1,2 mm bề ngang, nhưng chứng cứ **rất yếu**, và chưa rõ có giúp khỏi ghép xương lúc cắm implant không[3].
===
!vd Ca ngắn: Cô Tư, 45 tuổi, mất răng 26 mười hai năm. CBCT: xương dưới xoang còn cao 4 mm, rộng 8 mm. Màng xoang mỏng, không viêm. Răng 25, 27 đã trám nhỏ. // **Hướng 1:** nâng xoang có ghép, chờ xương lành rồi cắm. Tổng thời gian có thể gần một năm. // **Hướng 2:** cầu răng 25–27, phải mài hai răng. // **Hướng 3:** chưa làm gì, theo dõi răng đối diện. // Cô Tư nghe tới “xoang” thì sợ, xin về suy nghĩ. Chuyện sau đó nằm ở **ca khó đoán số 1**.
# Đo gì trên phim CBCT?
1) **Bề ngang** sống hàm. Implant rộng 4 mm thì xương nên rộng khoảng 6–7 mm, để mỗi bên còn ít nhất 1 mm.
2) **Chiều cao** tới sàn xoang hoặc tới ống thần kinh răng dưới.
3) **Độ đặc** của xương. Hàm trên phía sau thường xốp nhất.
4) **Xoang hàm**: màng dày, dịch, polyp thì gửi tai mũi họng khám trước.
# Dặn sau khi nâng xoang
- Hai tuần đầu **không hỉ mũi mạnh**, hắt hơi thì há miệng, không lặn, không hút thuốc.
- Đi khám liền nếu nghẹt mũi một bên, mũi chảy **mủ hoặc máu**, có hạt vật liệu rớt ra.
# Hiểu lầm hay gặp
!sai Xương ghép là xương của người chết. => Có nhiều nguồn: xương của chính mình, người hiến đã xử lý, xương bò, vật liệu tổng hợp. Người bệnh có quyền hỏi nguồn gốc và chọn.
!sai Bị ghép xương là do bác sĩ vẽ thêm việc. => Hỏi bác sĩ cho coi số đo trên phim. Xương rộng, cao đủ thì không cần ghép.
!noi tu:lolang:noi | Để tui về nghĩ đã. Nghe nói đầu hẻm có ông làm lẹ lắm…
'''
