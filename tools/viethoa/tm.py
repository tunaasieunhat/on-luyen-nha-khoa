S={}
def V(L,s=0.9):
    return [[round(v/s) for v in it[:4]]+list(it[4:]) for it in L]
S['tmh-f03']=dict(fs=16,L=V([
 [130,36,198,53,'BÌNH THƯỜNG','c',14,10],
 [425,36,568,53,'TỊT LỖ MŨI SAU','c',14],
 [88,229,204,248,'Đường thở mũi','c'],
 [410,236,522,274,'Xương bít\nđường thở mũi','c']]))
S['tmh-f09']=dict(fs=16,snap=False,L=V([
 [54,8,290,32,'Các vị trí dây thanh','c',18,10],
 [134,31,228,57,'Bình thường','c',20,20,(200,30,30)],
 [33,281,117,302,'Dạng','l'],
 [56,304,152,324,'Cạnh giữa','l'],
 [118,329,180,350,'Giữa','l'],
 [340,302,560,344,'Liệt TK quặt ngược trái\n(hít vào)','l'],
 [607,302,900,344,'Liệt TK quặt ngược trái\nchưa bù trừ (phát âm)','l'],
 [40,634,318,674,'Liệt TK quặt ngược trái\nđã bù trừ (phát âm)','l'],
 [366,634,574,674,'Liệt TK quặt ngược\nhai bên (hít vào)','l'],
 [628,634,890,694,'Cắt sụn phễu qua soi\nthanh quản treo (liệt\nTK quặt ngược hai bên)','l']]))
S['tmh-f11']=dict(fs=21,inpaint=1,dil=1,L=V([
 [276,100,504,129,'ĐM sàng trước','l'],
 [340,140,579,168,'ĐM sàng sau','l'],
 [478,187,632,215,'ĐM mắt','l'],
 [651,218,847,247,'ĐM cảnh trong','l'],
 [649,329,840,358,'ĐM bướm khẩu cái','l'],
 [650,446,780,474,'ĐM hàm trên','l'],
 [649,496,890,525,'ĐM khẩu cái xuống','l'],
 [648,644,845,672,'ĐM cảnh ngoài','l'],
 [386,696,477,724,'ĐM mặt','c'],
 [650,721,852,750,'ĐM cảnh chung','l']]))
S['tmh-f14']=dict(fs=24,L=V([
 [18,43,317,134,'Thiết đồ hốc mũi\nvà nguồn cấp máu','l',26],
 [28,193,272,247,'Các ĐM\nsàng trước','c'],
 [603,96,884,217,'Đám rối Kiesselbach\n(mạng ĐM ở phần\ntrước hốc mũi)','c'],
 [713,281,792,312,'Mũi','l'],
 [113,482,560,517,'Khẩu cái cứng (vòm miệng)','c'],
 [700,435,829,524,'Chảy máu\nqua lỗ\nmũi trước','c',None,15],
 [270,605,504,664,'Các ĐM\nsàng sau','c'],
 [106,753,380,842,'Mạng ĐM ở\nphần sau\nhốc mũi','c'],
 [208,956,350,1047,'Chảy máu\nxuống\nhọng','c'],
 [186,1060,262,1090,'','c']],0.942))
