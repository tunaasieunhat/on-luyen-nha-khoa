S={}
W=(255,255,255)
S['dl-f00']=dict(fs=18,snap=False,L=[
 [90,110,202,137,'Thượng bì','r'],
 [80,198,190,222,'Mao mạch','r'],
 [110,228,190,279,'Ống tuyến\nmồ hôi','r'],
 [123,293,202,319,'Trung bì','r'],
 [126,340,190,390,'Sợi\nthần kinh','r'],
 [112,400,192,451,'Mạch\nmáu','r'],
 [43,473,202,527,'Mô mỡ\ndưới da','r'],
 [738,102,840,128,'Thân lông','l'],
 [738,173,812,224,'Tế bào\nMerkel','l'],
 [738,248,857,300,'Tuyến\nbã','l'],
 [738,325,854,351,'Nang lông','l'],
 [738,396,857,420,'Nhú lông','l'],
 [738,441,832,492,'Tuyến\nbán hủy','l'],
 [738,508,820,559,'Tuyến\nmồ hôi','l'],
 [136,588,342,642,'Viêm ở đây =\nviêm mô mỡ tiểu thùy','c'],
 [501,588,716,642,'Viêm ở đây =\nviêm mô mỡ vách','c']])
S['dl-f01']=dict(fs=18,snap=False,L=[
 [526,26,848,82,'Dày hơn ở lòng bàn tay, bàn chân\nvà trong bệnh như vảy cá','c'],
 [63,126,254,204,'Mất trong vảy nến,\ndày lên trong\nliken phẳng','c'],
 [346,120,626,180,'Khảo sát lớp này để\ntìm nấm da','c'],
 [93,250,248,278,'Lớp hạt','r'],
 [746,206,844,260,'Lớp\nsừng','l'],
 [120,346,258,371,'Tế bào sừng','r',None,20],
 [86,388,260,472,'Tế bào Langerhans\n(tế bào trình\ndiện kháng nguyên)','r',None,20],
 [746,352,856,408,'Lớp\ngai','l'],
 [120,508,260,592,'Tế bào hắc tố:\n~1/10 tế bào\nở lớp đáy','r',None,20],
 [746,498,812,554,'Lớp\nđáy','l'],
 [376,578,486,632,'Màng\nđáy','c']])
S['dl-f33']=dict(fs=13,snap=False,L=[
 [18,16,240,44,'DA CHƯA TỔN THƯƠNG (VDCĐ)','l'],
 [323,16,560,44,'VDCĐ CẤP (<3 NGÀY)','l'],
 [586,16,800,44,'TỔN THƯƠNG MẠN (>3 NGÀY)','l'],
 [460,60,525,80,'Xốp bào','c',None,10],
 [20,318,240,370,'Tăng sản thượng bì nhẹ,\nthâm nhiễm quanh mạch thưa','l'],
 [324,318,520,370,'Xốp bào thượng bì,\ntăng thâm nhiễm viêm','l'],
 [586,318,888,370,'Thượng bì tăng sản, mào liên nhú dài,\ntăng sừng rõ, xốp bào ít','l'],
 [20,380,262,432,'TB Langerhans, TB tua viêm\nthượng bì, đại thực bào','l'],
 [324,380,568,432,'Dưỡng bào (thoát hạt); ít BC ái\ntoan, ái kiềm và trung tính','l'],
 [586,380,860,432,'TB Langerhans, dưỡng bào (đủ hạt),\nkhông có BC trung tính, tăng ái toan','l']])
S['dl-f40']=dict(fs=15,snap=False,L=[
 [368,10,530,34,'Cơ chế bệnh sinh mụn trứng cá','c',None,90],
 [28,386,162,408,'Vi nhân mụn','l'],
 [23,420,177,524,'• Tăng sừng hóa\n  phễu nang lông\n• Tế bào sừng\n  kết dính\n• Tăng tiết bã','l'],
 [261,388,352,408,'Nhân mụn','l'],
 [255,420,412,520,'• Tích tụ tế bào\n  sừng bong và bã\n• Giãn lỗ\n  nang lông','l'],
 [491,376,632,418,'Sẩn hoặc\nmụn mủ viêm','l'],
 [481,421,642,560,'• Đơn vị nang lông\n  tiếp tục giãn\n• Tăng sinh\n  Propionibacterium\n  acnes\n• Viêm quanh\n  nang lông','l'],
 [718,385,780,406,'Nốt','l'],
 [708,421,874,525,'• Vỡ thành\n  nang lông\n• Viêm quanh nang\n  lông rõ\n• Sẹo','l']])
