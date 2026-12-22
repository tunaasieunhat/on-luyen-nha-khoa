# 11. Hỏi bệnh
from m import *
SO, NHAN, HOI, PHU, VAT = 11, '11 · Đi lâm sàng', ['Lần đầu', '*hỏi bệnh*'], 'Sao hỏi xong mới nhớ mình quên hỏi chuyện quan trọng?', 'so'
MAU = dat_(SO)
A = ([(1.0, [1]), (1.0, [1, 1.05], 12)], [
  dict(boi='pk1', nv=[('men', .23, .61, .88, dict(mat='cuoi', mieng='noi', tay='cam', do='so')), ('bay', .76, .62, .88, dict(mat='to', mieng='noi'))],
    noi=[(0, 'Chú đau răng nào? Rồi, chú há miệng ra cho con coi!', dict(o=(.29, .18), n=2)), (1, 'Ủa, hỏi có một câu thôi hả con?', dict(o=(.76, .2), n=2))]),
  dict(boi=XANHN, nv=[('nga', .27, .72, .8, dict(mat='gian', mieng='noi', tay='chingang')), ('men', .78, .72, .78, dict(mat='soc', mieng='o'))], noi=[(0, 'Ông hỏi chú dị ứng thuốc gì chưa?', dict(o=(.33, .22), n=2)), (1, 'Quên!', dict(o=(.8, .3), n=1))]),
  dict(boi=LAN, nv=[('bay', .5, .68, 1.0, dict(mat='nham', mieng='noi', tay='suynghi', lat=False))], noi=[(0, 'Chú có uống thuốc huyết áp, với cái viên gì… loãng máu đó.')]),
])
B = ([(1.0, [1]), (1.0, [1.1, 1], 12), (1.05, [1.1, 1], 12)], [
  dict(boi='pk3', nv=[('tuy', .24, .67, .84, dict(mat='thuong', mieng='noi', tay='chi')), ('men', .77, .68, .82, dict(mat='soc', mieng='nghien', them=('mohoi',)))],
    noi=[(0, 'Em nghe chưa? Không hỏi mà nhổ răng là chảy máu khó cầm đó.', dict(o=(.32, .19), n=2)), (1, 'Dạ, để em hỏi lại từ đầu.', dict(o=(.78, .21), n=2))]),
  dict(boi='pk1', nv=[('men', .5, .71, .92, dict(mat='gian', mieng='noi', tay='cam', do='so', lat=False))], noi=[(0, 'Chú có bị tim mạch, tiểu đường, gan, thận, dị ứng gì không chú?', dict(n=3))]),
  dict(boi=LAN, nv=[('bay', .5, .7, .95, dict(mat='lolang', mieng='noi', tay='gio', lat=False))], noi=[(0, 'Có! Chú dị ứng…')]),
  dict(boi=HONG, nv=[('men', .5, .71, .95, dict(mat='soc', mieng='hela', tay='nhun', lat=False))], noi=[(0, 'Dị ứng gì? Thuốc nào? Hồi nào vậy chú?!', dict(k='het', n=2))]),
  dict(boi=LAN, nv=[('bay', .5, .71, .92, dict(mat='nham', mieng='cuoi', tay='khoanh', lat=False))], noi=[(0, '…dị ứng mấy đứa hỏi nhanh quá, chú theo không kịp.')]),
])
HINH = {}
GIAI = '''
> Người mới hay nhìn cái răng mà quên người có cái răng đó. Có khung hỏi cố định thì khỏi dựa vào trí nhớ lúc đang run.
# Đi theo thứ tự này
1) **Vì sao tới khám**, ghi bằng lời của bệnh nhân: “Nhai bên trái là nhói”.
2) **Bệnh sử**: đau từ khi nào, kiểu gì, bao lâu, cái gì làm tăng, cái gì làm giảm.
3) **Tiền sử toàn thân**: năm câu bắt buộc bên dưới.
4) **Tiền sử răng miệng**: từng nhổ răng, từng chích tê có sao không.
5) **Thói quen**: hút thuốc, rượu bia, chải răng, nghiến răng.
# Năm câu không bao giờ được quên
|Câu hỏi|Bỏ sót thì sao|
|**Dị ứng** thuốc, latex, thức ăn?|Phản vệ|
|Đang **uống thuốc** gì? Có toa không?|Chảy máu, tương tác thuốc, hoại tử xương|
|**Bệnh** tim, huyết áp, tiểu đường, gan, thận, hen?|Cơn cấp ngay trên ghế|
|Từng **chảy máu lâu cầm**, từng xỉu?|Không kịp chuẩn bị cầm máu, xử trí ngất|
|Phụ nữ: có đang **mang thai**, cho con bú?|Chọn sai thuốc, sai thời điểm|
# Hỏi mở trước, hỏi đóng sau
Bắt đầu bằng “Chú kể con nghe coi”. Im lặng vài giây cho họ nói. Rồi mới hỏi câu có – không để rà cho đủ, **mỗi lần một ý**. Không nhớ tên thuốc thì nhờ chụp hình toa.
!sai Đang uống thuốc chống đông thì bảo họ ngưng vài bữa rồi nhổ. => Tự ý ngưng có thể gây tắc mạch. Hỏi ý kiến bác sĩ đang điều trị trước.
!nn Người trước, răng sau. // Dị ứng, thuốc, bệnh, chảy máu, thai. // Hỏi từng ý một, ghi liền.
'''
