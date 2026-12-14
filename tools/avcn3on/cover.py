# Bìa bản ôn thi: lấy bìa giáo trình AVCN3 hiện có (trang 1 PDF), thay nhãn "GIÁO TRÌNH LÝ THUYẾT" bằng "ÔN THI CUỐI HỌC PHẦN".
#   pdftoppm -r 150 -png -f 1 -l 1 ../../pdf/GiaoTrinh-Anh-van-chuyen-nganh-3.pdf out/old   (chỉ chạy khi PDF còn là bản cũ)
#   python3 -I cover.py -> out/cover.png, out/cover-1x.png
import os
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__)); OUT = D + '/out'
im = Image.open(f'{OUT}/old-01.png').convert('RGB'); W, H = im.size
px = im.load()
# tìm khung nhãn tím (màu đậm) trong vùng trên
xs, ys = [], []
for y in range(290, 362):
    for x in range(60, 600):
        r, g, b = px[x, y]
        if r < 110 and g < 100 and b > 120: xs.append(x); ys.append(y)
x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
col = px[(x0 + x1) // 2, y0 + 3]
bg = px[x0 - 10, (y0 + y1) // 2]
d = ImageDraw.Draw(im)
d.rectangle([x0 - 4, y0 - 4, x1 + 4, y1 + 4], fill=bg)
f = ImageFont.truetype(D + '/../avcn3/cover/BeVietnamPro-Bold.ttf', int((y1 - y0) * 0.55))
t = 'ÔN THI CUỐI HỌC PHẦN'
tw = d.textlength(t, font=f); pad = (y1 - y0) * 0.7
d.rounded_rectangle([x0, y0, x0 + tw + 2 * pad, y1], radius=(y1 - y0) // 2, fill=(217, 83, 122))
d.text((x0 + pad, (y0 + y1) / 2), t, font=f, fill='white', anchor='lm')
im.save(f'{OUT}/cover.png'); im.resize((W // 2, H // 2), Image.LANCZOS).save(f'{OUT}/cover-1x.png')
print('nhãn', (x0, y0, x1, y1), col)
