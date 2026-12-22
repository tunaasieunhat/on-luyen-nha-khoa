# 10. Gặp bệnh nhân đầu tiên
from m import *
SO, NHAN, HOI, PHU, VAT = 10, '10 · Đi lâm sàng', ['Lần đầu có', '*bệnh nhân*'], 'Bị hỏi “Con làm lần đầu hả?” thì trả lời sao?', 'guong'
MAU = dat_(SO); VATS = 1.55; VATY = 44
A = ([(1.0, [1]), (1.0, [1, 1.1], 12)], [
  dict(boi='pk2', chu='Bệnh nhân đầu tiên trong đời', nv=[('bay', .24, .62, .9, dict(mat='thuong', mieng='noi', tay='xuoi')), ('men', .77, .6, .88, dict(mat='soc', mieng='nghien', tay='cam', do='guong', gang=True, them=('mohoi',)))],
    noi=[(0, 'Chào con. Ủa, sao cây gương nó run dữ vậy?', dict(o=(.31, .25), n=2)), (1, 'Dạ… tại máy lạnh đó chú.', dict(o=(.77, .2), n=2))]),
  dict(boi=LAN, nv=[('bay', .5, .66, 1.1, dict(mat='liec', mieng='noi', lat=False))], noi=[(0, 'Con làm lần đầu hả?')]),
  dict(boi=HONG, nv=[('men', .5, .72, .95, dict(mat='lolang', mieng='mim', tay='cam2', lat=False))], noi=[(0, 'Nói thật thì chú bỏ về mất. Mà nói xạo thì kỳ quá…', dict(k='nghi', n=3))]),
])
B = ([(1.0, [1.1, 1], 12), (1.05, [1]), (1.05, [1, 1.1], 12)], [
  dict(boi='pk3', nv=[('tuy', .28, .69, .82, dict(mat='nham', mieng='noi', tay='chi')), ('men', .77, .7, .8, dict(mat='to', mieng='ngang'))], noi=[(0, 'Cứ nói thật đi em. Nói luôn là có cô đứng kế bên.', dict(o=(.4, .19), n=3))]),
  dict(boi=TIMN, nv=[('men', .5, .7, .92, dict(mat='nham', mieng='mim', tay='chong', lat=False))], sfx=[('Phùùù…', .5, .16, 54, X0, -3)]),
  dict(boi='pk2', nv=[('men', .23, .65, .84, dict(mat='thuong', mieng='noi', tay='dua')), ('bay', .77, .66, .84, dict(mat='thuong', mieng='ngang'))],
    noi=[(0, 'Dạ con là sinh viên, có cô Tủy coi từng bước. Chú thấy không ổn thì giơ tay trái, con dừng liền.', dict(o=(.4, .19), n=3))]),
  dict(boi=LAN, nv=[('bay', .5, .69, .95, dict(mat='cuoi', mieng='cuoito', tay='dua', lat=False))], noi=[(0, 'Vậy thì được! Chú hồi mới đi phụ hồ, xây bức tường cong queo.')]),
  dict(boi=KEM, nv=[('bay', .26, .71, .8, dict(mat='nham', mieng='noi', tay='chi')), ('men', .77, .71, .78, dict(mat='soc', mieng='o'))], noi=[(0, 'Làm được bữa nay, mai chú kêu cả xóm tới cho con tập.', dict(o=(.35, .2), n=3)), (1, 'Cả xóm hả chú?', dict(o=(.8, .27), n=2))]),
])
HINH = {}
GIAI = '''
> Nói thật, nói gọn và nói kèm sự bảo đảm. Bệnh nhân có quyền biết ai đang làm răng cho mình và có quyền từ chối.
# Một câu trả lời đủ bốn ý
!tu Mình là ai: “Dạ con là Men, sinh viên Răng Hàm Mặt.” // Ai giám sát: “Cô Tủy coi và kiểm tra từng bước.” // Sẽ làm gì: “Bữa nay con khám và cạo vôi, khoảng bốn mươi phút.” // Quyền dừng lại: “Khó chịu thì chú giơ tay trái, con dừng liền.”
# Lỡ bị hỏi khó thì sao?
|Bệnh nhân nói|Nên nói|Đừng nói|
|“Có đau không?”|“Lúc chích sẽ nhói vài giây, con báo trước.”|“Không đau đâu!”|
|“Cho bác sĩ thật làm đi.”|“Dạ được, để con mời cô lại nói chuyện với chú.”|“Ở đây ai cũng vậy.”|
|“Con làm mấy ca rồi?”|“Đây là ca đầu. Con tập trên mô hình rồi, và có cô làm cùng.”|“Nhiều lắm rồi chú.”|
**Vì sao không được nói xạo?** Luật Khám bệnh, chữa bệnh 2023 cho người bệnh quyền được thông tin và quyền từ chối[1]. Giấu vai trò của mình là lấy mất quyền đó.
# Tay run thì làm gì?
1) Soạn dụng cụ, đọc lại các bước **trước khi** mời bệnh nhân vô.
2) Ngồi vững, khuỷu tay sát người, có điểm tựa rồi mới đưa dụng cụ vào miệng.
3) Thở ra chậm vài nhịp. Run nhẹ là bình thường.
!nn Tên, vai trò, người giám sát, quyền dừng. // Đừng hứa “không đau”.
'''
