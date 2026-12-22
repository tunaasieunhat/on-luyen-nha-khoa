# Trang phụ của số 1
import importlib.util
from m import *
from khuonmau import chuto, logo, chantrang, trangtruyen
from giai import ct, mix as mx
import ve
_s = importlib.util.spec_from_file_location('phu2', D + '/so2/phu.py'); phu2 = importlib.util.module_from_spec(_s); _s.loader.exec_module(phu2)
dongbo, cap = phu2.dongbo, phu2.cap
TRANG = {1: 6, 2: 9, 3: 12, 4: 15, 5: 18, 6: 21, 7: 24, 8: 27, 9: 31, 10: 34, 11: 37, 12: 40, 13: 43, 14: 46, 15: 50, 16: 53, 17: 56, 18: 59, 19: 62, 20: 65}
CSSPHU = phu2.CSSPHU + '''
th sup{color:inherit}.cham{margin-top:5mm;border:.5mm solid #1F171E;border-radius:3mm;background:#FFF3CF;padding:3mm 4mm;line-height:1.5}
.tui{columns:2;column-gap:7mm;margin:0 0 2mm}.tui p{break-inside:avoid;margin:0 0 1.7mm;padding-left:6.6mm;position:relative;font-size:9.4pt;line-height:1.36}.tui p:before{content:"";position:absolute;left:0;top:.5mm;width:3.6mm;height:3.6mm;border:.5mm solid #1F171E;border-radius:1mm;background:#fff}
'''
NGO = '''
> “Vì răng?” là cách người miền Trung hỏi “vì sao?”. Tạp chí này hỏi vì sao về cái răng, nên lấy luôn tên đó.
# Vì sao số đầu lại nói về “lần đầu”?
Bác sĩ nào cũng từng có lần đầu cầm tay khoan mà tay run, lần đầu bị hỏi “con làm lần đầu hả?” mà không biết trả lời sao. Lúc đó ai cũng tưởng chỉ có mình mình dở.
Số này kể lại **hai mươi lần đầu** như vậy, từ phòng thực tập tới ghế bệnh nhân. Chuyện nào cũng có chỗ để cười. Và sau mỗi chuyện là một câu hỏi thật: **vì sao lại hư, và làm sao cho đúng?**
# Mỗi lần đầu có gì?
|Phần|Số trang|Đọc để làm gì|
|**Truyện tranh**|2|Thấy mình trong đó, nhớ lâu|
|**Vì sao vậy?**|1–2|Cơ chế, các bước làm đúng, hiểu lầm hay gặp|
Hai mươi truyện nối nhau thành một mạch, nên đọc từ đầu tới cuối là vui nhất. Nhưng mai có buổi thực tập nào thì lật ngay tới bài đó cũng được.
# Đọc sao cho có ích?
1) Đọc truyện, tự đoán xem Men sai ở đâu.
2) Đọc trang “Vì sao vậy?”, dò lại chỗ mình đoán.
3) Trước buổi thực tập, đọc lại ô **Nhớ nhanh**.
4) Làm xong lần đầu của mình thì ghi vào “Sổ lần đầu” ở trang 74.
!noi tuy:cuoi:cuoito | Tạp chí để học và ôn. Khi làm thật, các em theo quy trình của trường, của bệnh viện và lời thầy cô hướng dẫn nhé.
!noi men:lolang:noi | Còn tui thì dở giùm cho mấy bạn trước rồi đó!
'''
def nhanvat(so):
    s = R(-14, -14, W + 28, H + 28, 0, '#6FA897', K0, 0) + loang(0, 0, W, H, '#A9D6CC', 7, .22, 9) + chuto(['Dàn nhân vật'], 54, 140, 96) + T('Tập này kể hồi Ngà với Men mới vô nghề', 58, 192, 36, '#fff', neo='start')
    ds = [('nga', 'Ngà', 'Sinh viên', 'Hay lo, hay hỏi vì sao. Nhắc Men đúng lúc, trừ lúc Men không nghe.', 'cuoi', 'cuoito', 'chi', {}), ('men', 'Men', 'Sinh viên', 'Tự tin trước, run sau. Làm lẹ, quên cũng lẹ.', 'soc', 'nghien', 'nhun', dict(them=('mohoi',))), ('tuy', 'Cô Tủy', 'Bác sĩ hướng dẫn', 'Thấy hết, nói ít. Luôn đứng kế bên đúng lúc cần.', 'thuong', 'cuoi', 'chong', {}), ('bay', 'Chú Bảy', 'Bệnh nhân số 1', 'Bệnh nhân đầu tiên trong đời của Men. Dễ tính, hay chọc.', 'cuoi', 'cuoito', 'gio', {}),
          ('tu', 'Cô Tư', 'Bán chè đầu hẻm', 'Mười năm chưa cạo vôi răng lần nào.', 'thuong', 'cuoi', 'cam', dict(do='che')), ('ship', 'Anh Shipper', 'Giao hàng', 'Gan dạ, trừ lúc nhìn thấy cây kim.', 'cuoi', 'cuoito', 'xuoi', {}), ('be', 'Bé Na', 'Năm tuổi', 'Cháu ngoại chú Bảy. Không dễ dụ đâu.', 'gian', 'mim', 'khoanh', {}), (None, 'Bạn', 'Người đang đọc', 'Cũng từng có lần đầu, hoặc sắp có.', '', '', '', {})]
    for i, (k, t, v, m, a, b, c, kw) in enumerate(ds):
        x = 40 + (i % 4) * 233; y = 236 + (i // 4) * 562; w = 220
        s += R(x + 6, y + 7, w, 536, 24, INK, K0, 0) + R(x, y, w, 536, 24, '#fff', INK, 6) + R(x + 11, y + 11, w - 22, 286, 16, ('#D6F5EC', '#DCE6FF', '#FFE3E0', '#DCEBEE', '#EDE3FB', '#FFE6D3', '#FBE3EA', '#FFF0C2')[i], K0, 0)
        IDC[0] += 1; cid = f'nv{IDC[0]}'; s += f'<clipPath id="{cid}"><rect x="{x+11}" y="{y+11}" width="{w-22}" height="286" rx="16"/></clipPath><g clip-path="url(#{cid})">' + (nguoi(k, x + w / 2 - 4, y + 160, .82 if k not in ('tu', 'be') else .68, a, b, c, lat=False, **kw)[0] if k else P(f'M{x+34},{y+300} C{x+30},{y+226} {x+66},{y+214} {x+w/2},{y+212} C{x+w-66},{y+214} {x+w-30},{y+226} {x+w-34},{y+300} Z', '#C9C0B2', INK, 6, 'stroke-dasharray="16 11"') + C(x + w / 2, y + 142, 66, '#E4DCCD', INK, 6, 'stroke-dasharray="16 11"') + T('?', x + w / 2, y + 172, 88, INK, 'tua')) + '</g>'
        s += T(t, x + w / 2, y + 344, 33, INK, 'tua') + T(v, x + w / 2, y + 376, 27, '#C8402F') + dongbo(m, x + w / 2, y + 412, w - 26, 25, neo='middle', lh=1.18)[0]
    return s + chantrang(so, '#fff')
def mucluc(so, ms):
    s = R(-14, -14, W + 28, H + 28, 0, '#fff', K0, 0) + R(-14, -14, W + 28, 180, 0, '#E79C68', K0, 0) + P('M0,166 H1000', K0, INK, 9) + chuto(['Trong số này'], 54, 118, 84) + G('translate(872,88) rotate(8)', C(0, 0, 66, '#FFE27A', INK, 6) + T('SỐ', 0, -12, 31, INK, 'to') + T('1', 0, 42, 60, INK, 'to'))
    y = 186
    def dau(t): return T(t, 54, y + 30, 34, '#B4561B', 'tua', 'start')
    def dg(tr, t, phu, m, cao=40): return R(54, y, 892, cao, 13, mx(diu(m), '#ffffff', .86), INK, 3.6) + R(54, y, 76, cao, 13, m, INK, 3.6) + T(str(tr), 92, y + cao / 2 + 10, 28, INK if m == VANG else '#fff', 'to') + T(t, 146, y + cao / 2 + 10, 28, INK, 'tua', 'start') + (T(phu, 930, y + cao / 2 + 8, 22.5, '#4A4048', neo='end') if phu else '')
    cau = {14: 'Mấy phút đầu tiên phải làm gì?'}
    for m in ms:
        if m.SO == 1: s += dau('Phần 1. Ở trường'); y += 42
        if m.SO == 9: y += 4; s += dau('Phần 2. Đi lâm sàng'); y += 42
        ten = f'{m.SO}. ' + (m.HOI[1].replace('*', '') if m.SO != 10 else 'có bệnh nhân').capitalize(); phu = m.PHU
        if len(phu) > 47: phu = {1: 'Sao đọc “ba sáu” mà không phải “ba mươi sáu”?', 4: 'Sao chưa lấy dấu đã đông? Sao đầy bọt?', 6: 'Sao phải có điểm tựa?', 11: 'Sao luôn quên hỏi chuyện quan trọng?', 12: 'Bóng đen này là sâu hay không phải?'}.get(m.SO, phu)
        s += dg(TRANG[m.SO], ten, phu, m.MAU); y += 44.3
    y += 6
    for tr, t in ((69, 'Túi đồ ngày đầu đi lâm sàng'), (70, 'Nhầm hoài: 8 cặp dễ lẫn'), (71, 'Đố nhanh 10 câu, có đáp án'), (74, 'Sổ lần đầu của tui')): s += dg(tr, t, '', '#4A4660', 34); y += 37.5
    return s + chantrang(so)
def phan(so, n):
    """trang mở phần, một khung tranh lớn"""
    dg = [(-14, -14), (W + 14, -14), (W + 14, H + 14), (-14, H + 14)]; from ve2 import khung
    if n == 1:
        kh = dict(boi='lab', tren=lambda o: banlab(o, .8, (('rang', .2), ('lo', .3), ('khay', .5), ('tube', .66), ('rang', .82))) + G(f'translate({o.X(.36):.0f},{o.Y(.82):.0f}) scale(1.5)', do_ve('sap', 4)) + G(f'translate({o.X(.66):.0f},{o.Y(.84):.0f}) scale(1.6)', do_ve('chen', 4)) + G(f'translate({o.X(.5):.0f},{o.Y(.88):.0f}) scale(1.4)', do_ve('mauham', 4)),
                  nv=[('nga', .27, .61, 1.5, dict(mat='to', mieng='o', tay='nhun', lat=False)), ('men', .72, .61, 1.55, dict(mat='cuoi', mieng='cuoito', tay='chong', lat=True))])
        tt, phu = ['Phần 1', '*Ở trường*'], ('Răng nhựa, sáp đỏ, thạch cao.', 'Hư thì làm lại, nên cứ hư cho hết đi.')
    else:
        kh = dict(boi='pk2', nv=[('ship', .8, .58, 1.15, dict(mat='lolang', mieng='mim', lat=True)), ('tu', .5, .57, 1.1, dict(mat='cuoi', mieng='cuoi', lat=False)), ('bay', .2, .6, 1.3, dict(mat='cuoi', mieng='cuoito', tay='gio', lat=False)), ('be', .57, .8, .95, dict(mat='gian', mieng='mim', tay='khoanh', lat=False)), ('men', .9, .87, 1.15, dict(mat='soc', mieng='nghien', them=('mohoi',), lat=True)), ('nga', .1, .88, 1.1, dict(mat='to', mieng='o', lat=False))])
        tt, phu = ['Phần 2', '*Đi lâm sàng*'], ('Bây giờ trước mặt là người thật.', 'Biết đau, biết sợ, và biết hỏi: “Con làm lần đầu hả?”')
    s = khung(dg, kh, f'phần {n}') + chuto(tt, 60, 168, 118)
    s += R(54, 336, 740, 104, 24, '#FFFEFA', INK, 6) + T(phu[0], 84, 380, 36, INK, neo='start') + T(phu[1], 84, 422, 36 if len(phu[1]) < 48 else 31, INK, neo='start')
    return s + R(-14, 1362, W + 28, 70, 0, '#FFFEFA', K0, 0, 'opacity=".9"') + chantrang(so)
TUI = '''
Cầm viết, đánh dấu vô ô vuông. Thiếu món nào thì chuẩn bị từ tối hôm trước.
# Trong túi
<div class="tui"><p>Áo blouse sạch, đã ủi, có bảng tên</p><p>Giày kín mũi, dễ lau</p><p>Kính bảo hộ, khẩu trang dự phòng</p><p>Kẹp tóc, dây cột tóc</p><p>Sổ nhỏ và hai cây viết khác màu</p><p>Sổ tay lâm sàng, bảng chỉ tiêu</p><p>Khăn giấy, nước uống</p><p>Bánh nhỏ: bạn cũng có thể xỉu vì đói</p></div>
# Trên người
<div class="tui"><p>Móng tay cắt ngắn, không sơn</p><p>Không đeo nhẫn, vòng, đồng hồ</p><p>Chích ngừa viêm gan B đủ mũi</p><p>Điện thoại để chế độ im lặng, cất trong túi</p></div>
# Trong đầu
<div class="tui"><p>Tên thầy cô phụ trách buổi đó</p><p>Các bước của việc sẽ làm, nói ra được thành lời</p><p>Câu tự giới thiệu với bệnh nhân (trang 34)</p><p>Năm câu hỏi bệnh không được quên (trang 37)</p><p>Bị kim đâm thì báo ai (trang 46)</p><p>Túi cấp cứu, bình oxy nằm ở đâu (trang 65)</p></div>
# Bốn câu nên nói sớm, đừng để muộn
!tu “Em chưa làm cái này bao giờ.”: Nói trước khi bắt đầu, thầy cô sẽ đứng gần bạn hơn. // “Em không chắc, cô coi giùm em.”: Nói lúc còn phân vân, đừng đợi tới lúc đã hư. // “Em lỡ làm sai rồi.”: Nói liền. Phần lớn sai sót sửa được khi báo sớm. // “Em cần nghỉ một chút.”: Mệt, đói, chóng mặt thì dừng tay. Đó cũng là an toàn cho bệnh nhân.
!noi nga:cuoi:cuoito | Tối trước buổi đầu tiên, tui soạn túi ba lần. Vậy mà vẫn quên cây viết!
'''
CAP = [('Nhận ra', 'Nhìn lại bài thấy quen. Chưa chắc nói ra được.', 'Nhớ lại', 'Gấp sách mà tự nói được từng bước. Đi thi cần cái này.'),
 ('Khử khuẩn', 'Giảm phần lớn vi sinh vật, có thể còn bào tử.', 'Tiệt khuẩn', 'Diệt hết vi sinh vật, kể cả bào tử. Ví dụ: hấp ướt.'),
 ('Dấu hút nước', 'Alginate ngâm nước thì nở ra.', 'Dấu mất nước', 'Alginate để ngoài không khí thì co lại.'),
 ('Thấu quang', 'Tia đi qua nhiều nên phim đen: sâu răng, tủy, xoang hàm.', 'Cản quang', 'Tia bị chặn nên phim trắng: men, amalgam, chất trám bít.'),
 ('Tê môi', 'Nhánh thần kinh ra môi đã bị chặn.', 'Tê tủy răng', 'Răng hết đáp ứng với lạnh. Có cái này mới khoan.'),
 ('Mảng bám', 'Mềm, dính, đầy vi khuẩn. Chải răng lấy được.', 'Cao răng', 'Mảng bám đã khoáng hóa, cứng. Phải cạo mới ra.'),
 ('Cây nạy', 'Chêm giữa răng và xương để làm nở ổ, lung lay răng.', 'Kềm nhổ', 'Ôm chân răng, lung lay thêm rồi đưa răng ra.'),
 ('Ngất', 'Vẫn thở, có mạch, tỉnh sau một hai phút khi nằm ngửa.', 'Ngưng tim', 'Không thở hoặc thở ngáp, mất mạch. Gọi 115, ép tim ngay.')]
DO = [
 ('Bệnh nhân ngồi đối diện bạn. Họ chỉ vào răng cối lớn thứ nhất hàm dưới, nằm phía **tay trái của bạn**. Bạn ghi răng số mấy?', ['36', '46', '26', '16'], 'B', 'Phía tay trái của bạn là bên phải của bệnh nhân. Hàm dưới bên phải là phần tư 4, răng cối lớn thứ nhất là số 6.', 1),
 ('Hũ có mười răng nhổ, hai răng có miếng trám amalgam. Bạn xử lý sao trước khi thực tập?', ['Hấp ướt cả mười răng trong 40 phút', 'Ngâm Javel cả mười răng qua đêm', 'Hấp tám răng, ngâm formalin 10% hai răng còn lại', 'Lau cồn cả mười răng rồi mang găng khi làm'], 'C', 'Hấp amalgam làm bay hơi thủy ngân. Hai răng đó ngâm formalin 10% trong 2 tuần.', 2),
 ('Phòng nóng 33 °C, alginate cứ đông trước khi kịp đưa vào miệng. Cách nào hợp lý nhất?', ['Cho thêm bột để khối alginate chắc hơn', 'Cho thêm thật nhiều nước cho loãng ra', 'Trộn lâu hơn để kéo dài thời gian', 'Dùng nước mát, giữ đúng tỷ lệ bột và nước'], 'D', 'Nước mát làm phản ứng chậm lại mà không đổi độ bền. Đổi tỷ lệ thì dấu yếu hoặc khó chảy.', 4),
 ('Bạn cần xoang sâu 2 mm. Phần cắt của mũi khoan dài 4 mm. Làm sao kiểm soát độ sâu tốt nhất?', ['Đưa ngập khoảng nửa phần cắt, nhấc ra đo lại', 'Đưa ngập hết phần cắt rồi mài rộng ra', 'Nhấn mạnh trong hai giây rồi dừng', 'Tắt nước để nhìn rõ đáy xoang hơn'], 'A', 'Phần cắt là cây thước có sẵn. Khoan ngắt quãng và đo lại mới chắc.', 6),
 ('Vừa nhổ răng xong, găng dính máu, kính mờ, khẩu trang ngộp. Bạn tháo món nào trước?', ['Khẩu trang, vì đang khó thở', 'Găng, vì dơ nhất', 'Kính, vì không thấy đường', 'Áo choàng, vì rộng và vướng'], 'B', 'Để găng lại mà đưa tay lên mặt là đem máu lên mặt. Tháo găng trước, rửa tay, rồi tới món khác.', 9),
 ('Phim cánh cắn có vùng đen hình tam giác, mờ, ở cổ hai răng kế nhau. Thăm thấy cứng, nhẵn. Chụp lệch góc thì mất. Bạn làm gì?', ['Trám cả hai răng vì đã thấy trên phim', 'Lấy tủy vì vùng đen gần tủy', 'Không trám, đây là vùng thấu quang cổ răng', 'Nhổ răng có vùng đen lớn hơn'], 'C', 'Mờ, đối xứng, biến mất khi đổi góc và bề mặt cứng: đó là ảo giác trên phim.', 12),
 ('Gây tê thần kinh răng dưới được sáu phút, môi đã tê. Thử lạnh, răng 46 vẫn thấy lạnh. Bước tiếp theo?', ['Khoan luôn vì môi tê là đủ', 'Trấn an rồi khoan thật nhanh', 'Hẹn bệnh nhân bữa khác', 'Chờ thêm, thử lại, chưa được thì chích bổ sung'], 'D', 'Tủy răng thường tê sau môi, khoảng 15 phút. Còn thấy lạnh là chưa đủ tê.', 13),
 ('Bốn giờ chiều thứ sáu, bạn bị kim đâm. Bệnh nhân đã về, chưa biết có bệnh gì không. Bạn làm gì?', ['Rửa xà phòng, báo người phụ trách, đi khám liền chiều đó', 'Nặn máu, dán băng, thứ hai báo khoa', 'Gọi bệnh nhân, đợi họ xét nghiệm rồi tính', 'Ngâm Javel mười phút rồi theo dõi ở nhà'], 'A', 'Thuốc dự phòng HIV cần bắt đầu càng sớm càng tốt, không quá 72 giờ. Không đợi kết quả của nguồn.', 14),
 ('Răng khôn hàm trên, bạn kẹp thân răng kéo mãi không ra. Sửa thế nào trước tiên?', ['Đổi kềm lớn hơn và kéo mạnh hơn', 'Ấn kềm sâu xuống chân răng, lung lay chậm ra ngoài rồi vào trong', 'Xoay tròn thật nhanh cho đứt dây chằng', 'Giật từng cái ngắn, dứt khoát'], 'B', 'Răng ra nhờ ổ xương nở và dây chằng đứt dần. Kéo, giật hay xoay răng nhiều chân dễ làm gãy.', 17),
 ('Bệnh nhân xỉu khi chích tê. Đã nằm ngửa, kê chân cao ba phút mà không tỉnh, thở ngáp, không bắt được mạch. Bạn làm gì?', ['Tiếp tục kê chân, đợi thêm vài phút', 'Cho uống nước đường', 'Đỡ ngồi dậy cho dễ thở', 'Gọi 115 và ép tim ngay'], 'D', 'Thở ngáp và mất mạch là ngưng tim, không phải ngất. Mỗi phút chậm là mất thêm cơ hội.', 20)]
phu2.DO = DO; dohtml = phu2.dohtml
def dapan(): return '<div class="dap">' + ''.join(f'<div><b>{i+1}. {d}</b><p>{ct(g)} <i>Xem lần đầu số {c}, trang {TRANG[c]}.</i></p></div>' for i, (q, o, d, g, c) in enumerate(DO)) + '</div>' + ('<p class="cham"><b>9–10 câu:</b> sẵn sàng đi lâm sàng, nhớ ăn sáng. <b>6–8 câu:</b> coi lại mấy trang mình sai. <b>Dưới 6 câu:</b> đọc truyện vui quá nên quên đọc trang “Vì sao vậy?” rồi.</p>')
def solandau(so):
    s = R(-14, -14, W + 28, H + 28, 0, '#FBF1D8', K0, 0) + chuto(['Sổ *lần đầu* của tui'], 54, 128, 80) + T('Ghi lại lúc còn nóng. Vài năm sau đọc lại sẽ thấy thương mình lắm.', 58, 180, 32, neo='start')
    ds = (('Lần đầu cầm tay khoan', 'ngày'), ('Lần đầu có bệnh nhân', 'tên họ là'), ('Lần đầu chích tê', 'người chịu trận'), ('Lần đầu nhổ răng', 'răng số'))
    ke = lambda x, y, w: P(f'M{x},{y} H{x+w}', K0, INK, 3, 'stroke-dasharray="2 9"')
    for i, (a, b) in enumerate(ds):
        x = 54 + (i % 2) * 456; y = 216 + (i // 2) * 268; s += G(f'rotate({(-.7, .6, .5, -.6)[i]} {x+210} {y+120})', R(x, y, 436, 246, 20, '#fff', INK, 5) + T(a, x + 24, y + 50, 32, INK, 'tua', 'start') + T(b, x + 24, y + 98, 28, neo='start') + ke(x + 34 + TAY.w(b, 28), y + 98, 372 - TAY.w(b, 28)) + T('Lúc đó tui thấy', x + 24, y + 144, 28, neo='start') + ke(x + 30 + TAY.w('Lúc đó tui thấy', 28), y + 144, 370 - TAY.w('Lúc đó tui thấy', 28)) + ke(x + 24, y + 186, 388) + ke(x + 24, y + 226, 388))
    s += R(54, 764, 892, 250, 20, '#FFE27A', INK, 5) + T('Chuyện quê nhất từ hồi vô nghề tới giờ', 84, 812, 34, INK, 'tua', 'start') + ''.join(ke(84, 862 + i * 44, 832) for i in range(4))
    s += R(54, 1034, 560, 306, 20, '#fff', INK, 5) + T('Người đứng kế bên lúc đó', 84, 1084, 32, INK, 'tua', 'start') + ke(84, 1134, 500) + T('Tui muốn nói với họ là', 84, 1184, 28, neo='start') + ''.join(ke(84, 1228 + i * 44, 500) for i in range(3))
    s += R(634, 1034, 312, 306, 14, '#F4EFE4', INK, 5, 'stroke-dasharray="15 10"') + T('dán hình', 790, 1170, 32) + T('hoặc vẽ đại cũng được', 790, 1208, 28)
    return s + chantrang(so)
NGUON = {2: ['CDC. Extracted Teeth, Dental Infection Prevention FAQs; MMWR 2003;52(RR-17). Xử lý răng nhổ dùng trong giảng dạy.', 'UNC Adams School of Dentistry. Infection Control Manual, chương 14.'],
 4: ['StatPearls. Dental Alginate Impressions. Cơ chế đông, nhiệt độ nước, thời gian đông.'], 5: ['PLoS One 2018 (PMC5843268). Khéo tay khi nhìn gián tiếp ở sinh viên nha.', 'PubMed 31182623, 2019. So sánh bộ dụng cụ tập gương, 40 sinh viên.'],
 8: ['Khảo sát 138 sinh viên nha ở Kerman (PMC5441202). Lo lắng và kết quả OSCE.', 'Eur J Dent Educ 2009, doi 10.1111/j.1600-0579.2008.00554.x. OSCE có căng thẳng hơn không?'], 9: ['CDC. Sequence for removing PPE; Isolation Precautions, Appendix A.'],
 10: ['Luật Khám bệnh, chữa bệnh số 15/2023/QH15. Điều 9 (được cung cấp thông tin), Điều 13 (được từ chối).'], 12: ['Oral Radiology 2025, doi 10.1007/s11282-025-00879-2. Ảo giác trên phim cánh cắn (tổng quan).', 'Columbia University College of Dental Medicine. Bài giảng X quang sâu răng.'],
 13: ['American Association of Endodontists. Endodontics: Colleagues for Excellence, Winter 2009.', 'PMC4450520. Hiệu quả gây tê thần kinh răng dưới ở răng viêm tủy (tổng quan hệ thống).'],
 14: ['CDC/NIOSH. Bloodborne Infectious Disease Risk Factors.', 'Clin Microbiol Rev 2000 (PMC88939). Nguy cơ lây HIV, HBV, HCV cho nhân viên y tế.', '2025 US Public Health Service Guidelines, Infect Control Hosp Epidemiol 2025;46. Dự phòng HIV sau phơi nhiễm nghề nghiệp. Tại Việt Nam: tra Hướng dẫn điều trị và chăm sóc HIV/AIDS của Bộ Y tế (QĐ 5968/QĐ-BYT, 2021) và quy trình của cơ sở.'],
 16: ['J Dent (Shiraz) 2023;24(4):372–381. Xử lý phản xạ nôn (tổng quan hệ thống).', 'Cochrane Database Syst Rev 2019;11:CD011116. Xử lý phản xạ nôn khi làm răng.'], 18: ['J Endod 2018;44(11):1641–1649. Tỷ lệ MB2 ở 21 vùng trên thế giới, đo bằng CBCT.', 'J Dent Sci 2025, doi 10.1016/j.jds.2025.09.008. MB2 ở người Hán (phân tích gộp).'],
 19: ['American Academy of Pediatric Dentistry. Behavior Guidance for the Pediatric Dental Patient.', 'PMC10619962. Khảo sát 518 bác sĩ răng trẻ em ở Mỹ.'], 20: ['Dentalcare CE 391. Management of Pediatric Medical Emergencies in the Dental Office.', 'Hutse I và cs. J Evid Based Dent Pract 2021;21(3):101581. Ngất ở phòng nha (tổng quan hệ thống).']}
def nguon(ms):
    s = '<p>Số nhỏ phía trên chữ trong bài ứng với số thứ tự trong từng lần đầu dưới đây. Kiến thức nền không ghi số lấy theo các giáo trình của Ôn Luyện Nha Khoa. Một số nguồn tiếng Anh được đọc ở bản tóm tắt.</p><div class="ng">'
    for m in ms:
        if m.SO in NGUON: s += f'<h4 style="--dam:{ {VANG: "#A66A00", BACHA: "#0B7A61", CAM: "#C44E00"}.get(m.MAU, m.MAU)}">Lần đầu số {m.SO}</h4><ol>' + ''.join(f'<li>{ct(q)}</li>' for q in NGUON[m.SO]) + '</ol>'
    return s + '</div>'
def biasau():
    s = tia(-14, -14, W + 28, H + 28, '#7FB3A4', '#9CC9BC', .5, .42, 26)
    s += R(54, 50, 892, 600, 0, '#fff', INK, 8) + f'<clipPath id="bs"><rect x="54" y="50" width="892" height="600"/></clipPath><g clip-path="url(#bs)">' + boi('pk2', 54, 50, 892, 600) + nguoi('bay', 250, 420, 1.15, 'cuoi', 'cuoito', 'gio', lat=False)[0] + nguoi('men', 530, 440, 1.05, 'soc', 'nghien', 'cam', do='den', gang=True, lat=True, them=('mohoi',))[0] + nguoi('nga', 790, 430, 1.05, 'cuoi', 'cuoito', 'cam2', lat=True)[0] + '</g>' + R(54, 50, 892, 600, 0, K0, INK, 8)
    for B, t, mg in (((80, 92, 420, 196), 'Tới răng ba sáu của chú rồi đó!', (270, 470)), ((520, 96, 900, 200), 'Tập sau trám răng. Lại là lần đầu nữa…', (520, 490))): s += bongbong(B, can(tu(t), 33, 2), mg, {})
    s += chuto(['Số 2: *Trám xong sao vẫn ê?*'], 500, 752, 54, neo='middle')
    for i, t in enumerate(('Vì sao ngà ê mà men không ê?', 'Vì sao composite co lại?', 'Vì sao uống không đau, cắn mới đau?', 'Vì sao cắn trúng giấy bạc lại giật?')):
        y = 790 + i * 84; s += R(54, y, 892, 70, 18, '#fff', INK, 5) + C(100, y + 35, 17, '#FFE27A', INK, 4.5) + T(t, 140, y + 47, 34, INK, 'tua', 'start')
    s += R(54, 1136, 892, 116, 20, '#FFE27A', INK, 6) + T('Bạn có một “lần đầu” muốn kể? Viết vô Sổ lần đầu ở trang 74,', 84, 1184, 32, neo='start') + T('rồi đọc cho đứa bạn thân nghe. Cười xong là hết quê.', 84, 1224, 32, neo='start')
    return s + logo(54, 1282, 92, 6) + f'<text class="tua" x="168" y="1326" font-size="44" fill="{INK}">Ôn Luyện Nha Khoa</text>' + T('Vì Răng? · Số 1 · Tài liệu mang tính tham khảo', 168, 1364, 30, INK, neo='start')
