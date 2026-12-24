from ic import *
SO, MAU = 8, '#3B4392'
HOI = ['Răng implant có', 'bị *sâu* không?']
TUA = 'Giấc mơ hai năm sau'
def h_ba():
    s = nen(470); ym = 170
    for i, (t, u, v) in enumerate((('Khỏe', 'không chảy máu, xương ổn', 0), ('Viêm niêm mạc', 'chảy máu, xương còn nguyên', .7), ('Viêm quanh implant', 'chảy máu, túi sâu, mất xương', 1))):
        x = 12 + i * 328; w = 320; cx = x + 150; yx = 196 if i < 2 else 262; m = mix(NUOU, NVIEM, v); y0 = ym - 12 * v; g = 6 + 9 * v
        nd = ''; xg_ = ''
        for sg, x1 in ((-1, x - 8), (1, x + w + 8)):
            X = lambda d: cx + sg * d; k = abs(x1 - cx); bx = 200
            nd += P(f'M{X(30+g):.0f},{y0} C{X(48+g):.0f},{y0-18-8*v:.0f} {X(84):.0f},{y0-6} {X(112):.0f},{y0+16} S{x1},{y0+26} {x1},{y0+26} V430 H{cx} V{yx} H{X(28+g*.6):.0f} Z', m, INK, 5)
            xg_ += P(f'M{X(-1)},{430} V{yx + (0 if i < 2 else 4)} H{X(24)} ' + (f'C{X(50)},{yx-6} {X(90)},{bx-2} {x1},{bx+6}' if i < 2 else f'C{X(44)},{yx-2} {X(70)},{yx-20} {X(88)},{bx+10} S{X(140)},{bx+2} {x1},{bx+6}') + f' V430 Z', XUONG, K0, 0) + P(f'M{X(30)},{yx + (0 if i < 2 else 4)} ' + (f'C{X(50)},{yx-6} {X(90)},{bx-2} {x1},{bx+6}' if i < 2 else f'C{X(44)},{yx-2} {X(70)},{yx-20} {X(88)},{bx+10} S{X(140)},{bx+2} {x1},{bx+6}'), K0, '#B8955A', 5)
        nd += xg_ + tru(cx, 194, 34, 60, 4) + fix(cx, 192, 176, 36, 4) + mao_(cx, ym - 2, 72, 122, 4.5)
        if i: nd += ''.join(P(f'M{cx+sg*66},{ym-44} C{cx+sg*78},{ym-24} {cx+sg*66},{ym-4} {cx+sg*(50 if i<2 else 40)},{ym+(14 if i<2 else 60)} C{cx+sg*44},{ym+4} {cx+sg*54},{ym-20} {cx+sg*66},{ym-44} Z', '#E6D27F', INK, 3.6) for sg in (-1, 1)) + giot(cx + 104, ym - 34, 1.1) + (giot(cx + 122, ym - 10, .8) if i == 2 else '')
        s += o4(x, 14, w, 388, nd) + L(t, x + w / 2, 430, 26, 'middle', dam=800) + L(u, x + w / 2, 456, 19.5, 'middle', dam=500)
        if i == 0: s += nh('nướu', x + 262, 226, 66, 20) + nh('xương', x + 262, 330, 74, 20)
        if i == 1: s += dan(x + 258, 46, x + 222, 140) + nh('mảng bám', x + 256, 38, 104, 19)
        if i == 2: s += mui(x + 246, 208, 0, 52, D0, 8) + nh('mất xương', x + 256, 296, 104, 20)
    return 1000, 470, s