W=(255,255,255)
S['tmh-f07']=dict(fs=14,inpaint=1,dil=1,snap=False,L=V([
 [490,98,892,167,'Viêm ĐM tế bào khổng lồ (GCA) còn gọi là viêm\nĐM sọ hay viêm ĐM thái dương, theo tên các\nmạch hay bị tổn thương nhất.','l'],
 [490,190,892,234,'GCA là tình trạng viêm lớp lót động mạch, một\nbệnh viêm mạch khá thường gặp ở người lớn tuổi.','l'],
 [490,256,892,324,'Triệu chứng thường gặp: nhìn mờ hoặc mất thị\nlực, đau đầu, đau hàm. GCA cũng có thể ảnh\nhưởng các vùng khác ở đầu và cổ.','l'],
 [253,232,420,254,'ĐM thái dương nông','l'],
 [364,336,424,377,'ĐM\nchẩm','l'],
 [95,423,174,444,'ĐM mặt','l'],
 [311,476,412,518,'ĐM cảnh\ntrong','l'],
 [120,506,210,527,'ĐM lưỡi','l'],
 [134,543,235,586,'ĐM cảnh\nngoài','l'],
 [305,550,392,592,'ĐM cảnh\nchung trái','l'],
 [690,375,855,397,'ĐM thái dương bình thường','c',None,30],
 [598,417,682,438,'Lớp áo giữa','c',None,10,W],
 [603,533,686,554,'Nội mô','l'],
 [353,657,475,679,'Viêm ĐM thái dương','c',None,30],
 [215,820,370,925,'Lòng mạch hẹp','c',15,0,None,42],
 [413,864,474,886,'TB khổng lồ','l',None,20],
 [481,952,548,974,'BC ái toan','l',None,20,W],
 [210,982,300,1004,'Lớp áo trong','c'],
 [423,1003,499,1024,'Lympho bào','l',None,10,W],
 [333,1054,496,1075,'Màng đàn hồi trong','l',None,10,W],
 [228,1135,322,1157,'Lớp áo ngoài','c'],
 [625,840,897,1017,'Về mô học, lớp áo giữa dày lên và lòng\nmạch hẹp lại do xơ hoá lớp áo trong.\nThấy tế bào viêm xâm nhập lớp áo giữa,\nnhất là lympho bào và bạch cầu ái toan.\nĐôi khi thấy tế bào khổng lồ quanh\nmàng đàn hồi trong.','l']],0.975))
S['tmh-f15']=dict(fs=15,snap=False,L=V([
 [43,608,466,752,'Nguyên nhân tại chỗ của chảy máu mũi thứ phát.\nA: bệnh nhân HHT có giãn mao mạch ở vách\nngăn trước phải và cuốn dưới. B: u hạt sinh\nmủ ở van mũi trong bên phải ở thai phụ.\nC: u nhú đảo ngược bên phải.','l']]))
S['tmh-f17']=dict(fs=11,snap=False,L=V([
 [0,428,358,482,'Chụp ĐM cảnh trong phải ở phụ nữ 57 tuổi chảy máu\nmũi tái phát 6 tháng sau tai nạn xe: 2 giả phình\nmạch lớn do chấn thương (mũi tên cong).','l'],
 [372,568,900,644,'Chụp ĐM cảnh ngoài phải ở trẻ nam 12 tuổi bị u xơ mạch vòm\nmũi họng thiếu niên, tắc mũi và chảy máu mũi tái phát: khối tăng\nsinh mạch xuất phát từ đoạn chân bướm khẩu cái của ĐM hàm trên.','l',13]]))
S['tmh-f19']=dict(fs=30,inpaint=1,L=V([
 [78,13,439,84,'Đám rối Kiesselbach\nở vách ngăn','l'],
 [81,136,210,169,'Ống hút','l'],
 [605,456,715,567,'Que\nbạc\nnitrat','l']]))
S['tmh-f23']=dict(fs=30,inpaint=1,L=[
 [390,128,552,170,'Bóng','c',40],
 [205,318,405,348,'Bóng trước','c',None,0,(70,70,70)],
 [575,398,692,462,'Bóng\nsau','c',None,0,(70,70,70)]])
S['tmh-f24']=dict(fs=16,snap=False,L=V([
 [6,398,895,444,'Chụp siêu chọn lọc hai ĐM bướm khẩu cái. A: nối thông chéo của các ĐM cấp máu niêm mạc\nvách ngăn. B: hình ảnh sau nút mạch.','l']]))
S['tmh-f31']=dict(fs=28,inpaint=1,dil=1,L=V([
 [518,33,684,62,'LUỒNG KHÍ','c',24,0,(30,40,120)],
 [398,403,820,437,'Niêm mạc hô hấp (mũi)','c'],
 [388,518,820,554,'Thiết đồ đứng dọc giữa các cuốn mũi','l',26]]))
