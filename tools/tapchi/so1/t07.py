from chung import *
from giai import L, dan
SO, MAU = 7, VANG
HOI = ['Xoang nào', 'cũng phải *lót* hả?']
TUA = 'Tấm nệm thừa'
def nem(o, x, y, n, w=230, h=34, sc=1): return ''.join(R(o.X(x) - w / 2 + (i % 2) * 14 - 7, o.Y(y) - (i + 1) * h, w, h, 14, ('#E7DFC8', '#F2616B', '#A9D4FF', '#BFE8B0')[i % 4], INK, 5) + P(f'M{o.X(x)-w/2+30+(i%2)*14},{o.Y(y)-(i+.5)*h} h{w-60}', K0, '#ffffff', 4, 'stroke-dasharray="10 10"') for i in range(n))
MO = dict(boi='tia:#FFC145,#FFD270,.5,.6', nv=[('lot', .72, .36, 1.35, dict(mat='cuoi', mieng='cuoito', tay='len')), ('men', .27, .58, 1.6, dict(mat='cuoi', mieng='cuoito', tay=((-92, 232), (150, 120)))), ('nga', .87, .83, .85, dict(mat='lim', mieng='ngang'))], duoi=lambda o: nem(o, .7, .9, 9, 400, 66), sfx=[('BỊCH!', .2, .33, 84, '#fff', -10)])
T1 = ([(1.05, [1]), (1.1, [1, 1.15], 16), (1.05, [1])], [
  dict(boi='lab', chu='Bàn pha vật liệu', duoi=lambda o: nem(o, .5, .98, 4, 210, 30), nv=[('men', .23, .7, .98, dict(mat='gian', mieng='cuoito', tay='nhun')), ('nga', .8, .72, .92, dict(mat='lim', mieng='noi', tay='chong'))],
    noi=[(0, 'Lót calcium hydroxide, lót GIC, *lót thêm lớp nữa* cho chắc!'), (1, 'Ông trám răng hay *trải nệm* vậy?')]),
  dict(boi='xoang', nv=[('lot', .5, .6, 1.0, dict(mat='cuoi', mieng='noi', tay='dang', nhan='lớp lót'))], noi=[(0, 'Có tui là *êm*, hết ê liền!')]),
  dict(boi='xoang', phong=1.05, nv=[('lot', .5, .64, 1.05, dict(mat='lim', mieng='cuoi')), ('mono', .28, .4, .62, dict(mat='gian', mieng='noi')), ('mono', .73, .4, .62, dict(mat='lolang', mieng='mim', mau='#FFC145'))], noi=[(1, 'Ông nằm vậy tụi tui *dán vô đâu*?', dict(n=2, o=(.52, .16)))]),
  dict(boi='ongnga', nv=[('giot', .2, .62, .8, dict(mat='lim', mieng='ngang')), ('nbn', .5, .74, .8, dict(mat='thuong', mieng='noi', nhan='nguyên bào ngà')), ('ad', .84, .56, .85, dict(mat='nham', mieng='cuoi', tay='chong', nhan='sợi Aδ'))],
    noi=[(1, 'Ngà phía trên còn *dày cui*, tụi này có thấy gì đâu mà lót?')]),
])
def ba_xoang(o):
    s = ''
    for i, (d, t) in enumerate(((.2, 'nông'), (.42, 'vừa'), (.62, 'sát tủy'))):
        x = o.X(.36 + i * .255); w = o.w * .215; y0 = o.Y(.3); h = o.h * .62
        s += R(x - w / 2, y0, w, h, 10, '#F4C95D', INK, 6) + R(x - w / 2 + 3, y0 + 3, w - 6, h * .13, 0, '#fff', K0, 0) + P(f'M{x-w*.38},{y0+h+3} Q{x-w*.36},{y0+h*.74} {x},{y0+h*.74} Q{x+w*.36},{y0+h*.74} {x+w*.38},{y0+h+3} Z', '#FF8A97', INK, 5)
        s += P(f'M{x-w*.24},{y0-6} L{x-w*.2},{y0+h*d} H{x+w*.2} L{x+w*.24},{y0-6} Z', '#EAF6FF', INK, 5) + P(f'M{x+w*.31},{y0+h*d} V{y0+h*.74}', K0, '#C62F22', 6)
    return s