HINH = dict(ba=h_ba)
GIAI = '''
> Không sâu, vì sâu răng là men và ngà bị axit hòa tan, còn titan và sứ thì không. Nhưng **nướu và xương quanh implant vẫn viêm được**. Bệnh này ít đau, chạy âm thầm, và là một lý do chính làm implant hỏng muộn. Vậy răng implant vẫn phải chải kỹ như răng thật.
# Ba trạng thái quanh một implant
!hinh ba | Hình 1. Lớp vàng là mảng bám. Bên phải, xương lùi xuống làm lộ ren implant. | 67
- **Viêm niêm mạc quanh implant** (peri-implant mucositis): giống viêm nướu. Chỉ có mô mềm viêm. **Lành lại được**.
- **Viêm quanh implant** (peri-implantitis): giống viêm nha chu. Viêm kèm **mất xương** tiến triển[1].
# Mảng bám đi xuống từng bậc
1) Mảng bám đọng ở **cổ mão**, chỗ mão gặp nướu. Vài ngày không chải là có.
2) Nướu quanh implant viêm: đỏ, phù, chảy máu khi chạm.
3) Không ai làm sạch thì vùng viêm lan xuống, **hủy cốt bào** bắt đầu dọn xương.
4) Ren implant lộ ra. Bề mặt nhám của ren rất dễ giữ vi khuẩn, nên càng về sau càng khó sạch.
!noi be:to:noi | Vậy con vi khuẩn không ăn được cái răng, nó phá cái nhà.
===
# Vì sao quanh implant dễ thủng phòng tuyến hơn?
Ở răng thật, sợi nướu cắm thẳng góc vào chân răng như dây neo. Ở implant, sợi chạy **song song** và chỉ ôm vòng quanh. Dây chằng nha chu cũng không có, nên ít mạch máu nuôi hơn. Khi mảng bám nằm lâu, vùng viêm dễ lan xuống sát xương.
!so 43% | có viêm niêm mạc quanh implant[2] || 22% | có viêm quanh implant[2]
Hai con số trên là ước tính trung bình của năm 2015, dao động rất nhiều vì mỗi nghiên cứu định nghĩa bệnh một kiểu. Tổng hợp năm 2022 ra khoảng **19,5% số người**[3].
# Phân biệt cho đúng
|Dấu hiệu|Khỏe|Viêm niêm mạc|Viêm quanh implant|
|Chảy máu khi đo|Không|**Có**|**Có**, có thể có mủ|
|Độ sâu túi|Ổn định|Có thể tăng do phù|**Tăng dần**|
|Xương trên phim|Ổn định|Ổn định|**Mất thêm**|
|Đau|Không|Thường không|Thường không|
|Lung lay|Không|Không|Chỉ khi đã mất gần hết xương|
Muốn biết túi có sâu thêm không thì phải có **số đo và phim lúc mới gắn răng** để so. Không có thì tạm dựa vào: chảy máu, túi từ **6 mm** và xương mất từ **3 mm**[1].
!noi nga:to:noi | Vậy tấm phim ngày gắn răng quan trọng dữ hả cô?
!noi tuy:thuong:noi | Nó là tấm hình “lúc còn khỏe”. Không có nó thì sau này không biết so với cái gì.
!nn Implant không sâu nhưng vẫn viêm. // Chỉ viêm mô mềm thì lành lại được. Mất xương rồi thì khó. // Phim và số đo ngày gắn răng là mốc để so.
===
!vd Ca ngắn: Nam 58 tuổi, implant răng 36 hai năm, bỏ tái khám. Không đau. Nướu đỏ, chảy máu khi đo, túi 6 mm. Phim: xương mất 3 mm so với ngày gắn răng. Mão dán xi măng. // **Nhận định:** viêm quanh implant. // **Tìm nguyên nhân:** mảng bám, **xi măng dư**, mão quá phồng khó chải, hút thuốc, từng bị nha chu, đường huyết cao. // **Xử trí:** làm sạch dưới nướu, lấy xi măng dư, sửa mão cho chải được, chỉ cách vệ sinh, khám lại sau vài tuần. Chưa ổn thì phẫu thuật[4].
# Chăm răng implant mỗi ngày
1) Chải ngày hai lần, lông mềm, đặt sát **bờ nướu** như răng thật.
2) Mỗi tối làm sạch kẽ bằng **bàn chải kẽ** hoặc chỉ mềm loại to sợi.
3) Tái khám 3–6 tháng một lần trong năm đầu, sau đó bác sĩ hẹn theo nguy cơ.
4) Thấy **chảy máu, có mùi, có mủ, nướu tụt lộ kim loại** thì đi khám sớm.
# Hiểu lầm hay gặp
!sai Răng giả thì khỏi chải. => Răng giả không sâu, nhưng nướu là nướu thật.
!sai Implant viêm thì nhổ ra cắm cái khác là xong. => Lấy implant ra thường mất thêm xương. Cắm lại khó hơn lần đầu.
!sai Không đau là không sao. => Viêm quanh implant thường không đau cho tới khi đã nặng.
!noi bay:lolang:noi | Tui nằm mơ một lần là sợ tới già rồi cô ơi.
'''