S['tmh-f32']=dict(fs=15,snap=False,L=V([
 [268,35,350,69,'Thùy trán\nđại não','l'],
 [268,76,370,95,'Dải khứu','l'],
 [268,115,396,135,'Hành khứu','l'],
 [268,140,413,162,'Biểu mô khứu','l'],
 [333,263,372,282,'Mũi','l'],
 [268,316,328,367,'Cuốn\nmũi trên','l',None,20],
 [76,508,210,529,'(a) Thiết đồ đứng dọc','l'],
 [481,8,600,29,'Dải khứu','c'],
 [713,0,793,22,'Tế bào hai lá','l',None,20],
 [755,53,828,74,'Tiểu cầu khứu','l',None,30],
 [763,135,865,155,'Hành khứu','l'],
 [763,223,873,260,'Mảnh sàng\nxương sàng','l'],
 [763,283,890,319,'Các phần của\nTK khứu (I)','l'],
 [381,333,445,370,'Tuyến\nkhứu','l'],
 [763,393,835,414,'TB đáy','l'],
 [763,433,890,469,'TB thụ cảm\nkhứu giác','l'],
 [381,463,460,502,'Biểu mô\nkhứu','l'],
 [763,482,867,502,'TB chống đỡ','l'],
 [763,528,828,547,'Đuôi gai','l'],
 [763,561,863,582,'Lông khứu','l'],
 [381,573,432,611,'Lớp\nnhầy','l'],
 [763,598,881,618,'Phân tử mùi','l']]))
S['tmh-f33']=dict(fs=20,snap=False,L=V([
 [300,0,595,25,'Viêm mũi do virus (cảm lạnh)','c'],
 [8,95,168,142,'Viêm niêm mạc\nmũi xoang','c'],
 [245,95,412,142,'Mất lông chuyển hoặc\nrối loạn lông chuyển','c'],
 [520,95,620,142,'Các yếu tố\nnguy cơ khác','c'],
 [728,95,897,162,'Giảm miễn dịch\ntại chỗ','c'],
 [52,273,240,347,'• Tăng tiết dịch\n• Phù nề niêm mạc\n• Rối loạn luồng khí','l'],
 [478,260,800,366,'• Tăng sản xuất cytokin tiền viêm\n  (vd IL-6, IL-8) và protein\n• Hoạt hoá dòng thác bổ thể','l'],
 [105,380,305,430,'Ứ đọng dịch và\nkém dẫn lưu','c'],
 [553,380,873,430,'Vi khuẩn lưu lại lâu hơn\nvà/hoặc bám dính nhiều hơn','c'],
 [295,473,603,498,'Nhiễm khuẩn thứ phát','c'],
 [297,545,602,570,'Viêm mũi xoang cấp do vi khuẩn','c']]))
S['tmh-f43']=dict(fs=14,snap=False,inpaint=1,dil=1,L=V([
 [85,42,175,62,'Tai ngoài','c'],
 [216,28,282,62,'Tai\ngiữa','c'],
 [284,42,370,62,'Tai trong','c'],
 [6,158,62,177,'Vành tai','l',None,15],
 [123,160,207,194,'Ống tai\nngoài','c'],
 [206,185,315,219,'Vòi nhĩ','c'],
 [463,23,539,41,'X. bàn đạp','l',None,10],
 [463,40,539,58,'X. đe','l'],
 [463,60,539,78,'X. búa','l'],
 [571,33,684,52,'Xương sọ','c'],
 [656,18,844,38,'Các ống bán khuyên','c'],
 [756,50,900,84,'TK thính giác\nđến não','l'],
 [512,214,615,248,'Màng nhĩ','c'],
 [626,214,702,248,'Cửa sổ\nbầu dục','c'],
 [751,205,830,224,'Ốc tai','l'],
 [755,228,830,262,'Cửa sổ\ntròn','l'],
 [578,255,732,274,'Vòi nhĩ','c'],
 [201,274,304,307,'Màng mái','c'],
 [95,303,185,322,'TB lông','c'],
 [283,348,365,382,'Nơ-ron\ncảm giác','c'],
 [130,434,234,468,'Màng\nđáy','c'],
 [274,434,384,468,'Đến TK\nthính giác','c'],
 [466,305,600,324,'Ống ốc tai','c'],
 [676,295,727,314,'Xương','c'],
 [741,333,825,367,'TK\nthính giác','l'],
 [623,348,704,375,'Thang\ntiền đình','c',11],
 [611,406,689,434,'Thang\nnhĩ','c',11],
 [738,430,875,449,'Cơ quan Corti','l']]))