T2 = ([(1.18, [1]), (1.08, [1, 1.12], 16), (.95, [1, 1.1], 14)], [
  dict(boi='mau:#FFF6DF', duoi=ba_xoang, nv=[('tuy', .115, .68, .92, dict(mieng='noi', tay='chingang'))], nhan=[('nông: dán kín là đủ', .36, .95), ('vừa: tùy ca', .615, .95), ('sát tủy: cần che', .87, .95)], noi=[(0, 'Trước khi hỏi “lót gì”, hãy hỏi: *ngà còn lại dày bao nhiêu?*', dict(o=(.25, .16), n=2))]),
  dict(boi='xoang', nv=[('moi', .5, .56, .95, dict(mat='gian', mieng='cuoito', tay='chong', mau='#FFB36B', nhan='keo dán'))], chu='Xoang nông, vừa', noi=[(0, 'Dán kín là *đủ*. Để tui lo!')]),
  dict(boi='tuy', chu='Xoang sát tủy', duoi=lambda o: R(o.x - 9, o.Y(.36), o.w + 18, o.h * .09, 0, '#F4C95D', INK, 5), nv=[('lot', .6, .29, .72, dict(mat='gian', mieng='noi', tay='len')), ('nbn', .28, .76, .8, dict(mat='cuoi', mieng='cuoito')), ('nbn', .78, .82, .7, dict(mat='lap', mieng='cuoito'))], noi=[(1, 'Tường mỏng quá, *có anh che* đỡ sợ!'), ]),
  dict(boi='pk3', nv=[('men', .5, .72, .95, dict(mat='lolang', mieng='mim', tay='cam2'))], noi=[(0, 'Vậy đống *nệm* này em cất đâu?')]),
  dict(boi='mau:#CFE0FF', duoi=lambda o: nem(o, .5, 1.02, 3, 400, 32), nv=[('men', .27, .66, .74, dict(mat='nham', mieng='cuoi', ngh=-78, tay='xuoi')), ('nga', .84, .76, .66, dict(mat='lim', mieng='ngang'))], sfx=[('KHÒ…', .58, .2, 66, '#8FE0FF', -6)], noi=[(1, 'Biết ngay.')]),
])
def h_day():
    s = R(0, 0, 1000, 340, 0, '#fff', K0, 0)
    for i, (d, t, a, b) in enumerate(((70, 'Ngà còn trên 1,5 mm', 'dán kín, không lót', '#0C7A5A'), (124, 'Còn khoảng 0,5–1,5 mm', 'tùy ca, GIC lai nhựa là đủ', '#A66A00'), (168, 'Còn dưới 0,5 mm', 'đặt chất che tủy trước', '#C62F22'))):
        x = 168 + i * 332; s += R(x - 140, 14, 280, 230, 10, '#F4C95D', INK, 5) + R(x - 137, 17, 274, 34, 0, '#fff', K0, 0) + P(f'M{x-137},51 h274', K0, INK, 3) + P(f'M{x-110},244 Q{x-104},190 {x},190 Q{x+104},190 {x+110},244 Z', '#FF8A97', INK, 5)
        s += P(f'M{x-62},14 L{x-52},{d} H{x+52} L{x+62},14 Z', '#A9D4FF', INK, 5)
        if i == 1: s += R(x - 52, d - 12, 104, 12, 0, '#E7DFC8', INK, 4)
        if i == 2: s += R(x - 26, d - 9, 52, 9, 0, '#fff', INK, 4) + P(f'M{x-52},{d} V{d-26} H{x+52} V{d} M{x-26},{d-9} h52', K0, INK, 4) + P(f'M{x-50},{d-2} V{d-24} H{x+50} V{d-2} H{x+28} V{d-11} H{x-28} V{d-2} Z', '#E7DFC8', K0, 0)
        s += P(f'M{x+84},{d} V190 M{x+74},{d} h20 M{x+74},190 h20', K0, '#C62F22', 5)
        s += L(t, x, 278, 24, 'middle', dam=800) + L(a, x, 310, 20, 'middle', b, 700)
    return 1000, 326, s
def h_lop():
    s = R(0, 0, 1000, 280, 0, '#fff', K0, 0); x = 60
    for (t, y, h, c) in (('Composite', 14, 86, '#A9D4FF'), ('Keo dán phủ hết ngà còn lại và men', 100, 22, '#FF9F5A'), ('GIC lai nhựa: bảo vệ và bít kín', 122, 38, '#E7DFC8'), ('Chất che tủy: một chấm ở chỗ sâu nhất', 160, 20, '#FFFFFF'), ('Ngà mỏng dưới 0,5 mm', 180, 26, '#F4C95D'), ('Tủy', 206, 60, '#FF8A97')):
        s += R(x, y, 300, h, 0, c if t[:4] != 'Chất' else '#F4C95D', INK, 4)
        if t[:4] == 'Chất': s += R(x + 96, y, 108, h, 0, '#fff', INK, 4)
        s += dan(396, y + h / 2, 350 if t[:4] != 'Chất' else 190 + x - 60, y + h / 2)
        s += L(t, 408, y + h / 2 + 8, 23)
    return 1000, 280, s
