# Trang phụ của số 6
import importlib.util
from ts import *
from khuonmau import chuto, logo, chantrang
from giai import ct, mix as mx
import ve
_s = importlib.util.spec_from_file_location('phu2', D + '/so2/phu.py'); phu2 = importlib.util.module_from_spec(_s); _s.loader.exec_module(phu2)
dongbo, cap, CSSPHU = phu2.dongbo, phu2.cap, phu2.CSSPHU + '.ng{columns:2;column-gap:6mm;font-size:7.1pt;line-height:1.34}.ng h4{break-after:avoid}.ng li{break-inside:avoid;margin:0 0 .3mm}'
from ca import DAPCA
MB, TU_ = '#4A4E9A', '#4A4660'
tr_ = lambda n: 8 + 6 * (n - 1)
NGO = '''
> “Vì răng?” là cách người miền Trung hỏi “vì sao?”. Tạp chí này hỏi vì sao về cái răng, nên lấy luôn tên đó.
# Vì sao số này nói về niềng răng?
Ai định niềng cũng nghe đủ thứ: niềng xong bốn chục tuổi rụng răng, nhổ răng là hóp má, siết mạnh là mau xong. Có câu đúng một nửa, có câu sai hẳn. Số này lấy từng câu ra hỏi lại.
Người trong cuộc là **Ngà**. Cô đeo mắc cài gần hai năm, từ câu 2 tới câu 10. **Men** cũng niềng, bằng khay trong, và làm mất khay đúng một bữa. Cô Tư thì mua khay trên mạng, vì nó có hộp đàng hoàng.
# Mỗi câu hỏi có gì?
|Phần|Số trang|Đọc để làm gì|
|**Truyện tranh**|3|Hiểu cơ chế bằng hình, nhớ lâu|
|**Nói cho đúng**|2|Thuật ngữ chuẩn, hình, bảng, số liệu có nguồn|
|**Ra phòng khám**|1|Ca ngắn, các bước làm đúng, hiểu lầm hay gặp|
Chỗ nào nghiên cứu chưa chắc, như máy rung cho răng chạy lẹ hay loại hàm duy trì nào giữ tốt nhất, tạp chí nói rõ là chưa chắc.
# Đọc theo nhu cầu
1) Đang phân vân có nên niềng: đọc câu 1, câu 3 rồi câu 5.
2) Đang đeo niềng: đọc câu 7 trước, tối nay chải khác liền.
3) Sắp thi hay đi lâm sàng: đọc câu 2, câu 4 và hai ca khó đoán.
!noi tuy:cuoi:cuoito | Tạp chí để học và ôn. Khi điều trị thật, các em theo phác đồ của cơ sở và lời thầy cô nhé.
!noi nga:cuoi:nieng | Ai đang đeo niềng thì cười lên. Mình có đồng minh mà!
'''
def nhanvat(so):
    ds = [('nga', 'Ngà', 'Người đeo mắc cài', 'Có răng khểnh. Chải ngày bốn lần mà vẫn sợ.', 'cuoi', 'nieng', 'gio', dict(do='bchai')), ('men', 'Men', 'Người đeo khay', 'Khay trong suốt nên hay bỏ quên. Kết luận vẫn nhanh nhất lớp.', 'nham', 'cuoito', 'gio', dict(do='khay')), ('tuy', 'Cô Tủy', 'Bác sĩ', 'Chụp phim trước, siết nhẹ, hẹn đúng ngày.', 'thuong', 'cuoi', 'gio', dict(do='phim')), ('be', 'Bé Na', 'Năm tuổi', 'Muốn gắn dây màu hồng. Đếm giờ chải răng rất kỹ.', 'cuoi', 'cuoito', 'gio', dict(do='dongho')),
          ('tu', 'Cô Tư', 'Bán chè đầu hẻm', 'Mua khay niềng trên mạng. Giờ có khuôn đổ rau câu.', 'cuoi', 'noi', 'gio', dict(do='raucau')), ('ship', 'Anh Shipper', 'Giao hàng', 'Tin là cái gì siết chặt cũng tốt.', 'to', 'cuoi', 'gio', dict(do='thung')), ('bay', 'Chú Bảy', 'Khách quen', 'Răng cửa bỗng thưa ra, khoe huýt sáo hay hơn.', 'cuoi', 'o', 'chi', {}), ('tam', 'Bà Tám', 'Má của cô Tư', '72 tuổi, xin niềng cho cái hàm giả.', 'cuoi', 'cuoi', 'gio', dict(do='lyham'))]
    s = R(-14, -14, W + 28, H + 28, 0, '#7C7FC0', K0, 0) + loang(0, 0, W, H, '#FFFFFF', 7, .16, 9) + chuto(['Dàn nhân vật'], 54, 140, 96) + T('Hai người niềng, sáu người góp ý', 58, 192, 36, '#fff', neo='start')
    mau = ('#F6DCE6', '#FFE6D3', '#DCEBEE', '#FDEBC8', '#DCEBEE', '#DCE6FF', '#CFE3E6', '#F3E4C4')
    for i, (k, t, v, m, a, b, c, kw) in enumerate(ds):
        x = 40 + (i % 4) * 233; y = 236 + (i // 4) * 562; w = 220; IDC[0] += 1; cid = f'nv{IDC[0]}'
        s += R(x + 6, y + 7, w, 536, 24, INK, K0, 0) + R(x, y, w, 536, 24, '#fff', INK, 6) + R(x + 11, y + 11, w - 22, 286, 16, mau[i], K0, 0) + f'<clipPath id="{cid}"><rect x="{x+11}" y="{y+11}" width="{w-22}" height="286" rx="16"/></clipPath><g clip-path="url(#{cid})">'
        z = .82 if k not in ('tu', 'be') else .68; s += nguoi(k, x + w / 2 - (4 if c != 'gio' else 24), y + 160, z if c != 'gio' else z * .9, a, b, c, lat=False, **kw)[0] + '</g>'
        s += T(t, x + w / 2, y + 344, 33, INK, 'tua') + T(v, x + w / 2, y + 376, 27, '#C8402F') + dongbo(m, x + w / 2, y + 412, w - 26, 25, neo='middle', lh=1.18)[0]
    return s + chantrang(so, '#fff')
def tihon(so):
    s = R(-14, -14, W + 28, H + 28, 0, '#ECEAF6', K0, 0) + chuto(['Dàn nhân vật *tí hon*'], 54, 130, 82) + T('Nửa là đồ niềng, nửa sống quanh chân răng. Nhớ mặt để đọc truyện cho dễ.', 58, 180, 32, neo='start')
    ds = [('mc', 'Mắc cài', 'Dán cứng một chỗ. Tự nhận là sếp công trường.', 'nham', 'cuoi', {}), ('day', 'Dây cung', 'Bị bẻ cong là đòi thẳng lại. Nhờ vậy mà răng đi.', 'gian', 'cuoi', {}), ('khay', 'Khay trong', 'Tháo ra được, nên hay đi lạc.', 'liec', 'cuoi', {}),
          ('cua', 'Răng cửa', 'Đứng ngoài cùng. Té là lãnh trước.', 'lolang', 'cuoi', dict(ngh=8)), ('cuacut', 'Răng mòn chóp', 'Lùn đi chút xíu, vẫn làm việc tốt.', 'cuoi', 'cuoi', {}), ('dc', 'Dây chằng nha chu', 'Người chuyển lệnh. Bên thì bị ép, bên thì bị căng.', 'xiet', 'cuoi', {}),
          ('hcb', 'Hủy cốt bào', 'Đội tháo dỡ. Lâu lâu gặm lộn chân răng.', 'gian', 'cuoito', {}), ('tcb', 'Tạo cốt bào', 'Thợ xây. Có chỗ trống là đắp xương mới.', 'cuoi', 'cuoito', {}), ('xuong', 'Xương ổ răng', 'Dời theo răng. Lớn tuổi thì dời chậm hơn.', 'nham', 'cuoi', {}),
          ('thun', 'Sợi nướu', 'Đàn hồi như dây thun, nhớ chỗ cũ rất dai.', 'gian', 'noi', dict(mau='#F3C08A')), ('vk', 'Vi khuẩn', 'Mê mái hiên của mắc cài. Mê luôn hồ trà sữa.', 'nham', 'cuoito', {}), ('giot', 'Nước bọt', 'Trả khoáng cho men, nếu được ai đó chải giùm.', 'cuoi', 'cuoi', {})]
    for i, (k, t, m, a, b, kw) in enumerate(ds):
        x = 54 + (i % 3) * 302; y = 214 + (i // 3) * 287; IDC[0] += 1; ck = f'th{IDC[0]}'
        z, dy, dx = {'mc': (.52, 86, 84), 'day': (.56, 102, 86), 'khay': (.56, 92, 84), 'cua': (.72, 78, 78), 'cuacut': (.78, 80, 76), 'dc': (.9, 88, 78), 'hcb': (.8, 90, 82), 'tcb': (.92, 94, 80), 'xuong': (.92, 84, 80), 'thun': (.98, 86, 82), 'vk': (.86, 86, 78), 'giot': (.86, 88, 78)}[k]
        s += R(x, y, 288, 272, 22, '#fff', INK, 5) + f'<clipPath id="{ck}"><rect x="{x+3}" y="{y+3}" width="282" height="164" rx="19"/></clipPath><g clip-path="url(#{ck})">' + li(k, x + dx, y + dy, z, a, b, None, **kw)[0] + '</g>'
        s += dongbo(t, x + 164, y + 66, 120, 28, INK, 1.12, ve.Do('paytone-one-*-400-normal.woff2'), 'tua')[0] + dongbo(m, x + 20, y + 190, 254, 26.5, lh=1.2)[0]
    return s + chantrang(so)
def mucluc(so, ms):
    s = R(-14, -14, W + 28, H + 28, 0, '#fff', K0, 0) + R(-14, -14, W + 28, 210, 0, MB, K0, 0) + P('M0,196 H1000', K0, INK, 9) + chuto(['Trong số này'], 54, 132, 94) + G('translate(866,104) rotate(8)', C(0, 0, 74, '#FFE27A', INK, 6) + T('SỐ', 0, -14, 34, INK, 'to') + T('6', 0, 46, 66, INK, 'to')); y = 226
    def dg(tr, t, phu, m, y, cao=71): return R(54, y, 892, cao, 16, mx(diu(m), '#ffffff', .86), INK, 4) + R(54, y, 96, cao, 16, m, INK, 4) + T(str(tr), 102, y + cao / 2 + 15, 40, INK if m == VANG else '#fff', 'to') + T(t, 170, y + (33 if phu else cao / 2 + 11), 32 if len(t) < 44 else 28, INK, 'tua', 'start') + (T(phu, 170, y + 60, 25, '#4A4048', neo='start') if phu else '')
    s += dg(6, 'Bản đồ niềng răng và sơ đồ tìm nhanh', '', TU_, y, 54); y += 64
    for i, m in enumerate(ms): s += dg(tr_(i + 1), f'{i+1}. ' + ' '.join(m.HOI).replace('*', ''), f'Truyện: {m.TUA}', m.MAU, y); y += 79
    for tr, t in ((68, 'Hai ca khó đoán'), (72, 'Chỉnh nha: chọn hướng nào?'), (73, 'Nhầm hoài: 8 cặp dễ lẫn'), (74, 'Đố nhanh 10 câu, đáp án có giải thích'), (78, 'Từ điển bỏ túi và nguồn')): s += dg(tr, t, '', TU_, y, 44); y += 50
    return s + chantrang(so)
def rangdu(cx, yg, tren, w=42, hc=128, hr=214, q=0, sw=6, mau='#FFFDF6', ngan=0):   # răng trước đủ thân và chân, yg = bờ nướu
    h = hc + hr; g = chop(0, 0, h, w / .74 * .9, ngan, sw, mau, tl=hc / h, gai=1 if ngan else 0); return G(f'translate({cx},{yg}) rotate({q}) ' + (f'scale(1,-1) translate(0,{-hc})' if tren else f'translate(0,{-hc})'), g)
def bando(so, ms):
    s = R(-14, -14, W + 28, H + 28, 0, '#F8E9E3', K0, 0); yt, yd = 590, 886; b = 88; X = [500 + (k - 3.5) * b for k in range(8)]
    r = random.Random(8); s += R(-14, 190, W + 28, 420, 0, XUONG, K0, 0) + ''.join(E(20 + 960 * r.random(), 220 + 290 * r.random(), 11, 7, '#D9BE82', K0, 0) for _ in range(34))
    s += P(f'M-14,{yt-74} C300,{yt-82} 700,{yt-66} 1014,{yt-74} V{yt} ' + ' '.join(f'Q{X[k]:.0f},{yt-30} {X[k]-44:.0f},{yt+10}' if k < 8 else '' for k in range(7, -1, -1)) + f' L-14,{yt} Z', NUOU, INK, 7) + R(-14, yt + 6, W + 28, yd - yt - 12, 0, '#7E3A48', K0, 0)
    s += P(f'M-14,{yt-74} C300,{yt-82} 700,{yt-66} 1014,{yt-74} V{yt} L{X[7]+44:.0f},{yt+10} ' + ' '.join(f'Q{X[k]:.0f},{yt-30} {X[k]-44:.0f},{yt+10}' for k in range(7, -1, -1)) + f' L-14,{yt} Z', NUOU, INK, 7)
    s += P(f'M-14,{yd} L{X[0]-44:.0f},{yd-10} ' + ' '.join(f'Q{X[k]:.0f},{yd+30} {X[k]+44:.0f},{yd-10}' for k in range(8)) + f' L1014,{yd} V1440 H-14 Z', NUOU, INK, 7) + P(f'M-14,{yd+74} C300,{yd+66} 700,{yd+82} 1014,{yd+74} V1200 C700,1210 300,1194 -14,1202 Z', XUONG, '#B8955A', 6) + ''.join(E(20 + 960 * r.random(), yd + 110 + 170 * r.random(), 11, 7, '#D9BE82', K0, 0) for _ in range(26))
    for k in range(8):
        if k == 1: s += G(f'translate({X[1]:.0f},{yt+50})', P('M-34,-34 L34,34 M34,-34 L-34,34', K0, INK, 24) + P('M-34,-34 L34,34 M34,-34 L-34,34', K0, D0, 14)); continue
        q, dy = {2: (-7, -26), 3: (5, 0)}.get(k, (0, 0)); s += rangdu(X[k] + (-10 if k == 2 else 0), yt + dy, 1, q=q, mau='#FFF1C9' if k == 2 else '#FFFDF6', ngan=.3 if k == 5 else 0)
    w_ = f'M{X[0]-30:.0f},{yt+64} L{X[2]-16:.0f},{yt+40} ' + ' '.join(f'L{X[k]:.0f},{yt+64}' for k in (3, 4, 5, 6, 7)) + ' h40'; s += P(w_, K0, INK, 15) + P(w_, K0, '#C6D0DB', 8) + ''.join(mcv(X[k] - (16 if k == 2 else 0), yt + (40 if k == 2 else 64), 1.35, -7 if k == 2 else 0) for k in (0, 2, 3, 4, 5, 6, 7))
    s += P(f'M{X[6]-26:.0f},{yt+92} q26,18 52,0 l-2,20 q-24,12 -48,0 Z', '#E6D27F', INK, 4) + vk_(X[6] + 4, yt + 104, .9)
    for k in range(8): s += rangdu(X[k], yd, 0, w=36, hc=112, hr=190)
    s += P(f'M{X[0]-54:.0f},{yd-22} C{X[0]-62:.0f},{yd-70} {X[0]-58:.0f},{yd-116} {X[0]-46:.0f},{yd-128} H{X[4]-46:.0f} V{yd-22} ' + ' '.join(f'Q{X[k]:.0f},{yd+2} {X[k]-44:.0f},{yd-22}' for k in (3, 2, 1, 0)) + ' Z', '#BFE3F2', '#4E93B5', 6, 'fill-opacity=".6"') + P(f'M{X[4]-30:.0f},{yd-46} L{X[7]+30:.0f},{yd-46}', K0, INK, 11, 'stroke-dasharray="16 9"') + P(f'M{X[4]-30:.0f},{yd-46} L{X[7]+30:.0f},{yd-46}', K0, '#C6D0DB', 6, 'stroke-dasharray="16 9"')
    s += R(0, -14, W, 212, 0, '#F8E9E3', K0, 0) + chuto(['Bản đồ *niềng răng*'], 54, 126, 84) + T('Mười câu hỏi nằm ở đâu trong miệng? Lật theo số trang.', 58, 178, 33, neo='start') + P('M-14,198 H1014', K0, INK, 6)
    ds = [(3, X[5], yt - 156, 912, 270, 'Mòn chóp răng'), (2, X[4] + 26, yt - 118, 88, 270, 'Răng chạy'), (1, X[2] - 24, yt - 30, 88, 404, 'Răng lệch'), (4, X[5] - 40, yt + 64, 912, 404, 'Siết mạnh'), (5, X[1], yt + 48, 88, 540, 'Nhổ răng'), (7, X[6] + 6, yt + 104, 912, 640, 'Lười chải'), (6, X[1], yd - 70, 88, 1010, 'Mắc cài hay khay'), (10, X[5], yd - 46, 912, 906, 'Hàm duy trì'), (9, X[4], yd + 60, 912, 1060, 'Mua trên mạng'), (8, 470, 1250, 88, 1250, 'Mấy tuổi')]
    s += R(230, 1216, 560, 108, 18, '#fff', INK, 5) + ''.join(R(252 + i * 176, 1236, 164, 66, 12, m, INK, 4) + T(t, 334 + i * 176, 1280, 31) for i, (m, t) in enumerate((('#FBE6B3', '7 tuổi'), ('#CFE7DE', 'dậy thì'), ('#C9DDEB', 'người lớn'))))
    for n, x, y, X_, Y_, t in ds: m = ms[n - 1].MAU; s += P(f'M{X_},{Y_} L{x:.0f},{y:.0f}', K0, INK, 7) + P(f'M{X_},{Y_} L{x:.0f},{y:.0f}', K0, m, 3) + C(x, y, 9, m, INK, 4)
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
    s += kq(222, [('Khó thở, ho sặc sau khi rớt mắc cài', 'Đi cấp cứu ngay, đừng chờ', '#C8402F')], 82) + hoi(222, 'Đang có chuyện gấp?') + co(262) + ko(384, 44)
    s += hoi(446, 'Đang đeo niềng mà thấy lạ?') + co(521) + kq(330, [('Răng lung lay, sợ yếu răng', q(3), '#C8388B'), ('Đốm trắng quanh mắc cài', q(7), VANG), ('Mất khay, quên đeo', q(6), '#1398C7'), ('Một răng không chịu chạy', 'Ca khó đoán số 1, trang 68', M)]) + ko(608, 76)
    s += hoi(700, 'Niềng xong rồi, hay răng tự thưa?', 150) + co(770) + kq(678, [('Hàm duy trì đeo vô chật', q(10), TIM), ('Răng cửa tự nhiên thưa ra', 'Ca khó đoán số 2, trang 70', M)], 72) + ko(862, 56)
    s += hoi(934, 'Đang tính đi niềng?', 150) + co(1006) + kq(846, [('Có cần niềng không?', q(1), '#E0322B'), ('Bị báo phải nhổ răng', q(5), '#3B4392'), ('Còn nhỏ quá hay lớn quá', q(8), XANH), ('Thấy khay bán trên mạng rẻ', q(9), '#5F6B7E')], 72) + ko(1096, 56)
    s += R(60, 1175, 320, 130, 26, INK, K0, 0) + R(54, 1168, 320, 130, 26, '#fff', INK, 6) + dongbo('Vậy là bạn chỉ tò mò. Tốt quá!', 214, 1222, 280, 31, neo='middle', lh=1.14)[0] + mui(384, 1234, 74, 0, '#17B794', 11) + kq(1186, [('Răng chạy bằng cách nào?', q(2), BACHA), ('Siết mạnh có mau xong không?', q(4), CAM)], 72)
    return s + chantrang(so)
TENTRA = ('Chỉnh nha: chọn hướng nào?', 'Bảng tra')
TRA = '''
Bảng này gợi ý **hướng hay nghĩ tới trước**, không phải chỉ định. Quyết định cuối cùng cần khám, phim và ý của người bệnh.
|Tình huống|Hướng hay nghĩ tới|Để ý điều gì?|Trang|
|Lệch nhẹ, không than phiền|Không bắt buộc niềng, dạy chải kỹ|Người bệnh muốn gì|8|
|Trẻ 7–10 tuổi, răng cửa cắn ngược|Khám sớm, thường can thiệp sớm|Lệch do răng hay do xương|50|
|Trẻ có răng cửa chìa nhiều|Hội chẩn kéo lui sớm, máng bảo vệ|Môi có khép kín không|8|
|Thiếu chỗ dưới 4 mm|Mài kẽ, nong, dời răng sau|Hình dạng răng, độ dày nướu|32|
|Thiếu chỗ từ 10 mm, môi chìa|Thường nhổ răng cối nhỏ|Neo chặn, phim sọ nghiêng|32|
|Đang niềng, phim thấy mòn chóp rõ|Ngừng kéo 2–3 tháng, chụp lại|Rút gọn mục tiêu|20|
|Đốm trắng, nướu sưng trùm mắc cài|Ngừng kéo, làm sạch trước|Hẹn lại sau 2–4 tuần|44|
|Người lớn từng viêm nha chu|Chữa ổn rồi niềng lực nhẹ|Túi, chảy máu, tái khám 3 tháng|50|
|Một răng không chịu chạy|Gõ răng, chụp phim, hỏi chấn thương|Dính khớp|68|
|Răng cửa người lớn tự thưa ra|Khám nha chu trước|Đừng khép liền|70|
|Hàm duy trì không xuống hết|Khám trong tuần|Đừng cắn ép cho lọt|62|
# Sáu câu nên hỏi trước khi ký hợp đồng niềng
1) **Ai** là người điều trị chính, có giấy phép hành nghề không?
2) Trường hợp của tôi có **mấy cách**, nếu không niềng thì sao?
3) Có **nhổ răng** không, dựa vào số đo nào?
4) Bao lâu chụp **phim** lại một lần để coi chân răng?
5) Chi phí đã gồm **hàm duy trì**, dán lại mắc cài, tái khám chưa?
6) Nếu tôi **chuyển chỗ ở** hay phải ngừng giữa chừng thì hồ sơ và tiền tính ra sao?
!noi tu:lolang:noi | Câu số một đó, phải chi tui hỏi trước khi bấm “đặt hàng”.
'''
CAP = [('Độ cắn chìa (overjet)', 'Răng cửa trên nằm trước răng cửa dưới bao xa. Đo theo chiều ngang.', 'Độ cắn phủ (overbite)', 'Răng cửa trên che răng cửa dưới bao nhiêu. Đo theo chiều đứng.'),
 ('Tiêu xương trực tiếp', 'Lực nhẹ. Tiêu ngay mặt xương sát dây chằng, răng đi đều.', 'Tiêu xương ngầm', 'Lực mạnh. Tiêu từ phía sau vùng hyalin hóa, răng khựng lại.'),
 ('Nghiêng (tipping)', 'Thân răng đi, chân răng gần như ở lại. Dễ và lẹ.', 'Tịnh tiến (bodily movement)', 'Thân và chân cùng đi. Cần lực lớn hơn, lâu hơn.'),
 ('Tiêu chân răng do chỉnh nha', 'Chóp ngắn đi, còn dây chằng, răng vẫn dời được.', 'Dính khớp răng (ankylosis)', 'Mất dây chằng, xương dính vào chân, răng đứng im.'),
 ('Đốm trắng do mất khoáng', 'Quanh mắc cài hay sát nướu, xuất hiện trong lúc niềng.', 'Nhiễm fluor men răng', 'Có từ lúc răng mọc, đối xứng hai bên, bờ mờ.'),
 ('Neo chặn', 'Giữ răng làm điểm tựa đứng yên trong lúc kéo.', 'Duy trì', 'Giữ kết quả sau khi kéo xong.'),
 ('Tái phát sau chỉnh nha', 'Từng niềng, nướu lành. Răng quay về hướng cũ.', 'Di chuyển răng bệnh lý', 'Có mất xương nha chu. Răng tự trồi, tự thưa.'),
 ('Chỉnh răng', 'Dời răng trong xương. Làm được ở mọi tuổi.', 'Chỉnh hình xương hàm', 'Dẫn hướng cho xương lớn. Phải làm khi còn đang lớn.')]
NHAM = '<p>Đọc cột trái, che cột phải và tự nói điểm khác nhau. Nói được trong một câu là đã nhớ.</p>\n<div class="caps">' + cap(CAP) + '</div>'
DO = [
 ('Mẹ đưa bé trai 9 tuổi tới: độ cắn chìa 10 mm, môi trên ngắn không che răng cửa, bé mê trượt ván. Vì sao nên bàn chuyện kéo lui **sớm** thay vì chờ đủ răng vĩnh viễn?', ['Để tránh sâu răng về sau', 'Để ngừa rối loạn thái dương hàm', 'Để giảm nguy cơ chấn thương răng cửa', 'Để khỏi phải niềng lần nào nữa'], 'C', 'Lợi ích có bằng chứng của việc chữa sớm răng cửa chìa là bớt chấn thương mới. Sau này vẫn có thể cần niềng đợt hai.', 1),
 ('Người bệnh niềng có một implant ở răng 36. Trong lúc kéo, răng nào sẽ **không** đổi chỗ, và vì sao?', ['Implant 36, vì không có dây chằng nha chu', 'Răng 35, vì nằm sát implant', 'Răng 37, vì chân răng to', 'Cả cung răng, vì implant giữ hết lại'], 'A', 'Không có dây chằng thì lực không thành tín hiệu cho tế bào. Implant đứng yên nên còn dùng được làm chỗ neo.', 2),
 ('Nữ 20 tuổi, niềng 8 tháng, **không đau**. Phim cho thấy răng 12 ngắn đi 3 mm so với đầu kỳ. Việc nên làm trước hết là gì?', ['Lấy tủy răng 12', 'Tháo hết mắc cài và nhổ răng 12', 'Kéo mạnh hơn cho mau xong', 'Ngừng kéo khoảng 2–3 tháng rồi chụp lại'], 'D', 'Tiêu chóp thường ngừng khi ngừng lực. Tủy vẫn sống nên không lấy tủy. Kéo mạnh thêm thì mòn nhiều hơn.', 3),
 ('Ba tuần sau lần kéo rất mạnh, răng nanh **gần như chưa nhích**, mà người bệnh đau nhiều. Giải thích nào hợp lý nhất?', ['Dây đã hết lực ngay từ ngày đầu', 'Vùng bị ép hyalin hóa, phải chờ tiêu xương từ phía sau', 'Răng nanh không có dây chằng', 'Xương người trẻ quá cứng'], 'B', 'Lực quá mạnh làm nghẹt mạch máu trong dây chằng. Hủy cốt bào phải đào vòng từ phía sau, nên răng khựng lại.', 4),
 ('Nữ 24 tuổi, thiếu 3 mm chỗ ở mỗi hàm, môi mỏng, mặt nhìn nghiêng phẳng. Kế hoạch nào nên nghĩ tới trước?', ['Mài kẽ và sắp đều, không nhổ răng', 'Nhổ bốn răng cối nhỏ thứ nhất', 'Nhổ bốn răng nanh', 'Phẫu thuật hai hàm'], 'A', 'Thiếu ít chỗ và môi không chìa thì nhổ sẽ dư khoảng và kéo môi lùi thêm.', 5),
 ('Nam 21 tuổi đeo khay trong. Khay đang đeo **hở 1 mm ở rìa cắn** một răng cửa bên, hôm nay tới lịch đổi khay kế. Nên làm gì?', ['Đổi khay kế cho đúng lịch', 'Bỏ hai khay, nhảy cóc cho kịp', 'Chưa đổi, hỏi lại giờ đeo và liên hệ bác sĩ', 'Ngâm khay vào nước sôi cho ôm lại'], 'C', 'Khay hở là răng chưa theo kịp. Đổi tiếp thì càng hở. Nước nóng làm nhựa biến dạng.', 6),
 ('Sau khi tháo mắc cài, răng 13 có **khung trắng đục bao quanh một ô vuông màu bình thường**. Bề mặt nhẵn, chưa có lỗ. Đây là gì?', ['Keo dán còn sót', 'Nhiễm fluor từ nhỏ', 'Men bị mài khi tháo', 'Mất khoáng men do mảng bám quanh đế mắc cài'], 'D', 'Ô vuông là chỗ được đế mắc cài che. Khung trắng là men mất khoáng. Còn nhẵn, chưa có lỗ thì ưu tiên làm sạch và fluor.', 7),
 ('Bé 6 tuổi có răng 75 sâu lớn, tủy còn chữa được. Bà nói “răng sữa mà, nhổ đi”. Lý do **chính** để giữ răng 75 là gì?', ['Răng sữa không bao giờ mọc lại', 'Giữ chỗ cho răng 35, không cho răng 36 trôi ra trước', 'Nhổ răng sữa gây liệt mặt', 'Răng 75 phải dùng tới già'], 'B', 'Răng cối sữa thứ hai đứng chắn trước răng cối lớn thứ nhất. Mất sớm thì răng 36 đổ ra trước, răng 35 mọc kẹt.', 8),
 ('Bé gái 10 tuổi, hai răng cửa trên trồi, lung lay, nướu sưng quanh đúng hai răng đó. Phim thấy tiêu xương khu trú, các răng khác bình thường. Câu hỏi nào có giá trị nhất?', ['Bé có từng quấn thun vào răng cho khít không?', 'Nhà có ai bị đái tháo đường không?', 'Bé có uống sữa buổi tối không?', 'Bé mọc răng sữa lúc mấy tháng?'], 'A', 'Thun tuột xuống dưới nướu gây viêm và tiêu xương khu trú. Thun thường không hiện trên phim nên phải hỏi.', 9),
 ('Tháo niềng 5 tháng, răng 12 từng **xoay nhiều** nay quay về một chút. Hàm duy trì đeo vẫn xuống hết nhưng chật. Hướng xử trí?', ['Bỏ hàm, chờ răng tự ổn', 'Đeo lại cả ngày vài ngày, rồi hẹn kiểm tra', 'Nhổ răng khôn để răng hết chạy', 'Dán mắc cài lại ngay hôm nay cho cả hai hàm'], 'B', 'Sợi trên mào xương ổn định chậm nhất nên răng từng xoay dễ quay về. Hàm còn xuống hết thì đeo lại liền là kịp.', 10)]
phu2.DO = DO; dohtml, dapan = phu2.dohtml, phu2.dapan
TD = [('Chỉnh nha', 'ngành sắp xếp răng và hướng dẫn xương hàm', 'orthodontics'), ('Cắn chéo', 'răng trên cắn vào phía trong răng dưới', 'crossbite'), ('Cắn hở', 'hai hàm khép mà răng không chạm nhau', 'open bite'), ('Dây cung', 'dây kim loại nối các mắc cài', 'archwire'), ('Di chuyển răng bệnh lý', 'răng tự đi vì mất xương nâng đỡ', 'pathologic tooth migration'), ('Dính khớp răng', 'chân răng dính thẳng vào xương', 'ankylosis'), ('Đốm trắng', 'men mất khoáng, chưa thành lỗ', 'white spot lesion'), ('Đường thẩm mỹ', 'đường nối đỉnh mũi với cằm', 'E-line'), ('Độ cắn chìa', 'khoảng cách trước sau của răng cửa', 'overjet'),
 ('Độ cắn phủ', 'phần răng cửa dưới bị che theo chiều đứng', 'overbite'), ('Hàm duy trì', 'khí cụ giữ răng sau khi niềng', 'retainer'), ('Hyalin hóa', 'dây chằng bị ép mất tế bào, trong như kính', 'hyalinization'), ('IOTN', 'chỉ số nhu cầu điều trị chỉnh nha', 'Index of Orthodontic Treatment Need'), ('Khay trong', 'chuỗi khay nhựa dời răng từng chút', 'clear aligner'), ('Khí cụ giữ khoảng', 'giữ chỗ khi mất răng sữa sớm', 'space maintainer'), ('Mài kẽ', 'mài mỏng men mặt bên để lấy chỗ', 'interproximal reduction'), ('Mắc cài', 'miếng dán trên răng để giữ dây', 'bracket'), ('Neo chặn', 'sự đứng vững của điểm tựa khi kéo', 'anchorage'),
 ('Nút dán', 'cục composite cho khay bám', 'attachment'), ('Sai khớp cắn', 'răng hay hai hàm khớp nhau không đúng', 'malocclusion'), ('Sợi trên mào xương', 'sợi nướu đàn hồi, ổn định chậm', 'supracrestal fibres'), ('Tái phát', 'răng lệch lại sau điều trị', 'relapse'), ('Tiêu chân răng', 'chân răng ngắn đi do hủy cốt bào', 'root resorption'), ('Tịnh tiến', 'thân và chân răng cùng đi', 'bodily movement'), ('Trồi răng', 'răng được kéo ra khỏi ổ', 'extrusion'), ('Vít nhỏ', 'vít tạm trong xương để làm neo', 'mini-screw')]
phu2.TD = [(a, b) for a, b, c in TD]; phu2.EN = [c for a, b, c in TD]; tudien = phu2.tudien
_B = 'Batista KBSL và cs. Cochrane 2018;3:CD003452. Chữa sớm răng cửa chìa.'; _P = 'Proffit WR và cs. Contemporary Orthodontics, bản 6. Elsevier; 2019.'; _H = 'Herrera D và cs. J Clin Periodontol 2022;49(Suppl 24):4–71. Hướng dẫn nha chu giai đoạn IV.'
NGUON = [
 ['Brook PH, Shaw WC. Eur J Orthod 1989;11:309–320. Chỉ số IOTN.', 'Macey R và cs. AJODO 2020;157:738–744. Lệch răng và sức khỏe răng miệng.', _B, 'Michelotti A, Iodice G. J Oral Rehabil 2010;37:411–429. Chỉnh nha và rối loạn thái dương hàm.'],
 ['Krishnan V, Davidovitch Z. AJODO 2006;129:469.e1–32. Phản ứng của mô với lực.', 'Theodorou CI và cs. AJODO 2019;156:582–592. Lực tối ưu.', 'Tsichlaki A và cs. AJODO 2016;149:308–318. Thời gian điều trị.'],
 ['Malmgren O và cs. Am J Orthod 1982;82:487–491. Phân độ tiêu chóp.', 'Sondeijker CFW và cs. Eur J Orthod 2020;42:157–164. Hướng dẫn về tiêu chân răng.', 'Gandhi V và cs. Prog Orthod 2021;22:3. Mức tiêu chân răng cửa trên.', 'Bollen AM và cs. J Am Dent Assoc 2008;139:413–422. Chỉnh nha và nha chu.', 'Papageorgiou SN và cs. Eur J Orthod 2018;40:176–194. Bám dính sau chỉnh nha.', 'Weltman B và cs. AJODO 2010;137:462–476. Lực và tiêu chân răng.', 'Levander E và cs. Eur J Orthod 1994;16:223–228. Ngừng kéo khi thấy tiêu chóp.', 'Segal GR và cs. Orthod Craniofac Res 2004;7:71–78. Yếu tố điều trị và tiêu chóp.'],
 ['Theodorou CI 2019, như câu 2.', _P, 'El-Angbawi A và cs. Cochrane 2023;6:CD010887. Cách làm răng chạy nhanh.', 'Monk AB và cs. Cochrane 2017;11:CD003976. Thuốc giảm đau khi chỉnh nha.'],
 ['Proffit WR 2019, như câu 4.', 'Leonardi R và cs. Angle Orthod 2010;80:211–216. Môi sau khi nhổ bốn răng cối nhỏ.', 'Konstantonis D và cs. Orthod Craniofac Res 2018;21:167–179. Nhổ và không nhổ răng.'],
 ['Clin Oral Investig 2024;28:249. Khay và mắc cài ở ca chen nhẹ tới vừa.', 'Jaber ST và cs. Cureus 2023;15:e38311. Khay và mắc cài ở ca nhổ răng.', 'Ke Y và cs. BMC Oral Health 2019;19:24. Khay so với mắc cài.', 'Mã PMC11641221. Mảng bám khi đeo khay và mắc cài.'],
 ['Øgaard B và cs. AJODO 1988;94:68–73. Mất khoáng quanh mắc cài.', 'Sundararaj D và cs. J Int Soc Prev Community Dent 2015;5:433–439. Tỷ lệ đốm trắng.', 'BMC Oral Health 2025;25:1058. Súc miệng fluor khi chỉnh nha.', 'Benson PE và cs. Cochrane 2019;11:CD003809. Fluor khi đeo mắc cài.'],
 ['American Association of Orthodontists. Khuyến cáo khám chỉnh nha lần đầu.', 'Batista KBSL 2018, như câu 1.', 'Proffit WR 2019, như câu 4.', _H, 'Martin C và cs. J Clin Periodontol 2022;49(Suppl 24):72–101. Chỉnh nha ở người nha chu.'],
 ['Dianiskova S và cs. World J Clin Cases 2016;4:285. Mất răng do thun.', 'FDA (Hoa Kỳ). Trang thông tin về khay niềng trong suốt.', 'Belgal P và cs. Dent J 2023;11:174. Báo cáo sự cố của khay bán trực tiếp.', 'Luật Khám bệnh, chữa bệnh số 15/2023/QH15.', 'VnExpress 26/7/2025. Gặp họa khi niềng răng thẩm mỹ.'],
 ['Proffit WR 2019, như câu 4.', 'British Orthodontic Society 2013. Hướng dẫn duy trì.', 'Martin C và cs. Cochrane 2023;5:CD002283. Các cách duy trì.', 'Little RM và cs. AJODO 1988;93:423–428. Theo dõi 10–20 năm.', 'Angle Orthod, mã PMC8597330. Duy trì hơn 10 năm.'],
 ['Campbell KM và cs. J Can Dent Assoc 2005;71:763–768. Dính khớp răng.', 'Sandler C và cs. J Orthod 2021;48:74–81. Chỉnh nha cho răng từng chấn thương.', 'Mã PMC11399084. Răng di chuyển ở nha chu giai đoạn III, IV.', 'Herrera D 2022, như câu 8.']]
phu2.NGUON = NGUON
def nguon(ms): return phu2.nguon(ms).replace('lấy theo giáo trình của Ôn Luyện Nha Khoa.', 'lấy theo giáo trình của Ôn Luyện Nha Khoa và kiến thức chỉnh nha thường dạy. Nhiều nguồn tiếng Anh được đọc ở bản tóm tắt. AJODO là Am J Orthod Dentofacial Orthop.')
def biasau():
    s = tia(-14, -14, W + 28, H + 28, '#D5B6DF', '#EBD9F1', .5, .42, 26)
    s += R(54, 50, 892, 560, 0, '#fff', INK, 8) + f'<clipPath id="bs"><rect x="54" y="50" width="892" height="560"/></clipPath><g clip-path="url(#bs)">' + boi('quan', 54, 50, 892, 560) + nguoi('nga', 220, 430, .98, 'cuoi', 'cuoito', 'gio', do='khay', lat=False)[0] + nguoi('men', 510, 440, .92, 'nham', 'noi', 'chong', lat=True)[0] + nguoi('tam', 790, 420, .98, 'cuoi', 'cuoito', 'gio', do='lyham', lat=True)[0] + '</g>' + R(54, 50, 892, 560, 0, K0, INK, 8)
    for B, t, mg in (((84, 96, 370, 192), 'Hàm duy trì đâu, giơ lên coi!', (226, 440)), ((400, 190, 640, 282), 'Tui… để quên ở nhà.', (505, 440)), ((610, 96, 926, 188), 'Của tui lúc nào cũng mang theo ly!', (780, 420))): s += bongbong(B, can(tu(t), 31, 2), mg, {})
    s += chuto(['Số sau bạn muốn hỏi gì?'], 500, 706, 66, neo='middle')
    for i, (t, p) in enumerate((('Lấy tủy rồi sao vẫn nhức?', 'nội nha, quanh chóp, ống tủy sót'), ('Răng sữa sâu có cần trám?', 'răng trẻ em, mầm răng, giữ khoảng'), ('Tẩy trắng có làm hư răng?', 'màu răng, thuốc tẩy, ê buốt, dán sứ'))):
        y = 748 + i * 104; s += R(54, y, 892, 90, 20, '#fff', INK, 6) + R(80, y + 23, 44, 44, 9, '#FFE27A', INK, 5) + T(t, 150, y + 43, 34, INK, 'tua', 'start') + T(p, 150, y + 74, 27, '#4A4048', neo='start')
    s += R(54, 1068, 892, 180, 20, '#FFE27A', INK, 6) + T('Bảy ngày đeo hàm duy trì (hoặc đủ giờ đeo khay), tô vào ô:', 84, 1112, 32, neo='start')
    for i, d in enumerate(('T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'CN')): x = 226 + i * 102; s += T(d, x + 26, 1152, 28) + R(x, 1162, 52, 32, 7, '#fff', INK, 4) + R(x, 1202, 52, 32, 7, '#fff', INK, 4)
    s += T('Đeo', 84, 1187, 28, neo='start') + T('Chải kẽ', 84, 1227, 28, neo='start')
    return s + logo(54, 1282, 92, 6) + f'<text class="tua" x="168" y="1326" font-size="44" fill="{INK}">Ôn Luyện Nha Khoa</text>' + T('Vì Răng? · Số 6 · Tài liệu mang tính tham khảo', 168, 1364, 30, INK, neo='start')
