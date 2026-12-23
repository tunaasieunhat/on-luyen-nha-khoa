from nc import *
SO, MAU = 2, BACHA
HOI = ['Chảy máu rồi,', 'có *chải tiếp* không?']
TUA = 'Ba ngày không chải'
def h_tn():
    s = nen(300); X = lambda d: 120 + d * 28.5; Y = lambda v: 232 - v * 178
    s += R(X(0), 34, X(18) - X(0), 198, 0, '#F9DEDA', K0, 0) + R(X(18), 34, X(29) - X(18), 198, 0, '#DDF0E8', K0, 0) + L('ngưng chải', X(9), 62, 23, 'middle', dam=800, f='#B14A3C') + L('chải lại', X(23.6), 62, 23, 'middle', dam=800, f='#2F7A61')
    s += P(f'M{X(0)},{Y(1.1)} V{Y(0)} H{X(29.4)}', K0, INK, 5) + ''.join(P(f'M{X(d):.0f},{Y(0)} v9', K0, INK, 4) + L(f'ngày {d}' if d else 'bắt đầu', X(d), 264, 20, 'middle', dam=600) for d in (0, 7, 14, 21, 28)) + L('nhiều', 108, 58, 20, 'end', dam=600) + L('ít', 108, 230, 20, 'end', dam=600)
    def cong(pt, m):
        d = f'M{X(pt[0][0]):.0f},{Y(pt[0][1]):.0f}'
        for (a, b), (c, e_) in zip(pt, pt[1:]): h = (X(c) - X(a)) * .45; d += f' C{X(a)+h:.0f},{Y(b):.0f} {X(c)-h:.0f},{Y(e_):.0f} {X(c):.0f},{Y(e_):.0f}'
        return P(d, K0, INK, 13) + P(d, K0, m, 8)
    return 1000, 300, s + cong([(0, .06), (6, .62), (18, .86), (20.5, .12), (29, .05)], '#E0B34A') + cong([(0, .04), (7, .12), (18, .7), (26, .1), (29, .05)], '#D9574E') + L('Mảng bám', X(5.3), Y(.74), 23, 'middle', f='#9A6B00', dam=800) + L('Viêm nướu', X(13.2), Y(.22), 23, f='#B14A3C', dam=800) + L('Sơ đồ minh họa hướng thay đổi, không phải số đo', 960, 292, 18, 'end', dam=500)
def chai(x, y, q, s=1):   # đầu bàn chải, lông hướng về trái
    return G(f'translate({x},{y}) rotate({q}) scale({s})', ''.join(P(f'M8,{-34+i*11.4:.0f} L-46,{-34+i*11.4:.0f}', K0, INK, 9) + P(f'M8,{-34+i*11.4:.0f} L-44,{-34+i*11.4:.0f}', K0, '#8CC3E6', 5) for i in range(7)) + R(4, -46, 34, 92, 12, '#5FB79C', INK, 5) + P('M22,44 L22,150', K0, INK, 24) + P('M22,44 L22,148', K0, '#5FB79C', 15))
def h_bass():
    s = nen(350)
    for i, (t, u, dung_) in enumerate((('Đúng: nghiêng 45 độ vào bờ nướu', 'đầu lông len nhẹ vào miệng khe nướu', 1), ('Sai: chải ngang, ấn mạnh', 'chỉ sạch chỗ phình của răng, bỏ sót bờ nướu', 0))):
        x = 20 + i * 490; w = 470; T_ = Rang(x + 120, 26, 146, 480, 100); y1 = 300; nd = T_.mo(-1, x - 6, y1, 140, 20, 214, 0) + T_.mo(1, x + w + 6, y1, 140, 20, 214, 0) + T_.ve(5, tuy=False)
        nd += T_.mang(1, 108 if dung_ else 96, 150, .08) + (chai(x + 268, 82, 145 - 180, .92) if dung_ else chai(x + 270, 74, 0, .92)) + (mui(x + 372, 130, -38, 36, '#5FB79C', 8) if dung_ else mui(x + 372, 74, -44, 0, D0, 8) + mui(x + 372, 104, 44, 0, D0, 8))
        s += o4(x, 16, w, 266, nd) + C(x + w - 40, 52, 22, '#5FB79C' if dung_ else D0, INK, 4) + (P(f'M{x+w-50},{52} l8,9 l14,-18', K0, '#fff', 6) if dung_ else P(f'M{x+w-48},{44} l16,16 M{x+w-32},{44} l-16,16', K0, '#fff', 6)) + L(t, x + w / 2, 312, 24.5, 'middle', dam=800) + L(u, x + w / 2, 339, 20.5, 'middle', dam=500)
    return 1000, 350, s