HINH = dict(day=h_day, lop=h_lop)
GIAI = '''
> Không. Xoang nông và vừa chỉ cần **dán kín**. Lớp lót chỉ có việc để làm khi ngà còn lại quá mỏng hoặc khi vật liệu trám cần lớp ngăn cách. Lót tràn lan làm mất chỗ dán và không giúp hết ê.
# Ba thứ hay bị gọi chung là “lót”
|Tên|Độ dày|Việc chính|Ví dụ|
|**Chất bít** (sealer)|Màng rất mỏng|Bịt ống ngà|Keo dán, vecni|
|**Lớp lót** (liner)|Dưới 0,5 mm|Tác động sinh học lên tủy, bít kín|Calcium hydroxide, calcium silicate, GIC lai nhựa|
|**Lớp nền** (base)|0,5–2 mm|Thay ngà, cách nhiệt, chịu lực|GIC, GIC lai nhựa|
# Câu hỏi quyết định: ngà còn bao nhiêu?
**Độ dày ngà còn lại** là lớp bảo vệ tủy tốt nhất, hơn mọi vật liệu. Ngà vừa cách nhiệt, vừa đệm bớt axit, vừa ngăn chất lạ khuếch tán vào tủy.
!hinh day | Hình 1. Chọn cách bảo vệ theo độ dày ngà còn lại (vạch đỏ). Các mốc là mức tham khảo. | 45
!noi men:liec:noi | Mà đang làm sao biết còn mấy milimet?
!noi tuy:thuong:noi | Không đo thẳng được. Em ước lượng từ phim, từ độ sâu đo bằng cây đo nha chu, và từ ánh hồng của tủy dưới đáy xoang.
===
# Lót có làm bớt ê không? Bằng chứng nói gì?
Đây là chỗ nhiều người bất ngờ.
!so 8 | nghiên cứu, trên 700 người, trong tổng quan Cochrane 2019[1] || 5,6% và 10% | bệnh nhân ê ở tuần đầu: có lót và không lót || Thấp | mức tin cậy của bằng chứng này
- Lợi ích về ê sau trám **không đồng nhất**: có ở vài thời điểm, mất ở thời điểm khác[1].
- Không thấy khác biệt về **tuổi thọ** miếng trám giữa có lót và không lót[1].
- Thử nghiệm PEARL theo dõi 341 miếng trám composite sâu vừa: lót GIC lai nhựa **không giảm** ê so với chỉ dùng keo dán[2].
Vì vậy lót không thay được việc dán đúng. Dán kín mới là thứ ngăn dịch ngà chuyển động.
# Lót dày thì mất gì?
- **Mất diện tích dán**: composite không dính vào calcium hydroxide.
- **Mất độ dày composite**: miếng trám mỏng dễ gãy.
- **Tạo điểm yếu**: calcium hydroxide loại thường yếu và tan dần, để lại khoảng rỗng dưới miếng trám.
# Khi cần thì đặt sao cho đúng?
!hinh lop | Hình 2. Xoang sát tủy dưới composite. Chất che tủy chỉ đặt một chấm nhỏ, phía trên phủ GIC lai nhựa. | 40
# Amalgam thì khác
Amalgam là kim loại, dẫn nhiệt cao và không tự dính. Xoang sâu trám amalgam vẫn cần lớp nền cách nhiệt. Composite dẫn nhiệt kém, gần giống ngà, nên lý do “lót cho khỏi lạnh” không còn mạnh.
===
!vd Ca ngắn: Nữ 19 tuổi, sâu răng 36 sâu vừa, ngà còn lại ước chừng trên 1,5 mm. Sinh viên lót calcium hydroxide kín đáy, thêm một lớp GIC, rồi trám composite dày chưa tới 1,5 mm. Một năm sau miếng trám gãy. // **Phân tích:** ngà còn dày nên không cần lót. Hai lớp lót chiếm chỗ của composite và giảm diện tích dán. // **Đáng lẽ phải:** dán kín toàn bộ men và ngà, đắp composite đủ dày.
!vd Ca ngược lại: Nam 16 tuổi, sâu răng 46 rất sâu, tủy còn sống, không đau tự phát. Lấy mô sâu chọn lọc, đáy ánh hồng, chưa lộ tủy. // **Xử trí:** đặt calcium silicate hoặc calcium hydroxide ở điểm sâu nhất, phủ GIC lai nhựa, dán và trám kín. Hẹn thử tủy lại.
# Hiểu lầm hay gặp
!sai Lót càng dày càng êm. => Thứ làm êm là lớp dán kín. Lót dày chỉ làm composite mỏng và yếu.
!sai Axit phosphoric chạm ngà là chết tủy, nên phải lót trước. => Ngà còn đủ dày sẽ đệm axit. Nguy cơ thật sự là vi khuẩn lọt qua khe hở.
!sai Calcium hydroxide đặt đâu cũng tạo ngà mới. => Nó chỉ có ý nghĩa khi nằm sát hoặc chạm tủy.
!nn Hỏi độ dày ngà trước, hỏi vật liệu sau. // Nông, vừa: dán kín là đủ. // Sát tủy: một chấm chất che tủy, phủ GIC lai nhựa, rồi dán. // Lót không chữa được lỗi dán.
'''
