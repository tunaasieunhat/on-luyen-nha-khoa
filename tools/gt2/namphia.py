# Xếp lại hình "năm phía" của sách (rải rác trên trang trắng) thành một hàng: khóa "v:np6-8"… -> out/ve/np6-8.png
import os, sys
from PIL import Image, ImageDraw, ImageFont
import numpy as np
from scipy import ndimage as nd
D = os.path.dirname(os.path.abspath(__file__)); G = D + '/../../slides/gpr/fig'; F = ImageFont.truetype(D + '/../vlnk2/cov/BeVietnamPro-SemiBold.ttf', 30)
TEN = {'6-8', '6-9', '6-10', '6-15', '6-16', '6-18', '6-19', '6-20', '6-21b', '6-22', '6-23', '6-24', '6-25', '6-26', '6-27', '6-28', '6-29', '6-30', '6-31', '6-32', '6-33'}
DOI = set()   # răng có hai mặt bên đổi chỗ (gần nằm bên phải hình gốc)
def lam(k):
    i0 = Image.open(f'{G}/{k}.webp').convert('L'); im = Image.new('L', (i0.width + 40, i0.height + 40), 255); im.paste(i0, (20, 20)); im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS); a = np.array(im) < 200; lb, n = nd.label(nd.binary_dilation(a, iterations=10)); o = []
    for i, sl in enumerate(nd.find_objects(lb)):
        m = (lb[sl] == i + 1) & a[sl]
        if m.sum() > 1500: o.append((sl[0].start, sl[0].stop, sl[1].start, sl[1].stop, m.sum()))
    o = sorted(sorted(o, key=lambda q: -q[4])[:5], key=lambda q: q[0] + q[1]); assert len(o) == 5, (k, len(o)); tr = sorted(o[:2], key=lambda q: q[2]); du = sorted(o[3:], key=lambda q: q[2]); g = o[2]
    if k in DOI: du = du[::-1]
    p = [im.crop((q[2] - 4, q[0] - 4, q[3] + 4, q[1] + 4)) for q in (*tr, *du, g)]; h = max(x.height for x in p[:4]); tl = 460 / h; p = [x.resize((int(x.width * tl * z), int(x.height * tl * z)), Image.LANCZOS) for x, z in zip(p, (1, 1, 1, 1, min(1.6, 250 / (p[4].width * tl))))]; W = 5 * 290
    R = Image.new('L', (W, 540), 255); d = ImageDraw.Draw(R)
    for i, (x, t) in enumerate(zip(p, ('ngoài', 'trong', 'gần', 'xa', 'nhai (phóng to)'))): c = 145 + i * 290; R.paste(x, (c - x.width // 2, 20 + (460 - x.height) // 2)); d.text((c, 512), t, fill=70, font=F, anchor='mm')
    R.save(f'{D}/out/ve/np{k}.png')
if __name__ == '__main__':
    for k in sys.argv[1:] or sorted(TEN): lam(k)
