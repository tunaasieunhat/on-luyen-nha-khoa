# Trang phụ của số 7
import importlib.util
from mt import *
from khuonmau import chuto, logo, chantrang
from giai import ct, mix as mx
import ve
_s = importlib.util.spec_from_file_location('phu2', D + '/so2/phu.py'); phu2 = importlib.util.module_from_spec(_s); _s.loader.exec_module(phu2)
dongbo, cap, CSSPHU = phu2.dongbo, phu2.cap, phu2.CSSPHU + '.ng{columns:2;column-gap:6mm;font-size:7.5pt;line-height:1.36}.ng h4{break-after:avoid}.ng li{break-inside:avoid;margin:0 0 .4mm}.ph{border:.45mm solid #1F171E;border-radius:3mm;padding:2.2mm 4mm 1.6mm;margin:0 0 2.2mm;background:#fff}.ph h4{margin:0 0 1mm;font-size:10pt}.ph p{margin:0 0 1.3mm;font-size:9pt;line-height:1.5}.o{display:inline-block;width:3.3mm;height:3.3mm;border:.4mm solid #1F171E;border-radius:.7mm;margin:0 1.4mm 0 0;vertical-align:-.45mm}.k{display:inline-block;border-bottom:.35mm dotted #6A5E66;height:3.6mm}.hai{display:grid;grid-template-columns:1fr 1fr;gap:0 5mm}'
from ca import DAPCA
MB, TU_ = '#2F6F6B', '#4A4660'
tr_ = lambda n: 8 + 6 * (n - 1)
NGO = '''
> “Vì răng?” là cách người miền Trung hỏi “vì sao?”. Tạp chí này hỏi vì sao về cái răng, nên lấy luôn tên đó.
# Số này dành cho ai?
Cho bạn sinh viên Răng Hàm Mặt vừa nhận **cuốn sổ chỉ tiêu** và đếm thấy quá nhiều ô trống. Sách dạy cách trám răng. Ít ai dạy cách tìm người để trám, soạn đồ khỏi sót, trình ca cho gọn, và nói sao khi lỡ tay.
Số này đi theo **Ngà và Men** từ ngày nhận sổ tới ngày nộp sổ. Cô Tủy kèm hai bạn. Còn cả hẻm thì lúc đầu trốn, lúc sau tự tới.
# Mỗi câu hỏi có gì?
|Phần|Số trang|Đọc để làm gì|
|**Truyện tranh**|3|Thấy mình trong đó, cười một cái|
|**Nói cho đúng**|2|Cách làm, bảng, mẫu câu, số liệu có nguồn|
|**Ra phòng khám**|1|Danh sách việc, ca ngắn, hiểu lầm hay gặp|
Trang 72 là **phiếu chuẩn bị một ca**, photo ra dùng được liền.
# Đọc theo nhu cầu
1) Mới nhận sổ: đọc câu 1, câu 2 rồi câu 7.
2) Mai có ca: đọc câu 4 và câu 6, in phiếu ở trang 72.
3) Đang thiếu ca, đang đuối: đọc câu 9 và câu 10 trước.
**Một điều cần nhớ:** mỗi trường một quy định. Chỗ nào tạp chí nói khác khoa của bạn thì **theo khoa của bạn**.
!noi tuy:cuoi:cuoito | Tạp chí để học và chuẩn bị. Làm trên người bệnh thì phải có giảng viên theo dõi nhé.
!noi men:cuoi:noi | Còn bạn nào dư bệnh nhân cạo vôi thì nhắn em!
'''
def nhanvat(so):
    ds = [('men', 'Men', 'Sinh viên năm 4', 'Một ngày đòi làm năm ca. Hay quên bật đèn.', 'cuoi', 'cuoito', 'gio', dict(do='socc')), ('nga', 'Ngà', 'Sinh viên năm 4', 'Soạn đồ từ tối. Mỗi ca chỉ sửa đúng một lỗi.', 'cuoi', 'noi', 'gio', dict(do='khaydc')), ('tuy', 'Cô Tủy', 'Giảng viên', 'Đứng đó để nghe chỗ em chưa chắc.', 'thuong', 'cuoi', 'gio', dict(do='so')), ('be', 'Bé Na', 'Năm tuổi', 'Cũng có sổ: mười ô ăn kem. Ký mượn đúng một ô.', 'nham', 'cuoito', 'gio', dict(do='lich')),
          ('tu', 'Cô Tư', 'Bán chè đầu hẻm', 'Người há miệng nhiều nhất số này. Đòi sửa tuổi.', 'cuoi', 'noi', 'gio', dict(do='che')), ('ship', 'Anh Shipper', 'Giao hàng', 'Quên hẹn, nhưng tin người dám nói “em chê tay em”.', 'to', 'cuoi', 'gio', dict(do='phone')), ('bay', 'Chú Bảy', 'Khách quen', 'Nói miệng hết chỗ cho tụi nhỏ tập. Rồi vẫn tới.', 'cuoi', 'cuoito', 'chi', {}), ('tam', 'Bà Tám', 'Má của cô Tư', '72 tuổi, “không uống thuốc gì hết trơn”.', 'cuoi', 'cuoi', 'gio', dict(do='lyham'))]
    s = R(-14, -14, W + 28, H + 28, 0, '#6FA39C', K0, 0) + loang(0, 0, W, H, '#FFFFFF', 7, .16, 9) + chuto(['Dàn nhân vật'], 54, 140, 96) + T('Hai người chạy chỉ tiêu, cả hẻm chạy trốn', 58, 192, 36, '#fff', neo='start')
    mau = ('#FFE6D3', '#F6DCE6', '#DCEBEE', '#FDEBC8', '#DCEBEE', '#DCE6FF', '#CFE3E6', '#F3E4C4')
    for i, (k, t, v, m, a, b, c, kw) in enumerate(ds):
        x = 40 + (i % 4) * 233; y = 236 + (i // 4) * 562; w = 220; IDC[0] += 1; cid = f'nv{IDC[0]}'
        s += R(x + 6, y + 7, w, 536, 24, INK, K0, 0) + R(x, y, w, 536, 24, '#fff', INK, 6) + R(x + 11, y + 11, w - 22, 286, 16, mau[i], K0, 0) + f'<clipPath id="{cid}"><rect x="{x+11}" y="{y+11}" width="{w-22}" height="286" rx="16"/></clipPath><g clip-path="url(#{cid})">'
        z = .82 if k not in ('tu', 'be') else .68; s += nguoi(k, x + w / 2 - (4 if c != 'gio' else 24), y + 160, z if c != 'gio' else z * .9, a, b, c, lat=False, **kw)[0] + '</g>'
        s += T(t, x + w / 2, y + 344, 33 if len(t) < 10 else 29, INK, 'tua') + T(v, x + w / 2, y + 376, 27, '#C8402F') + dongbo(m, x + w / 2, y + 412, w - 26, 25, neo='middle', lh=1.18)[0]
    return s + chantrang(so, '#fff')
def tihon(so):
    s = R(-14, -14, W + 28, H + 28, 0, '#E3EFEC', K0, 0) + chuto(['Dàn nhân vật *tí hon*'], 54, 130, 82) + T('Nửa là đồ nghề, nửa là bệnh nhân. Nhớ mặt để đọc truyện cho dễ.', 58, 180, 32, neo='start')
    ds = [('sct', 'Sổ chỉ tiêu', 'Một trăm ô, ô nào cũng đói chữ ký.', 'gian', 'cuoi', {}), ('ba', 'Bệnh án', 'Tờ giấy phải kể được chuyện một con người.', 'nham', 'cuoi', {}), ('lichc', 'Tờ lịch', 'Luôn biết còn mấy tuần. Hay lo.', 'lolang', 'cuoi', {}),
          ('kdc', 'Khay dụng cụ', 'Điểm danh trước mỗi ca.', 'gian', 'cuoi', {}), ('gk', 'Gương khám', 'Nhìn giùm chỗ khó, để bạn khỏi cúi.', 'cuoi', 'cuoito', {}), ('tt', 'Thám trâm', 'Đi đâu cũng có mặt.', 'cuoi', 'cuoi', {}),
          ('mk', 'Mũi khoan', 'Món hay ngủ quên trong tủ.', 'nham', 'cuoi', {}), ('dh', 'Đồng hồ', 'Giữ sáu mươi giây trình ca, giữ luôn giờ nghỉ.', 'gian', 'noi', {}), ('trg', 'Đầu trâm gãy', 'Kẹt trong ống tủy. Đừng xô nó xuống nữa.', 'xiet', 'cuoi', {}),
          ('rang', 'Cái răng', 'Chỉ mong được làm cho đàng hoàng.', 'lolang', 'cuoi', {}), ('khon', 'Răng khôn', 'Nằm ngang, ngủ cạnh dây thần kinh. Ca nên nhường.', 'nham', 'cuoi', {}), ('dot', 'Đốt sống', 'Gánh cái đầu cúi suốt mùa chỉ tiêu.', 'xiet', 'cuoi', {})]
    for i, (k, t, m, a, b, kw) in enumerate(ds):
        x = 54 + (i % 3) * 302; y = 214 + (i // 3) * 287; IDC[0] += 1; ck = f'th{IDC[0]}'
        z, dy, dx = {'sct': (.86, 88, 80), 'ba': (.84, 88, 78), 'lichc': (.88, 88, 80), 'kdc': (.54, 92, 88), 'gk': (.72, 76, 76), 'tt': (.68, 98, 82), 'mk': (.8, 104, 78), 'dh': (.86, 86, 80), 'trg': (.9, 86, 78), 'rang': (.66, 84, 80), 'khon': (.6, 96, 80), 'dot': (.82, 90, 84)}[k]
        s += R(x, y, 288, 272, 22, '#fff', INK, 5) + f'<clipPath id="{ck}"><rect x="{x+3}" y="{y+3}" width="282" height="164" rx="19"/></clipPath><g clip-path="url(#{ck})">' + li(k, x + dx, y + dy, z, a, b, None, **kw)[0] + '</g>'
        s += dongbo(t, x + 166, y + 66, 106, 26, INK, 1.14, ve.Do('paytone-one-*-400-normal.woff2'), 'tua')[0] + dongbo(m, x + 20, y + 190, 254, 26.5, lh=1.2)[0]
    return s + chantrang(so)
def mucluc(so, ms):
    s = R(-14, -14, W + 28, H + 28, 0, '#fff', K0, 0) + R(-14, -14, W + 28, 210, 0, MB, K0, 0) + P('M0,196 H1000', K0, INK, 9) + chuto(['Trong số này'], 54, 132, 94) + G('translate(866,104) rotate(8)', C(0, 0, 74, '#FFE27A', INK, 6) + T('SỐ', 0, -14, 34, INK, 'to') + T('7', 0, 46, 66, INK, 'to')); y = 226
    def dg(tr, t, phu, m, y, cao=71): return R(54, y, 892, cao, 16, mx(diu(m), '#ffffff', .86), INK, 4) + R(54, y, 96, cao, 16, m, INK, 4) + T(str(tr), 102, y + cao / 2 + 15, 40, INK if m == VANG else '#fff', 'to') + T(t, 170, y + (33 if phu else cao / 2 + 11), 32 if len(t) < 44 else 28, INK, 'tua', 'start') + (T(phu, 170, y + 60, 25, '#4A4048', neo='start') if phu else '')
    s += dg(6, 'Bản đồ mùa chỉ tiêu và sơ đồ tìm nhanh', '', TU_, y, 54); y += 64
    for i, m in enumerate(ms): s += dg(tr_(i + 1), f'{i+1}. ' + ' '.join(m.HOI).replace('*', ''), f'Truyện: {m.TUA}', m.MAU, y); y += 79
    for tr, t in ((68, 'Hai ca khó đoán'), (72, 'Phiếu chuẩn bị một ca'), (73, 'Nhầm hoài: 8 cặp dễ lẫn'), (74, 'Đố nhanh 10 câu, đáp án có giải thích'), (78, 'Từ điển bỏ túi và nguồn')): s += dg(tr, t, '', TU_, y, 44); y += 50
    return s + chantrang(so)
def bando(so, ms):
    s = R(-14, -14, W + 28, H + 28, 0, '#DCEBE4', K0, 0); r = random.Random(5); s += ''.join(E(1000 * r.random(), 220 + 1100 * r.random(), 40 + 50 * r.random(), 16 + 14 * r.random(), '#CBE0D6', K0, 0) for _ in range(26))
    d = 'M-30,338 C200,322 640,352 800,336 C960,322 980,560 800,592 C640,612 420,572 220,596 C40,620 20,820 190,850 C380,874 640,836 810,852 C970,870 980,1080 800,1106 C640,1126 420,1088 230,1110 C60,1134 60,1290 230,1310 C400,1322 520,1312 640,1312'
    s += P(d, K0, INK, 92) + P(d, K0, '#F3E3BF', 80) + P(d, K0, '#C9AE74', 5, 'stroke-dasharray="26 20"')
    s += R(0, -14, W, 212, 0, '#DCEBE4', K0, 0) + chuto(['Bản đồ *mùa chỉ tiêu*'], 54, 126, 78) + T('Mười chặng từ ngày nhận sổ tới ngày nộp sổ. Lật theo số trang.', 58, 178, 33, neo='start') + P('M-14,198 H1014', K0, INK, 6)
    ds = [(1, 190, 320, 'Nhận sổ', 'sct', 'gian', 'cuoi', .8), (2, 500, 320, 'Tìm người', 'rang', 'lolang', 'cuoi', .7), (3, 806, 320, 'Chọn ca', 'khon', 'nham', 'cuoi', .66), (4, 690, 580, 'Soạn đồ', 'kdc', 'gian', 'cuoi', .56), (5, 300, 580, 'Viết bệnh án', 'ba', 'nham', 'cuoi', .8), (6, 190, 838, 'Trình ca', 'dh', 'gian', 'noi', .8), (7, 500, 838, 'Xếp lịch', 'lichc', 'lolang', 'cuoi', .8), (8, 806, 838, 'Lỡ có sự cố', 'trg', 'xiet', 'nghien', .86), (9, 690, 1096, 'Thiếu ca', 'sct', 'liec', 'mim', .8), (10, 300, 1096, 'Giữ sức', 'dot', 'xiet', 'cuoi', .8)]
    for n, x, y, t, k, a, b, z in ds:
        m = ms[n - 1].MAU; w = max(TAY.w(t, 31), TAY.w(f'trang {tr_(n)}', 26)) + 100
        s += E(x, y + 24, 96, 26, '#00000022', K0, 0) + li(k, x, y - 40, z, a, b, None)[0] + R(x - w / 2, y + 32, w, 78, 18, '#fff', INK, 5) + C(x - w / 2 + 38, y + 71, 27, m, INK, 5) + T(str(n), x - w / 2 + 38, y + 82, 30, INK if m == VANG else '#fff', 'to') + T(t, x - w / 2 + 76, y + 66, 31, neo='start') + T(f'trang {tr_(n)}', x - w / 2 + 76, y + 96, 26, '#C8402F', neo='start')
    s += nguoi('men', 856, 1284, .5, 'cuoi', 'cuoito', 'gio2', lat=False)[0] + nguoi('nga', 942, 1292, .48, 'cuoi', 'cuoito', 'xuoi', lat=True)[0]
    s += P('M660,1344 V1226', K0, INK, 13) + P('M660,1344 V1226', K0, '#C98A6E', 7) + P('M664,1228 L742,1252 L664,1278 Z', '#D9675A', INK, 5) + T('Nộp sổ!', 480, 1324, 42, INK, 'tua')
    return s + R(0, 1362, W, 60, 0, '#fff', K0, 0, '') + chantrang(so)
def tim(so):
    s = R(-14, -14, W + 28, H + 28, 0, '#fff', K0, 0) + R(-14, -14, W + 28, 204, 0, MB, K0, 0) + P('M0,190 H1000', K0, INK, 9) + chuto(['Bạn đang ở *đâu*?'], 54, 124, 82) + T('Hỏi từ trên xuống. Gặp “Có” thì rẽ phải.', 58, 170, 32, '#fff', neo='start'); TU = ve.Do('paytone-one-*-400-normal.woff2')
    def hoi(y, t, cao=150): n = dongbo(t, 0, 0, 292, 31, INK, 1.16, TU)[1]; return R(60, y + 7, 320, cao, 26, INK, K0, 0) + R(54, y, 320, cao, 26, '#FFE27A', INK, 6) + dongbo(t, 214, y + cao / 2 - (n - 1) * 18 + 11, 292, 31, INK, 1.16, TU, 'tua', 'middle')[0]
    dm = lambda m: {VANG: '#A66A00', BACHA: '#0B7A61'}.get(m, m)
    def kq(y, ds, h=74):
        o = ''
        for i, (a, b, m) in enumerate(ds): Y = y + i * (h + 10); o += R(476, Y, 470, h, 16, mx(diu(m), '#ffffff', .85), INK, 5) + R(476, Y, 16, h, 6, m, K0, 0) + T(a, 508, Y + h * .42, 28 if TAY.w(a, 28) < 425 else 25, neo='start') + T(b, 508, Y + h * .84, 25, dm(m), 'tua', 'start')
        return o
    def co(y): return mui(384, y, 74, 0, '#17B794', 11) + T('Có', 420, y - 30, 32, '#0B7A61', 'tua')
    def ko(y, d): return mui(214, y, 0, d, '#8E9BB0', 11) + T('Không', 292, y + d / 2 + 10, 32, INK, 'tua')
    q = lambda n: f'Câu hỏi {n}, trang {tr_(n)}'; M = TU_
    s += kq(222, [('Người bệnh run, lú lẫn, khó thở, lịm đi', 'Dừng, gọi thầy cô và 115 liền', '#C8402F')], 82) + hoi(222, 'Đang có chuyện gấp?') + co(262) + ko(384, 44)
    s += hoi(446, 'Mai có ca mà thấy chưa yên?') + co(521) + kq(330, [('Sợ thiếu đồ', q(4), '#1398C7'), ('Bệnh án bị trả hoài', q(5), '#3B4392'), ('Trình ca cứ dài dòng', q(6), VANG), ('Phân vân ca này nhận được không', q(3), BACHA)]) + ko(608, 76)
    s += hoi(700, 'Lỡ tay làm hỏng gì đó?', 150) + co(770) + kq(678, [('Gãy trâm, nhổ nhầm, thủng sàn', q(8), '#C8388B'), ('Kim đâm vào tay', 'Đọc số 1, trang 46', M)], 72) + ko(862, 56)
    s += hoi(934, 'Lo không kịp nộp sổ?', 150) + co(1006) + kq(846, [('Chưa có bệnh nhân', q(2), '#E0322B'), ('Bệnh nhân bỏ hẹn, lịch bể', q(7), XANH), ('Thiếu ca, định ký mượn', q(9), '#5F6B7E'), ('Mệt quá, chịu hết nổi', q(10), TIM)], 72) + ko(1096, 56)
    s += R(60, 1175, 320, 130, 26, INK, K0, 0) + R(54, 1168, 320, 130, 26, '#fff', INK, 6) + dongbo('Mọi thứ đều ổn? Hiếm lắm đó!', 214, 1222, 280, 31, neo='middle', lh=1.14)[0] + mui(384, 1234, 74, 0, '#17B794', 11) + kq(1186, [('Đủ số ca là giỏi chưa?', q(1), CAM), ('Thử sức với hai ca khó đoán', 'Trang 68 và trang 70', M)], 72)
    return s + chantrang(so)
K = lambda w: f'<span class="k" style="width:{w}mm"></span>'
_o = '<i class="o"></i>'
TENTRA = ('Phiếu chuẩn bị một ca', 'Photo mà dùng')
TRA = '\n'.join(l.strip() for l in f"""
Điền từ **tối hôm trước**. Chỗ nào còn trống là chỗ phải hỏi thầy cô.
<div class="ph"><h4>1. Ca này là ca gì?</h4><p>Người bệnh (viết tắt tên): {K(20)} Tuổi: {K(8)} Ngày, giờ, ghế: {K(18)}</p><p>Răng số: {K(9)} Chẩn đoán: {K(36)} Việc hôm nay: {K(20)}</p></div>
<div class="ph"><h4>2. Người bệnh</h4><div class="hai"><p>{_o}Bệnh nền: {K(36)}</p><p>{_o}Thuốc uống: {K(33)}</p><p>{_o}Thuốc tiêm, dán, thuốc nam: {K(11)}</p><p>{_o}Dị ứng: {K(39)}</p><p>{_o}Hôm nay đã ăn, đã uống thuốc</p><p>{_o}Huyết áp: {K(16)} Mạch: {K(10)}</p></div></div>
<div class="ph"><h4>3. Đồng ý và nhắc hẹn</h4><div class="hai"><p>{_o}Đã nói mình là sinh viên, ai theo dõi</p><p>{_o}Đã nói cách làm, cách khác, rủi ro</p><p>{_o}Nhắc trước 1 ngày</p><p>{_o}Nhắc sáng hôm nay</p></div></div>
<div class="ph"><h4>4. Từng bước và đồ cho từng bước</h4><p>Bước 1: {K(50)} Đồ: {K(56)}</p><p>Bước 2: {K(50)} Đồ: {K(56)}</p><p>Bước 3: {K(50)} Đồ: {K(56)}</p><p>Bước 4: {K(50)} Đồ: {K(56)}</p><p>Kế hoạch B nếu {K(38)} thì {K(52)}</p></div>
<div class="ph"><h4>5. Câu trình ca (60 giây)</h4><p>Ai, đau gì, khám thấy gì: {K(92)}</p><p>Em nghĩ là: {K(44)} Em <b>chưa chắc</b>: {K(44)}</p></div>
<div class="ph"><h4>6. Xong ca</h4><div class="hai"><p>{_o}Đếm lại dụng cụ, bỏ vật nhọn</p><p>{_o}Viết bệnh án xong tại chỗ</p><p>{_o}Dặn dò, hẹn lần sau: {K(20)}</p><p>{_o}Thầy cô ký, đúng ngày</p></div><p>Ca sau em sửa <b>một</b> điều: {K(86)}</p></div>
!noi nga:cuoi:noi | Tờ này mà kín chữ thì tối đó ngủ ngon lắm.
""".strip().split('\n'))
CAP = [('Chỉ tiêu', 'Số ca tối thiểu phải làm. Đếm được bằng ô.', 'Năng lực', 'Làm đúng, an toàn, tự quyết định được. Phải có người đánh giá.'),
 ('Triệu chứng', 'Điều người bệnh kể: “buốt khi uống lạnh”.', 'Chẩn đoán', 'Kết luận của mình sau khi khám, thử, đọc phim.'),
 ('Làm sạch', 'Rửa hết máu, mô, xi măng. Vi khuẩn vẫn còn.', 'Tiệt khuẩn', 'Diệt cả bào tử. Phải làm sạch trước rồi mới tiệt khuẩn được.'),
 ('Ngất phế vị', 'Mạch chậm, tái, nằm xuống là tỉnh.', 'Hạ đường huyết', 'Mạch nhanh, vã mồ hôi, lú lẫn. Cho đường mới tỉnh.'),
 ('SNAPPS', 'Khung trình ca khi có thời gian để suy luận.', 'SBAR', 'Khung báo tin khi có chuyện gấp.'),
 ('Đồng ý điều trị', 'Người bệnh đã hiểu, được hỏi, được quyền từ chối.', 'Chữ ký', 'Chỉ là bằng chứng trên giấy. Ký mà không hiểu thì chưa đủ.'),
 ('Phụ ca', 'Có mặt, có làm, ghi đúng phần mình làm.', 'Mượn ca', 'Người khác làm, mình ghi tên. Là gian lận.'),
 ('Mệt thường', 'Nghỉ vài bữa thì đỡ, vẫn còn thấy vui.', 'Kiệt sức nghề nghiệp', 'Cạn năng lượng, thờ ơ, thấy mình dở. Nghỉ một bữa không hết.')]
NHAM = '<p>Đọc cột trái, che cột phải và tự nói điểm khác nhau. Nói được trong một câu là đã nhớ.</p>\n<div class="caps">' + cap(CAP) + '</div>'
DO = [
 ('Bạn đã đủ 100% số ca trám, nhưng ca gần nhất vẫn để hở tiếp xúc bên lần thứ ba. Việc nào giúp bạn tiến bộ **nhiều nhất** ở ca kế tiếp?', ['Làm thêm mười ca theo cách cũ', 'Đổi sang loại composite đắt hơn', 'Chọn đúng lỗi tiếp xúc hở, xin thầy cô coi bước đặt khuôn và chêm', 'Chuyển sang nhổ răng cho đỡ chán'], 'C', 'Luyện tập có chủ đích là chọn một lỗi, sửa có người góp ý. Lặp lại cách cũ thì tay quen luôn cái sai.', 1),
 ('Một người nhắn tin kèm hình răng: “Răng này trám bao nhiêu, em làm liền được không?”. Trả lời nào đúng nhất?', ['Em là sinh viên, mời anh tới phòng khám trường để em khám, có giảng viên coi rồi mới biết', 'Nhìn hình là sâu ngà rồi, mai anh tới em trám', 'Em làm miễn phí, lại gửi anh tiền xe, nhớ giữ kín', 'Anh gửi thêm hình, em chẩn đoán qua tin nhắn cho lẹ'], 'A', 'Nói rõ mình là ai, ai theo dõi, và khám trước rồi mới quyết. Không chẩn đoán qua hình, không trả tiền.', 2),
 ('Bạn đang cần một ca nội nha. Người bệnh có răng 47 chân cong, ống mờ trên phim, há miệng hạn chế. Quyết định nào hợp lý?', ['Nhận, vì người bệnh đã đồng ý', 'Nhận, hẹn hai buổi cho chắc', 'Nhận, nếu kẹt thì trám dở rồi tính', 'Trình giảng viên và chuyển người có tay nghề cao hơn'], 'D', 'Nhiều yếu tố khó cùng lúc thì vượt sức sinh viên. Đồng ý của người bệnh không làm ca bớt khó.', 3),
 ('Mười phút trước giờ hẹn, bạn thấy bao đựng kềm nhổ còn kín, chỉ thị đã đổi màu, còn hạn, nhưng **mặt trong đọng nước**. Làm gì?', ['Lau khô bên ngoài rồi dùng', 'Đổi gói khác', 'Dùng, vì chỉ thị đã đổi màu', 'Hơ nóng cho khô rồi dùng'], 'B', 'Gói ướt coi như đã nhiễm, vì nước dẫn vi khuẩn đi qua bao. Sai một điều kiện là đổi gói.', 4),
 ('Bệnh án ghi: “Răng 26 đau. Chẩn đoán: viêm tủy không hồi phục.” Thầy trả lại. Dòng nào **thiếu** nghiêm trọng nhất?', ['Thời gian, kiểu đau và kết quả thử tủy', 'Màu composite dự định dùng', 'Nghề nghiệp của người bệnh', 'Số điện thoại của bạn phụ'], 'A', 'Chẩn đoán phải suy ra được từ lời kể và thử nghiệm. Không có hai thứ đó thì kết luận đứng một mình.', 5),
 ('Đang trình ca, bạn phân vân giữa viêm tủy có hồi phục và không hồi phục. Câu nào nên nói với giảng viên?', ['“Dạ em không biết.”', '“Dạ chắc là không hồi phục.”', '“Dạ em nghe theo thầy.”', '“Em phân vân, vì thử lạnh kéo dài 8 giây mà chưa đau tự phát. Em xin thầy thử lại giùm.”'], 'D', 'Nói rõ phân vân chỗ nào, vì sao, và xin một việc cụ thể. Đó là bước Probe trong SNAPPS.', 6),
 ('Còn 9 tuần. Bạn thiếu một mão răng, bốn ca trám, hai ca nhổ. Nên bắt đầu ca nào **trước**?', ['Nhổ răng, vì lẹ nhất', 'Mão răng, vì cần nhiều lần hẹn nhất', 'Trám răng, vì dễ xin nhất', 'Chờ đủ bệnh nhân rồi làm một lượt'], 'B', 'Tính ngược từ hạn nộp: ca nhiều lần hẹn chậm một bước là trễ cả dây. Ca một lần hẹn thì chen vào giữa.', 7),
 ('Đang đặt mão thử thì mão tuột khỏi tay, người bệnh ho một cái, **không thấy mão đâu**. Người bệnh nói “chắc nuốt rồi, không sao”, thở êm. Bước tiếp theo?', ['Cho về, dặn theo dõi', 'Làm mão khác cho kịp', 'Ngừng, báo giảng viên, đưa đi chụp phim tìm mão', 'Móc họng cho ói ra'], 'C', 'Không thấy dị vật thì phải chụp phim. Vật rơi vào phổi có khi im lặng vài ngày rồi mới gây viêm.', 8),
 ('Bạn thiếu một ca trám. Người bệnh có răng 37 rãnh nâu, đáy cứng, phim sạch. Việc nên làm là gì?', ['Theo dõi, hướng dẫn chải, trám bít nếu có chỉ định', 'Mở nhỏ thôi, vì người bệnh không đau', 'Trám, rồi ghi là sâu ngà', 'Nhờ bạn ký giùm một ca'], 'A', 'Không có sổ thì mình đâu làm việc này. Răng không sâu mà khoan là điều trị thừa. Thiếu ca thì báo giảng viên.', 9),
 ('Bạn cùng nhóm mấy tuần nay mất ngủ, hay cáu với bệnh nhân, nói “tui vô dụng quá”. Điều nào nên làm **đầu tiên**?', ['Nói bạn ráng lên, ai cũng vậy', 'Tránh ra cho bạn yên', 'Kể mình còn khổ hơn', 'Hỏi thăm riêng, nghe hết, rủ bạn cùng lên gặp thầy cô hoặc đi khám'], 'D', 'Ba dấu hiệu này khớp với kiệt sức. Nghe và đi cùng tới nơi giúp được thì có ích hơn lời khuyên.', 10)]
phu2.DO = DO; dohtml, dapan = phu2.dohtml, phu2.dapan
TD = [('Bệnh sử', 'diễn tiến của bệnh lần này', 'history of present illness'), ('Che tủy', 'phủ vật liệu bảo vệ tủy', 'pulp capping'), ('Chỉ thị tiệt khuẩn', 'vạch đổi màu khi đủ nhiệt và thời gian', 'sterilization indicator'), ('Chỉ tiêu lâm sàng', 'số thủ thuật tối thiểu phải làm', 'clinical requirement'), ('Chuyển ca', 'giao người bệnh cho người phù hợp hơn', 'referral'), ('Dấu hiệu sống', 'mạch, huyết áp, nhịp thở, nhiệt độ', 'vital signs'), ('Đê cao su', 'tấm cao su cô lập răng', 'rubber dam'), ('Điều trị thừa', 'làm khi không có chỉ định', 'overtreatment'), ('Đồng ý sau khi hiểu', 'quyết định khi đã rõ lợi, hại, cách khác', 'informed consent'),
 ('Giám sát', 'giảng viên theo dõi, chịu trách nhiệm', 'supervision'), ('Hạ đường huyết', 'đường huyết dưới 70 mg/dL', 'hypoglycemia'), ('Hoại tử xương hàm do thuốc', 'xương lộ lâu lành do thuốc', 'MRONJ'), ('Kế hoạch dự phòng', 'việc sẽ làm nếu bước chính hỏng', 'contingency plan'), ('Kiệt sức nghề nghiệp', 'cạn năng lượng, thờ ơ, thấy mình dở', 'burnout'), ('Luyện tập có chủ đích', 'tập đúng điểm yếu, có góp ý', 'deliberate practice'), ('Năng lực', 'làm được việc an toàn, độc lập', 'competence'), ('Nhổ nhầm răng', 'sự cố làm sai vị trí', 'wrong-site extraction'), ('Phân biệt', 'các bệnh có thể giống', 'differential diagnosis'),
 ('Rối loạn cơ xương', 'đau cổ, vai, lưng do nghề', 'musculoskeletal disorder'), ('SBAR', 'khung báo tin gấp bốn phần', 'Situation, Background, Assessment, Recommendation'), ('SNAPPS', 'khung trình ca sáu bước', 'case presentation'), ('SOAP', 'khung ghi bệnh án mỗi lần hẹn', 'progress note'), ('Sự cố y khoa', 'chuyện ngoài ý muốn khi chữa bệnh', 'adverse event'), ('Tiền sử', 'bệnh, thuốc, dị ứng từ trước', 'medical history'), ('Trám bít hố rãnh', 'phủ nhựa lên rãnh để ngừa sâu', 'sealant'), ('Trâm gãy', 'mẩu dụng cụ kẹt trong ống tủy', 'separated instrument')]
phu2.TD = [(a, b) for a, b, c in TD]; phu2.EN = [c for a, b, c in TD]; tudien = phu2.tudien
NGUON = [
 ['Miller GE. Acad Med 1990;65(9 Suppl):S63–67. Bốn bậc đánh giá năng lực.', 'Marchan SM và cs. BMC Med Educ 2023, doi 10.1186/s12909-023-04438-3. Số ca và điểm thi năng lực.', 'Ali K và cs. Nghiên cứu đoàn hệ về năng lực nhổ răng của sinh viên năm cuối. Kho CORE, mã 356542083.', 'Br Dent J 2007, doi 10.1038/bdj.2007.777. Yêu cầu số ca ở Anh và Ireland.', 'Ericsson KA. Acad Med 2004;79(10 Suppl):S70–81. Luyện tập có chủ đích.'],
 ['Nghị định 111/2017/NĐ-CP về tổ chức đào tạo thực hành khối ngành sức khỏe: Điều 3, 8, 9, 17.'],
 ['University of Oklahoma College of Dentistry 2025. Hướng dẫn với người bệnh tăng huyết áp.', 'Yarows SA và cs. J Am Dent Assoc 2020. Bằng chứng về ngưỡng huyết áp để hoãn chữa răng.', 'American Association of Endodontists. Educator Guide to the Case Difficulty Assessment Form.'],
 ['Thông tư 16/2018/TT-BYT về kiểm soát nhiễm khuẩn.', 'CDC (Hoa Kỳ). MMWR 2003;52(RR-17). Kiểm soát nhiễm khuẩn ở cơ sở nha khoa.'],
 ['Luật Khám bệnh, chữa bệnh số 15/2023/QH15.'],
 ['Wolpaw T và cs. Acad Med 2009;84:517–524. Thử nghiệm SNAPPS.', 'Fagundes EDT và cs. Perspect Med Educ 2020;9:245–250. So hai cách trình ca.', 'Sawanyawisuth K và cs. Med Teach 2015;37:379–384. SNAPPS ở Thái Lan.'],
 ['Gurol-Urganci I và cs. Cochrane Database Syst Rev 2013;12:CD007458. Tin nhắn nhắc hẹn.'],
 ['Dargue A và cs. Eur J Dent Educ 2021;25:670–678. Làm nhầm vị trí ở trường nha Anh.', 'Jacob O và cs. Acta Stomatol Croat 2021;55:316–324. Ngừa nhổ nhầm răng.', 'Algie CM và cs. Cochrane Database Syst Rev 2015;3:CD009404. Giảm phẫu thuật nhầm vị trí.', 'Panitvisai P và cs. J Endod 2010;36:775–780. Trâm gãy và tiên lượng.'],
 ['Khảo sát tại Zahedan, Iran, 2023. Strides Dev Med Educ, bài số 93194.', 'Choi J. Korean J Med Educ 2019;31. Gian lận ở sinh viên nha khoa Hàn Quốc.', 'Nghiên cứu cắt ngang ở một trường công lập Ecuador về liêm chính trong thực hành nha khoa.'],
 ['Almeida MB và cs. Heliyon 2023;9:e19956. Rối loạn cơ xương ở sinh viên nha khoa.', 'BMC Medical Education. Tổng quan 27 nghiên cứu về kiệt sức ở sinh viên nha khoa (tới 8/2025), theo tóm tắt của DrBicuspid.'],
 ['AAOMS. J Oral Maxillofac Surg 2022;80:920–943. Hoại tử xương hàm do thuốc.', 'StatPearls. Medication-Related Osteonecrosis of the Jaw. Mức nguy cơ theo liều.', 'Báo cáo ca hoại tử xương hàm sau nhổ răng ở người tiêm denosumab, PMC9722355.', 'Anastasilakis AD và cs. 2022, PMC9016445. Đồng thuận về hoại tử xương hàm.', 'University of Oklahoma College of Dentistry; MD Anderson Cancer Center. Phác đồ xử trí hạ đường huyết.']]
phu2.NGUON = NGUON
def nguon(ms): return phu2.nguon(ms).replace('lấy theo giáo trình của Ôn Luyện Nha Khoa.', 'lấy theo giáo trình của Ôn Luyện Nha Khoa và cách dạy lâm sàng thường gặp. Nhiều nguồn tiếng Anh được đọc ở bản tóm tắt. Mẫu câu, mốc giờ, bảng chọn ca là gợi ý của tạp chí, không phải quy định.')
def biasau():
    s = tia(-14, -14, W + 28, H + 28, '#F0B49E', '#F9DACD', .5, .42, 26)
    s += R(54, 50, 892, 560, 0, '#fff', INK, 8) + f'<clipPath id="bs"><rect x="54" y="50" width="892" height="560"/></clipPath><g clip-path="url(#bs)">' + boi('quan', 54, 50, 892, 560) + nguoi('men', 220, 440, .94, 'cuoi', 'cuoito', 'gio', do='socc', lat=False)[0] + nguoi('tu', 500, 460, .86, 'liec', 'noi', 'chong')[0] + nguoi('be', 790, 470, .82, 'nham', 'noi', 'gio', do='socc', lat=False)[0] + '</g>' + R(54, 50, 892, 560, 0, K0, INK, 8)
    for B, t, mg in (((84, 92, 384, 190), 'Nộp sổ rồi! Mai cô bác khỏi trốn con nữa!', (226, 446)), ((392, 206, 640, 298), 'Vậy ai coi răng cho cô đây?', (500, 460)), ((620, 92, 926, 190), 'Con mới nhận sổ mới, hai mươi ô kem!', (780, 474))): s += bongbong(B, can(tu(t), 31, 2), mg, {})
    s += chuto(['Số sau bạn muốn hỏi gì?'], 500, 706, 66, neo='middle')
    for i, (t, p) in enumerate((('Lấy tủy rồi sao vẫn nhức?', 'nội nha, quanh chóp, ống tủy sót'), ('Răng sữa sâu có cần trám?', 'răng trẻ em, mầm răng, giữ khoảng'), ('Tẩy trắng có làm hư răng?', 'màu răng, thuốc tẩy, ê buốt, dán sứ'))):
        y = 748 + i * 104; s += R(54, y, 892, 90, 20, '#fff', INK, 6) + R(80, y + 23, 44, 44, 9, '#FFE27A', INK, 5) + T(t, 150, y + 43, 34, INK, 'tua', 'start') + T(p, 150, y + 74, 27, '#4A4048', neo='start')
    s += R(54, 1068, 892, 180, 20, '#FFE27A', INK, 6) + T('Bảy ngày chỉ tiêu: nhắc hẹn xong, soạn đồ xong thì tô vào ô:', 84, 1112, 32, neo='start')
    for i, d in enumerate(('T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'CN')): x = 226 + i * 102; s += T(d, x + 26, 1152, 28) + R(x, 1162, 52, 32, 7, '#fff', INK, 4) + R(x, 1202, 52, 32, 7, '#fff', INK, 4)
    s += T('Nhắc hẹn', 84, 1187, 28, neo='start') + T('Soạn đồ', 84, 1227, 28, neo='start')
    return s + logo(54, 1282, 92, 6) + f'<text class="tua" x="168" y="1326" font-size="44" fill="{INK}">Ôn Luyện Nha Khoa</text>' + T('Vì Răng? · Số 7 · Tài liệu mang tính tham khảo', 168, 1364, 30, INK, neo='start')
