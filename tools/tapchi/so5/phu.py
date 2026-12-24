# Trang phụ của số 5
import importlib.util
from ic import *
from khuonmau import chuto, logo, chantrang
from giai import ct, mix as mx
import ve
_s = importlib.util.spec_from_file_location('phu2', D + '/so2/phu.py'); phu2 = importlib.util.module_from_spec(_s); _s.loader.exec_module(phu2)
dongbo, cap, CSSPHU = phu2.dongbo, phu2.cap, phu2.CSSPHU + '.ng{columns:2;column-gap:6mm;font-size:7.5pt}.ng h4{break-after:avoid}.ng li{break-inside:avoid;margin:0 0 .5mm}'
from ca import DAPCA
MB, TU_ = '#A8483A', '#4A4660'
tr_ = lambda n: 8 + 6 * (n - 1)
NGO = '''
> “Vì răng?” là cách người miền Trung hỏi “vì sao?”. Tạp chí này hỏi vì sao về cái răng, nên lấy luôn tên đó.
# Vì sao số này nói về trồng răng?
Mất răng xong, câu đầu tiên ai cũng hỏi là “trồng cách nào, bao nhiêu tiền?”. Câu nên hỏi trước là “có cần trồng không, và miệng mình hợp với cách nào?”. Số này đi theo thứ tự đó.
Mọi chuyện bắt đầu khi **chú Bảy cắn mía bể răng 46**. Từ đó cả xóm dính vào. Anh Shipper té xe gãy răng cửa. Cô Tư mất răng mười hai năm mà cứ tưởng mới đây. Và có một nhân vật mới: **bà Tám**, má của cô Tư, có hàm răng biết bay.
# Mỗi câu hỏi có gì?
|Phần|Số trang|Đọc để làm gì|
|**Truyện tranh**|3|Hiểu cơ chế bằng hình, nhớ lâu|
|**Nói cho đúng**|2|Thuật ngữ chuẩn, hình, bảng, số liệu có nguồn|
|**Ra phòng khám**|1|Ca ngắn, các bước làm đúng, hiểu lầm hay gặp|
Chỗ nào nghiên cứu chưa thống nhất, như chuyện mất một răng có chạy hết cả hàm không, hay có phải ngưng thuốc loãng xương không, tạp chí nói rõ là chưa chắc.
# Đọc theo nhu cầu
1) Mới mất răng: đọc câu 1 và câu 2, rồi coi bảng ở trang 72.
2) Sắp đi lâm sàng: đọc các trang “Ra phòng khám” trước.
3) Sắp thi: đọc truyện, che phần giải thích lại và tự kể cơ chế.
!noi tuy:cuoi:cuoito | Tạp chí để học và ôn. Khi điều trị thật, các em theo phác đồ của cơ sở và lời thầy cô nhé.
!noi be:to:noi | Ai đọc xong mà còn cắn mía bằng răng giả là con méc cô Tủy đó!
'''
def nhanvat(so):
    ds = [('bay', 'Chú Bảy', 'Bệnh nhân chính', 'Cắn mía bể răng 46. Muốn món rẻ nhất mà sang nhất.', 'cuoi', 'cuoito', 'gio', dict(do='mia')), ('tam', 'Bà Tám', 'Nhân vật mới', 'Má của cô Tư, 72 tuổi. Cười lớn là hàm răng cất cánh.', 'cuoi', 'cuoi', 'gio', dict(do='lyham')), ('tu', 'Cô Tư', 'Bán chè đầu hẻm', 'Mất răng 26 mười hai năm. Dễ xiêu lòng vì đồ rẻ.', 'lolang', 'noi', 'cam', dict(do='che')), ('ship', 'Anh Shipper', 'Giao hàng', 'Té xe gãy răng cửa. Bỏ thuốc lá rồi, còn con ốc xe thì mất.', 'to', 'cuoi', 'gio', dict(do='tuavit')),
          ('tuy', 'Cô Tủy', 'Bác sĩ', 'Hỏi trước, đo sau, làm cuối cùng.', 'thuong', 'cuoi', 'gio', dict(do='implant')), ('nga', 'Ngà', 'Sinh viên', 'Đọc cả hàng chữ nhỏ cuối tờ quảng cáo.', 'lim', 'cuoi', 'gio', dict(do='so')), ('men', 'Men', 'Sinh viên', 'Kết luận nhanh nhất lớp. Rút lại cũng nhanh nhất lớp.', 'nham', 'cuoito', 'chong', {}), ('be', 'Bé Na', 'Năm tuổi', 'Giữ lịch, giữ nhãn dán ly, giữ luôn con ốc xe.', 'cuoi', 'cuoito', 'gio', dict(do='lich'))]
    s = R(-14, -14, W + 28, H + 28, 0, '#C9806F', K0, 0) + loang(0, 0, W, H, '#FFFFFF', 7, .16, 9) + chuto(['Dàn nhân vật'], 54, 140, 96) + T('Chú Bảy mất một cái răng, cả xóm góp ý', 58, 192, 36, '#fff', neo='start')
    mau = ('#CFE3E6', '#F6DCE6', '#FFE6D3', '#DCEBEE', '#FFE3E0', '#FDEBC8', '#F3E4C4', '#DCE6FF')
    for i, (k, t, v, m, a, b, c, kw) in enumerate(ds):
        x = 40 + (i % 4) * 233; y = 236 + (i // 4) * 562; w = 220; IDC[0] += 1; cid = f'nv{IDC[0]}'
        s += R(x + 6, y + 7, w, 536, 24, INK, K0, 0) + R(x, y, w, 536, 24, '#fff', INK, 6) + R(x + 11, y + 11, w - 22, 286, 16, mau[i], K0, 0) + f'<clipPath id="{cid}"><rect x="{x+11}" y="{y+11}" width="{w-22}" height="286" rx="16"/></clipPath><g clip-path="url(#{cid})">'
        z = .82 if k not in ('tu', 'be') else .68; s += nguoi(k, x + w / 2 - (4 if c != 'gio' else 24), y + 160, z if c != 'gio' else z * .9, a, b, c, lat=False, **kw)[0] + '</g>'
        s += T(t, x + w / 2, y + 344, 33, INK, 'tua') + T(v, x + w / 2, y + 376, 27, '#C8402F') + dongbo(m, x + w / 2, y + 412, w - 26, 25, neo='middle', lh=1.18)[0]
    return s + chantrang(so, '#fff')
def tihon(so):
    s = R(-14, -14, W + 28, H + 28, 0, '#E6F2EF', K0, 0) + chuto(['Dàn nhân vật *tí hon*'], 54, 130, 82) + T('Nửa là đồ giả, nửa là hàng xóm thiệt. Nhớ mặt để đọc truyện cho dễ.', 58, 180, 32, neo='start')
    ds = [('imp', 'Trụ implant', 'Bằng titan. Đi xin việc làm chân răng.', 'cuoi', 'cuoito', {}), ('oc', 'Ốc nối', 'Nhỏ xíu mà giữ cả cái mão. Hay chóng mặt.', 'cuoi', 'cuoi', {}), ('mao', 'Mão răng', 'Ai cũng khen đẹp, tưởng có mình nó làm việc.', 'nham', 'cuoi', {}),
          ('cau', 'Cầu răng', 'Bắc qua chỗ trống. Mượn vai hai anh hàng xóm.', 'cuoi', 'cuoito', {}), ('hg', 'Hàm giả', 'Ngày đi làm, tối ngâm nước. Lâu lâu tập bay.', 'nham', 'cuoito', {}), ('rang', 'Răng kế', 'Hiền lành, còn nguyên. Nghe chữ “mài” là run.', 'soc', 'nghien', {}),
          ('xuong', 'Xương ổ răng', 'Có răng thì ở, hết răng thì dọn đi dần.', 'lolang', 'mim', {}), ('hcb', 'Hủy cốt bào', 'Đội tháo dỡ. Dọn xương cũ, xương thất nghiệp.', 'gian', 'cuoito', {}), ('tcb', 'Tạo cốt bào', 'Thợ xây. Đắp xương mới sát vô titan.', 'cuoi', 'cuoito', {}),
          ('xg', 'Xoang hàm', 'Ở tầng trên, thích nhà rộng. Có cái màng mỏng dính.', 'liec', 'cuoi', {}), ('giot', 'Nước bọt', 'Lớp keo tự nhiên giữ hàm giả. Hở là chịu thua.', 'cuoi', 'cuoi', {}), ('vk', 'Vi khuẩn', 'Không ăn được sứ, nhưng thích ở cổ implant.', 'nham', 'cuoito', {})]
    for i, (k, t, m, a, b, kw) in enumerate(ds):
        x = 54 + (i % 3) * 302; y = 214 + (i // 3) * 287; IDC[0] += 1; ck = f'th{IDC[0]}'
        z, dy, dx = {'imp': (.78, 76, 78), 'oc': (.84, 78, 76), 'mao': (.74, 92, 84), 'cau': (.5, 90, 84), 'hg': (.62, 92, 82), 'rang': (.72, 82, 80), 'xuong': (.92, 84, 80), 'hcb': (.8, 90, 82), 'tcb': (.92, 94, 80), 'xg': (.78, 90, 84), 'giot': (.86, 88, 78), 'vk': (.86, 86, 78)}[k]
        s += R(x, y, 288, 272, 22, '#fff', INK, 5) + f'<clipPath id="{ck}"><rect x="{x+3}" y="{y+3}" width="282" height="164" rx="19"/></clipPath><g clip-path="url(#{ck})">' + li(k, x + dx, y + dy, z, a, b, None, **kw)[0] + '</g>'
        s += dongbo(t, x + 164, y + 66, 120, 28, INK, 1.12, ve.Do('paytone-one-*-400-normal.woff2'), 'tua')[0] + dongbo(m, x + 20, y + 190, 254, 26.5, lh=1.2)[0]
    return s + chantrang(so)
def mucluc(so, ms):
    s = R(-14, -14, W + 28, H + 28, 0, '#fff', K0, 0) + R(-14, -14, W + 28, 210, 0, MB, K0, 0) + P('M0,196 H1000', K0, INK, 9) + chuto(['Trong số này'], 54, 132, 94) + G('translate(866,104) rotate(8)', C(0, 0, 74, '#FFE27A', INK, 6) + T('SỐ', 0, -14, 34, INK, 'to') + T('5', 0, 46, 66, INK, 'to')); y = 226
    def dg(tr, t, phu, m, y, cao=71): return R(54, y, 892, cao, 16, mx(diu(m), '#ffffff', .86), INK, 4) + R(54, y, 96, cao, 16, m, INK, 4) + T(str(tr), 102, y + cao / 2 + 15, 40, INK if m == VANG else '#fff', 'to') + T(t, 170, y + (33 if phu else cao / 2 + 11), 32 if len(t) < 44 else 28, INK, 'tua', 'start') + (T(phu, 170, y + 60, 25, '#4A4048', neo='start') if phu else '')
    s += dg(6, 'Bản đồ chỗ mất răng và sơ đồ tìm nhanh', '', TU_, y, 54); y += 64
    for i, m in enumerate(ms): s += dg(tr_(i + 1), f'{i+1}. ' + ' '.join(m.HOI).replace('*', ''), f'Truyện: {m.TUA}', m.MAU, y); y += 79
    for tr, t in ((68, 'Hai ca khó đoán'), (72, 'Mất răng: chọn hướng nào?'), (73, 'Nhầm hoài: 8 cặp dễ lẫn'), (74, 'Đố nhanh 10 câu, đáp án có giải thích'), (78, 'Từ điển bỏ túi và nguồn')): s += dg(tr, t, '', TU_, y, 44); y += 50
    return s + chantrang(so)
def bando(so, ms):
    s = R(-14, -14, W + 28, H + 28, 0, '#F8E9E3', K0, 0); yt, yd = 508, 806
    s += R(-14, 190, W + 28, 160, 0, '#CDE6F1', K0, 0) + P(f'M-14,{250} C{120},{330} {260},{372} {430},{372} C{640},{372} {760},{330} 1014,{236} V{yt} H-14 Z', XUONG, '#B8955A', 7) + P(f'M-14,{yt-46} C{300},{yt-52} {700},{yt-40} 1014,{yt-46} V{yt} C{700},{yt+8} {300},{yt-6} -14,{yt} Z', NUOU, INK, 7) + T('xoang hàm', 500, 286, 36, INK)
    s += rtrenv(260, yt, .92) + rtrenv(500, yt + 26, .96, 0, '#FFE9C9') + rtrenv(745, yt, .92)
    s += P(f'M-14,{yd} C200,{yd-10} 700,{yd+8} 1014,{yd} V1440 H-14 Z', NUOU, INK, 7) + P(f'M-14,{yd+48} C200,{yd+40} 700,{yd+56} 1014,{yd+48} V1130 C700,1140 300,1124 -14,1132 Z', XUONG, '#B8955A', 6) + rmol(250, yd + 4, .96, 7) + rmol(750, yd, .96)
    r = random.Random(5); s += ''.join(E(20 + 960 * r.random(), 1010 + 100 * r.random(), 11, 7, '#D9BE82', K0, 0) for _ in range(22))
    d = 'M-14,1072 C200,1050 380,1096 560,1078 C760,1060 860,1088 1014,1070'; s += P(d, K0, INK, 42) + P(d, K0, '#FFFDF4', 34) + P(d, K0, '#F3C95B', 18) + P(d, K0, '#D9574E', 6)
    s += rangimp(500, yd, yd + 50, 40, 176, 84, 124, 6) + P(f'M{420},{yd-22} C{408},{yd-4} {424},{yd+22} {452},{yd+30} L{446},{yd-4} Z', '#E6D27F', INK, 5) + vk_(404, yd - 34, 1.4)
    s += R(-14, 1150, W + 28, 300, 0, '#7E3A48', K0, 0) + P('M-14,1150 H1014', K0, INK, 7) + hamgiav(500, 1262, 330, 1, 6) + P('M322,1206 q-22,-14 -30,-38 M678,1206 q22,-14 30,-38', K0, '#F8D4CE', 7)
    s += R(0, -14, W, 212, 0, '#F8E9E3', K0, 0) + chuto(['Bản đồ *chỗ mất răng*'], 54, 126, 84) + T('Mười câu hỏi nằm ở đâu trong miệng? Lật theo số trang.', 58, 178, 33, neo='start')
    s += L('45', 750, yd - 26, 34, 'middle', dam=800) + L('47', 250, yd - 26, 34, 'middle', dam=800) + L('16', 500, yt + 62, 34, 'middle', dam=800) + L('ống thần kinh', 210, 1126, 23, 'middle', dam=800)
    ds = [(6, 330, 366, 88, 392, 'Thiếu xương'), (1, 440, 590, 88, 582, 'Mất một răng'), (8, 402, 786, 88, 680, 'Viêm quanh implant'), (7, 250, 980, 88, 960, 'Bệnh nền'), (9, 350, 1262, 88, 1262, 'Hàm lỏng'), (2, 548, 706, 912, 560, 'Ba cách trồng'), (3, 806, 752, 912, 700, 'Mài răng kế'), (10, 516, 832, 912, 838, 'Xài bao lâu'), (4, 536, 900, 912, 960, 'Implant là gì'), (5, 528, 1000, 912, 1214, 'Đợi mấy tháng')]
    for n, x, y, X_, Y_, t in ds: m = ms[n - 1].MAU; s += P(f'M{X_},{Y_} L{x},{y}', K0, INK, 7) + P(f'M{X_},{Y_} L{x},{y}', K0, m, 3) + C(x, y, 9, m, INK, 4)
    for n, x, y, X_, Y_, t in ds:
        m = ms[n - 1].MAU; w = max(TAY.w(t, 29), TAY.w(f'trang {tr_(n)}', 25)) + 96; x0 = 24 if X_ < 400 else 976 - w
        s += R(x0, Y_ - 38, w, 76, 18, '#fff', INK, 5) + C(x0 + 38, Y_, 27, m, INK, 5) + T(str(n), x0 + 38, Y_ + 11, 31, INK if m == VANG else '#fff', 'to') + T(t, x0 + 74, Y_ - 4, 29, neo='start') + T(f'trang {tr_(n)}', x0 + 74, Y_ + 25, 25, '#C8402F', neo='start')
    return s + R(0, 1362, W, 60, 0, '#fff', K0, 0, 'opacity=".9"') + chantrang(so)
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
    s += kq(222, [('Đau tăng, sưng, có mủ, tê môi không hết', 'Gọi bác sĩ ngay. Xem trang 37', '#C8402F')], 82) + hoi(222, 'Mới cắm implant và thấy lạ?') + co(262) + ko(384, 44)
    s += hoi(446, 'Răng giả đang mang bị trục trặc?') + co(521) + kq(330, [('Hàm tháo lắp lỏng, cấn', q(9), XANH), ('Nướu quanh implant chảy máu', q(8), '#3B4392'), ('Răng implant lúc lắc', 'Ca khó đoán số 2, trang 70', M), ('Hàm dán, không tháo ra được', 'Ca khó đoán số 1, trang 68', M)]) + ko(608, 76)
    s += hoi(700, 'Mới mất răng, chưa biết làm gì?', 150) + co(770) + kq(678, [('Có cần trồng không?', q(1), '#E0322B'), ('Có mấy cách để chọn?', q(2), BACHA)], 72) + ko(862, 56)
    s += hoi(934, 'Đang tính một cách cụ thể?', 150) + co(1006) + kq(850, [('Làm cầu răng, sợ mài răng kế', q(3), VANG), ('Muốn hiểu implant là gì', q(4), '#1398C7'), ('Nghe nói thiếu xương', q(6), '#5F6B7E'), ('Tiểu đường, hút thuốc, loãng xương', q(7), CAM)], 72) + ko(1096, 56)
    s += R(60, 1175, 320, 130, 26, INK, K0, 0) + R(54, 1168, 320, 130, 26, '#fff', INK, 6) + dongbo('Vậy là bạn chỉ tò mò. Tốt quá!', 214, 1222, 280, 31, neo='middle', lh=1.14)[0] + mui(384, 1234, 74, 0, '#17B794', 11) + kq(1186, [('Cắm rồi sao phải đợi?', q(5), '#C8388B'), ('Trồng xong xài được bao lâu?', q(10), TIM)], 72)
    return s + chantrang(so)
TENTRA = ('Mất răng: chọn hướng nào?', 'Bảng tra')
TRA = '''
Bảng này gợi ý **hướng hay nghĩ tới trước**, không phải chỉ định. Quyết định cuối cùng cần khám, phim và ý của người bệnh.
|Tình huống|Hướng hay nghĩ tới|Để ý điều gì?|Trang|
|Mất răng cối cuối, nhai vẫn êm|Theo dõi|Răng đối diện có trồi không|8|
|Mất một răng, hai răng kế còn nguyên|Implant|Đủ xương, không có gì phải hoãn|14, 26|
|Mất một răng, hai răng kế cần bọc mão|Cầu răng|Tủy và nha chu của răng trụ|20|
|Mất răng cửa ở người trẻ, răng kế nguyên|Cầu dán, hoặc implant khi đã hết lớn|Men còn đủ để dán|20|
|Mất nhiều răng, ngại phẫu thuật|Hàm khung tháo lắp|Răng còn lại có chắc không|14|
|Mất hết răng hàm dưới, hàm cứ lỏng|Hàm phủ trên hai implant|Chi phí, khả năng làm sạch|56|
|Hàm trên sau, xương thấp dưới xoang|Implant ngắn, nâng xoang, hoặc cầu|Tình trạng xoang hàm|38|
|Đường huyết đang cao, nha chu nặng|Chữa cho ổn trước, mang **hàm tạm**|HbA1c, chảy máu nướu|44|
|Đang truyền thuốc chống tiêu xương liều ung thư|Tránh implant, tránh nhổ răng nếu được|Hội ý bác sĩ ung bướu|44|
|Trẻ mất răng vĩnh viễn|Hàm giữ khoảng, cầu dán, chỉnh nha|Implant phải chờ hết lớn|62|
# Sáu câu nên hỏi trước khi gật đầu làm răng
1) Trường hợp của tôi có **mấy cách**, nếu chưa làm gì thì sao?
2) Có phải **mài răng lành** không? Mấy cái?
3) Người làm có **giấy phép hành nghề** không? Dùng vật liệu gì, hãng nào?
4) Làm mấy lần hẹn, mất bao lâu, **tổng chi phí** gồm những gì?
5) Sau này **chải và luồn chỉ** chỗ đó bằng cách nào?
6) Hỏng thì sửa ra sao, **bảo hành** phần nào, điều kiện gì?
!noi tu:lolang:noi | Phải chi tui đọc bảng này trước khi ghé đầu hẻm.
'''
CAP = [('Trụ implant', 'Nằm trong xương, thay chân răng.', 'Mão răng', 'Phần nhìn thấy, thay thân răng.'),
 ('Vững sơ cấp', 'Nhờ ren bấu vào xương cũ. Có ngay, rồi giảm dần.', 'Vững thứ cấp', 'Nhờ xương mới dính vào titan. Tăng dần qua nhiều tuần.'),
 ('Viêm niêm mạc quanh implant', 'Chỉ viêm mô mềm, xương còn nguyên. Lành lại được.', 'Viêm quanh implant', 'Viêm kèm mất xương. Khó chữa hơn nhiều.'),
 ('Lỏng ốc nối', 'Mão lắc, trụ vững, xương bình thường. Siết hoặc thay ốc.', 'Mất tích hợp xương', 'Cả trụ lắc, viền đen dọc ren trên phim. Phải lấy trụ ra.'),
 ('Tồn tại (survival)', 'Răng còn trong miệng, có thể đã phải sửa.', 'Thành công (success)', 'Còn trong miệng và không gặp trục trặc gì.'),
 ('Cầu thường', 'Mài nhỏ răng kế, giữ bằng hình dạng cùi và xi măng.', 'Cầu dán', 'Mài rất ít, giữ bằng keo dán vào men.'),
 ('Đệm hàm', 'Thêm nhựa vào mặt trong. Răng và khớp cắn giữ nguyên.', 'Làm hàm mới', 'Lấy dấu lại từ đầu khi răng đã mòn, cắn đã lệch.'),
 ('GTR', 'Tái sinh mô nha chu quanh răng thật.', 'GBR', 'Chỉ tạo xương, cho sống hàm và implant.')]
NHAM = '<p>Đọc cột trái, che cột phải và tự nói điểm khác nhau. Nói được trong một câu là đã nhớ.</p>\n<div class="caps">' + cap(CAP) + '</div>'
DO = [
 ('Nữ 62 tuổi, mất răng 17 và 37 đã lâu. Còn đủ răng cối nhỏ, răng 16, 26, 36, 46. Nhai êm, không thấy phiền. Hướng nào hợp lý nhất?', ['Bắt buộc cắm hai implant', 'Làm hàm tháo lắp ngay vì xương sẽ tiêu', 'Không bắt buộc phục hình, theo dõi định kỳ', 'Nhổ luôn răng đối diện để khỏi trồi'], 'C', 'Mất răng cối cuối mà nhai êm thì theo dõi là lựa chọn đúng. Cần ghi lại vị trí răng đối diện để so về sau.', 1),
 ('Nam 45 tuổi mất răng 36. Răng 35 và 37 đều trám rất lớn, có đường nứt, cần bọc mão. Tủy và nha chu tốt. Anh ngại phẫu thuật. Cách nào hợp nhất?', ['Cầu răng 35–37', 'Cầu dán tựa vào men răng 37', 'Hàm nhựa dán cố định vào hai răng kế', 'Chờ hai năm rồi tính'], 'A', 'Hai răng kế đằng nào cũng phải bọc mão, nên dùng làm trụ cầu là hợp lý, khỏi phẫu thuật.', 2),
 ('Một cầu dán hai cánh bị **bong một cánh** mà người bệnh không hay biết. Nguy cơ đáng lo nhất là gì?', ['Răng đối diện chết tủy', 'Viêm xoang hàm', 'Nhịp cầu dài ra', 'Sâu răng âm thầm dưới cánh đã bong'], 'D', 'Cánh bong tạo khe đọng mảng bám mà cầu vẫn đứng yên nhờ cánh kia. Đó là lý do cầu dán tựa một răng thường được ưa hơn.', 3),
 ('Mão implant 46 chạm đậm bằng răng thật ngay khi cắn **nhẹ**. Vì sao vẫn phải chỉnh?', ['Sứ mềm hơn men nên sẽ mòn hết', 'Răng thật lún khi cắn mạnh, implant thì không, nên implant sẽ gánh nhiều hơn', 'Implant sẽ tự trồi lên theo thời gian', 'Tủy trong implant dễ viêm'], 'B', 'Răng thật có dây chằng nha chu nên lún vài chục µm. Implant dính thẳng vào xương, gần như không lún.', 4),
 ('Tuần thứ ba sau khi cắm implant, máy đo cho độ vững **thấp hơn ngày cắm**. Không đau, không lung lay, nướu lành tốt. Bạn làm gì?', ['Giữ kế hoạch, dặn tránh lực, đo lại sau', 'Lấy implant ra ngay', 'Gắn mão liền để kích thích xương', 'Kê kháng sinh mười ngày'], 'A', 'Đây là khúc trũng khi vững sơ cấp giảm mà vững thứ cấp chưa lên kịp. Hay gặp, chỉ cần tránh lực và theo dõi.', 5),
 ('Người bệnh hỏi: “Nhổ răng xong nhét bột xương vô là khỏi lo tiêu xương phải không?” Câu trả lời đúng nhất?', ['Đúng, xương sẽ giữ nguyên', 'Không, ghép xương không có tác dụng gì', 'Giúp bớt tiêu một phần, vẫn có thể phải ghép thêm lúc cắm', 'Không cần, uống canxi là đủ'], 'C', 'Bảo tồn sống hàm làm giảm phần xương mất đi, không ngăn được hoàn toàn. Cochrane xếp chứng cứ ở mức rất thấp.', 6),
 ('Nữ 68 tuổi, ung thư vú di căn xương, **tuần sau bắt đầu truyền zoledronate liều cao**. Răng 46 hư, không giữ được. Nên làm gì?', ['Truyền sáu tháng rồi hãy nhổ', 'Nhổ và dọn ổ nhiễm trùng trước, hội ý bác sĩ ung bướu về ngày bắt đầu truyền', 'Nhổ và cắm implant trong lúc đang truyền', 'Khuyên bỏ thuốc'], 'B', 'Can thiệp vào xương nên xong trước khi bắt đầu thuốc liều ung thư. Không trì hoãn điều trị ung thư khi chưa hội ý.', 7),
 ('Implant gắn răng ba năm. Nướu đỏ, chảy máu khi đo. Túi 4 mm như ngày gắn răng, xương trên phim **không thay đổi**. Chẩn đoán?', ['Viêm quanh implant', 'Mô quanh implant khỏe', 'Mất tích hợp xương', 'Viêm niêm mạc quanh implant'], 'D', 'Có chảy máu nhưng không mất thêm xương là viêm niêm mạc. Làm sạch tốt thì lành lại được.', 8),
 ('Cụ bà đeo hàm trên toàn bộ cả ngày lẫn đêm. Vòm miệng **đỏ đúng khuôn hàm**. Bà muốn lấy dấu làm hàm mới ngay hôm nay. Bạn khuyên sao?', ['Lấy dấu luôn cho kịp', 'Kê amoxicillin rồi lấy dấu', 'Tháo hàm ban đêm, chữa viêm cho lành rồi mới lấy dấu', 'Bôi nhiều keo dán hàm'], 'C', 'Niêm mạc đang phù mà lấy dấu thì hàm mới sẽ không khít khi hết phù. Phải cho mô nghỉ và lành trước.', 9),
 ('Tờ quảng cáo ghi “tỷ lệ tồn tại 95% sau 5 năm”. Hiểu thế nào là đúng?', ['95% người không gặp trục trặc gì', '95% răng vẫn còn trong miệng, có thể đã từng phải sửa', 'Mỗi người có 95% cơ hội dùng trọn đời', '5% người chắc chắn bị viêm quanh implant'], 'B', 'Tồn tại chỉ nói là còn. Muốn biết có êm không thì phải coi tỷ lệ thành công hoặc tỷ lệ biến chứng.', 10)]
phu2.DO = DO; dohtml, dapan = phu2.dohtml, phu2.dapan
TD = [('Bảo tồn sống hàm', 'ghép vật liệu vào ổ răng lúc nhổ', 'alveolar ridge preservation'), ('Bisphosphonate', 'thuốc kìm hủy cốt bào, trị loãng xương', 'bisphosphonate'), ('Cầu dán', 'cầu răng dán vào men răng kế', 'resin-bonded bridge'), ('Cầu răng', 'răng giả cố định tựa lên răng kế', 'fixed dental prosthesis'), ('CBCT', 'phim cắt lớp chùm tia hình nón', 'cone-beam CT'), ('Cung răng ngắn', 'mất răng cối lớn mà vẫn nhai đủ', 'shortened dental arch'), ('Đệm hàm', 'thêm nhựa vào mặt trong hàm giả', 'relining'), ('GBR', 'tái sinh xương có màng che', 'guided bone regeneration'), ('Hàm phủ', 'hàm tháo lắp bấm lên implant', 'overdenture'),
 ('Hủy cốt bào', 'tế bào làm tiêu xương', 'osteoclast'), ('Lực vặn', 'lực xoay khi siết implant hoặc ốc', 'insertion torque'), ('Mão răng', 'lớp bọc thay thân răng', 'crown'), ('MRONJ', 'hoại tử xương hàm do thuốc', 'medication-related osteonecrosis of the jaw'), ('Nâng xoang', 'nâng màng xoang, ghép xương bên dưới', 'sinus floor elevation'), ('Nhịp cầu', 'răng giả ở giữa cầu', 'pontic'), ('Răng trồi', 'răng mọc quá mặt nhai do mất răng đối', 'overeruption'), ('Răng trụ', 'răng đỡ cầu', 'abutment tooth'), ('Tải lực tức thì', 'gắn răng trong vòng một tuần', 'immediate loading'),
 ('Tạo cốt bào', 'tế bào đắp xương mới', 'osteoblast'), ('Tích hợp xương', 'xương sống tiếp xúc thẳng với implant', 'osseointegration'), ('Trụ nối', 'đoạn nối implant với mão', 'abutment'), ('Viêm miệng do hàm giả', 'niêm mạc đỏ dưới nền hàm', 'denture stomatitis'), ('Viêm niêm mạc quanh implant', 'viêm mô mềm, chưa mất xương', 'peri-implant mucositis'), ('Viêm quanh implant', 'viêm kèm mất xương quanh implant', 'peri-implantitis'), ('Vững sơ cấp', 'vững nhờ ren bấu xương lúc cắm', 'primary stability'), ('Xoang hàm', 'hốc chứa khí trên răng cối trên', 'maxillary sinus')]
phu2.TD = [(a, b) for a, b, c in TD]; phu2.EN = [c for a, b, c in TD]; tudien = phu2.tudien
_P = 'Pjetursson BE và cs. Clin Oral Implants Res 2007;18(Suppl 3):97–113. So sánh cầu răng và răng trên implant.'; _T = 'Thoma DS và cs. Clin Oral Implants Res 2017;28:1421–1432. Cầu dán sau 5 và 10 năm.'; _J = 'Jung RE và cs. Clin Oral Implants Res 2008;19:119–130. Mão đơn trên implant sau 5 năm.'
NGUON = [
 ['Craddock HL, Youngson CC. Br Dent J 2004;196:341–348. Răng trồi khi mất răng đối diện.', 'Kiliaridis S và cs. Int J Prosthodont 2000;13:480–486. Răng cối không có răng đối diện.', 'Shugars DA và cs. J Am Dent Assoc 2000;131:1317–1323. Hậu quả khi không thay một răng sau.', 'Schierz O và cs. J Evid Based Dent Pract 2021;21:101622. Cung răng ngắn, theo dõi 15 năm.'],
 [_P], ['Pjetursson BE 2007, như câu 2.', _T],
 ['Albrektsson T và cs. Acta Orthop Scand 1981;52:155–170. Tích hợp xương.', 'Kim Y và cs. Clin Oral Implants Res 2005;16:26–35. Khớp cắn trên implant.'],
 ['Huang H và cs. J Oral Biol Craniofac Res 2020;10:629–638. Độ vững implant (tổng quan).', 'Ersanli S và cs. J Periodontol 2005;76:1066–1071. Đo độ vững theo thời gian.', 'Esposito M và cs. Cochrane Database Syst Rev 2013;3:CD003878. Thời điểm gắn răng.', 'Javed F và cs. Interv Med Appl Sci 2013;5:162–167. Vai trò của vững sơ cấp.'],
 ['Tan WL và cs. Clin Oral Implants Res 2012;23(Suppl 5):1–21. Sống hàm sau nhổ răng.', 'Van der Weijden F và cs. J Clin Periodontol 2009;36:1048–1058. Xương ổ sau nhổ răng.', 'Atieh MA và cs. Cochrane Database Syst Rev 2021;4:CD010176. Bảo tồn sống hàm.', 'Materials 2022;15:4722. Implant ngắn so với nâng xoang, 5 năm.', 'J Pers Med 2023;13:169. Implant ngắn so với nâng xoang, từ 5 năm.'],
 ['Chrcanovic BR và cs. J Dent 2015;43:487–498. Thuốc lá và implant.', 'Mustapha AD và cs. Medicina 2022;58:39. Thuốc lá và implant (cập nhật).', 'Chen H và cs. PLoS One 2013;8:e71955. Thuốc lá, xạ trị, đái tháo đường, loãng xương.', 'Ruggiero SL và cs. J Oral Maxillofac Surg 2022;80:920–943. MRONJ, bản 2022 của AAOMS.', 'Nhóm chuyên gia hoại tử xương hàm. Endocr Pract 2025;31:686–698. Thuốc loãng xương và implant.'],
 ['Berglundh T và cs. J Clin Periodontol 2018;45(Suppl 20):S286–S291. Đồng thuận 2017 về bệnh quanh implant.', 'Derks J, Tomasi C. J Clin Periodontol 2015;42(Suppl 16):S158–S171. Tỷ lệ mắc.', 'Diaz P và cs. BMC Oral Health 2022;22:449. Tỷ lệ viêm quanh implant.', 'Herrera D và cs. J Clin Periodontol 2023;50(Suppl 26):4–76. Hướng dẫn của châu Âu.'],
 ['Iinuma T và cs. J Dent Res 2015;94(3 Suppl):28S–36S. Đeo hàm lúc ngủ và viêm phổi.', 'Duyck J và cs. PLoS One 2016;11:e0145837. Bảo quản hàm qua đêm.', 'Felton D và cs. J Prosthodont 2011;20(Suppl 1):S1–S12. Chăm sóc hàm toàn bộ.', 'Thomason JM và cs. Br Dent J 2009;207:185–186. Đồng thuận York.', 'Tallgren A. J Prosthet Dent 1972;27:120–132. Tiêu sống hàm, 25 năm.'],
 ['Pjetursson BE 2007, như câu 2.', 'Thoma DS 2017, như câu 3.', 'Howe MS và cs. J Dent 2019;84:9–21. Trụ implant sau 10 năm.', 'Kupka JR và cs. Clin Oral Investig 2024;28:541. Trụ implant sau 20 năm.', 'Pjetursson BE và cs. Clin Oral Implants Res 2012;23(Suppl 6):22–38. Cầu trên implant.', _J],
 ['Luật Khám bệnh, chữa bệnh số 15/2023/QH15.', 'Jung RE 2008, như câu 10.', 'Lee KY và cs. J Korean Assoc Oral Maxillofac Surg 2020;46:133–142. Lỏng ốc nối.']]
phu2.NGUON = NGUON
def nguon(ms): return phu2.nguon(ms).replace('lấy theo giáo trình của Ôn Luyện Nha Khoa.', 'lấy theo giáo trình của Ôn Luyện Nha Khoa và kiến thức phục hình, implant thường dạy. Nhiều nguồn tiếng Anh được đọc ở bản tóm tắt.')
def biasau():
    s = tia(-14, -14, W + 28, H + 28, '#8FBFD8', '#C3DDE9', .5, .42, 26)
    s += R(54, 50, 892, 560, 0, '#fff', INK, 8) + f'<clipPath id="bs"><rect x="54" y="50" width="892" height="560"/></clipPath><g clip-path="url(#bs)">' + boi('quan', 54, 50, 892, 560) + nguoi('bay', 220, 420, .98, 'cuoi', 'noi', 'gio', do='mia', lat=False)[0] + nguoi('be', 510, 440, .88, 'gian', 'noi', 'chingang', lat=True)[0] + nguoi('tam', 790, 420, .98, 'cuoi', 'cuoito', 'gio', do='hamgia', lat=True)[0] + '</g>' + R(54, 50, 892, 560, 0, K0, INK, 8)
    for B, t, mg in (((84, 100, 380, 196), 'Cắn có một miếng thôi mà con!', (226, 430)), ((420, 200, 640, 290), 'Ngoại bỏ xuống liền!', (500, 440)), ((610, 96, 926, 188), 'Đưa đây, răng tui tháo ra được nè!', (780, 420))): s += bongbong(B, can(tu(t), 31, 2), mg, {})
    s += chuto(['Số sau bạn muốn hỏi gì?'], 500, 706, 66, neo='middle')
    for i, (t, p) in enumerate((('Lấy tủy rồi sao vẫn nhức?', 'nội nha, quanh chóp, ống tủy sót'), ('Răng sữa sâu có cần trám?', 'răng trẻ em, mầm răng, giữ khoảng'), ('Niềng răng có làm yếu răng?', 'dịch chuyển răng, tiêu chân răng, hàm duy trì'))):
        y = 748 + i * 104; s += R(54, y, 892, 90, 20, '#fff', INK, 6) + R(80, y + 23, 44, 44, 9, '#FFE27A', INK, 5) + T(t, 150, y + 43, 34, INK, 'tua', 'start') + T(p, 150, y + 74, 27, '#4A4048', neo='start')
    s += R(54, 1068, 892, 180, 20, '#FFE27A', INK, 6) + T('Bảy ngày làm sạch kẽ răng và gầm cầu, tô vào ô:', 84, 1112, 32, neo='start')
    for i, d in enumerate(('T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'CN')): x = 226 + i * 102; s += T(d, x + 26, 1152, 28) + R(x, 1162, 52, 32, 7, '#fff', INK, 4) + R(x, 1202, 52, 32, 7, '#fff', INK, 4)
    s += T('Chải', 84, 1187, 28, neo='start') + T('Luồn chỉ', 84, 1227, 28, neo='start')
    return s + logo(54, 1282, 92, 6) + f'<text class="tua" x="168" y="1326" font-size="44" fill="{INK}">Ôn Luyện Nha Khoa</text>' + T('Vì Răng? · Số 5 · Tài liệu mang tính tham khảo', 168, 1364, 30, INK, neo='start')
