# 19. Khám em bé
from m import *
SO, NHAN, HOI, PHU, VAT = 19, '19 · Đi lâm sàng', ['Lần đầu', '*khám em bé*'], 'Sao chưa kịp há miệng đã khóc rồi?', 'gau'
MAU = dat_(SO); VATS = 1.7; VATY = 44
A = ([(1.0, [1]), (1.0, [1, 1.05], 12)], [
  dict(boi='pk2', nv=[('bay', .22, .62, .86, dict(mat='thuong', mieng='noi', tay='chingang')), ('be', .53, .76, .6, dict(mat='gian', mieng='mim', tay='khoanh', lat=False)), ('men', .82, .61, .86, dict(mat='cuoi', mieng='cuoi', tay='xuoi'))],
    noi=[(0, 'Bé Na, cháu ngoại chú đó. Đau răng mà không cho ai coi.', dict(o=(.27, .17), n=2)), (1, 'Con hổng chịu!', dict(o=(.58, .4), n=1))]),
  dict(boi=KEM, nv=[('men', .5, .69, .98, dict(mat='cuoi', mieng='cuoito', tay='nhun', lat=False))], noi=[(0, 'Nín đi con! Không đau đâu, không có chích gì hết á!')]),
  dict(boi=TIA, nv=[('be', .5, .72, .92, dict(mat='xiet', mieng='hela', tay='omdau', them=('khoc',), lat=False))], noi=[(0, 'Có chích hả?!', dict(k='het', n=1, o=(.5, .14)))]),
])
B = ([(1.0, [1]), (1.05, [1.1, 1], 12), (1.05, [1.05, 1], 12)], [
  dict(boi='pk1', nv=[('nga', .23, .68, .84, dict(mat='gian', mieng='noi', tay='chingang')), ('men', .77, .69, .82, dict(mat='lolang', mieng='meo', tay='omdau'))],
    noi=[(0, 'Tự nhiên ông nhắc tới chữ đó chi vậy? Để tui.', dict(o=(.28, .19), n=2)), (1, 'Tui đang dỗ nó mà!', dict(o=(.77, .2), n=1))]),
  dict(boi=HONG, nv=[('nga', .27, .71, .8, dict(mat='cuoi', mieng='noi', tay='cam', do='gau')), ('be', .8, .77, .56, dict(mat='to', mieng='o', tay='xuoi'))], noi=[(0, 'Gấu bông há miệng nè. Cô đếm răng cho gấu: một, hai, ba…', dict(o=(.42, .19), n=3))]),
  dict(boi=XANHN, nv=[('be', .27, .75, .62, dict(mat='lap', mieng='noi', tay='cam', do='guong')), ('nga', .77, .71, .78, dict(mat='cuoi', mieng='cuoi', tay='xuoi'))], noi=[(0, 'Con cầm cái gương này được hông cô?', dict(o=(.32, .24), n=2))]),
  dict(boi='pk2', nv=[('be', .28, .75, .64, dict(mat='cuoi', mieng='hela', tay='xuoi')), ('nga', .77, .7, .8, dict(mat='cuoi', mieng='noi', tay='cam', do='guong', gang=True))], noi=[(1, 'Giỏi quá, há to ghê! Hai mươi cái răng luôn nè.', dict(o=(.64, .19), n=3))]),
  dict(boi=KEM, nv=[('be', .27, .76, .6, dict(mat='gian', mieng='noi', tay='cam', do='guong')), ('men', .77, .71, .78, dict(mat='xiet', mieng='hela', tay='xuoi'))], noi=[(0, 'Tới chú kia há miệng cho con đếm!', dict(o=(.38, .22), n=2))]),
])
HINH = {}
GIAI = '''
> Trẻ sợ cái **chưa biết**. Những chữ như “chích”, “đau”, “khoan” làm trẻ tưởng tượng ra điều tệ nhất. Cho trẻ biết trước chuyện gì sắp xảy ra, bằng lời của trẻ, thì nỗi sợ giảm đi nhiều.
# Nói – cho xem – làm
1) **Nói**: giải thích bằng từ dễ hiểu, câu ngắn.
2) **Cho xem**: làm thử trên gấu bông, trên ngón tay của trẻ.
3) **Làm** đúng y như đã nói, không thêm gì bất ngờ.
Hội Răng Trẻ em Hoa Kỳ khuyên dùng cách này[1]. Khảo sát 518 bác sĩ răng trẻ em ở Mỹ, 98,6% dùng thường xuyên[2].
# Đổi chữ cho đỡ sợ
|Đừng nói|Hãy nói|
|“Không chích đâu”|“Cô đếm răng cho con nha”|
|“Khoan răng”|“Vòi nước xịt cho con sâu đi chỗ khác”|
|“Chích thuốc tê”|“Cho răng ngủ một chút, nhói như kiến cắn”|
|“Ngoan đi!”|“Con để tay trên bụng giỏi quá”|
# Sắp xếp buổi khám đầu tiên
- Ngồi thấp ngang tầm mắt trẻ. Chào trẻ **trước**, rồi mới chào người lớn.
- Bắt đầu bằng việc dễ nhất: đếm răng bằng gương. Buổi đầu nên ngắn.
- Quy ước **giơ tay thì dừng**, và phải dừng thật.
- Trẻ dưới ba tuổi: khám kiểu gối kề gối, đầu trẻ nằm trên đùi bạn, người nhà ôm trẻ.
!sai Dỗ bằng cách hứa “không đau”. => Lỡ có đau là trẻ hết tin, lần sau còn khó hơn. Nói thật theo cách nhẹ nhàng.
!nn Nói, cho xem, rồi mới làm. // Tránh chữ gây sợ. // Đã hứa dừng thì phải dừng.
'''
