# Trang phụ của số 4
import importlib.util
from nc import *
from khuonmau import chuto, logo, chantrang
from giai import ct, mix as mx
import ve
_s = importlib.util.spec_from_file_location('phu2', D + '/so2/phu.py'); phu2 = importlib.util.module_from_spec(_s); _s.loader.exec_module(phu2)
dongbo, cap, CSSPHU = phu2.dongbo, phu2.cap, phu2.CSSPHU + '.ng{columns:2;column-gap:6mm;font-size:7.5pt}.ng h4{break-after:avoid}.ng li{break-inside:avoid;margin:0 0 .5mm}'
from ca import DAPCA
MB, TU_ = '#8C4A6B', '#4A4660'
tr_ = lambda n: 8 + 6 * (n - 1)
NGO = '''
> “Vì răng?” là cách người miền Trung hỏi “vì sao?”. Tạp chí này hỏi vì sao về cái răng, nên lấy luôn tên đó.
# Vì sao số này nói về nướu?
Ai cũng từng nhổ ra một bãi bọt kem màu hồng, rồi tự nhủ “chắc không sao”. Nướu chảy máu không đau nên hay bị bỏ qua. Tới lúc răng lung lay thì đã trễ một khúc.
Số này **cả xóm đều có chuyện với nướu**. Cô Tư chảy máu. Anh Shipper không chảy máu mà còn nặng hơn. Chú Bảy vừa tiểu đường vừa lung lay răng. Ngà chải siêng quá thành tụt nướu. Còn Men thì… hơi thở có vấn đề.
# Mỗi câu hỏi có gì?
|Phần|Số trang|Đọc để làm gì|
|**Truyện tranh**|3|Hiểu cơ chế bằng hình, nhớ lâu|
|**Nói cho đúng**|2|Thuật ngữ chuẩn, hình, bảng, số liệu có nguồn|
|**Ra phòng khám**|1|Ca ngắn, các bước làm đúng, hiểu lầm hay gặp|
Có vài chỗ y văn chưa chắc chắn, như chuyện chải mạnh có gây tụt nướu không, hay cạo vôi bao lâu một lần. Ở những chỗ đó tạp chí nói rõ là chưa chắc.
# Đọc theo nhu cầu
1) Đang chảy máu nướu: lật tới trang 7, rồi trang 72.
2) Sắp đi lâm sàng: đọc các trang “Ra phòng khám” trước.
3) Sắp thi: đọc truyện, che phần giải thích lại và tự kể cơ chế.
!noi tuy:cuoi:cuoito | Tạp chí để học và ôn. Khi điều trị thật, các em theo phác đồ của cơ sở và lời thầy cô nhé.
!noi be:to:noi | Đọc xong nhớ đi đánh răng nghen! Con canh đó.
'''
def nhanvat(so):
    ds = [('tu', 'Cô Tư', 'Bệnh nhân kỳ này', 'Bán chè đầu hẻm. Tưởng cây bàn chải đâm mình.', 'soc', 'noi', 'cam', dict(do='bchaimau', them=('botkem:#F3A9B0',))), ('ship', 'Anh Shipper', 'Giao hàng', 'Hút mười năm, khoe nướu ngon nhất xóm.', 'nham', 'cuoi', 'cam', dict(do='thuocla')), ('bay', 'Chú Bảy', 'Bệnh nhân ruột', 'Tiểu đường, mê chè, có cái răng đung đưa như võng.', 'liec', 'cuoi', 'cam', dict(do='che')), ('tuy', 'Cô Tủy', 'Bác sĩ', 'Hỏi thêm một câu là ra bệnh. Cũng là người chấm thi.', 'thuong', 'cuoi', 'chong', {}),
          ('nga', 'Ngà', 'Sinh viên', 'Chải răng ngày bốn lần. Siêng quá cũng khổ.', 'xiet', 'meo', 'cam', dict(do='bchai')), ('men', 'Men', 'Sinh viên', 'Có một cuộc hẹn quan trọng ở câu hỏi 10.', 'cuoi', 'cuoito', 'chong', {}), ('be', 'Bé Na', 'Năm tuổi', 'Trọng tài bấm giờ chải răng của cả xóm.', 'to', 'cuoito', 'cam', dict(do='dongho')), (None, 'Bạn', 'Người đang đọc', 'Sáng nay bọt kem màu gì?', '', '', '', {})]
    return phu_the(so, '#C58AA0', 'Dàn nhân vật', 'Kỳ này cô Tư ra mặt tiền, cả xóm theo sau', ds, ('#E4F1EE', '#FFE6D3', '#DCEBEE', '#FFE3E0', '#FDEBC8', '#DCE6FF', '#FBE3EA', '#FFF0C2'))