S['tmh-f51']=dict(fs=22,inpaint=1,L=V([[681,86,862,202,'Cholesteatoma\năn mòn vào\nốc tai và\nxương chũm','l',None,0,W]]))
S['tmh-f53']=dict(fs=14,snap=False,L=V([
 [288,40,612,94,'Giải phẫu xoang lê','c',24,0,(235,225,60)],
 [166,126,302,148,'Thiết đồ đứng dọc','c',None,20],
 [550,126,720,148,'Nhìn từ sau (mở)','c',None,10],
 [416,254,480,274,'Họng','c'],
 [400,308,500,328,'Họng mũi','c'],
 [406,381,496,401,'Họng miệng','c'],
 [400,447,500,467,'Hạ họng','c'],
 [394,514,478,534,'Thực quản','l'],
 [398,561,458,581,'Khí quản','l',None,20],
 [56,495,112,515,'Thanh quản','l',None,30],
 [145,521,219,541,'Nắp thanh môn','l',None,30],
 [98,547,234,568,'Dây thanh','l'],
 [124,572,244,593,'Sụn nhẫn','l'],
 [753,374,828,394,'Nắp thanh môn','l',None,40],
 [728,411,826,448,'Nếp phễu\nnắp','l'],
 [728,451,790,488,'Xoang\nlê','l'],
 [726,493,790,548,'Đỉnh\nxoang lê','l'],
 [506,543,580,582,'Sụn\nphễu','c'],
 [723,560,807,580,'Thực quản','l'],
 [723,617,784,637,'Khí quản','l',None,10]]))
S['tmh-f54']=dict(fs=10,snap=False,L=V([
 [30,28,90,54,'Hạnh nhân\nvòm','r'],
 [44,70,90,96,'Các cuốn\nmũi','r'],
 [42,113,100,128,'Khẩu cái mềm','r',None,30],
 [15,170,100,218,'Mô lympho dải\nbên dọc nếp\nvòi – họng','r',None,10],
 [429,14,472,42,'Trần\nhọng','l'],
 [429,70,496,119,'Hạnh nhân vòi\n(phần kéo dài\ncủa hạnh nhân\nvòm)','l'],
 [415,141,447,156,'Lưỡi gà','l',None,20],
 [415,163,457,190,'Hạnh nhân\nkhẩu cái','l'],
 [415,199,454,226,'Hạnh nhân\nlưỡi','l'],
 [415,234,464,249,'Nắp thanh môn','l',None,20],
 [763,188,819,205,'VA','l',12],
 [768,223,847,240,'Hạnh nhân vòi','l',12,15],
 [780,274,875,305,'Hạnh nhân khẩu cái\n("amiđan")','l',12,20],
 [785,323,875,340,'Hạnh nhân lưỡi','l',12,10]]))
NV=(25,30,110)
S['tmh-f55']=dict(fs=17,inpaint=1,dil=1,snap=False,L=V([
 [111,22,330,78,'Vi khuẩn','c',48,0,NV],
 [618,22,734,78,'Virus','c',48,40,NV],
 [50,208,110,244,'Lưỡi gà\nsưng','l',None,0,NV],
 [23,250,82,286,'Đốm\ntrắng','l',None,0,NV],
 [3,288,92,323,'Amiđan\nsưng đỏ','l',None,0,NV],
 [1,328,60,363,'Họng\nđỏ','l',None,0,NV],
 [28,388,102,424,'Lưỡi\nphủ rêu','l',None,0,NV],
 [808,286,898,322,'Amiđan\nsưng đỏ','r',None,0,NV],
 [838,326,898,361,'Họng\nđỏ','r',None,0,NV]]))
S['tmh-f56']=dict(fs=32,inpaint=1,snap=False,L=V([
 [462,112,884,548,'• Giả mạc dày màu xám\n  gồm fibrin, tế bào\n  biểu mô, vi khuẩn và\n  bạch cầu đa nhân\n  trung tính\n• Giả mạc có thể gây\n  tắc nghẽn, ngạt thở','l',None,0,W],
 [45,728,845,808,'Hạch cổ sưng to gây phù nề vùng cổ\n(dấu hiệu kinh điển “cổ bò”)','c',27,0,W]],0.946))
S['tmh-f57']=dict(fs=30,inpaint=1,dil=1,L=V([
 [481,176,834,222,'Viêm họng Vincent','c',34,0,(185,20,20)],
 [725,310,874,359,'Loét do viêm\nhọng Vincent','c',16]]))