def V(L,s):
    return [[round(v/s) for v in it[:4]]+list(it[4:]) for it in L]
S['shm-l1_tuyen']=dict(fs=30,snap=False,L=V([
 [48,90,150,128,'Ống tuyến mang tai','l',None,150],
 [780,214,892,268,'Tuyến\nmang tai','l'],
 [22,393,165,418,'Tuyến dưới lưỡi','r'],
 [12,418,182,444,'Ống tuyến dưới hàm','r'],
 [6,528,184,554,'Tuyến dưới hàm','l']],0.711))
PU=(60,40,140)
S['shm-l2_mangthudac']=dict(fs=36,snap=False,L=V([
 [476,30,552,64,'Răng','c',None,0,PU],
 [470,158,564,192,'Màng thu đắc','r',None,70,PU],
 [728,115,837,147,'Vi khuẩn','c',None,10,PU],
 [774,432,866,494,'Màng\nsinh học','l',None,10,PU]],0.75))
GR=(95,95,95)
S['shm-l6_dantruyen']=dict(fs=44,snap=False,L=V([
 [8,48,476,94,'TỦY SỐNG VÀ PHẢN XẠ','l',None,0,(255,255,255)],
 [40,450,142,487,'THỤ THỂ','l',None,20,GR],
 [743,253,812,287,'NÃO','l',None,0,GR],
 [456,682,594,718,'TỦY SỐNG','c',None,0,GR],
 [86,814,170,852,'CƠ','l',None,0,GR]],0.6))
S['shm-l6_dantruyen']['inpaint']=1; S['shm-l6_dantruyen']['dil']=3
S['shm-l7_nu']=dict(fs=24,snap=False,L=V([
 [116,63,207,86,'Lỗ vị giác','c',None,20],
 [376,50,497,75,'Gai đài','c'],
 [406,217,467,242,'Gai lá','c'],
 [391,388,482,414,'Gai nấm','c'],
 [303,268,354,312,'Nụ\nvị giác','c']],0.851))
S['vl-12-f10']=dict(fs=26,inpaint=1,dil=1,L=[[561,83,675,144,'Dây dẫn\nngoài','l']])
S['vl-13-f08']=dict(fs=24,inpaint=1,dil=1,snap=False,L=[
 [58,400,172,440,'%KL Au','r',30],
 [658,400,782,440,'%KL Ag','l',30],
 [353,800,477,842,'%KL Cu','c',30],
 [398,188,437,270,'Vàng','c',24,0,None,90],
 [296,423,330,524,'Hơi đỏ','c',24,0,None,90],
 [390,360,424,500,'Vàng nhạt','c',24,0,None,90],
 [458,358,560,457,'Vàng\nnhạt\nánh xanh','c'],
 [168,608,254,672,'Đỏ\nđậm','c'],
 [386,613,472,677,'Vàng\nhơi trắng','c',None,10],
 [623,678,694,708,'Trắng','c']])
S['vl-14-f04']=dict(fs=22,snap=False,L=V([
 [174,150,252,170,'Chất xử lý','c',None,10],
 [268,150,315,170,'Chất mồi','c',None,8],
 [326,150,424,170,'Nhựa dán','c'],
 [174,310,252,330,'Chất xử lý','c',None,10],
 [273,310,394,348,'Chất mồi – nhựa\ndán kết hợp','c'],
 [601,153,727,173,'Chất mồi tự xoi mòn','c',None,10],
 [743,153,842,173,'Nhựa dán','c'],
 [578,288,702,349,'Chất mồi/dán tự\nxoi mòn\n2 thành phần','c'],
 [731,313,878,350,'Chất dán tự xoi mòn\n1 thành phần','c']],0.592))