def phu_the(so, nenm, tua_, phu, ds, mau, chu='#fff'):
    s = R(-14, -14, W + 28, H + 28, 0, nenm, K0, 0) + loang(0, 0, W, H, '#FFFFFF', 7, .16, 9) + chuto([tua_], 54, 140, 96) + T(phu, 58, 192, 36, chu, neo='start')
    for i, (k, t, v, m, a, b, c, kw) in enumerate(ds):
        x = 40 + (i % 4) * 233; y = 236 + (i // 4) * 562; w = 220; IDC[0] += 1; cid = f'nv{IDC[0]}'
        s += R(x + 6, y + 7, w, 536, 24, INK, K0, 0) + R(x, y, w, 536, 24, '#fff', INK, 6) + R(x + 11, y + 11, w - 22, 286, 16, mau[i], K0, 0) + f'<clipPath id="{cid}"><rect x="{x+11}" y="{y+11}" width="{w-22}" height="286" rx="16"/></clipPath><g clip-path="url(#{cid})">'
        s += (nguoi(k, x + w / 2 - 4, y + 160, .82 if k not in ('tu', 'be') else .68, a, b, c, lat=False, **kw)[0] if k else P(f'M{x+34},{y+300} C{x+30},{y+226} {x+66},{y+214} {x+w/2},{y+212} C{x+w-66},{y+214} {x+w-30},{y+226} {x+w-34},{y+300} Z', '#C9C0B2', INK, 6, 'stroke-dasharray="16 11"') + C(x + w / 2, y + 142, 66, '#E4DCCD', INK, 6, 'stroke-dasharray="16 11"') + T('?', x + w / 2, y + 172, 88, INK, 'tua')) + '</g>'
        s += T(t, x + w / 2, y + 344, 33, INK, 'tua') + T(v, x + w / 2, y + 376, 27, '#C8402F') + dongbo(m, x + w / 2, y + 412, w - 26, 25, neo='middle', lh=1.18)[0]
    return s + chantrang(so, chu)
def tihon(so):
    s = R(-14, -14, W + 28, H + 28, 0, '#E6F2EF', K0, 0) + chuto(['Dàn nhân vật *tí hon*'], 54, 130, 82) + T('Họ sống quanh cổ răng của bạn. Nhớ mặt để đọc truyện cho dễ.', 58, 180, 32, neo='start')
    ds = [('nuou', 'Nướu', 'Hiền, dễ sưng. Có người lạ tới là báo động liền.', 'lolang', 'noi', {}), ('vk', 'Vi khuẩn', 'Mở tiệc ở chỗ nào không ai quét.', 'cuoi', 'cuoito', {}), ('bot', 'Mảng bám', 'Mềm, dính. Để lâu là hóa đá.', 'nham', 'cuoi', dict(mau='#E6D27F')),
          ('voi', 'Cao răng', 'Từng là mảng bám. Giờ làm chủ nhà cho vi khuẩn thuê.', 'lim', 'nhech', {}), ('giot', 'Nước bọt', 'Rửa trôi vi khuẩn, nhưng cũng chở canxi tới cho cao răng.', 'cuoi', 'cuoi', {}), ('bc', 'Bạch cầu', 'Đội cứu hộ. Tới đâu là đỏ, là phù tới đó.', 'gian', 'cuoito', {}),
          ('hc', 'Hồng cầu', 'Chen chúc trong mạch máu. Thành mạch rách là chảy ra ngoài.', 'soc', 'o', {}), ('dc', 'Dây chằng', 'Dây chằng nha chu, một tay nắm răng, một tay nắm xương.', 'xiet', 'nghien', {}), ('xuong', 'Xương ổ răng', 'Thấy ồn ào thì lùi xuống. Lùi rồi khó lên lại.', 'thuong', 'cuoi', {}),
          ('khoi', 'Khói thuốc', 'Đi tới đâu tắt chuông báo cháy tới đó.', 'lim', 'nhech', {}), ('duong', 'Đường', 'Đông vui quá trong máu thì ai cũng mệt.', 'cuoi', 'cuoito', {}), ('dcao', 'Đầu cạo', 'Đội tháo dỡ nhà đá. Luôn đi cùng nước.', 'cuoi', 'cuoito', {})]
    for i, (k, t, m, a, b, kw) in enumerate(ds):
        x = 54 + (i % 3) * 302; y = 214 + (i // 3) * 287; IDC[0] += 1; ck = f'th{IDC[0]}'
        z, dy = {'nuou': (.82, 88), 'voi': (.8, 88), 'dc': (.86, 84), 'xuong': (.92, 84), 'khoi': (.74, 80), 'duong': (.92, 86), 'dcao': (.76, 112), 'hc': (.92, 84), 'bot': (.86, 88)}.get(k, (.86, 84))
        s += R(x, y, 288, 272, 22, '#fff', INK, 5) + f'<clipPath id="{ck}"><rect x="{x+3}" y="{y+3}" width="282" height="158" rx="19"/></clipPath><g clip-path="url(#{ck})">' + li(k, x + 80, y + dy, z, a, b, None, **kw)[0] + '</g>'
        s += dongbo(t, x + 156, y + 66, 126, 29, INK, 1.12, ve.Do('paytone-one-*-400-normal.woff2'), 'tua')[0] + dongbo(m, x + 20, y + 188, 254, 26.5, lh=1.2)[0]
    return s + chantrang(so)
def mucluc(so, ms):
    s = R(-14, -14, W + 28, H + 28, 0, '#fff', K0, 0) + R(-14, -14, W + 28, 210, 0, MB, K0, 0) + P('M0,196 H1000', K0, INK, 9) + chuto(['Trong số này'], 54, 132, 94) + G('translate(866,104) rotate(8)', C(0, 0, 74, '#FFE27A', INK, 6) + T('SỐ', 0, -14, 34, INK, 'to') + T('4', 0, 46, 66, INK, 'to')); y = 226
    def dg(tr, t, phu, m, y, cao=71): return R(54, y, 892, cao, 16, mx(diu(m), '#ffffff', .86), INK, 4) + R(54, y, 96, cao, 16, m, INK, 4) + T(str(tr), 102, y + cao / 2 + 15, 40, INK if m == VANG else '#fff', 'to') + T(t, 170, y + (33 if phu else cao / 2 + 11), 32 if len(t) < 44 else 29, INK, 'tua', 'start') + (T(phu, 170, y + 60, 25, '#4A4048', neo='start') if phu else '')
    s += dg(6, 'Bản đồ viền nướu và sơ đồ tìm nhanh', '', TU_, y, 54); y += 64
    for i, m in enumerate(ms): s += dg(tr_(i + 1), f'{i+1}. ' + ' '.join(m.HOI).replace('*', ''), f'Truyện: {m.TUA}', m.MAU, y); y += 79
    for tr, t in ((68, 'Hai ca khó đoán'), (72, 'Nướu chảy máu: tự lo hay phải đi khám?'), (73, 'Nhầm hoài: 8 cặp dễ lẫn'), (74, 'Đố nhanh 10 câu, đáp án có giải thích'), (78, 'Từ điển bỏ túi và nguồn')): s += dg(tr, t, '', TU_, y, 44); y += 50
    return s + chantrang(so)
def bando(so, ms):
    s = R(-14, -14, W + 28, H + 28, 0, '#F8E9E3', K0, 0); T_ = Rang(490, 236, 540, 1236, 176)
    s += T_.mo(-1, -12, 1440, 640, 44, 770, 0, 7) + T_.mo(1, 1012, 1440, 520, 232, 930, 1, 7) + T_.lien(1440) + T_.ve(8) + T_.voi(1, 470, 690, .15, 6) + T_.mang(-1, 440, 600, .09, sw=5)
    s += giot(720, 470, 2) + giot(752, 512, 1.4) + vk_(664, 640, 1.5) + vk_(676, 706, 1.3, '#8C6BB1') + vk_(690, 580, 1.2, '#E0B34A')
    s += G('translate(214,486) rotate(38) scale(.9)', P('M-9,40 L-8,300 L14,300 L14,40 Z', '#5FB79C', INK, 7) + R(-20, -62, 40, 110, 14, '#5FB79C', INK, 7) + ''.join(P(f'M20,{-50+i*15} h48', K0, INK, 10) + P(f'M20,{-50+i*15} h46', K0, '#8CC3E6', 5) for i in range(7)))
    s += G('translate(120,250) scale(.86)', P('M-58,34 C-84,30 -82,-8 -56,-10 C-58,-44 -20,-60 -2,-42 C16,-66 58,-52 52,-20 C80,-20 82,20 58,30 C52,52 22,50 12,38 C0,54 -30,54 -36,38 C-44,44 -54,42 -58,34 Z', '#B9CF7E', INK, 6)) + G('translate(886,250) scale(.86)', P('M-58,34 C-84,30 -82,-8 -56,-10 C-58,-44 -20,-60 -2,-42 C16,-66 58,-52 52,-20 C80,-20 82,20 58,30 C52,52 22,50 12,38 C0,54 -30,54 -36,38 C-44,44 -54,42 -58,34 Z', '#B9B5BD', INK, 6))
    s += R(0, -14, W, 212, 0, '#F8E9E3', K0, 0) + chuto(['Bản đồ *viền nướu*'], 54, 126, 88) + T('Bên trái chải mạnh quá. Bên phải lâu rồi không ai quét.', 58, 178, 33, neo='start')
    s += L('men', 490, 330, 25, 'middle', dam=800) + L('chân', 404, 650, 23, 'middle', dam=800) + L('răng', 404, 678, 23, 'middle', dam=800) + L('tủy', 490, 700, 23, 'middle', dam=800) + L('xương', 150, 1130, 27, 'middle', dam=800) + L('xương', 800, 1210, 27, 'middle', dam=800)
    ds = [(1, 738, 500, 912, 508, 'Ra máu'), (2, 300, 494, 88, 450, 'Chải tiếp không'), (3, 676, 560, 912, 606, 'Cao răng'), (4, 654, 484, 912, 418, 'Cạo vôi'), (5, 660, 742, 912, 712, 'Viêm nướu, nha chu'), (6, 886, 284, 912, 330, 'Hút thuốc'), (7, 800, 806, 912, 826, 'Tiểu đường'), (8, 640, 950, 912, 1000, 'Lung lay'), (9, 338, 650, 88, 770, 'Tụt nướu'), (10, 120, 284, 88, 342, 'Hôi miệng')]
    for n, x, y, X_, Y_, t in ds: m = ms[n - 1].MAU; s += P(f'M{X_},{Y_} L{x},{y}', K0, INK, 7) + P(f'M{X_},{Y_} L{x},{y}', K0, m, 3) + C(x, y, 9, m, INK, 4)
    for n, x, y, X_, Y_, t in ds:
        m = ms[n - 1].MAU; w = max(TAY.w(t, 29), TAY.w(f'trang {tr_(n)}', 25)) + 96; x0 = 24 if X_ < 400 else 976 - w
        s += R(x0, Y_ - 38, w, 76, 18, '#fff', INK, 5) + C(x0 + 38, Y_, 27, m, INK, 5) + T(str(n), x0 + 38, Y_ + 11, 31, INK if m == VANG else '#fff', 'to') + T(t, x0 + 74, Y_ - 4, 29, neo='start') + T(f'trang {tr_(n)}', x0 + 74, Y_ + 25, 25, '#C8402F', neo='start')
    return s + R(0, 1362, W, 60, 0, '#fff', K0, 0, 'opacity=".85"') + chantrang(so)
def tim(so):
    s = R(-14, -14, W + 28, H + 28, 0, '#fff', K0, 0) + R(-14, -14, W + 28, 204, 0, MB, K0, 0) + P('M0,190 H1000', K0, INK, 9) + chuto(['Bạn đang ở *đâu*?'], 54, 124, 82) + T('Hỏi từ trên xuống. Gặp “Có” thì rẽ phải.', 58, 170, 32, '#fff', neo='start'); TU = ve.Do('paytone-one-*-400-normal.woff2')
    def hoi(y, t, cao=150): n = dongbo(t, 0, 0, 292, 31, INK, 1.16, TU)[1]; return R(60, y + 7, 320, cao, 26, INK, K0, 0) + R(54, y, 320, cao, 26, '#FFE27A', INK, 6) + dongbo(t, 214, y + cao / 2 - (n - 1) * 18 + 11, 292, 31, INK, 1.16, TU, 'tua', 'middle')[0]
    dm = lambda m: {VANG: '#A66A00', BACHA: '#0B7A61'}.get(m, m)
    def kq(y, ds, h=74):
        o = ''
        for i, (a, b, m) in enumerate(ds): Y = y + i * (h + 10); o += R(476, Y, 470, h, 16, mx(diu(m), '#ffffff', .85), INK, 5) + R(476, Y, 16, h, 6, m, K0, 0) + T(a, 508, Y + 31, 28 if TAY.w(a, 28) < 425 else 25, neo='start') + T(b, 508, Y + 62, 25, dm(m), 'tua', 'start')
        return o
    def co(y): return mui(384, y, 74, 0, '#17B794', 11) + T('Có', 420, y - 30, 32, '#0B7A61', 'tua')
    def ko(y, d): return mui(214, y, 0, d, '#8E9BB0', 11) + T('Không', 292, y + d / 2 + 10, 32, INK, 'tua')
    q = lambda n: f'Câu hỏi {n}, trang {tr_(n)}'; M = TU_
    s += kq(222, [('Máu tự chảy, kèm sốt, bầm da, xanh xao', 'Đi bệnh viện ngay. Xem trang 70', '#C8402F')], 82) + hoi(222, 'Có dấu hiệu nguy hiểm không?') + co(262) + ko(384, 44)
    s += hoi(446, 'Nướu đang chảy máu hoặc sưng?') + co(521) + kq(330, [('Ra máu lúc chải răng', q(1), '#E0322B'), ('Sợ quá, không dám chải nữa', q(2), BACHA), ('Đang bị tiểu đường', q(7), CAM), ('Nướu phồng to, đang uống thuốc', 'Ca khó đoán số 1, trang 68', M)]) + ko(608, 76)
    s += hoi(700, 'Răng lung lay, hở kẽ hoặc dài ra?', 160) + co(780) + kq(690, [('Răng đung đưa', q(8), '#3B4392'), ('Chân răng lộ ra, ê khi lạnh', q(9), XANH)], 80) + ko(872, 60)
    s += hoi(948, 'Có chuyện khác quanh cổ răng?', 160) + co(1028) + kq(890, [('Có cục cứng sau răng cửa', q(3), VANG), ('Sợ cạo vôi làm hư răng', q(4), '#1398C7'), ('Hút thuốc mà nướu êm ru', q(6), '#5F6B7E'), ('Hơi thở có mùi', q(10), TIM)]) + ko(1120, 44)
    s += R(60, 1189, 320, 130, 26, INK, K0, 0) + R(54, 1182, 320, 130, 26, '#fff', INK, 6) + dongbo('Vậy là bạn chỉ tò mò. Tốt quá!', 214, 1236, 280, 31, neo='middle', lh=1.14)[0] + mui(384, 1248, 74, 0, '#17B794', 11) + kq(1236, [('Viêm nướu với nha chu khác nhau sao?', q(5), '#C8388B')], 82)
    return s + chantrang(so)
TENTRA = ('Tự lo hay phải đi khám?', 'Bảng tra')
TRA = '''
Bảng này để người đọc **tự kiểm tra** trước khi quyết định. Nó không thay được việc khám.
|Bạn thấy gì?|Thường là gì?|Nên làm gì?|Trang|
|Ra máu khi chải, vài ngày nay|Viêm nướu|Chải kỹ hơn ở bờ nướu. Sau hai tuần chưa hết thì đi khám|8, 14|
|Cục cứng bám ở cổ răng|Cao răng|Hẹn cạo vôi|20|
|Răng dài ra, hở kẽ, ê lạnh|Tụt nướu hoặc nha chu|Hẹn khám, đo túi|32, 56|
|Hút thuốc, nướu êm, không ra máu|Có thể nha chu bị che|Hẹn khám dù không đau|38|
|Răng lung lay, nhai không chắc|Nha chu, cắn trúng|Khám sớm trong tuần|50|
|Có thai, nướu sưng đỏ|Viêm nướu thai kỳ|Vẫn chải kỹ, vẫn khám và cạo vôi được|–|
|Nướu phồng to, săn, đang uống thuốc|Phì đại do thuốc|Khám. **Đừng tự ngưng thuốc**|68|
|Sưng một cục, đau, có mủ|Áp xe nha chu|Khám **trong ngày**|50|
|Nướu loét, đau nhiều, hôi dữ, có màng xám|Viêm nướu hoại tử|Khám **trong ngày**|–|
|Máu **tự chảy**, kèm sốt, bầm da, chấm đỏ, xanh xao|Sốt xuất huyết, bệnh máu|**Đi bệnh viện ngay**|70|
|Vết loét hoặc khối ở nướu quá hai tuần|Cần loại trừ ung thư|Khám chuyên khoa sớm|–|
# Năm việc giữ nướu khỏe
1) **Chải hai phút, ngày hai lần**, lông mềm, nghiêng 45 độ vào bờ nướu.
2) **Làm sạch kẽ răng mỗi tối** bằng chỉ nha khoa hoặc bàn chải kẽ.
3) **Không hút thuốc.** Có tiểu đường thì giữ đường huyết ổn định.
4) **Khám đều.** Nha chu thì 3–12 tháng một lần, bác sĩ hẹn theo nguy cơ.
5) **Đừng đợi đau.** Bệnh nướu thường không đau cho tới lúc nặng.
!noi tu:cuoi:cuoito | Tui dán bảng này kế bên nồi chè luôn!
'''
CAP = [('Mảng bám', 'Mềm, có vi khuẩn sống. Bàn chải lấy được.', 'Cao răng', 'Mảng bám đã hóa khoáng. Phải dùng dụng cụ mới lấy được.'),
 ('Viêm nướu', 'Bám dính và xương còn nguyên. Chữa là lành lại.', 'Viêm nha chu', 'Đã mất bám dính, tiêu xương. Chữa để dừng bệnh.'),
 ('Độ sâu túi', 'Tính từ bờ nướu tới đáy túi.', 'Mất bám dính (CAL)', 'Tính từ đường nối men – xê măng tới đáy túi.'),
 ('Túi giả', 'Nướu phồng lên, đáy túi không xuống. Xương còn nguyên.', 'Túi nha chu thật', 'Đáy túi đi xuống phía chóp. Xương tiêu.'),
 ('Giai đoạn (I–IV)', 'Bệnh đã phá bao nhiêu, chữa khó cỡ nào.', 'Độ (A–C)', 'Bệnh chạy nhanh cỡ nào, có thuốc lá và đường huyết đẩy thêm không.'),
 ('Không ra máu vì khỏe', 'Nướu ôm sát, túi nông, phim bình thường.', 'Không ra máu vì thuốc lá', 'Nướu nhạt và săn, nhưng túi sâu, phim thấy tiêu xương.'),
 ('Áp xe nha chu', 'Mủ từ túi nướu. Thử tủy thường còn sống.', 'Áp xe quanh chóp', 'Mủ từ chóp chân răng. Tủy đã chết.'),
 ('Răng dài ra vì tụt nướu', 'Mặt nhai không đổi, bờ nướu đi xuống.', 'Răng trồi', 'Cả cái răng đi lên, thường vì mất răng đối diện.')]
NHAM = '<p>Đọc cột trái, che cột phải và tự nói điểm khác nhau. Nói được trong một câu là đã nhớ.</p>\n<div class="caps">' + cap(CAP) + '</div>'
DO = [
 ('Nam 23 tuổi, nướu khỏe, tham gia nghiên cứu **ngưng làm sạch răng ba tuần**. Điều nào có khả năng xảy ra nhất?', ['Không sao, vì nướu đang khỏe', 'Viêm nướu, rồi hết khi chải kỹ trở lại', 'Nha chu, mất xương không hồi phục', 'Chỉ viêm nếu trước đó đã có cao răng'], 'B', 'Trong thí nghiệm của Löe, ai cũng viêm nướu sau 10–21 ngày, và nướu lành lại sau khi làm sạch.', 1),
 ('Nữ 30 tuổi mới tập dùng chỉ nha khoa, thấy ra máu ở nhiều kẽ răng, không đau. Bạn dặn sao?', ['Ngưng dùng chỉ cho nướu nghỉ', 'Thay bằng chlorhexidine trong ba tháng', 'Dùng tăm tre cho nhẹ hơn', 'Dùng tiếp mỗi ngày, hẹn coi lại sau hai tuần'], 'D', 'Máu ở nhiều kẽ là dấu hiệu viêm kẽ. Lấy mảng bám đều thì máu giảm. Chlorhexidine dùng lâu làm răng nhiễm màu.', 2),
 ('Bệnh nhân chải răng đều nhưng mặt trong răng cửa dưới vẫn đóng cao răng nhiều nhất hàm. Lý do hợp lý nhất?', ['Gần chỗ nước bọt giàu khoáng đổ ra', 'Men răng cửa dưới mỏng hơn răng khác', 'Răng cửa dưới nhai nhiều nhất', 'Uống nhiều sữa có canxi'], 'A', 'Ống tuyến dưới hàm mở ra ngay sàn miệng phía sau răng cửa dưới, nên mảng bám ở đó được cấp khoáng nhiều.', 3),
 ('Hai ngày sau cạo vôi, bệnh nhân gọi: uống lạnh thì ê vài giây rồi hết, không đau tự phát, đêm ngủ bình thường. Hướng xử trí?', ['Mở tủy răng ê nhất', 'Kê kháng sinh năm ngày', 'Trấn an, kem cho răng nhạy cảm, hẹn lại nếu kéo dài', 'Trám cổ tất cả các răng cửa dưới'], 'C', 'Ê ngắn sau khi làm sạch là do chân răng lộ ống ngà, thường giảm dần trong vài tuần.', 4),
 ('Răng 36: nướu **tụt 3 mm**, đo túi **3 mm**, không chảy máu. Mất bám dính lâm sàng là bao nhiêu?', ['0 mm, vì túi nông', '3 mm', '6 mm', '9 mm'], 'C', 'Mất bám dính tính từ đường nối men – xê măng: 3 mm tụt cộng 3 mm túi. Túi nông không có nghĩa là chưa mất mô.', 5),
 ('Nam 50 tuổi, hút 20 điếu mỗi ngày. Nướu hồng, săn, chỉ 6% số chỗ chảy máu. Trước khi nói “nướu anh tốt”, bạn phải làm gì?', ['Đo túi toàn hàm và coi phim', 'Hỏi có chảy máu khi chải không là đủ', 'Cho súc chlorhexidine một tuần rồi khám lại', 'Không cần gì thêm, vì chảy máu dưới 10%'], 'A', 'Khói thuốc che dấu chảy máu. Chỉ số chảy máu thấp ở người hút thuốc chưa nói lên được gì.', 6),
 ('Nữ 55 tuổi, HbA1c 8,9%, nha chu nặng. Bà hỏi: “Chữa nướu xong tui ngưng metformin được không?”', ['Được, vì nha chu là gốc của bệnh', 'Được, nếu nướu hết chảy máu', 'Ngưng một nửa liều rồi theo dõi', 'Không. Chữa nướu chỉ giúp giảm thêm một chút, vẫn phải dùng thuốc'], 'D', 'Chữa nha chu làm HbA1c giảm trung bình khoảng 0,4 điểm %. Đó là phần cộng thêm, không thay thuốc.', 7),
 ('Răng 41 lung lay độ 2 mới ba ngày nay. Nướu sưng một cục, ấn ra mủ, thử tủy còn sống, phim tiêu xương vừa phải. Việc hợp lý hôm nay?', ['Nhổ ngay vì đã lung lay', 'Dẫn lưu, làm sạch túi, giảm điểm chạm, rồi đánh giá lại', 'Nẹp chắc rồi hẹn sáu tháng', 'Chỉ kê kháng sinh rồi cho về'], 'B', 'Đây là áp xe nha chu. Lung lay một phần do phù dây chằng. Hết viêm rồi mới đánh giá đúng răng có giữ được không.', 8),
 ('Răng 13 tụt nướu 3 mm mặt ngoài. Nướu và bám dính ở kẽ hai bên **còn nguyên**, không viêm. Bệnh nhân muốn che chân răng. Nhận định nào đúng?', ['RT3, không nên ghép', 'RT2, chỉ che được một phần', 'RT1, chờ thêm sáu tháng nướu sẽ tự mọc', 'RT1, khả năng che kín cao nếu ghép'], 'D', 'Kẽ răng còn nguyên là RT1. Nướu tụt không tự mọc lại, nhưng ghép ở nhóm này dễ che kín.', 9),
 ('Nữ 28 tuổi khổ sở vì nghĩ mình hôi miệng. Hai bác sĩ khám ba lần đều **không thấy mùi**. Lưỡi sạch, nướu khỏe, mũi họng bình thường. Hướng tiếp theo?', ['Cho thấy kết quả đo, giải thích, cân nhắc chuyển chuyên khoa tâm lý', 'Kháng sinh diệt vi khuẩn kỵ khí', 'Nước súc miệng mạnh hơn, dùng mỗi ngày', 'Thuốc bao tử trong một tháng'], 'A', 'Khoảng 16% người tới phòng khám hôi miệng không có mùi thật. Kê thêm thuốc chỉ làm họ tin hơn là mình bị hôi.', 10)]
phu2.DO = DO; dohtml, dapan = phu2.dohtml, phu2.dapan
TD = [('Áp xe nha chu', 'ổ mủ khu trú trong túi nha chu', 'periodontal abscess'), ('BOP', 'tỷ lệ chỗ chảy máu khi đo túi', 'bleeding on probing'), ('CAL', 'mất bám dính lâm sàng', 'clinical attachment loss'), ('Cao răng', 'mảng bám đã khoáng hóa', 'calculus'), ('Dây chằng nha chu', 'các sợi treo răng vào xương ổ', 'periodontal ligament'), ('Đường nối men – xê măng', 'ranh giới giữa thân răng và chân răng', 'cemento-enamel junction'), ('Fremitus', 'răng rung thấy được khi cắn', 'fremitus'), ('Ghép mô liên kết', 'lấy mô ở vòm miệng che chân răng', 'connective tissue graft'), ('HbA1c', 'đường huyết trung bình khoảng ba tháng', 'glycated haemoglobin'),
 ('Hôi miệng', 'hơi thở có mùi khó chịu', 'halitosis'), ('Hủy cốt bào', 'tế bào làm tiêu xương', 'osteoclast'), ('Kháng insulin', 'tế bào giảm đáp ứng với insulin', 'insulin resistance'), ('Khe nướu', 'rãnh nông giữa răng và nướu khỏe', 'gingival sulcus'), ('Làm sạch dưới nướu', 'lấy mảng bám, cao răng trong túi', 'subgingival instrumentation'), ('Mảng bám', 'màng vi khuẩn dính trên răng', 'dental biofilm'), ('Màng thụ đắc', 'lớp protein nước bọt phủ lên men', 'acquired pellicle'), ('Nẹp răng', 'nối răng yếu với răng chắc', 'splint'), ('Nhú nướu', 'phần nướu hình tam giác ở kẽ răng', 'interdental papilla'),
 ('Phì đại nướu', 'nướu tăng khối, có thể do thuốc', 'gingival overgrowth'), ('Túi nha chu', 'khe nướu sâu bất thường, đáy đi xuống', 'periodontal pocket'), ('Tụt nướu', 'bờ nướu thấp xuống, lộ chân răng', 'gingival recession'), ('Viêm nha chu', 'viêm làm mất bám dính và xương', 'periodontitis'), ('Viêm nướu', 'viêm khu trú ở nướu, lành lại được', 'gingivitis'), ('VSC', 'khí lưu huỳnh gây mùi hôi', 'volatile sulfur compounds'), ('Xê măng', 'lớp khoáng mỏng phủ chân răng', 'cementum'), ('Xương ổ răng', 'phần xương ôm chân răng', 'alveolar bone')]
phu2.TD = [(a, b) for a, b, c in TD]; phu2.EN = [c for a, b, c in TD]; tudien = phu2.tudien
_L = 'Löe H và cs. J Periodontol 1965;36:177–187; Theilade E và cs. J Periodontal Res 1966;1:1–13. Viêm nướu thực nghiệm.'; _S3 = 'Sanz M và cs. J Clin Periodontol 2020;47(Suppl 22):4–60. Hướng dẫn điều trị nha chu của châu Âu.'; _CH = 'James P và cs. Cochrane Database Syst Rev 2017;3:CD008676. Chlorhexidine và viêm nướu'
NGUON = [
 [_L, 'Payne WA và cs. J Periodontal Res 1975;10:51–64. Mô học giai đoạn sớm của viêm nướu.', _CH + ' (phần mở đầu).', 'Dietrich T và cs. Br Dent J 2019;226:16–22. Áp dụng phân loại mới, mốc chảy máu 10%.'],
 [_L, 'Worthington HV và cs. Cochrane Database Syst Rev 2019;4:CD012018. Dụng cụ làm sạch kẽ răng.', _CH + '.'],
 ['Jin Y, Yip HK. Crit Rev Oral Biol Med 2002;13:426–441. Cao răng trên nướu.', 'White DJ. Eur J Oral Sci 1997;105:508–522. Cao răng (tổng quan).', 'Carranza’s Clinical Periodontology. Mốc 24–72 giờ và 12 ngày, đọc qua tài liệu giảng dạy.'],
 ['Lin YH, Gillam DG. Int J Dent 2012:407023. Ê chân răng sau điều trị nha chu.', 'von Troil B và cs. J Clin Periodontol 2002;29(Suppl 3):173–177. Ê chân răng (tổng quan).', 'Lamont T và cs. Cochrane Database Syst Rev 2018;12:CD004625. Cạo vôi định kỳ.', _S3],
 ['Tonetti MS và cs. J Periodontol 2018;89(Suppl 1):S159–S172; Papapanou PN và cs. S173–S182. Phân loại nha chu.', 'Nascimento GG và cs. J Clin Periodontol 2024. Gánh nặng nha chu nặng toàn cầu 2021.', _S3],
 ['Dietrich T và cs. J Periodontol 2004;75:16–22. Thuốc lá và chảy máu nướu.', 'Tomar SL, Asma S. J Periodontol 2000;71:743–751. Thuốc lá và nha chu tại Mỹ.', 'Nair P và cs. J Clin Periodontol 2003;30:435–437. Chảy máu nướu sau khi bỏ thuốc.', 'Preshaw PM và cs. J Clin Periodontol 2005;32:869–879. Bỏ thuốc và kết quả chữa nha chu.'],
 ['Preshaw PM và cs. Diabetologia 2012;55:21–31. Nha chu và đái tháo đường.', 'Simpson TC và cs. Cochrane Database Syst Rev 2022;4:CD004714. Chữa nha chu và đường huyết.'],
 ['Carvalho R và cs. J Clin Periodontol 2021;48:1019–1036. Mất răng trong giai đoạn duy trì.', 'Campos ISO và cs. Phân tích gộp về tuân thủ tái khám và mất răng (kho lưu trữ UFMG).'],
 ['Rajapakse PS và cs. J Clin Periodontol 2007;34:1046–1061. Chải răng và tụt nướu.', 'Heasman PA và cs. J Clin Periodontol 2015;42(Suppl 16):S237–S255. Chải răng, tụt nướu, mòn cổ răng.', 'Chambrone L và cs. Cochrane Database Syst Rev 2018;10:CD007161. Phẫu thuật che chân răng.'],
 ['Quirynen M và cs. J Clin Periodontol 2009;36:970–975. 2.000 người ở phòng khám hôi miệng.', 'Kumbargere Nagraj S và cs. Cochrane Database Syst Rev 2019;12:CD012213. Can thiệp cho hôi miệng.'],
 ['Gaur S, Agnihotri R. J Clin Exp Dent 2018;10:e610–e619. Amlodipine và phì đại nướu.', 'J Indian Soc Periodontol 2014;18:226–228. Tỷ lệ phì đại nướu do amlodipine.', 'CDC (Hoa Kỳ). Clinical Care of Dengue; Clinical Features of Dengue.', 'WHO. Dengue and severe dengue.']]
phu2.NGUON = NGUON
def nguon(ms): return phu2.nguon(ms).replace('lấy theo giáo trình của Ôn Luyện Nha Khoa.', 'lấy theo giáo trình của Ôn Luyện Nha Khoa (Sinh học miệng, Bệnh học miệng – Hàm mặt 2, Cắn khớp học) và kiến thức nha chu thường dạy. Nhiều nguồn tiếng Anh được đọc ở bản tóm tắt.')
def biasau():
    s = tia(-14, -14, W + 28, H + 28, '#A8637F', '#C58AA0', .5, .42, 26)
    s += R(54, 50, 892, 560, 0, '#fff', INK, 8) + f'<clipPath id="bs"><rect x="54" y="50" width="892" height="560"/></clipPath><g clip-path="url(#bs)">' + boi('quan', 54, 50, 892, 560) + nguoi('be', 220, 430, .92, 'nham', 'noi', 'cam', do='dongho', lat=False)[0] + nguoi('tu', 500, 420, 1.0, 'cuoi', 'cuoito', 'cam', do='bchai', them=('botkem',), lat=False)[0] + nguoi('bay', 790, 410, .98, 'liec', 'noi', 'cam', do='che', lat=True)[0] + '</g>' + R(54, 50, 892, 560, 0, K0, INK, 8)
    for B, t, mg in (((78, 112, 398, 208), 'Bà Tư đủ hai phút rồi đó!', (232, 440)), ((590, 104, 924, 200), 'Vậy ngoại ăn chén cuối nghen?', (780, 440))): s += bongbong(B, can(tu(t), 33, 2), mg, {})
    s += chuto(['Số sau bạn muốn hỏi gì?'], 500, 706, 66, neo='middle')
    for i, (t, p) in enumerate((('Lấy tủy rồi sao vẫn nhức?', 'nội nha, quanh chóp, ống tủy sót'), ('Răng sữa sâu có cần trám?', 'răng trẻ em, mầm răng, giữ khoảng'), ('Mất răng thì trồng cách nào?', 'cầu răng, hàm tháo lắp, implant'))):
        y = 748 + i * 104; s += R(54, y, 892, 90, 20, '#fff', INK, 6) + R(80, y + 23, 44, 44, 9, '#FFE27A', INK, 5) + T(t, 150, y + 43, 34, INK, 'tua', 'start') + T(p, 150, y + 74, 27, '#4A4048', neo='start')
    s += R(54, 1068, 892, 180, 20, '#FFE27A', INK, 6) + T('Bảy ngày chải đủ hai lần, tô vào ô:', 84, 1112, 32, neo='start')
    for i, d in enumerate(('T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'CN')): x = 190 + i * 106; s += T(d, x + 26, 1152, 28) + R(x, 1162, 52, 32, 7, '#fff', INK, 4) + R(x, 1202, 52, 32, 7, '#fff', INK, 4)
    s += T('Sáng', 84, 1187, 28, neo='start') + T('Tối', 84, 1227, 28, neo='start')
    return s + logo(54, 1282, 92, 6) + f'<text class="tua" x="168" y="1326" font-size="44" fill="{INK}">Ôn Luyện Nha Khoa</text>' + T('Vì Răng? · Số 4 · Tài liệu mang tính tham khảo', 168, 1364, 30, INK, neo='start')
