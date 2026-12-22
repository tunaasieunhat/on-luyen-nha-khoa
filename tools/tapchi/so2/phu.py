# Các trang phụ: nhân vật, mục lục, bản đồ, bảng tra, nhầm hoài, đố nhanh, đáp án, từ điển, nguồn, bìa sau
from chung import *
from khuonmau import chuto, logo, chantrang
from giai import L, dan, mix as mx
import ve
def dongbo(t, x, y, w, size=26, f=INK, lh=1.25, font=None, cls='tay', neo='start', dam=None):
    fo = font or TAY; ds = []; cur = ''
    for a in t.split():
        if cur and fo.w(cur + ' ' + a, size) > w: ds.append(cur); cur = a
        else: cur = (cur + ' ' + a).strip()
    ds.append(cur)
    return ''.join(f'<text x="{x}" y="{y+i*size*lh:.0f}" class="{cls}" font-size="{size}" fill="{f}" text-anchor="{neo}"{f" font-weight=%s" % dam if dam else ""}>{e(d)}</text>' for i, d in enumerate(ds)), len(ds)
def nhanvat(so):
    s = R(-14, -14, W + 28, H + 28, 0, '#6F8FCB', K0, 0) + cham(0, 0, W, 500, '#3E77FF', 9, 'tr', 13) + chuto(['Dàn nhân vật'], 54, 140, 96) + T('Gặp mặt sáu người trước khi vào truyện', 58, 192, 36, '#fff', neo='start')
    ds = [('nga', 'Ngà', 'Sinh viên năm 4', 'Nhạy cảm, hay hỏi “vì sao”. Đụng chút là la, y như ngà răng.', 'lap', 'cuoito', 'chi', {}), ('men', 'Men', 'Sinh viên năm 4', 'Cứng đầu, tỉnh bơ, thích làm cho lẹ. Ít khi thấy ê.', 'lim', 'nhech', 'khoanh', {}), ('tuy', 'Cô Tủy', 'Bác sĩ hướng dẫn', 'Ở trung tâm mọi chuyện. Bình tĩnh, trừ lúc 2 giờ sáng.', 'thuong', 'cuoi', 'chong', {}),
          ('bay', 'Chú Bảy', 'Bệnh nhân ruột', 'Chủ nhân răng 36, răng 46. Ghiền trà đá và bánh mì.', 'cuoi', 'cuoito', 'cam', dict(do='trada')), ('tu', 'Cô Tư', 'Bán chè đầu hẻm', 'Răng đau kiểu lạ, là khách mời của ca khó đoán số 1.', 'thuong', 'cuoi', 'cam', dict(do='che')), ('ship', 'Anh Shipper', 'Giao hàng', 'Chạy xe cả ngày ngoài gió. Khách mời của ca khó đoán số 2.', 'cuoi', 'cuoito', 'xuoi', {})]
    for i, (k, t, v, m, a, b, c, kw) in enumerate(ds):
        x = 54 + (i % 3) * 302; y = 232 + (i // 3) * 566
        s += R(x + 7, y + 8, 288, 540, 26, INK, K0, 0) + R(x, y, 288, 540, 26, '#fff', INK, 6) + R(x + 12, y + 12, 264, 306, 18, ('#D6F5EC', '#DCE6FF', '#FFE3E0', '#FFF0C2', '#EDE3FB', '#FFE6D3')[i], K0, 0)
        IDC[0] += 1; cid = f'nv{IDC[0]}'; s += f'<clipPath id="{cid}"><rect x="{x+12}" y="{y+12}" width="264" height="306" rx="18"/></clipPath><g clip-path="url(#{cid})">' + nguoi(k, x + 144, y + 152, .92 if k != 'tu' else .84, a, b, c, **kw)[0] + '</g>'
        s += T(t, x + 144, y + 366, 38, INK, 'tua') + T(v, x + 144, y + 400, 28, '#D6351F') + dongbo(m, x + 144, y + 436, 250, 26, neo='middle')[0]
    return s + chantrang(so, '#fff')
def tihon(so):
    s = R(-14, -14, W + 28, H + 28, 0, '#FFF6DF', K0, 0) + chuto(['Dàn nhân vật *tí hon*'], 54, 130, 82, nhan='#FFE45C') + T('Bạn chỉ gặp họ khi phóng to miếng trám. Nhớ mặt để đọc truyện cho dễ.', 58, 180, 31, neo='start')
    ds = [('giot', 'Dịch ngà', 'Chất lỏng trong ống ngà. Chạy đi đâu là ê theo đó.', 'cuoi', 'cuoito', {}), ('ad', 'Sợi Aδ', 'Thần kinh dẫn nhanh. Báo đau nhói, ngắn.', 'gian', 'cuoito', {}), ('c', 'Sợi C', 'Thần kinh dẫn chậm. Báo đau âm ỉ, dai.', 'lim', 'noi', {}), ('nbn', 'Nguyên bào ngà', 'Tế bào tạo ngà, xếp hàng ở rìa tủy.', 'thuong', 'cuoi', {}),
          ('cola', 'Sợi collagen', 'Lưới sợi còn lại sau khi axit lấy khoáng.', 'cuoi', 'cuoi', dict(h=84)), ('moi', 'Keo dán', 'Primer và nhựa dán, bắc cầu giữa răng và composite.', 'gian', 'cuoito', {}), ('mono', 'Monome', 'Phân tử nhựa. Nối nhau thành chuỗi khi có đèn.', 'cuoi', 'cuoito', {}), ('goc', 'Gốc tự do', 'Có electron lẻ, rủ mọi người nắm tay.', 'gian', 'cuoito', {}),
          ('bot', 'Nước bọt', '99% nước, còn lại là protein dính dai.', 'lap', 'cuoito', {}), ('vl', 'Vi lậu', 'Đi qua khe hở, dẫn cả vi khuẩn.', 'liec', 'nhech', {}), ('sl', 'Siêu lậu', 'Không cần khe, chui trong lớp lai.', 'gian', '', {}), ('lx', 'Dây chằng nha chu', 'Tấm nệm treo răng vào xương, rất nhạy với lực.', 'lolang', 'mim', {})]
    for i, (k, t, m, a, b, kw) in enumerate(ds):
        x = 54 + (i % 3) * 302; y = 214 + (i // 3) * 287
        IDC[0] += 1; ck = f'th{IDC[0]}'; s += R(x, y, 288, 272, 22, '#fff', INK, 5) + f'<clipPath id="{ck}"><rect x="{x+3}" y="{y+3}" width="282" height="158" rx="19"/></clipPath><g clip-path="url(#{ck})">' + li(k, x + 74, y + (84 if k not in ('ad', 'c', 'cola') else 78) + (14 if k == 'nbn' else 0), .86 if k not in ('bot', 'nbn', 'ad', 'c') else .74, a, b, None if k not in ('ad', 'c') else 'xuong', **kw)[0] + '</g>'
        s += dongbo(t, x + 146, y + 70, 136, 29, INK, 1.12, ve.Do('paytone-one-*-400-normal.woff2'), 'tua')[0] + dongbo(m, x + 20, y + 188, 256, 26.5, lh=1.2)[0]
    return s + chantrang(so)
def mucluc(so, ms):
    s = R(-14, -14, W + 28, H + 28, 0, '#fff', K0, 0) + R(-14, -14, W + 28, 210, 0, '#E79C68', K0, 0) + P('M0,196 H1000', K0, INK, 9) + chuto(['Trong số này'], 54, 132, 94) + G('translate(866,104) rotate(8)', C(0, 0, 74, '#FFE27A', INK, 6) + T('SỐ', 0, -14, 34, INK, 'to') + T('2', 0, 46, 66, INK, 'to'))
    y = 226
    def dg(tr, t, phu, m, y, cao=71):
        return R(54, y, 892, cao, 16, mx(m, '#ffffff', .86), INK, 4) + R(54, y, 96, cao, 16, m, INK, 4) + T(str(tr), 102, y + cao / 2 + 15, 40, INK if m == VANG else '#fff', 'to') + T(t, 170, y + (33 if phu else cao / 2 + 11), 32 if len(t) < 44 else 29, INK, 'tua', 'start') + (T(phu, 170, y + 60, 25, '#44476b', neo='start') if phu else '')
    s += dg(6, 'Bản đồ cơn ê', '', '#1B1B3A', y, 54); y += 64
    for i, m in enumerate(ms): s += dg(8 + 6 * i, f'{i+1}. ' + ' '.join(m.HOI).replace('*', ''), f'Truyện: {m.TUA}', m.MAU, y); y += 79
    for tr, t in ((68, 'Hai ca khó đoán'), (72, 'Bảng tra: đau kiểu nào, nghĩ tới gì'), (73, 'Nhầm hoài: 8 cặp dễ lẫn'), (74, 'Đố nhanh 10 câu, đáp án có giải thích'), (78, 'Từ điển bỏ túi và nguồn')): s += dg(tr, t, '', '#1B1B3A', y, 44); y += 50
    return s + chantrang(so)
def bando(so, ms):
    s = R(-14, -14, W + 28, H + 28, 0, '#EAF6FF', K0, 0) + chuto(['Bản đồ *cơn ê*'], 54, 126, 92, nhan='#FFE45C') + T('Mười chỗ có thể sinh chuyện sau khi trám một cái răng', 58, 178, 33, neo='start')
    # răng cắt dọc
    s += P('M0,900 Q160,850 250,870 L250,1412 H0 Z M1000,900 Q840,850 750,870 L750,1412 H1000 Z', '#FF9FAA', INK, 7) + P('M0,1010 Q120,960 246,980 V1412 H0 Z M1000,1010 Q880,960 754,980 V1412 H1000 Z', '#F7D9A6', INK, 6)
    s += P('M244,1412 C256,1200 240,1040 226,930 M756,1412 C744,1200 760,1040 774,930', K0, '#FFD0D8', 34)
    s += P('M250,1412 C262,1200 246,1010 226,880 C180,760 180,596 268,530 C332,482 420,572 500,572 C580,572 668,482 732,530 C820,596 820,760 774,880 C754,1010 738,1200 750,1412 Z', '#F4C95D', INK, 8)
    s += P('M226,880 C180,760 180,596 268,530 C332,482 420,572 500,572 C580,572 668,482 732,530 C820,596 820,760 774,880 C744,780 744,680 690,640 C620,610 560,650 500,650 C440,650 380,610 310,640 C256,680 256,780 226,880 Z', '#fff', INK, 7)
    s += P('M350,1412 C360,1240 350,1100 372,1000 C384,930 420,900 440,940 C470,985 530,985 560,940 C580,900 616,930 628,1000 C650,1100 640,1240 650,1412 Z', '#FF8A97', INK, 7) + P('M440,1412 C430,1240 452,1120 414,1010 M560,1412 C570,1240 548,1120 586,1010', K0, '#C62F22', 10)
    for x in range(330, 700, 34): s += P(f'M{x},{842+abs(x-500)*.0:.0f} L{500+(x-500)*.62:.0f},{930+abs(x-500)*.05:.0f}', K0, '#C99B3F', 4)
    s += P('M372,546 L404,800 Q408,826 436,826 H564 Q592,826 596,800 L628,546 C590,562 540,572 500,572 C460,572 410,562 372,546 Z', '#A9D4FF', INK, 7) + P('M404,790 Q408,818 436,818 H564 Q592,818 596,790', K0, '#FF9F5A', 13) + R(458, 812, 84, 15, 4, '#fff', INK, 4)
    s += P('M120,214 H880 V300 Q790,390 690,374 Q600,330 500,372 Q400,330 310,374 Q210,390 120,300 Z', '#fff', INK, 7) + P('M560,214 H880 V300 Q790,390 690,374 Q620,348 560,350 Z', '#F6C544', INK, 6) + L('mão kim loại', 720, 262, 23, 'middle', dam=800) + L('ở răng đối', 720, 290, 23, 'middle', dam=800) + L('răng đối diện', 330, 282, 23, 'middle', dam=700)
    # ghim
    ds = [(1, 300, 720, 88, 700), (2, 410, 776, 88, 812), (3, 624, 560, 912, 470), (4, 500, 690, 88, 594), (5, 470, 796, 88, 924), (6, 372, 550, 88, 496), (7, 530, 818, 912, 812), (8, 500, 572, 88, 402), (9, 640, 366, 912, 372), (10, 600, 1090, 912, 1090)]
    tt = ['Ngà đầy ống', 'Lớp lai xẹp', 'Dính nước bọt', 'Composite co', 'Đáy chưa chín', 'Bờ bị rò', 'Lót thừa, lót thiếu', 'Trám cao', 'Hai kim loại chạm', 'Tủy viêm']
    for (n, x, y, X, Y), t in zip(ds, tt):
        m = ms[n - 1].MAU; s += P(f'M{X},{Y} L{x},{y}', K0, INK, 7) + P(f'M{X},{Y} L{x},{y}', K0, m, 3) + C(x, y, 9, m, INK, 4)
    for (n, x, y, X, Y), t in zip(ds, tt):
        m = ms[n - 1].MAU; tr = X < 500; w = max(TAY.w(t, 29), TAY.w(f'trang {8+6*(n-1)}', 25)) + 96; x0 = 24 if tr else 976 - w
        s += R(x0, Y - 38, w, 76, 18, '#fff', INK, 5) + C(x0 + 38, Y, 27, m, INK, 5) + T(str(n), x0 + 38, Y + 11, 31, INK if m == VANG else '#fff', 'to') + T(t, x0 + 74, Y - 4, 29, neo='start') + T(f'trang {8+6*(n-1)}', x0 + 74, Y + 25, 25, '#D6351F', neo='start')
    s += L('men', 768, 640, 24, 'middle', dam=800) + L('ngà', 262, 1000, 26, dam=800) + L('tủy', 482, 1200, 28, dam=800) + L('composite', 446, 640, 24, dam=700) + L('nướu', 876, 958, 25, dam=700) + L('xương', 80, 1130, 25, dam=700)
    return s + R(0, 1362, W, 60, 0, '#fff', K0, 0, 'opacity=".85"') + chantrang(so)
def tim(so):
    s = R(-14, -14, W + 28, H + 28, 0, '#fff', K0, 0) + R(-14, -14, W + 28, 204, 0, '#6F8FCB', K0, 0) + P('M0,190 H1000', K0, INK, 9) + chuto(['Bắt đầu từ *cơn đau*'], 54, 124, 82) + T('Hỏi từ trên xuống. Gặp “Có” thì rẽ phải.', 58, 170, 32, '#fff', neo='start')
    TU = ve.Do('paytone-one-*-400-normal.woff2')
    def hoi(y, t, cao=176): d, n = dongbo(t, 214, y + cao / 2 - 22, 292, 31, INK, 1.16, TU, 'tua', 'middle'); return R(54 + 6, y + 7, 320, cao, 26, INK, K0, 0) + R(54, y, 320, cao, 26, '#FFE27A', INK, 6) + dongbo(t, 214, y + cao / 2 - (n - 1) * 18 + 11, 292, 31, INK, 1.16, TU, 'tua', 'middle')[0]
    def kq(y, ds, cao):
        o = ''; h = (cao - (len(ds) - 1) * 12) / len(ds)
        for i, (a, b, c, m) in enumerate(ds):
            Y = y + i * (h + 12); o += R(476, Y, 470, h, 18, mx(m, '#ffffff', .85), INK, 5) + R(476, Y, 16, h, 6, m, K0, 0) + dongbo(a, 510, Y + 34, 420, 28, lh=1.12)[0] + T(b, 510, Y + h - 16, 27, dam_(m), 'tua', 'start') + T(c, 930, Y + h - 16, 26, '#D6351F', neo='end')
        return o
    dam_ = lambda m: {VANG: '#A66A00', BACHA: '#0B7A61'}.get(m, m)
    y = 222
    s += hoi(y, 'Đau tự nhiên, nhức đêm, hoặc kéo dài sau khi hết lạnh?') + mui(384, y + 88, 74, 0, '#17B794', 11) + T('Có', 420, y + 58, 32, '#0B7A61', 'tua') + kq(y, [('Nghĩ viêm tủy không hồi phục. Khám sớm.', 'Câu hỏi 10', 'trang 62', '#C8388B')], 150); y2 = y + 260
    s += mui(214, y + 188, 0, 58, '#8E9BB0', 11) + T('Không', 292, y + 230, 32, INK, 'tua')
    s += hoi(y2, 'Đau lúc cắn, nhai hoặc hai hàm chạm nhau?') + mui(384, y2 + 88, 74, 0, '#17B794', 11) + T('Có', 420, y2 + 58, 32, '#0B7A61', 'tua') + kq(y2 - 60, [('Chạm vào là đau, thấy cộm', 'Trám cao: câu hỏi 8', 'trang 50', '#E0322B'), ('Nhả ra mới đau rõ', 'Ca khó đoán số 1', 'trang 68', '#1B1B3A'), ('Nhói lúc kim loại vừa chạm', 'Câu hỏi 9', 'trang 56', TIM)], 336); y3 = y2 + 340
    s += mui(214, y2 + 188, 0, 138, '#8E9BB0', 11) + T('Không', 292, y2 + 262, 32, INK, 'tua')
    s += hoi(y3, 'Ê khi gặp lạnh, hơi, đồ ngọt, vài giây là hết?') + mui(384, y3 + 88, 74, 0, '#17B794', 11) + T('Có', 420, y3 + 58, 32, '#0B7A61', 'tua') + kq(y3 - 10, [('Mới trám vài ngày: xem lại bước dán, đắp, chiếu đèn', 'Câu hỏi 2, 3, 4, 5', 'trang 14–37', BACHA), ('Trám lâu rồi, nay mới ê', 'Vi lậu: câu hỏi 6', 'trang 38', '#3B4392'), ('Lộ ngà ở cổ răng, không liên quan miếng trám', 'Câu hỏi 1', 'trang 8', CAM)], 390); y4 = y3 + 330
    s += mui(214, y3 + 188, 0, 160, '#8E9BB0', 11) + T('Không', 292, y3 + 256, 32, INK, 'tua')
    s += R(60, y4 + 45, 320, 124, 26, INK, K0, 0) + R(54, y4 + 38, 320, 124, 26, '#fff', INK, 6) + dongbo('Đau mơ hồ nhiều răng? Có thể không phải do răng.', 214, y4 + 94, 292, 30, neo='middle', lh=1.14)[0] + mui(384, y4 + 118, 74, 0, '#17B794', 11) + kq(y4 + 74, [('Ê nhiều răng trên, cúi xuống đau hơn', 'Ca khó đoán số 2', 'trang 70', '#1398C7')], 108)
    return s + chantrang(so)
def biasau():
    s = tia(0, 0, W, H, '#5C7DBD', '#7A98D2', .5, .42, 26)
    s += R(54, 50, 892, 560, 0, '#fff', INK, 8) + f'<clipPath id="bs"><rect x="54" y="50" width="892" height="560"/></clipPath><g clip-path="url(#bs)">' + boi('quan', 54, 50, 892, 560) + nguoi('bay', 250, 380, 1.12, 'cuoi', 'cuoito', 'cam', do='trada')[0] + nguoi('men', 520, 400, 1.0, 'lim', 'nhech', 'cam', do='che')[0] + nguoi('nga', 770, 390, 1.05, 'cuoi', 'cuoito', 'cam', do='trada')[0] + '</g>' + R(54, 50, 892, 560, 0, K0, INK, 8)
    for B, t, mg in (((84, 118, 400, 218), 'Hết ê rồi, cho tui ly *nhiều đá!*', (250, 440)), ((560, 112, 916, 212), 'Số sau mình hỏi *chuyện gì* đây ta?', (770, 432))): s += bongbong(B, can(tu(t), 33, 2), mg, {})
    s += chuto(['Số sau bạn muốn hỏi gì?'], 500, 706, 66, neo='middle')
    for i, (t, p) in enumerate((('Nhổ răng khôn xong sao sưng?', 'viêm, đông máu, ổ răng khô'), ('Tê rồi sao vẫn đau?', 'thuốc tê, thần kinh, mô viêm'), ('Lấy tủy rồi sao vẫn nhức?', 'nội nha, quanh chóp, ống tủy sót'))):
        y = 748 + i * 104; s += R(54, y, 892, 90, 20, '#fff', INK, 6) + R(80, y + 23, 44, 44, 9, '#FFE27A', INK, 5) + T(t, 150, y + 43, 34, INK, 'tua', 'start') + T(p, 150, y + 74, 27, '#44476b', neo='start')
    s += R(54, 1068, 892, 180, 20, '#FFE27A', INK, 6) + T('Câu tui thắc mắc hoài mà chưa dám hỏi:', 84, 1112, 32, neo='start') + ''.join(P(f'M84,{1156+i*38} H916', K0, INK, 3, 'stroke-dasharray="2 9"') for i in range(3))
    return s + logo(54, 1282, 92, 6) + f'<text class="tua" x="168" y="1326" font-size="44" fill="{INK}">Ôn Luyện Nha Khoa</text>' + T('Vì Răng? · Số 2 · Tài liệu mang tính tham khảo', 168, 1364, 30, INK, neo='start')

NGO = '''
> “Vì răng?” là cách người miền Trung hỏi “vì sao?”. Tạp chí này hỏi vì sao về cái răng, nên lấy luôn tên đó.
# Vì sao có tạp chí này?
Trong giờ lâm sàng có những câu ai cũng thắc mắc mà ít ai dám hỏi: men với ngà cùng gặp lạnh, sao chỉ ngà ê? Sao thổi khô lại hỏng? Sách có trả lời, nhưng nằm rải rác ở nhiều môn.
Mỗi số **Vì Răng?** chọn **một chủ đề chính** rồi gom nhiều câu hỏi xoay quanh nó. Số này bắt đầu từ câu bệnh nhân hỏi nhiều nhất: “Trám xong sao vẫn ê?”.
# Mỗi câu hỏi có gì?
|Phần|Số trang|Đọc để làm gì|
|**Truyện tranh**|3|Hiểu cơ chế bằng hình, nhớ lâu|
|**Nói cho đúng**|2|Thuật ngữ chuẩn, hình, bảng, số liệu có nguồn|
|**Ra phòng khám**|1|Ca ngắn, các bước làm đúng, hiểu lầm hay gặp|
Truyện thì nói vui, nhưng thuật ngữ trong truyện vẫn đúng như trong sách. Chỗ nào khoa học còn tranh cãi, trang giải thích sẽ nói rõ là còn tranh cãi.
# Đọc sao cho đỡ quên?
1) Đọc tên câu hỏi, tự trả lời trước trong đầu.
2) Đọc truyện, rồi thử kể lại cơ chế cho bạn cùng bàn.
3) Đọc phần giải thích, sửa chỗ mình kể sai.
4) Vài ngày sau quay lại làm “Đố nhanh” ở trang 74.
!noi tuy:cuoi:cuoito | Tạp chí này để học và ôn. Khi điều trị thật, các em theo phác đồ của cơ sở và hướng dẫn của từng vật liệu nhé.
!noi bay:cuoi:cuoito | Còn tui thì chịu ê giùm cho mấy đứa học!
'''
TRA = '''
Dùng bảng này để **bắt đầu suy nghĩ**, không thay cho khám. Luôn thử lạnh, gõ, cắn, sờ và chụp phim khi cần.
|Bệnh nhân kể|Nghĩ tới đầu tiên|Kiểm tra ngay|Trang|
|Uống lạnh nhói, ngưng là hết, mỗi ngày mỗi đỡ|Ê sau trám thông thường, tủy viêm có hồi phục|Thử lạnh so với răng chứng, hẹn lại|62|
|Uống lạnh nhói, có vùng cổ răng lộ|Ê ngà|Xịt hơi vào cổ răng|8|
|Cắn chạm là đau, thấy cộm|Trám cao|Giấy cắn, so với răng bên cạnh|50|
|Nhai trúng một điểm thì nhói, khớp đã đúng|Bong đáy do co hoặc dán kém|Ấn lên giữa miếng trám|26|
|Nhói khi **nhả** ra, hay ê lạnh|Nứt răng|Cắn từng múi, nhuộm màu, chiếu sáng xuyên|68|
|Nhói lúc hai kim loại vừa chạm, vị kim loại|Sốc galvanic|Tìm hai kim loại khác nhau|56|
|Trám nhiều năm, gần đây mới ê, bờ hở|Vi lậu, sâu thứ phát|Thám trâm nhẹ, phim cánh cắn|38|
|Đau tự nhiên, nhức đêm, uống nóng đau dai|Viêm tủy không hồi phục|Thử lạnh, nóng, gõ, phim|62|
|Đau nhức rồi tự nhiên im|Tủy hoại tử|Thử tủy, phim quanh chóp|62|
|Ê nhiều răng trên một bên, đang nghẹt mũi|Viêm xoang hàm|Thử tủy từng răng, ấn vùng má|70|
|Sưng mặt, sốt, há miệng khó, khó nuốt|**Nhiễm trùng lan rộng**|Chuyển cấp cứu ngay|–|
# Năm câu hỏi đừng bao giờ quên
1) Đau **khi nào**: tự nhiên hay có kích thích?
2) Đau **bao lâu** sau khi hết kích thích?
3) Đau **ở đâu**: chỉ được răng, hay lan mơ hồ?
4) Đau **ra sao**: nhói, âm ỉ, giật theo nhịp mạch?
5) So với hôm qua: **đỡ hay tăng**?
'''
def cap(ds):
    return ''.join(f'<div class="cap"><div><b>{a}</b><p>{b}</p></div><i>≠</i><div><b>{c}</b><p>{d}</p></div></div>' for a, b, c, d in ds)
CAP = [('Vi lậu', 'Có khe. Vi khuẩn lọt qua được.', 'Siêu lậu', 'Không khe. Nằm trong lớp lai, chỉ nước và ion qua.'),
 ('Ê ngà', 'Do dịch trong ống ngà chuyển động. Tủy có thể hoàn toàn bình thường.', 'Viêm tủy', 'Mô tủy đang viêm. Kích thích nhẹ cũng đau, có thể đau tự phát.'),
 ('Viêm tủy có hồi phục', 'Lạnh thì nhói, vài giây hết. Không đau tự phát.', 'Viêm tủy không hồi phục', 'Đau kéo dài, tự phát, có thể lan và nhức đêm.'),
 ('Co thể tích', 'Vật liệu nhỏ lại bao nhiêu phần trăm.', 'Ứng suất co', 'Lực kéo sinh ra khi muốn co mà bị vách giữ lại.'),
 ('Lớp lót (liner)', 'Mỏng dưới 0,5 mm, tác động lên tủy và bít kín.', 'Lớp nền (base)', 'Dày hơn, thay phần ngà đã mất và cách nhiệt.'),
 ('Primer', 'Ưa nước, thấm vào lưới collagen, mở đường.', 'Keo dán (adhesive)', 'Kỵ nước hơn, lấp đầy và nối với composite.'),
 ('Xoi mòn và rửa', 'Axit phosphoric rồi rửa nước. Lấy hết lớp mùn.', 'Tự xoi mòn', 'Monome axit, không rửa. Hòa tan hoặc biến đổi lớp mùn.'),
 ('Sợi Aδ', 'Có bao myelin, nhanh, đau nhói, báo dịch ngà chuyển động.', 'Sợi C', 'Không myelin, chậm, đau âm ỉ, hoạt động khi tủy tổn thương nhiều.')]
NHAM = '<p>Đọc cột trái, che cột phải và tự nói điểm khác nhau. Nói được trong một câu là đã nhớ.</p>\n<div class="caps">' + cap(CAP) + '</div>'
DO = [
 ('Hai xoang cùng dán không kín như nhau. Vì sao xoang sâu sát tủy dễ ê hơn xoang nông?', ['Ngà sát tủy ít khoáng nên truyền lạnh nhanh hơn', 'Ống ngà ở đó nhiều và rộng nên dịch chảy mạnh hơn', 'Sợi C nằm ngay dưới men nên dễ bị kích thích', 'Nguyên bào ngà ở đó đã mất nên không còn che chắn'], 'B', 'Càng gần tủy, ống ngà càng dày đặc và càng rộng. Lưu lượng tỉ lệ với lũy thừa bốn của bán kính nên tăng rất nhanh.', 1),
 ('Sau khi rửa axit và lấy nước đọng, hình ảnh nào cho biết đã sẵn sàng bôi keo loại xoi mòn và rửa?', ['Men và ngà cùng trắng đục', 'Men bóng ướt, ngà trắng đục', 'Men và ngà cùng đọng nước', 'Men trắng đục, ngà ẩm bóng'], 'D', 'Men khô thì trắng đục như phấn. Ngà phải còn ẩm bóng để lưới collagen không xẹp. A là quá khô, C là quá ướt.', 2),
 ('Hãng yêu cầu 15 J/cm² cho một lớp composite. Đèn của bạn đo được 500 mW/cm². Cần chiếu tối thiểu bao lâu?', ['30 giây', '15 giây', '20 giây', '75 giây'], 'A', '15 : 0,5 = 30 giây. Đáy xa đầu đèn hoặc màu đậm thì phải chiếu thêm.', 5),
 ('Soi hiển vi điện tử một chỗ dán ngà, thấy bạc nitrat rải rác trong lớp lai, không có khe hở nào. Hiện tượng này là gì?', ['Vi lậu, do composite co lúc trùng hợp', 'Sâu thứ phát, do vi khuẩn đi qua bờ', 'Siêu lậu, do nhựa chưa thấm hết lưới collagen', 'Bong lớp dán, do chiếu đèn quá lâu'], 'C', 'Không có khe mà chất đánh dấu vẫn vào được lớp lai: đúng định nghĩa siêu lậu của Sano (1995).', 6),
 ('Cùng một loại composite, cùng thể tích. Vì sao trám xoang I dễ bong đáy hơn đắp một góc xoang IV?', ['Xoang I nằm xa tuyến nước bọt nên keo khô quá', 'Xoang I nhiều mặt dán, ít mặt tự do để xả lực co', 'Xoang I ở răng sau nên composite co nhiều hơn', 'Xoang I có nhiều men nên keo bám yếu hơn'], 'B', 'Phần trăm co như nhau, nhưng C-factor của xoang I khoảng 5, của xoang IV khoảng 0,5. Lực kéo lên mặt dán khác nhau rất xa.', 4),
 ('Đang trám răng 47. Lớp composite thứ hai vừa chiếu xong thì nước bọt tràn lên mặt. Bạn làm gì trước khi đắp lớp ba?', ['Thổi khô thật kỹ rồi đắp tiếp', 'Lau bằng gòn khô rồi chiếu đèn lại', 'Rửa nước, thổi khô, bôi keo mỏng, chiếu đèn', 'Tháo hết composite và làm lại từ đầu'], 'C', 'Thổi hoặc lau vẫn để lại protein. Rửa rồi bôi keo lại là đủ, chưa cần tháo toàn bộ.', 3),
 ('Nữ 28 tuổi, trám răng 36 hôm qua. Uống lạnh bình thường, nhưng cắn vào là đau và thấy cộm. Việc đầu tiên nên làm?', ['Lau khô, in giấy cắn và chỉnh điểm chạm sớm', 'Kê thuốc giảm đau và hẹn lại sau một tháng', 'Tháo miếng trám để lót calcium hydroxide', 'Mở tủy vì đau khi cắn là dấu hiệu viêm tủy'], 'A', 'Tủy đáp ứng bình thường, đau chỉ khi có lực, có cảm giác cộm: nghĩ trám cao. Chỉnh khớp dễ làm và ít xâm lấn nhất.', 8),
 ('Nam 60 tuổi vừa trám amalgam răng 36, đối diện mão vàng răng 26. Mỗi lần chạm hai răng là nhói, có vị kim loại, không chạm sớm. Hướng xử trí đầu tiên?', ['Tháo ngay cả hai phục hồi', 'Lấy tủy răng 36 vì đau khi chạm', 'Mài thấp mão vàng cho hết chạm', 'Giải thích, theo dõi vài ngày, cần thì phủ vecni'], 'D', 'Đây là sốc galvanic, thường tự giảm khi bề mặt kim loại có lớp phủ. Chỉ thay phục hồi khi kéo dài.', 9),
 ('Nam 45 tuổi, trám xoang II răng 15 ba tuần. Tuần đầu ê lạnh 2 giây. Tuần này đau tự nhiên về đêm, uống nóng đau vài phút. Gõ không đau, phim bình thường. Nhận định nào đúng?', ['Ê sau trám thông thường, theo dõi thêm một tháng', 'Viêm tủy không hồi phục, dù gõ và phim còn bình thường', 'Trám cao, chỉnh khớp là đủ vì gõ không đau', 'Chưa thể là bệnh tủy vì phim không có tổn thương'], 'B', 'Đau tự phát, kéo dài, tăng dần là dấu hiệu quyết định. Giai đoạn đầu viêm chưa ra quanh chóp nên gõ và phim có thể bình thường.', 10),
 ('Xoang II răng 46, ngà còn lại ước chừng 1 mm, tủy bình thường, cách ly tốt. Bạn cùng nhóm định lót calcium hydroxide kín đáy, rồi đắp một lớp composite thường dày 4 mm. Góp ý nào đúng nhất?', ['Kế hoạch ổn, chỉ cần chiếu đèn lâu gấp đôi', 'Thay calcium hydroxide bằng amalgam, giữ nguyên lớp 4 mm', 'Bỏ lớp lót, nhưng vẫn đắp một lớp 4 mm cho nhanh', 'Không phủ kín đáy bằng calcium hydroxide, đắp từng lớp tối đa 2 mm'], 'D', 'Hai lỗi: lót kín đáy làm mất diện tích dán và tạo điểm yếu; lớp 4 mm quá dày cho composite thường nên đáy không đủ chín.', 7)]
def dohtml(a, b):
    from giai import ct
    return ''.join(f'<div class="do"><b class="so2">{i+1}</b><div><p>{ct(q)}</p><ol type="A">' + ''.join(f'<li>{ct(x)}</li>' for x in o) + '</ol></div></div>' for i, (q, o, d, g, c) in list(enumerate(DO))[a:b])
def dapan():
    from giai import ct
    return '<div class="dap">' + ''.join(f'<div><b>{i+1}. {d}</b><p>{ct(g)} <i>Xem câu hỏi {c}, trang {8+6*(c-1)}.</i></p></div>' for i, (q, o, d, g, c) in enumerate(DO)) + '</div>'
DAPCA = '''
# Ca số 1, cô Tư: nứt răng 46
!vd Vì sao nghĩ nứt răng?: Đau rõ lúc **nhả**, ê lạnh thoáng qua, thử cắn dương tính ở một múi, miếng trám lớn ba mặt. Hay gặp ở tuổi 30–50 và răng cối dưới[1]. // **Vì sao nhả mới đau?** Cách giải thích thường dùng: khi nhả, hai mảnh răng khép lại nhanh, dịch trong ống ngà bị xô đột ngột và kích thích sợi Aδ. // **Vì sao phim không thấy?** Vết nứt hay chạy theo hướng gần – xa[1], song song với mặt phim nên tia đi qua không để lại đường. // **Hôm nay làm gì?** Cố định răng bằng khâu chỉnh nha hoặc mão tạm, giảm điểm chạm, hẹn 2–4 tuần[1]. Tủy ổn thì bọc múi bằng onlay hoặc mão. Viêm tủy không hồi phục mới nội nha.
# Ca số 2, anh Shipper: viêm xoang hàm
!vd Vì sao không phải răng 26?: Miếng trám nông, khớp đều. **Ba răng** cùng đau khi gõ mà thử lạnh đều bình thường. Đau tăng khi cúi, kèm nghẹt mũi và tức vùng má. // **Giải phẫu:** chóp răng cối trên nằm sát sàn **xoang hàm**, có khi chỉ cách một lớp xương mỏng. Xoang viêm kích thích thần kinh ổ răng trên, não tưởng là đau răng. // **Lỡ lấy tủy thì sao?** Mất tủy một răng lành mà cơn đau vẫn còn. // **Xử trí:** giải thích, chuyển khám Tai Mũi Họng, thử tủy lại sau khi hết viêm xoang. // **Dấu hiệu nguy hiểm:** sưng quanh mắt, nhìn đôi, sốt cao, đau đầu dữ dội, cứng cổ: đi cấp cứu.
!noi men:nham:noi | Bài học của em: nhiều răng cùng đau một lúc thì nghĩ rộng ra, đừng đổ cho cái răng gần nhất.
!nn Nhả ra mới đau: nghĩ nứt răng. // Phim bình thường không loại trừ nứt răng. // Nhiều răng trên cùng đau, thử tủy bình thường: nghĩ xoang hàm.
'''
TD = [('Aδ, sợi', 'thần kinh dẫn nhanh, báo đau nhói'), ('Anode', 'nơi kim loại mất electron'), ('Bulk-fill', 'composite đắp được lớp 4–5 mm'), ('C-factor', 'diện tích dán chia diện tích tự do'), ('Camphorquinone', 'chất khởi đầu quang trùng hợp'), ('Collagen', 'protein sợi, khung hữu cơ của ngà'), ('Dây chằng nha chu', 'mô sợi treo răng vào xương ổ'), ('Dịch ngà', 'chất lỏng trong ống ngà'), ('Đê cao su', 'tấm cách ly răng khỏi nước bọt'), ('Điểm gel', 'lúc nhựa hết chảy khi trùng hợp'), ('Galvanic, dòng', 'dòng điện giữa hai kim loại khác nhau'), ('Glycoprotein', 'protein gắn đường, rất dính'), ('Gốc tự do', 'phân tử có electron lẻ, mở đầu trùng hợp'), ('Lớp lai', 'nhựa và collagen đan vào nhau'), ('Lớp mùn', 'vụn mài phủ trên men, ngà'), ('MMP', 'enzym cắt collagen có sẵn trong ngà'), ('Monome dư', 'phân tử nhựa chưa được nối'), ('Ngà còn lại', 'lớp ngà giữa đáy xoang và tủy'), ('Nguyên bào ngà', 'tế bào tạo ngà ở rìa tủy'), ('Ống ngà', 'ống nhỏ chạy từ tủy ra phía men'), ('Răng chứng', 'răng lành dùng để so sánh khi thử'), ('Siêu lậu', 'rò trong lớp lai khi không có khe'), ('Thủy động, thuyết', 'dịch ngà chuyển động gây ê'), ('Trùng hợp', 'phản ứng nối monome thành polyme'), ('Ứng suất co', 'lực kéo do co mà bị giữ'), ('Vi lậu', 'rò qua khe hở ở bờ phục hồi')]
EN = ['A-delta fiber', '', '', 'configuration factor', '', '', 'periodontal ligament', 'dentinal fluid', 'rubber dam', 'gel point', 'galvanic current', '', 'free radical', 'hybrid layer', 'smear layer', 'matrix metalloproteinase', 'residual monomer', 'remaining dentin thickness', 'odontoblast', 'dentinal tubule', 'control tooth', 'nanoleakage', 'hydrodynamic theory', 'polymerization', 'shrinkage stress', 'microleakage']
def tudien():
    return '<div class="td">' + ''.join(f'<div><b>{a}</b>{" <i>"+b+"</i>" if b else ""}<p>{c}</p></div>' for (a, c), b in zip(TD, EN)) + '</div>'
NGUON = [
 ['Liu X-X và cs. BMC Oral Health 2020;20:220. Ê ngà: cơ chế, chẩn đoán, điều trị (tổng quan).', 'Pashley DH. J Dent 2013;41(Suppl 4):S49–S55. Vì sao ngà nhạy cảm trở nên quá cảm.', 'Garberoglio R, Brännström M. Arch Oral Biol 1976;21:355–362. Mật độ, đường kính ống ngà.'],
 ['Irmak Ö và cs. BMC Oral Health 2016;16:77. Dung môi keo và ngà thổi khô, thấm ẩm.', 'Choi A-N và cs. Materials 2017;10:1224 (PMC5706171). Độ ẩm ngà và keo đa năng.', 'Reis A và cs. Dent Mater 2015;31:1052–1067. Chiến lược dán và ê sau trám (gộp 13 nghiên cứu).', 'Pashley DH và cs. Dent Mater 2011;27:1–16 (PMC3857593). Keo xoi mòn và rửa.'],
 ['J Dent 2024;145:104985. Các chất gây nhiễm và độ bền dán (tổng quan phạm vi).', 'J Adhes Dent 2006;8:311–318. Nước bọt và keo tự xoi mòn một bước.', 'Kim J và cs. Restor Dent Endod 2015;40:299–305. Xử lý nhiễm nước bọt sau khi chiếu keo.'],
 ['Albeshir EG và cs. Materials 2022;15:2951. Nhựa ít co (tổng quan).', 'Topa-Skwarczyńska M, Ortyl J. Polym Chem 2023 (doi 10.1039/d3py00261f). Co và ứng suất co.', 'Feilzer AJ và cs. J Dent Res 1987;66:1636–1639. Ứng suất co và hình dạng xoang.', 'Clin Oral Investig 2022 (doi 10.1007/s00784-021-04337-1). Đắp từng lớp và bulk-fill (phân tích gộp).', 'Soares CJ và cs. Braz Oral Res 2017;31(Suppl):e62. Ứng suất co của composite và xi măng nhựa.'],
 ['Roulet J-F, Price R. J Adhes Dent 2014;16:303–304. Đồng thuận Halifax về chiếu đèn.', 'CDA Essentials 2014;1(6):21. Hướng dẫn chiếu đèn cho người hành nghề.', 'Giáo trình Vật Liệu Nha Khoa (Ôn Luyện Nha Khoa), Bài 5.'],
 ['Odovtos – Int J Dent Sci, 2025. Bài xã luận nhân 30 năm khái niệm siêu lậu.', 'Sano H và cs. Oper Dent 1995;20:18–25. Bài đặt tên nanoleakage.', 'Breschi L và cs. Dent Mater 2018;34:78–96. Lớp lai, MMP và độ bền dán.'],
 ['Schenkel AB, Veitz-Keenan A. Cochrane Database Syst Rev 2019;3:CD010526. Lót dưới composite.', 'Strober B và cs. J Am Dent Assoc 2013;144:886–897. Mạng PEARL, lót GIC lai nhựa.', 'Giáo trình Vật Liệu Nha Khoa ôn thi hành nghề (Ôn Luyện Nha Khoa), Bài 7.'],
 ['Tổng quan về sai lệch khớp cắn và thất bại phục hồi, 2024 (PMC11624512).', 'Giáo trình Vật Liệu Nha Khoa ôn thi hành nghề, Bài 4; giáo trình Cắn khớp học (Ôn Luyện Nha Khoa).'],
 ['Maxillofac Plast Reconstr Surg 2023 (doi 10.1186/s40902-023-00403-8). Dòng galvanic trong miệng.', 'Giáo trình Vật Liệu Nha Khoa (Ôn Luyện Nha Khoa), Bài 12.'],
 ['Briso ALF và cs. Oper Dent 2007;32:421–426. Ê sau trám composite răng sau.', 'American Association of Endodontists. Endodontic Diagnosis, Fall 2013.', 'AAE và ESE. Dự thảo thuật ngữ chẩn đoán tủy, 7/2025; tổng hợp góp ý 2026.', 'J Dent Res 2013;92:156–160. Tư thế và tưới máu tủy.', 'Jain N và cs. Korean J Pain 2013;26(4) (PMC3800706). Sinh lý thần kinh của đau tủy.'],
 ['Lynch CD, McConnell RJ. J Can Dent Assoc 2002;68:470–475. Hội chứng nứt răng.', 'PMC5939962, 2017. Triệu chứng của răng có vết nứt nhìn thấy được.', 'StatPearls NBK606115. Cracked Tooth Syndrome.']]
def nguon(ms):
    from giai import ct
    s = '<p>Số nhỏ phía trên chữ trong bài ứng với số thứ tự trong từng câu hỏi dưới đây. Kiến thức nền không ghi số lấy theo giáo trình của Ôn Luyện Nha Khoa.</p><div class="ng">'
    for t, m, l in zip([f'Câu hỏi {m.SO}' for m in ms] + ['Ca khó đoán'], [m.MAU for m in ms] + ['#1B1B3A'], NGUON):
        s += f'<h4 style="--dam:{ {VANG: "#A66A00", BACHA: "#0B7A61", CAM: "#C44E00"}.get(m, m)}">{t}</h4><ol>' + ''.join(f'<li>{ct(q)}</li>' for q in l) + '</ol>'
    return s + '</div>'
CSSPHU = '''
.ke{border-bottom:.35mm dotted #1B1B3A;height:5.4mm;margin:0 0 .3mm 5.5mm}
.caps{display:flex;flex-direction:column;gap:3.4mm}.cap{display:grid;grid-template-columns:1fr 9mm 1fr;align-items:stretch}.cap>div{border:.6mm solid #1B1B3A;border-radius:3.5mm;padding:2mm 3.4mm;background:#FFF0E2}.cap>div:last-child{background:#E3ECFF}.cap b{font-family:Tua;font-weight:400;font-size:11.5pt;display:block;line-height:1.25}.cap p{margin:0;font-size:9pt;line-height:1.36}.cap>i{align-self:center;justify-self:center;font-style:normal;font-family:Than;font-weight:800;font-size:17pt;color:#D6351F}
.do{display:flex;gap:3mm;margin:0 0 4.2mm}.do .so2{flex:none;width:8.6mm;height:8.6mm;border-radius:50%;background:var(--m);color:#fff;border:.6mm solid #1B1B3A;font-family:To;font-weight:400;font-size:11.5pt;display:flex;align-items:center;justify-content:center}.do p{margin:.6mm 0 1mm;font-weight:700;line-height:1.38}.do ol{margin:0;padding-left:5.4mm}.do li{margin:0 0 .35mm}
.dap{display:grid;grid-template-columns:1fr;gap:3mm}.dap div{display:grid;grid-template-columns:15mm 1fr;border:.5mm solid #1B1B3A;border-radius:3mm;overflow:hidden}.dap b{background:var(--m);color:#fff;font-family:To;font-weight:400;font-size:12pt;display:flex;align-items:center;justify-content:center}.dap p{margin:0;padding:1.7mm 3.2mm}.dap i{color:#44476b;white-space:nowrap}
.td{display:grid;grid-template-columns:1fr 1fr;gap:1.9mm 3mm}.td div{border:.45mm solid #1B1B3A;border-radius:2.6mm;padding:1.5mm 2.8mm;background:#fff}.td b{font-weight:800;color:var(--dam)}.td i{font-size:8.3pt;color:#44476b}.td p{margin:0;font-size:9pt;line-height:1.34}.td p::first-letter{text-transform:uppercase}
.ng{font-size:7.6pt;line-height:1.36}.ng h4{font-size:8.6pt;margin:1.15mm 0 .15mm;color:var(--dam)}.ng ol{margin:0;padding-left:4.6mm}.ng li{margin:0}
'''