OR=(200,100,60)
S['tmh-f60']=dict(fs=17,snap=False,paintex=False,L=V([
 [18,8,388,60,'Virus Coxsackie','l',40,0,OR],
 [18,83,240,124,'Họng bình thường','l',28,30,OR],
 [498,83,732,124,'Virus Coxsackie','l',28,0,OR],
 [18,184,52,205,'Môi','l'],
 [18,233,64,254,'Nướu','l'],
 [18,279,64,300,'Lưỡi gà','l',None,15],
 [18,335,69,395,'Mặt\ntrong\nmá','l'],
 [18,426,64,447,'Amiđan','l',None,10],
 [18,474,74,496,'Lưỡi','l'],
 [373,184,437,224,'Rãnh\nnướu – môi','r',None,20],
 [388,253,437,293,'Khẩu cái\nmềm','r',None,20],
 [376,331,437,390,'Trụ trước\namiđan','r',None,20],
 [370,428,437,506,'Thành sau\nhọng','r',None,20],
 [18,566,423,670,'Họng bình thường có màu hồng chứ không đỏ\nrực, không có vết loét. Kích thước amiđan thay\nđổi nhưng màu không khác nhiều so với mô\nhọng xung quanh.','l'],
 [493,566,878,670,'Virus Coxsackie thường gây mụn nước nhỏ\nở trụ trước amiđan (a.), thành họng (b.) và\nkhẩu cái mềm (c.). Amiđan có thể gần như\nbình thường (d.).','l']]))
S['tmh-f61']=dict(fs=46,snap=False,L=V([[10,8,892,72,'Viêm nướu – miệng cấp do herpes','l',None,0,(40,90,110)]]))
S['tmh-f63']=dict(fs=24,L=V([[33,683,372,717,'Hai săng giang mai trên lưỡi.','l',None,40]]))
S['tmh-f66']=dict(fs=16,snap=False,L=V([
 [110,11,205,32,'Khuyết giáp','c',None,20],
 [3,213,89,250,'Lồi\nthanh quản','c'],
 [3,301,87,354,'Dây chằng\nnhẫn giáp\ngiữa','c'],
 [401,246,519,267,'Sụn giáp','c'],
 [403,362,518,383,'Sụn nhẫn','c'],
 [743,13,872,34,'Sụn nắp thanh môn','c',None,20],
 [823,244,894,282,'Sụn\nphễu','c']]))
S['tmh-f67']=dict(fs=17,snap=False,L=V([
 [20,8,142,60,'Sừng lớn\nxương móng','l'],
 [20,76,120,124,'Màng giáp\nmóng','l'],
 [20,143,144,217,'Lỗ cho bó\nmạch – thần\nkinh','l'],
 [20,265,142,314,'Màng tứ\ngiác','l'],
 [20,355,199,380,'Sụn sừng','l'],
 [20,394,174,470,'Mỏm cơ\nsụn phễu','l'],
 [20,508,182,558,'Mỏm thanh âm\nsụn phễu','l'],
 [20,592,137,642,'Dây chằng\nnhẫn – khí quản','l',None,20],
 [751,116,877,167,'Mặt cắt\nxương móng','r'],
 [795,195,877,218,'Nắp thanh môn','r',None,30],
 [675,250,877,274,'DC giáp – nắp thanh môn','r'],
 [738,321,877,372,'Mặt cắt\nsụn giáp','r'],
 [713,397,877,421,'Dây chằng tiền đình','r'],
 [750,469,877,493,'Dây chằng thanh âm','r',None,20],
 [738,520,877,544,'Nón đàn hồi','r'],
 [736,591,877,615,'Sụn nhẫn','r']]))
S['tmh-f68']=dict(fs=18,snap=False,L=V([
 [60,48,286,72,'Mảnh sụn giáp','c'],
 [343,23,424,47,'Nắp thanh môn','c',None,25],
 [486,23,587,47,'Xương móng','c'],
 [638,46,832,94,'Đầu sừng lớn\nxương móng','l'],
 [723,235,872,305,'Nhánh lên\nTK thanh quản\ntrong','l'],
 [705,450,867,520,'Nhánh xuống\nTK thanh quản\ntrong','l'],
 [646,535,837,559,'Cơ liên phễu chéo','l'],
 [646,623,867,647,'Cơ liên phễu ngang','l'],
 [646,732,850,756,'Cơ nhẫn phễu sau','l'],
 [646,845,767,869,'Tuyến giáp','l'],
 [646,983,827,1007,'ĐM giáp dưới','l'],
 [646,1111,870,1135,'TK thanh quản quặt ngược','l'],
 [360,1158,435,1184,'Khí quản','c',None,20]],0.974))
S['tmh-f71']=dict(crop=[0,0,1000,330],L=[])
S['tmh-f75']=dict(crop=[0,0,1000,574],L=[])
