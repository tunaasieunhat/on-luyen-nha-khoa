# Trang phụ của số 3
import importlib.util
from rk import *
from khuonmau import chuto, logo, chantrang
from giai import ct, mix as mx
import ve
_s = importlib.util.spec_from_file_location('phu2', D + '/so2/phu.py'); phu2 = importlib.util.module_from_spec(_s); _s.loader.exec_module(phu2)
dongbo, cap, CSSPHU = phu2.dongbo, phu2.cap, phu2.CSSPHU + '.ng{columns:2;column-gap:6mm;font-size:7.5pt}.ng h4{break-after:avoid}.ng li{break-inside:avoid;margin:0 0 .5mm}'
from ca import DAPCA
tr_ = lambda n: 8 + 6 * (n - 1)
NGO = '''
> “Vì răng?” là cách người miền Trung hỏi “vì sao?”. Tạp chí này hỏi vì sao về cái răng, nên lấy luôn tên đó.
# Vì sao số này nói về răng khôn?
Nó là cái răng tới trễ nhất, làm phiền nhiều nhất và bị đồn đoán nhiều nhất. Nhổ hàm trên có mù mắt không? Có xô răng cửa không? Không đau thì có nhổ không? Bệnh nhân hỏi hoài, mà sách thì mỗi chỗ nói một chút.
Số này có một điều khác: **người đau răng là Men**. Sinh viên nha khoa mà bị răng khôn hành ngay đêm trước ngày thi. Đi hết mười câu hỏi là đi hết hành trình của cái răng 48 đó, từ lúc nằm nghiêng cho tới lúc nằm trên khay.
# Mỗi câu hỏi có gì?
|Phần|Số trang|Đọc để làm gì|
|**Truyện tranh**|3|Hiểu cơ chế bằng hình, nhớ lâu|
|**Nói cho đúng**|2|Thuật ngữ chuẩn, hình, bảng, số liệu có nguồn|
|**Ra phòng khám**|1|Ca ngắn, các bước làm đúng, hiểu lầm hay gặp|
Có vài chỗ y văn còn tranh cãi, như chuyện nhổ phòng ngừa. Ở những chỗ đó tạp chí nói rõ là còn tranh cãi, và cho bạn xem số liệu của hai phía.
# Đọc theo nhu cầu
1) Đang đau hoặc vừa nhổ xong: lật thẳng tới trang 7, rồi trang 72.
2) Sắp đi lâm sàng: đọc các trang “Ra phòng khám” trước.
3) Sắp thi: đọc truyện, che phần giải thích lại và tự kể cơ chế.
!noi tuy:cuoi:cuoito | Tạp chí để học và ôn. Khi điều trị thật, các em theo phác đồ của cơ sở và lời thầy cô nhé.
!noi men:lolang:meo | Còn tui thì đau giùm mọi người số này…
'''
def the(so, nenm, tua_, phu, ds, mau, chu='#fff'):
    s = R(-14, -14, W + 28, H + 28, 0, nenm, K0, 0) + loang(0, 0, W, H, '#FFFFFF', 7, .16, 9) + chuto([tua_], 54, 140, 96) + T(phu, 58, 192, 36, chu, neo='start')
    for i, (k, t, v, m, a, b, c, kw) in enumerate(ds):
        x = 40 + (i % 4) * 233; y = 236 + (i // 4) * 562; w = 220; IDC[0] += 1; cid = f'nv{IDC[0]}'
        s += R(x + 6, y + 7, w, 536, 24, INK, K0, 0) + R(x, y, w, 536, 24, '#fff', INK, 6) + R(x + 11, y + 11, w - 22, 286, 16, mau[i], K0, 0) + f'<clipPath id="{cid}"><rect x="{x+11}" y="{y+11}" width="{w-22}" height="286" rx="16"/></clipPath><g clip-path="url(#{cid})">'
        s += (nguoi(k, x + w / 2 - 4, y + 160, .82 if k not in ('tu', 'be') else .68, a, b, c, lat=False, **kw)[0] if k else P(f'M{x+34},{y+300} C{x+30},{y+226} {x+66},{y+214} {x+w/2},{y+212} C{x+w-66},{y+214} {x+w-30},{y+226} {x+w-34},{y+300} Z', '#C9C0B2', INK, 6, 'stroke-dasharray="16 11"') + C(x + w / 2, y + 142, 66, '#E4DCCD', INK, 6, 'stroke-dasharray="16 11"') + T('?', x + w / 2, y + 172, 88, INK, 'tua')) + '</g>'
        s += T(t, x + w / 2, y + 344, 33, INK, 'tua') + T(v, x + w / 2, y + 376, 27, '#C8402F') + dongbo(m, x + w / 2, y + 412, w - 26, 25, neo='middle', lh=1.18)[0]
    return s + chantrang(so, chu)
def nhanvat(so):
    ds = [('men', 'Men', 'Bệnh nhân kỳ này', 'Sinh viên nha khoa. Chủ nhân răng 48 nằm nghiêng.', 'lolang', 'meo', 'omma', dict(them=('sung:#E6B48A',))), ('nga', 'Ngà', 'Sinh viên, phụ mổ', 'Đọc phim giỏi. Thích ghẹo Men lúc Men không nói lại được.', 'cuoi', 'cuoito', 'chi', {}), ('tuy', 'Cô Tủy', 'Bác sĩ', 'Không có cái răng khôn nào mà vẫn khôn nhất nhóm.', 'thuong', 'cuoi', 'chong', {}), ('ship', 'Anh Shipper', 'Giao hàng', 'Không đau là không nhổ. Nhổ xong là quên lời dặn.', 'cuoi', 'cuoito', 'cam', dict(do='trasua')),
          ('bay', 'Chú Bảy', 'Bệnh nhân ruột', 'Sợ mù mắt nên đeo kính đen đi nhổ răng.', 'thuong', 'cuoi', 'gio', dict(them=('kinhden',))), ('tu', 'Cô Tư', 'Bán chè đầu hẻm', 'Khách mời của ca khó đoán số 1.', 'thuong', 'cuoi', 'cam', dict(do='che')), ('be', 'Bé Na', 'Năm tuổi', 'Hỏi một câu mà cả nhóm phải trả lời suốt 80 trang.', 'to', 'cuoito', 'chi', {}), (None, 'Bạn', 'Người đang đọc', 'Đang có mấy cái răng khôn?', '', '', '', {})]
    return the(so, '#D98A6C', 'Dàn nhân vật', 'Kỳ này Men đổi vai, ngồi ghế bệnh nhân', ds, ('#DCE6FF', '#D6F5EC', '#FFE3E0', '#FFE6D3', '#DCEBEE', '#EDE3FB', '#FBE3EA', '#FFF0C2'))
def tihon(so):
    s = R(-14, -14, W + 28, H + 28, 0, '#FBF1D8', K0, 0) + chuto(['Dàn nhân vật *tí hon*'], 54, 130, 82) + T('Họ sống trong hàm của bạn. Nhớ mặt để đọc truyện cho dễ.', 58, 180, 32, neo='start')
    ds = [('khon', 'Răng khôn', 'Răng số 8. Tới trễ nhất, đội mũ cử nhân nhưng chưa chắc khôn.', 'liec', 'nhech', {}), ('rang', 'Răng 7', 'Hàng xóm sát vách, bị dựa lưng mỗi ngày.', 'gian', 'mim', {}), ('cua', 'Răng cửa', 'Chen nhau rồi đi tìm người đổ lỗi.', 'lolang', 'noi', {}),
          ('trum', 'Lợi trùm', 'Vạt nướu che một nửa răng khôn. Che cho ai thì không rõ.', 'nham', 'cuoi', {}), ('vk', 'Vi khuẩn', 'Mở tiệc ở những chỗ bàn chải không tới.', 'cuoi', 'cuoito', {}), ('bc', 'Bạch cầu', 'Đội cứu hộ. Tới đâu là sưng tới đó.', 'gian', 'cuoito', {}),
          ('ad', 'Dây thần kinh', 'Thần kinh răng dưới. Lo cảm giác môi, cằm, nằm dưới chân răng khôn.', 'lim', 'noi', {}), ('xg', 'Xoang hàm', 'Phòng trống phía trên răng cối hàm trên.', 'cuoi', 'cuoito', {}), ('xuong', 'Xương ổ răng', 'Ôm chân răng. Sợ bị khoan, sợ bị lạnh.', 'thuong', 'cuoi', {}),
          ('mau', 'Cục máu đông', 'Cái nắp của ổ răng. Ghét ống hút và khói thuốc.', 'nham', 'cuoi', {}), ('giot', 'Dịch viêm', 'Chở đồ sửa chữa tới, đông quá thì thành sưng.', 'cuoi', 'cuoito', dict(mau='#F2C1B4')), ('mk', 'Mũi khoan', 'Chuyên chia cái lớn thành cái nhỏ. Luôn đi cùng nước.', 'nham', 'cuoi', {})]
    for i, (k, t, m, a, b, kw) in enumerate(ds):
        x = 54 + (i % 3) * 302; y = 214 + (i // 3) * 287; IDC[0] += 1; ck = f'th{IDC[0]}'
        z, dy = {'khon': (.66, 98), 'rang': (.7, 82), 'cua': (.74, 78), 'trum': (.72, 96), 'mk': (.74, 112), 'ad': (.72, 80), 'xuong': (.92, 84), 'mau': (.86, 84), 'xg': (.7, 86)}.get(k, (.86, 84))
        s += R(x, y, 288, 272, 22, '#fff', INK, 5) + f'<clipPath id="{ck}"><rect x="{x+3}" y="{y+3}" width="282" height="158" rx="19"/></clipPath><g clip-path="url(#{ck})">' + li(k, x + 76, y + dy, z, a, b, 'xuong' if k == 'ad' else None, **kw)[0] + '</g>'
        s += dongbo(t, x + 152, y + 66, 130, 29, INK, 1.12, ve.Do('paytone-one-*-400-normal.woff2'), 'tua')[0] + dongbo(m, x + 20, y + 188, 254, 26.5, lh=1.2)[0]
    return s + chantrang(so)
def mucluc(so, ms):
    s = R(-14, -14, W + 28, H + 28, 0, '#fff', K0, 0) + R(-14, -14, W + 28, 210, 0, '#C9604F', K0, 0) + P('M0,196 H1000', K0, INK, 9) + chuto(['Trong số này'], 54, 132, 94) + G('translate(866,104) rotate(8)', C(0, 0, 74, '#FFE27A', INK, 6) + T('SỐ', 0, -14, 34, INK, 'to') + T('3', 0, 46, 66, INK, 'to')); y = 226
    def dg(tr, t, phu, m, y, cao=71): return R(54, y, 892, cao, 16, mx(diu(m), '#ffffff', .86), INK, 4) + R(54, y, 96, cao, 16, m, INK, 4) + T(str(tr), 102, y + cao / 2 + 15, 40, INK if m == VANG else '#fff', 'to') + T(t, 170, y + (33 if phu else cao / 2 + 11), 32 if len(t) < 44 else 29, INK, 'tua', 'start') + (T(phu, 170, y + 60, 25, '#4A4048', neo='start') if phu else '')
    s += dg(6, 'Bản đồ răng khôn và sơ đồ tìm nhanh', '', '#4A4660', y, 54); y += 64
    for i, m in enumerate(ms): s += dg(tr_(i + 1), f'{i+1}. ' + ' '.join(m.HOI).replace('*', ''), f'Truyện: {m.TUA}', m.MAU, y); y += 79
    for tr, t in ((68, 'Hai ca khó đoán'), (72, 'Sau khi nhổ: bình thường hay phải quay lại?'), (73, 'Nhầm hoài: 8 cặp dễ lẫn'), (74, 'Đố nhanh 10 câu, đáp án có giải thích'), (78, 'Từ điển bỏ túi và nguồn')): s += dg(tr, t, '', '#4A4660', y, 44); y += 50
    return s + chantrang(so)
def bando(so, ms):
    s = R(-14, -14, W + 28, H + 28, 0, '#F8E9E3', K0, 0)
    # hàm trên: xương, hốc mắt, xoang, nướu, răng
    s += P('M-9,200 H1009 V600 C800,612 500,590 -9,604 Z', '#F1DFB2', INK, 6) + P('M-9,566 C300,556 600,580 1009,562 V604 C700,618 300,592 -9,606 Z', '#F2AAB1', INK, 5)
    s += P('M330,262 C230,262 180,300 190,336 C204,378 320,384 420,364 C520,346 640,330 760,330 V292 C620,292 440,262 330,262 Z', '#F7D3C9', '#C9A96A', 5) + P('M360,322 C480,340 620,310 800,312', K0, INK, 24) + P('M360,322 C480,340 620,310 800,312', K0, '#F3C95B', 15) + C(302, 318, 48, '#fff', INK, 5) + C(268, 318, 21, '#7A5237', INK, 4) + C(262, 318, 10, INK, K0, 0)
    s += P('M340,440 C350,408 440,404 530,406 C640,408 726,420 736,456 C742,494 690,516 640,520 C560,526 480,516 420,518 C370,518 336,484 340,440 Z', '#CDE9F4', INK, 5) + L('xoang hàm', 470, 470, 25, 'middle', dam=700)
    for x, q, m in ((470, 1, '#fff'), (586, -1, '#fff'), (702, 3, VANGR)): s += G(f'translate({x},568) scale(.6,-.6) rotate({q})', P(RANG, m, INK, 9))
    # hàm dưới
    s += P('M-9,884 C200,872 420,896 700,880 C760,872 800,700 840,640 H1009 V1412 H-9 Z', '#F2AAB1', INK, 5) + P('M-9,922 C200,910 420,934 706,916 C776,900 826,760 866,640 H1009 V1412 H-9 Z', '#F1DFB2', '#C9A96A', 5)
    r = random.Random(3); s += ''.join(E(20 + 960 * r.random(), 990 + 380 * r.random(), 11, 7, '#DDC48A', K0, 0) for _ in range(34))
    cua_ = lambda x, y, z, q: G(f'translate({x},{y}) rotate({q}) scale({z})', P('M-36,-72 C-30,-84 30,-84 36,-72 C41,-32 36,0 25,20 C20,60 10,104 0,108 C-10,104 -20,60 -25,20 C-36,0 -41,-32 -36,-72 Z', '#fff', INK, 9))
    s += ''.join(cua_(x, y, .76, q) for x, y, q in ((66, 878, 9), (118, 888, -10), (172, 876, 11)))
    s += P('M250,884 C254,960 262,1010 288,1022 C306,1026 306,990 318,988 C330,990 330,1026 348,1022 C374,1010 382,960 386,884 Z', '#C2413A', INK, 6)
    s += G('translate(486,904) scale(.96)', P(RANG, '#fff', INK, 7)) + G('translate(676,944) rotate(-38) scale(.94)', P(RANG, VANGR, INK, 7) + P('M-10,-106 L22,66', K0, '#C8402F', 8, 'stroke-dasharray="16 11"')) + lo_sau(566, 880, 1.1)
    s += P('M648,846 C690,800 760,812 790,866 C800,890 786,916 764,928 C764,900 754,874 732,864 C706,852 676,858 656,866 C644,864 640,856 648,846 Z', '#E2707C', INK, 6) + onghk(-9, 1096, 1018, 34) + L('ống răng dưới', 350, 1160, 24, dam=700) + L('răng 7', 452, 916, 24, dam=800) + L('răng 8', 548, 1048, 24, dam=800)
    s += chuto(['Bản đồ *răng khôn*'], 54, 126, 88) + T('Mười chỗ sinh chuyện quanh một cái răng', 58, 178, 33, neo='start')
    ds = [(1, 702, 600, 912, 520, 'Tên răng khôn'), (2, 676, 980, 912, 1030, 'Mọc lệch'), (3, 730, 830, 912, 760, 'Lợi trùm sưng'), (4, 118, 860, 88, 730, 'Răng cửa chen'), (5, 566, 880, 500, 720, 'Răng 7 sâu'), (6, 600, 1096, 912, 1180, 'Tê môi, tê cằm'), (7, 302, 318, 88, 430, 'Tin đồn mù mắt'), (8, 668, 922, 912, 900, 'Cắt mấy khúc'), (9, 60, 990, 88, 1100, 'Sưng má'), (10, 318, 960, 88, 1250, 'Khô ổ răng')]
    for n, x, y, X_, Y_, t in ds: m = ms[n - 1].MAU; s += P(f'M{X_},{Y_} L{x},{y}', K0, INK, 7) + P(f'M{X_},{Y_} L{x},{y}', K0, m, 3) + C(x, y, 9, m, INK, 4)
    for n, x, y, X_, Y_, t in ds:
        m = ms[n - 1].MAU; w = max(TAY.w(t, 29), TAY.w(f'trang {tr_(n)}', 25)) + 96; x0 = 24 if X_ < 400 else 976 - w if X_ > 600 else X_ - w / 2
        s += R(x0, Y_ - 38, w, 76, 18, '#fff', INK, 5) + C(x0 + 38, Y_, 27, m, INK, 5) + T(str(n), x0 + 38, Y_ + 11, 31, INK if m == VANG else '#fff', 'to') + T(t, x0 + 74, Y_ - 4, 29, neo='start') + T(f'trang {tr_(n)}', x0 + 74, Y_ + 25, 25, '#C8402F', neo='start')
    return s + R(0, 1362, W, 60, 0, '#fff', K0, 0, 'opacity=".85"') + chantrang(so)
def tim(so):
    s = R(-14, -14, W + 28, H + 28, 0, '#fff', K0, 0) + R(-14, -14, W + 28, 204, 0, '#C9604F', K0, 0) + P('M0,190 H1000', K0, INK, 9) + chuto(['Bạn đang ở *đâu*?'], 54, 124, 82) + T('Hỏi từ trên xuống. Gặp “Có” thì rẽ phải.', 58, 170, 32, '#fff', neo='start'); TU = ve.Do('paytone-one-*-400-normal.woff2')
    def hoi(y, t, cao=150): n = dongbo(t, 0, 0, 292, 31, INK, 1.16, TU)[1]; return R(60, y + 7, 320, cao, 26, INK, K0, 0) + R(54, y, 320, cao, 26, '#FFE27A', INK, 6) + dongbo(t, 214, y + cao / 2 - (n - 1) * 18 + 11, 292, 31, INK, 1.16, TU, 'tua', 'middle')[0]
    dm = lambda m: {VANG: '#A66A00', BACHA: '#0B7A61'}.get(m, m)
    def kq(y, ds, h=74):
        o = ''
        for i, (a, b, m) in enumerate(ds): Y = y + i * (h + 10); o += R(476, Y, 470, h, 16, mx(diu(m), '#ffffff', .85), INK, 5) + R(476, Y, 16, h, 6, m, K0, 0) + T(a, 508, Y + 31, 28 if TAY.w(a, 28) < 425 else 25, neo='start') + T(b, 508, Y + 62, 25, dm(m), 'tua', 'start')
        return o
    def co(y): return mui(384, y, 74, 0, '#17B794', 11) + T('Có', 420, y - 30, 32, '#0B7A61', 'tua')
    def ko(y, d): return mui(214, y, 0, d, '#8E9BB0', 11) + T('Không', 292, y + d / 2 + 10, 32, INK, 'tua')
    q = lambda n: f'Câu hỏi {n}, trang {tr_(n)}'; M = '#4A4660'
    s += kq(222, [('Khó thở, khó nuốt, sưng dưới lưỡi, sốt cao', 'Gọi 115 ngay. Xem trang 70', '#C8402F')], 82) + hoi(222, 'Có dấu hiệu nguy hiểm không?') + co(262) + ko(384, 44)
    s += hoi(446, 'Vừa mới nhổ răng khôn?') + co(521) + kq(330, [('Môi còn tê qua ngày hôm sau', q(6), '#3B4392'), ('Uống nước trào lên mũi', q(7), VANG), ('Má sưng ở ngày hai, ngày ba', q(9), TIM), ('Đau dữ trở lại ở ngày 2–4', q(10), '#C8388B')]) + ko(608, 76)
    s += hoi(700, 'Đang đau hoặc sưng quanh răng khôn?', 160) + co(780) + kq(690, [('Nướu phủ trên răng, sưng đỏ', q(3), '#1398C7'), ('Đau góc hàm mà không thấy răng khôn', 'Ca khó đoán số 1, trang 68', M)], 80) + ko(872, 60)
    s += hoi(948, 'Bác sĩ khuyên nhổ mà còn phân vân?', 160) + co(1028) + kq(890, [('Không đau, sao phải nhổ?', q(5), XANH), ('Sợ tê môi', q(6), '#3B4392'), ('Sợ mù mắt', q(7), VANG), ('Nghe nói phải cắt răng ra', q(8), '#E0322B')]) + ko(1120, 44)
    s += R(60, 1189, 320, 130, 26, INK, K0, 0) + R(54, 1182, 320, 130, 26, '#fff', INK, 6) + dongbo('Vậy là bạn chỉ tò mò. Tốt quá!', 214, 1236, 280, 31, neo='middle', lh=1.14)[0] + mui(384, 1248, 74, 0, '#17B794', 11) + kq(1236, [('Tên gọi, mọc lệch, răng cửa chen', 'Câu hỏi 1, 2, 4: trang 8, 14, 26', CAM)], 82)
    return s + chantrang(so)
TENTRA = ('Sau khi nhổ răng khôn', 'Bảng tra')
TRA = '''
Bảng này để **người vừa nhổ răng khôn** và người chăm sóc tự kiểm tra. Có gì lo lắng thì cứ gọi cho nơi đã nhổ.
|Bạn thấy gì?|Thường gặp, theo dõi tiếp|Phải quay lại hoặc đi cấp cứu|Trang|
|**Chảy máu**|Nước bọt hồng trong ngày đầu|Máu tươi đầy miệng, đã cắn gạc chặt 30 phút hai lần mà không cầm|–|
|**Tê môi, lưỡi**|Vài giờ sau khi chích|Qua ngày hôm sau vẫn tê|38|
|**Đau**|Mạnh trong ngày đầu, mỗi ngày mỗi bớt|Bớt rồi đau dữ lại ở ngày 2–4, lan lên tai|62|
|**Sưng má**|Tăng tới ngày 2–3 rồi xẹp|Tiếp tục tăng sau ngày 3, hoặc xẹp rồi sưng lại|56|
|**Há miệng khó**|Vài ngày đầu, cải thiện dần|Ngày càng khít, kèm sốt|20|
|**Sốt**|Hơi sốt trong ngày đầu|Sốt cao, lạnh run|56|
|**Mũi** (nhổ hàm trên)|Nghẹt nhẹ|Nước trào lên mũi, chảy mũi đặc một bên|44|
|**Bầm da**|Vết vàng xanh ở má, tan sau 1–2 tuần|Bầm lan nhanh, căng cứng|–|
|**Thở, nuốt**|Nuốt hơi vướng|**Khó thở, không nuốt được nước bọt: gọi 115**|70|
# Sáu việc trong 24 giờ đầu
1) **Cắn chặt gạc** khoảng 30–45 phút rồi bỏ ra, đừng ngậm hoài cả buổi.
2) **Không khạc nhổ, không súc miệng mạnh.** Có nước bọt thì nuốt.
3) **Chườm lạnh** ngoài má từng đợt, có khăn lót.
4) **Uống thuốc đúng giờ** bác sĩ dặn, đừng chờ thật đau mới uống.
5) **Ăn mềm, nguội**, nhai bên kia. Đừng cắn môi lúc còn tê.
6) **Không hút thuốc, không uống rượu.** Qua ngày sau mới súc nhẹ nước muối và chải răng như thường.
!noi ship:lolang:meo | Tui mà đọc trang này sớm hơn thì khỏi khổ.
'''
CAP = [('Răng ngầm', 'Còn nằm trong xương hoặc dưới nướu. Có thể vẫn đang trên đường mọc.', 'Răng kẹt', 'Không mọc tới đúng chỗ được vì bị răng khác, xương hoặc nướu chặn.'),
 ('Viêm quanh thân răng', 'Viêm nướu quanh răng mọc dở. Thử tủy răng 7 bình thường.', 'Viêm tủy răng 7', 'Đau khi gặp lạnh, nóng, đau tự phát. Nướu có thể bình thường.'),
 ('Thần kinh răng dưới', 'Lo cảm giác môi dưới, cằm. Tổn thương thì tê.', 'Thần kinh mặt', 'Lo cử động cơ mặt. Tổn thương thì méo miệng.'),
 ('Tê do thuốc', 'Hết sau vài giờ.', 'Tê do tổn thương', 'Qua ngày hôm sau vẫn còn. Phải khám và theo dõi vùng tê.'),
 ('Sưng do lành thương', 'Cao nhất ngày 2–3 rồi giảm. Vết mổ sạch.', 'Sưng do nhiễm trùng', 'Giảm rồi tăng lại, kèm sốt, mủ, đau theo nhịp mạch.'),
 ('Đau sau nhổ', 'Mạnh nhất ngày đầu, mỗi ngày mỗi bớt.', 'Khô ổ răng', 'Bớt rồi đau dữ lại ở ngày 2–4. Ổ răng trống, có mùi hôi.'),
 ('Cắt lợi trùm', 'Bỏ phần nướu phủ, giữ lại cái răng.', 'Cắt thân răng', 'Bỏ thân răng, chừa chân nằm yên trong xương.'),
 ('Winter', 'Răng **nghiêng** kiểu nào so với răng 7.'.replace('*', ''), 'Pell và Gregory', 'Răng sâu bao nhiêu (A, B, C), phía sau còn chỗ bao nhiêu (I, II, III).')]
NHAM = '<p>Đọc cột trái, che cột phải và tự nói điểm khác nhau. Nói được trong một câu là đã nhớ.</p>\n<div class="caps">' + cap(CAP) + '</div>'
DO = [
 ('Phim răng 38: thân răng nghiêng về phía răng 37, điểm cao nhất nằm **dưới cổ răng 37**, thân răng nằm **hẳn trong cành lên**. Ghi hồ sơ thế nào?', ['Nghiêng xa, vị trí C, loại III', 'Nghiêng gần, vị trí B, loại III', 'Nghiêng gần, vị trí C, loại III', 'Nghiêng gần, vị trí C, loại I'], 'C', 'Nghiêng về phía răng 7 là nghiêng gần. Dưới cổ răng 7 là vị trí C. Nằm hẳn trong cành lên là loại III.', 2),
 ('Bé 11 tuổi chụp phim chỉnh nha. Thấy mầm răng 18, 28, 38 nhưng vùng răng 48 chưa thấy gì. Bạn nói với phụ huynh sao?', ['Bé thiếu mầm răng 48, ghi vào hồ sơ', 'Chưa kết luận được, vì có mầm khoáng hóa trễ', 'Mầm răng 48 đã bị nang làm tiêu mất', 'Phải mổ thăm dò để biết chắc'], 'B', 'Mầm răng khôn có thể khoáng hóa trễ tới khoảng 14 tuổi. Để dành kết luận cho lần chụp sau, khi có lý do chụp.', 1),
 ('Nữ 22 tuổi, lợi trùm răng 48 sưng đỏ, đau hai ngày. Há miệng 40 mm, không sốt, không nổi hạch. Việc quan trọng nhất hôm nay?', ['Bơm rửa dưới lợi trùm và làm sạch tại chỗ', 'Kê kháng sinh năm ngày rồi hẹn lại', 'Chuyển cấp cứu vì nguy cơ lan rộng', 'Mài thấp răng khôn hàm trên cho khỏi cắn trúng'], 'A', 'Viêm còn khu trú. Làm sạch tại chỗ là việc đầu tiên, kháng sinh để dành cho ca lan rộng, khít hàm hoặc có dấu hiệu toàn thân.', 3),
 ('Mẹ xin nhổ bốn răng khôn cho con 17 tuổi vừa tháo niềng, “để răng cửa khỏi chen lại”. Răng khôn chưa có bệnh. Trả lời nào hợp lý nhất?', ['Nhổ sớm, vì răng khôn chắc chắn sẽ xô răng cửa', 'Nhổ hai cái hàm dưới là đủ giữ răng cửa', 'Khỏi lo, tháo niềng rồi răng không chạy nữa', 'Đeo hàm duy trì đều, còn răng khôn thì xét riêng từng cái'], 'D', 'Chưa có bằng chứng chắc chắn rằng nhổ răng khôn giữ được răng cửa thẳng. Hàm duy trì mới là thứ giữ răng.', 4),
 ('Răng 38 nghiêng gần, bệnh nhân không đau. Phim thấy vùng thấu quang ở mặt xa răng 37, ngay dưới chỗ tiếp xúc, tới nửa ngoài ngà. Kế hoạch phù hợp?', ['Theo dõi, vì chưa có triệu chứng', 'Nhổ răng 38, rồi trám mặt xa răng 37', 'Trám răng 37 trước, giữ răng 38 lại', 'Lấy tủy răng 37 ngay hôm nay'], 'B', 'Đã có bệnh dù không đau. Phải bỏ nguyên nhân trước thì mới có đường vào để trám răng 37.', 5),
 ('Phim toàn cảnh răng 48: chân răng sậm màu ở chỗ bắt chéo ống răng dưới, đường trắng phía trên ống bị mất. Bước tiếp theo?', ['Nhổ ngay, vì phim nào cũng thấy vậy', 'Không bao giờ được nhổ răng này', 'Cân nhắc chụp CBCT rồi bàn lại với bệnh nhân', 'Gây tê gai Spix hai lần cho chắc'], 'C', 'Hai dấu hiệu này gợi ý chân răng sát ống. CBCT cho biết vị trí thật và giúp chọn cách nhổ.', 6),
 ('Vừa nhổ răng 18. Bệnh nhân súc miệng thì nước trào lên mũi, lỗ thông ước chừng 6 mm. Bạn làm gì?', ['Bảo bệnh nhân bịt mũi thổi mạnh để kiểm tra lại', 'Dùng cây thăm đưa lên dò chiều sâu của xoang', 'Cho về, vì lỗ nào cũng tự lành', 'Khâu đóng lỗ thông, dặn không hỉ mũi, hẹn theo dõi'], 'D', 'Lỗ lớn khó tự đóng và dễ gây viêm xoang. Thổi mạnh hay thọc dụng cụ chỉ làm lỗ rộng thêm.', 7),
 ('Khi chia răng 48, vì sao không khoan xuyên hết tới bản xương phía trong?', ['Để tránh làm tổn thương thần kinh lưỡi', 'Để răng 47 không bị nóng', 'Để thuốc tê không bị trôi mất', 'Để ổ răng chảy máu nhiều hơn'], 'A', 'Thần kinh lưỡi chạy sát bản xương trong. Chừa lại một lớp mỏng rồi bẩy cho răng tự nứt.', 8),
 ('Ngày thứ hai sau mổ răng 48, má sưng hơn hôm qua. Không sốt, đau đã bớt, vết mổ sạch, nuốt bình thường. Hướng xử trí?', ['Rạch dẫn lưu ngay vì sưng tăng', 'Thêm một loại kháng sinh mạnh hơn', 'Trấn an, giảm đau, dặn dấu hiệu phải quay lại', 'Mở lại vết mổ để tìm mảnh răng sót'], 'C', 'Sưng cao nhất ở ngày 2–3 là đúng lịch. Lo khi sưng tăng tiếp sau ngày 3, có sốt hoặc mủ.', 9),
 ('Nam 27 tuổi, hút thuốc, ngày thứ ba sau nhổ răng 38 đau dữ lan lên tai. Ổ răng trống, thấy xương, không sốt, không mủ. Xử trí nào đúng?', ['Nạo ổ răng cho chảy máu lại', 'Bơm rửa nhẹ, đặt băng thuốc, cho thuốc giảm đau', 'Kháng sinh liều cao bảy ngày', 'Lấy tủy răng 37 vì nghi viêm tủy'], 'B', 'Đây là viêm ổ răng khô. Mục tiêu là che xương lại và làm hết đau, không nạo.', 10)]
phu2.DO = DO; dohtml, dapan = phu2.dohtml, phu2.dapan
TD = [('Băng thuốc', 'gạc tẩm thuốc đặt vào ổ răng cho êm', 'medicated dressing'), ('Bản xương trong', 'lớp xương phía lưỡi của hàm dưới', 'lingual plate'), ('CBCT', 'phim cắt lớp ba chiều dùng trong nha khoa', 'cone beam CT'), ('Cành lên', 'phần xương hàm dưới đi lên phía sau răng 8', 'ramus'), ('Cắt thân răng', 'lấy thân răng, chừa chân trong xương', 'coronectomy'), ('Cục máu đông', 'cái nắp tự nhiên của ổ răng', 'blood clot'), ('Ghép răng tự thân', 'chuyển răng sang chỗ khác trong cùng miệng', 'autotransplantation'), ('Khít hàm', 'há miệng bị hạn chế', 'trismus'),
 ('Lợi trùm', 'vạt nướu phủ một phần răng mọc dở', 'operculum'), ('Lồi củ', 'phần xương hàm trên sau răng cối cuối', 'maxillary tuberosity'), ('Mầm răng', 'cấu trúc ban đầu tạo ra cái răng', 'tooth germ'), ('Nghiêng gần', 'ngả về phía răng 7', 'mesioangular'), ('Nghiến răng', 'siết hoặc mài răng ngoài lúc nhai', 'bruxism'), ('Ổ răng', 'hốc xương ôm chân răng', 'socket'), ('Ống răng dưới', 'ống xương chứa thần kinh răng dưới', 'mandibular canal'), ('Plasmin', 'chất làm tan sợi fibrin của cục máu', 'plasmin'),
 ('Răng kẹt', 'răng không mọc tới đúng chỗ được', 'impacted tooth'), ('Răng ngầm', 'răng còn nằm trong xương hoặc dưới nướu', 'unerupted tooth'), ('Tăng tính thấm', 'thành mạch hở hơn nên dịch thoát ra', 'vascular permeability'), ('Thần kinh lưỡi', 'lo cảm giác hai phần ba trước của lưỡi', 'lingual nerve'), ('Thiếu mầm', 'mầm răng không hình thành', 'agenesis'), ('Thông xoang miệng', 'lỗ nối xoang hàm với miệng', 'oroantral communication'), ('Tràn khí dưới da', 'khí chui vào mô mềm, ấn nghe lép bép', 'emphysema'), ('Viêm ổ răng khô', 'mất cục máu đông, xương lộ ra', 'alveolar osteitis'), ('Viêm quanh thân răng', 'viêm mô mềm quanh răng mọc dở', 'pericoronitis'), ('Xoang hàm', 'hốc rỗng trên răng cối hàm trên', 'maxillary sinus')]
phu2.TD = [(a, b) for a, b, c in TD]; phu2.EN = [c for a, b, c in TD]; tudien = phu2.tudien
NGUON = [
 ['Carter K, Worthington S. J Dent Res 2015;94:886–894. Thiếu mầm răng khôn (phân tích gộp).', 'Ghaeminia H và cs. Cochrane Database Syst Rev 2020;5:CD003879. Nhổ hay giữ răng khôn kẹt không bệnh.'],
 ['Pinto AC và cs. J Clin Med 2024;13:7533. Tỷ lệ răng khôn kẹt trên thế giới (98 nghiên cứu).', 'Carter K, Worthington S. J Dent Res 2016;95:267–276. Yếu tố liên quan tới răng khôn kẹt.', 'von Cramon-Taubadel N. PNAS 2011;108:19546–19551. Hình dạng xương hàm dưới và cách kiếm ăn.'],
 ['StatPearls NBK576411. Pericoronitis.', 'Health Service Executive (Ireland). Pericoronitis guideline, antibioticprescribing.ie, 2026.', 'Br J Gen Pract 2016;66:e606 (PMC4979926). Viêm quanh thân răng răng khôn.'],
 ['Cochrane CD003879, 2020 (trích thử nghiệm của Harradine và cs).', 'Zawawi KH, Melis M. ScientificWorldJournal 2014 (PMC4032723). Răng khôn và chen chúc răng trước dưới.', 'Lyros I và cs. Dent J 2023;11:131. Răng khôn và chen chúc sau chỉnh nha.', 'PubMed 37848193, 2023. Răng khôn dưới và chen chúc muộn (phân tích gộp).', 'Clin Oral Investig 2026, doi 10.1007/s00784-026-06872-1. Răng khôn và chen chúc sau chỉnh nha.'],
 ['PMC5474337. Răng khôn dưới và sâu mặt xa răng 7 (203 người).', 'Clin Oral Investig 2020, doi 10.1007/s00784-020-03203-w. Khảo sát bằng CBCT.', 'BMC Oral Health 2025, doi 10.1186/s12903-025-06404-5. Kiểu kẹt và tổn thương răng 7.', 'Cochrane CD003879, 2020.', 'NICE. Technology appraisal guidance TA1, 2000.', 'Huang J và cs. J Evid Based Dent Pract 2023 (PubMed 37201977). Ghép răng khôn đã đóng chóp.'],
 ['Sarikov R, Juodzbalys G. J Oral Maxillofac Res 2014 (PMC4306319). Tổn thương thần kinh răng dưới sau nhổ răng khôn.', 'PMC12743382. Cắt thân răng so với nhổ trọn (tổng quan hệ thống).', 'PMC6694906; PMC3608375. Dấu hiệu trên phim toàn cảnh đối chiếu với CBCT.'],
 ['von Arx T và cs. Swiss Dent J 2014;124:784–806. Biến chứng mắt sau gây tê trong miệng.', 'Rishiraj B và cs. Int J Oral Maxillofac Surg 2005;34:220–223. Báo cáo một ca mất thị lực.', 'Med Oral Patol Oral Cir Bucal 2006;11:E334–E338. Thông xoang khi nhổ 389 răng khôn trên.', 'PMC5339603. Xử trí thông xoang miệng (tổng quan).', 'PMC8692004. Báo cáo ca thông xoang, mốc 5 mm.'],
 ['Eriksson RA, Albrektsson T. J Prosthet Dent 1983;50:101–107. Ngưỡng nhiệt làm tổn thương xương.', 'Lodi G và cs. Cochrane Database Syst Rev 2021;2:CD003811. Kháng sinh phòng biến chứng nhổ răng.'],
 ['Bailey E và cs. Cochrane Database Syst Rev 2013;12:CD004624. Ibuprofen, paracetamol sau mổ răng khôn.', 'Fernandes IA và cs. Int Arch Otorhinolaryngol 2019 (PMC6449133). Chườm lạnh (phân tích gộp).', 'Larsen MK và cs. J Oral Rehabil 2019;46:563–573. Chườm lạnh (tổng quan).', 'Larsen MK và cs. J Oral Maxillofac Res 2018;9(2):e1 (PMC6090248). Corticoid.'],
 ['Kuśnierek W và cs. Dent J 2022;10:121. Hút thuốc và khô ổ răng (phân tích gộp).', 'PMC5813994. Phòng ngừa khô ổ răng (tổng quan hệ thống).', 'Cochrane CD006968, 2022. Phòng và chữa viêm ổ răng khô.'],
 ['StatPearls NBK482354. Ludwig Angina, cập nhật 6/2025.']]
phu2.NGUON = NGUON
def nguon(ms): return phu2.nguon(ms).replace('lấy theo giáo trình của Ôn Luyện Nha Khoa.', 'lấy theo giáo trình của Ôn Luyện Nha Khoa (Phẫu thuật thực hành RHM, Bệnh học miệng – Hàm mặt 2, Cắn khớp học). Nhiều nguồn tiếng Anh được đọc ở bản tóm tắt.')
def biasau():
    s = tia(-14, -14, W + 28, H + 28, '#D98A6C', '#E7AC92', .5, .42, 26)
    s += R(54, 50, 892, 560, 0, '#fff', INK, 8) + f'<clipPath id="bs"><rect x="54" y="50" width="892" height="560"/></clipPath><g clip-path="url(#bs)">' + boi('quan', 54, 50, 892, 560) + nguoi('be', 240, 420, .95, 'to', 'noi', 'chingang', lat=False)[0] + nguoi('men', 520, 400, 1.04, 'cuoi', 'cuoito', 'cam', do='trasua', lat=False)[0] + nguoi('nga', 790, 396, 1.02, 'lim', 'noi', 'chong', lat=True)[0] + '</g>' + R(54, 50, 892, 560, 0, K0, INK, 8)
    for B, t, mg in (((80, 112, 400, 208), 'Chú Men nhổ rồi, hết khôn chưa?', (250, 440)), ((596, 104, 926, 200), 'Hồi giờ có khôn đâu mà hết.', (780, 430))): s += bongbong(B, can(tu(t), 33, 2), mg, {})
    s += chuto(['Số sau bạn muốn hỏi gì?'], 500, 706, 66, neo='middle')
    for i, (t, p) in enumerate((('Chảy máu nướu, tại chải mạnh?', 'mảng bám, cao răng, viêm nướu, nha chu'), ('Lấy tủy rồi sao vẫn nhức?', 'nội nha, quanh chóp, ống tủy sót'), ('Răng sữa sâu có cần trám?', 'răng trẻ em, mầm răng, giữ khoảng'))):
        y = 748 + i * 104; s += R(54, y, 892, 90, 20, '#fff', INK, 6) + R(80, y + 23, 44, 44, 9, '#FFE27A', INK, 5) + T(t, 150, y + 43, 34, INK, 'tua', 'start') + T(p, 150, y + 74, 27, '#4A4048', neo='start')
    s += R(54, 1068, 892, 180, 20, '#FFE27A', INK, 6) + T('Chuyện răng khôn của tui:', 84, 1112, 32, neo='start') + ''.join(P(f'M84,{1156+i*38} H916', K0, INK, 3, 'stroke-dasharray="2 9"') for i in range(3))
    return s + logo(54, 1282, 92, 6) + f'<text class="tua" x="168" y="1326" font-size="44" fill="{INK}">Ôn Luyện Nha Khoa</text>' + T('Vì Răng? · Số 3 · Tài liệu mang tính tham khảo', 168, 1364, 30, INK, neo='start')