HINH = dict(tn=h_tn, bass=h_bass)
GIAI = '''
> Có. Nên chải tiếp, và chải **kỹ hơn ở bờ nướu**. Ngưng chải thì mảng bám dày thêm, nướu viêm nặng hơn. Làm sạch đều thì máu thường giảm rõ trong **một tới hai tuần**. Quá hai tuần chưa giảm thì đi khám.
# Vì sao nghỉ chải lại hại?
Vết thương ở chân cần nghỉ vì vận động làm rách thêm. Nướu viêm thì khác: thứ làm nó viêm là **mảng bám đang nằm đó**. Không lấy mảng bám đi thì nguyên nhân còn nguyên.
!hinh tn | Hình 1. Ngưng chải thì mảng bám tăng trước, viêm nướu tăng theo sau. Chải lại thì cả hai cùng giảm[1]. | 44
# Chải sao cho tới bờ nướu?
1) Bàn chải **lông mềm**, đầu nhỏ. Kem đánh răng có fluor.
2) Đặt lông nghiêng **45 độ** vào bờ nướu (kỹ thuật Bass cải tiến).
3) **Rung nhẹ** tại chỗ, biên độ ngắn, rồi hất về phía mặt nhai.
4) Mỗi lần hai, ba răng. Đi hết mặt ngoài rồi mặt trong. Đủ **2 phút**, ngày hai lần.
!hinh bass | Hình 2. Mảng bám gây viêm nằm ở cổ răng, nên lông bàn chải phải tới được cổ răng. | 48
===
# Bàn chải không vào được kẽ răng
Kẽ răng là chỗ mảng bám hay bị bỏ sót nhất. Muốn sạch chỗ đó phải dùng thêm dụng cụ.
|Dụng cụ|Hợp với ai|Bằng chứng nói gì|
|**Chỉ nha khoa**|Kẽ răng khít|Dùng thêm với bàn chải có thể giảm viêm nướu[2]|
|**Bàn chải kẽ**|Kẽ răng hở, nha chu, cầu răng, mắc cài|Có thể giảm viêm nướu hơn chỉ nha khoa ở mốc 1 và 3 tháng[2]|
|**Tăm nước**|Người khó dùng chỉ|Có thể giảm viêm trong ngắn hạn, chưa thấy giảm mảng bám[2]|
|**Tăm tre**|Không dùng để xỉa mạnh vào nướu|Dễ làm tổn thương nhú nướu|
Phần lớn bằng chứng này có mức chắc chắn **thấp**. Món nào hợp kẽ răng và mình chịu dùng mỗi ngày thì chọn món đó.
# Nước súc miệng thay bàn chải được không?
Không. Mảng bám là một lớp màng dính, súc không trôi.
- **Chlorhexidine** dùng thêm với chải răng làm giảm nhiều mảng bám. Người viêm nướu nhẹ thấy bớt viêm sau 4–6 tuần[3].
- Đổi lại, dùng từ **4 tuần** trở lên thì răng **nhiễm màu**. Có người đóng cao răng nhiều hơn hoặc đổi vị giác tạm thời[3].
- Vì vậy chỉ dùng từng đợt ngắn theo lời dặn, như khi vừa mổ hoặc đau quá không chải nổi.
!noi tu:lolang:noi | Đang viêm, chải vô nó rát thì sao cô?
!noi tuy:thuong:noi | Cô đổi bàn chải lông thật mềm, chải nhẹ hơn, nhưng đừng bỏ chỗ đó.
!nn Chảy máu vẫn chải, chải nhẹ và chải đúng chỗ. // Lông nghiêng 45 độ vào bờ nướu. // Kẽ răng phải có chỉ hoặc bàn chải kẽ.
===
!vd Ca ngắn: Cô Tư ngưng chải răng ba ngày vì sợ chảy máu, máu lại ra nhiều hơn. Khám: mảng bám phủ kín cổ răng, nướu đỏ phù, chưa thấy túi sâu ở răng trước. // **Giải thích:** cho cô soi gương, thoa **chất nhuộm màu** để mảng bám hiện lên. Thấy tận mắt thì dễ nhớ hơn nghe dặn. // **Tập ngay tại ghế:** cô tự chải, mình sửa tay. // **Hẹn:** hai tuần sau nhuộm màu lại và đếm chỗ chảy máu.
# Dặn bệnh nhân trong năm câu
1) Mấy ngày đầu còn ra máu là bình thường, cứ chải tiếp.
2) Tối trước khi ngủ là lần chải quan trọng nhất.
3) Mỗi tối thêm một lần chỉ nha khoa hoặc bàn chải kẽ.
4) Nhổ bọt ra, đừng súc nước nhiều lần, để fluor còn lại trên răng.
5) Hai tuần không bớt, hoặc máu tự chảy, thì quay lại liền.
# Hiểu lầm hay gặp
!sai Chải càng mạnh càng sạch. => Mảng bám mềm, chạm đúng chỗ là ra. Chải mạnh dễ mòn cổ răng và trầy nướu.
!sai Mới tập xài chỉ mà chảy máu là do chỉ cắt nướu. => Thường là do kẽ răng đang viêm. Dùng đều vài ngày máu sẽ bớt. Đau nhói một chỗ thì coi lại cách đưa chỉ.
!sai Súc nước muối là đủ. => Nước muối làm dịu, không lấy được mảng bám.
!noi be:cuoi:cuoito | Con làm trọng tài bấm giờ nghen!
'''
