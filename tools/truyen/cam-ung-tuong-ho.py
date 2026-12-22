# Trang mẫu: khái niệm "Cảm ứng tương hỗ" (Mô Phôi Răng Miệng – Bài 1, 2, 4).  python3 -I cam-ung-tuong-ho.py -> out/*.html, .png, .pdf
import os, sys, subprocess
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from nhanvat import *
os.makedirs(D + '/out', exist_ok=True)
F = os.path.abspath(D + '/../gpr'); PW, PH = 561, 386
TOP, BOT = '#e4f3fb', '#fdeedd'
def nen(y, top=TOP, bot=BOT):
    g = f'<rect width="{PW}" height="{y}" fill="{top}"/><rect y="{y}" width="{PW}" height="{PH-y}" fill="{bot}"/>'
    for x in range(22, PW, 48): g += f'<rect x="{x-20}" y="{y-86}" width="40" height="84" rx="9" fill="#d3eaf6" stroke="#b9dbec" stroke-width="2"/><ellipse cx="{x}" cy="{y-64}" rx="9" ry="6" fill="#c2cfe8"/>'
    for i, x in enumerate(range(18, PW, 62)):
        yy = y + 48 + (i % 3) * 32
        if yy < PH - 6: g += f'<circle cx="{x}" cy="{yy}" r="15" fill="#fbe0c0" stroke="#f3cfa5" stroke-width="2"/><circle cx="{x}" cy="{yy}" r="5" fill="#f0bd8c"/>'
    return g
mang = lambda y: f'<path d="M0 {y} H{PW}" stroke="#7a3e6e" stroke-width="5" stroke-dasharray="14 7"/>'
def lop(y, h, col, line, tua=False):
    g = f'<rect y="{y}" width="{PW}" height="{h}" fill="{col}"/><path d="M0 {y} H{PW} M0 {y+h} H{PW}" stroke="{line}" stroke-width="3"/>'
    if tua: g += ''.join(f'<path d="M{x} {y+4} V{y+h-4}" stroke="{line}" stroke-width="1.6" opacity=".55"/>' for x in range(12, PW, 17))
    return g
def nhan(x, y, t, anchor='start', col='#5b2c52'):
    return f'<text x="{x}" y="{y}" font-family="BV" font-weight="700" font-size="14.5" fill="{col}" text-anchor="{anchor}" stroke="#fff" stroke-width="4" paint-order="stroke">{t}</text>'
thu = lambda x, y, r, t: f'<g transform="translate({x} {y}) rotate({r})"><rect x="-29" y="-19" width="58" height="38" rx="4" fill="#fff" stroke="{K}" stroke-width="3"/><path d="M-28 -17 L0 4 L28 -17" fill="none" stroke="{K}" stroke-width="2.4"/><text y="15" text-anchor="middle" font-family="BV" font-weight="800" font-size="12" fill="#c0392b">{t}</text></g>'
def bong(x, y, w, t, tx, ty, side='bottom', kieu=''):
    """bóng thoại: ô (x,y,w), đuôi chỉ về (tx,ty) theo toạ độ khung."""
    return dict(x=x, y=y, w=w, t=t, tx=tx, ty=ty, side=side, kieu=kieu)
P = []
A, B = '#cfeaf8', '#ffd98c'
MX, NX = 92, 455   # vị trí Men, Ngà
# 1
P.append(('Giai đoạn chuông. <b>Biểu mô men lớp trong</b> và <b>nhú răng</b> chỉ cách nhau một lớp <b>màng đáy</b>.',
  nen(234) + mang(234) + nhan(552, 228, 'màng đáy', 'end') + men(MX, 232, 'happy', 'laugh', arms=arm(58, 184, 28, 176, 24, 146, A) + arm(126, 190, 150, 196, 154, 214, A))
  + nhurang(NX, 308) + '<text x="522" y="274" font-family="Baloo" font-weight="800" font-size="22" fill="#5b6b7b">z Z</text>' + nhan(NX, 379, 'tế bào nhú răng', 'middle'),
  [bong(196, 76, 290, 'Men cứng nhất cơ thể. Để tôi làm trước cho!', 136, 172, 'left'), bong(60, 270, 290, 'Khò… tôi còn <b>chưa biệt hóa</b> mà…', 402, 304, 'right')]))
# 2
P.append(('Biểu mô men lớp trong gửi <b>tín hiệu cảm ứng</b>. Tế bào ngoại vi nhú răng biệt hóa.',
  nen(234) + mang(234) + men(MX, 232, 'open', 'smile', arms=arm(126, 192, 160, 206, 188, 190, A) + arm(58, 186, 34, 194, 28, 214, A))
  + thu(236, 196, -14, 'BMP') + thu(318, 226, 10, 'FGF') + '<path d="M204 166 Q300 146 384 226" fill="none" stroke="#c0392b" stroke-width="3" stroke-dasharray="7 7"/><path d="M376 212 L388 230 L368 228Z" fill="#c0392b"/>'
  + ''.join(f'<path d="M{x} {y} l6 -13 l6 13 l13 6 l-13 6 l-6 13 l-6 -13 l-13 -6Z" fill="#ffc531" stroke="{K}" stroke-width="2"/>' for x, y in ((394, 262), (512, 262), (504, 342)))
  + nga(NX, 254, 0, 'big', 'laugh', arms=arm(420, 316, 398, 322, 392, 344, B) + arm(490, 304, 518, 304, 522, 322, B)) + nhan(NX, 379, 'nguyên bào ngà', 'middle'),
  [bong(250, 72, 280, 'Có tín hiệu. Dậy biệt hóa đi!', 136, 170, 'left'), bong(20, 270, 300, 'Từ nay gọi tôi là <b>nguyên bào ngà</b>!', 416, 294, 'right')]))
# 3
P.append(('Nguyên bào ngà chế tiết <b>tiền ngà</b>, vừa làm vừa lùi về phía tủy và để lại <b>đuôi bào tương</b>.',
  nen(208) + lop(208, 42, '#ffe9a8', '#c99a2e') + nhan(12, 235, 'tiền ngà', col='#8a6412') + men(MX, 206, 'flat', 'flat', arms=arm(58, 158, 34, 176, 62, 186, A) + arm(126, 158, 150, 176, 120, 186, A))
  + nga(NX, 264, 42, 'open', 'smile', arms=arm(420, 326, 396, 326, 388, 288, B) + arm(490, 318, 514, 324, 516, 346, B))
  + f'<path d="M388 280 L370 256 L406 258Z" fill="#d7dde3" stroke="{K}" stroke-width="3" stroke-linejoin="round"/>' + nhan(438, 235, 'đuôi bào tương', 'end', '#8a6412'),
  [bong(200, 100, 240, 'Tới lượt tôi chưa?', 136, 146, 'left'), bong(24, 284, 290, 'Chưa. Chưa có ngà thì chưa có men.', 416, 304, 'right')]))
# 4
P.append(('Lớp ngà đầu tiên là <b>tín hiệu đáp lại</b>. Tiền nguyên bào men biệt hóa và chế tiết <b>khuôn men</b>.',
  nen(206) + lop(206, 24, '#ffffff', '#8fb7cc', True) + lop(230, 38, '#ffe08a', '#c99a2e') + nhan(12, 224, 'men', col='#2f6d8c') + nhan(12, 255, 'ngà', col='#8a6412')
  + men(100, 208, 'happy', 'laugh', True, arms=arm(66, 152, 34, 146, 30, 116, A) + arm(134, 160, 158, 160, 162, 182, A)) + nhan(180, 200, 'nguyên bào men')
  + nga(NX, 276, 36, 'happy', 'smile', arms=arm(420, 336, 396, 342, 392, 364, B) + arm(490, 330, 516, 326, 520, 304, B)),
  [bong(224, 84, 290, 'Có ngà rồi! Giờ tôi mới chế tiết được.', 144, 142, 'left'), bong(60, 296, 290, 'Đó, <b>ngà trước, men sau</b>.', 416, 318, 'right')]))
# 5
vali = f'<rect x="8" y="164" width="46" height="34" rx="6" fill="#c97b4a" stroke="{K}" stroke-width="3"/><path d="M8 179 H54" stroke="{K}" stroke-width="2"/>'
P.append(('Men đã khoáng hóa khoảng <b>96%</b>. Nguyên bào men hoàn thành chức năng và <b>mất đi khi răng mọc</b>.',
  nen(206) + lop(206, 38, '#ffffff', '#8fb7cc', True) + lop(244, 34, '#ffe08a', '#c99a2e') + nhan(12, 230, 'men', col='#2f6d8c') + nhan(12, 267, 'ngà', col='#8a6412')
  + vali + men(100, 204, 'happy', 'smile', arms=arm(66, 152, 44, 148, 31, 160, A) + arm(134, 160, 160, 168, 166, 186, A))
  + nga(NX, 280, 28, 'big', 'o', arms=arm(420, 338, 394, 326, 392, 300, B) + arm(490, 338, 514, 326, 518, 300, B)),
  [bong(236, 96, 300, 'Xong việc! Tôi nghỉ hưu đây.', 144, 142, 'left'), bong(40, 304, 300, 'Khoan! Lỡ men sứt thì sao?', 416, 322, 'right')]))
# 6
bien = (f'<rect x="272" y="136" width="10" height="72" fill="#a9713f" stroke="{K}" stroke-width="3"/><rect x="96" y="70" width="362" height="80" rx="8" fill="#fff6dc" stroke="{K}" stroke-width="3.6"/>'
  f'<text x="277" y="102" text-anchor="middle" font-family="Baloo" font-weight="800" font-size="22" fill="{K}">NGUYÊN BÀO MEN ĐÃ NGHỈ HƯU</text><text x="277" y="134" text-anchor="middle" font-family="Baloo" font-weight="800" font-size="24" fill="#c0392b">Cần trám, mời gặp nha sĩ</text>')
P.append(('Răng đã mọc. Một mảnh men bị sứt và <b>không tự tái tạo</b>.',
  f'<rect width="{PW}" height="{PH}" fill="#f9d9d6"/><rect y="278" width="{PW}" height="{PH-278}" fill="{BOT}"/>' + lop(206, 38, '#ffffff', '#8fb7cc', True) + lop(244, 34, '#ffe08a', '#c99a2e')
  + f'<path d="M96 203 L110 226 L128 218 L144 238 L164 203Z" fill="#f9d9d6"/><path d="M96 206 L110 226 L128 218 L144 238 L164 206" fill="none" stroke="{K}" stroke-width="3" stroke-linejoin="round"/>'
  + nhan(12, 230, 'men', col='#2f6d8c') + nhan(12, 267, 'ngà', col='#8a6412') + bien
  + nga(NX, 280, 28, 'open', 'sad', arms=arm(420, 338, 398, 342, 392, 364, B) + arm(490, 338, 514, 342, 518, 364, B)) + f'<path d="M506 290 q10 14 0 19 q-10 -5 0 -19Z" fill="#7cc3ea" stroke="{K}" stroke-width="2"/>',
  [bong(28, 292, 330, 'Còn tôi ở lại, tạo thêm <b>ngà</b> khi tủy còn sống.', 416, 322, 'right')]))
def khung(i, cap, art, bs):
    bh = ''
    for b in bs:
        bh += f'<div class="b" data-tx="{b["tx"]}" data-ty="{b["ty"]}" data-s="{b["side"]}" style="left:{b["x"]}px;top:{b["y"]}px;max-width:{b["w"]}px">{b["t"]}</div>'
    return f'<section class="k"><svg width="{PW}" height="{PH}" viewBox="0 0 {PW} {PH}">{art}</svg><svg class="tl" width="{PW}" height="{PH}" viewBox="0 0 {PW} {PH}"></svg><p class="cap"><i>{i}</i><span>{cap}</span></p>{bh}</section>'
H = f'''<!doctype html><html lang="vi"><head><meta charset="utf-8"><title>Ai làm trước?</title><style>
@font-face{{font-family:Baloo;src:url("file://{F}/baloo2.ttf");font-weight:400 800}}
@font-face{{font-family:BV;src:url("file://{F}/BeVietnamPro-Medium.ttf");font-weight:500}}@font-face{{font-family:BV;src:url("file://{F}/BeVietnamPro-Bold.ttf");font-weight:700}}@font-face{{font-family:BV;src:url("file://{F}/BeVietnamPro-ExtraBold.ttf");font-weight:800}}
@page{{size:1240px 1754px;margin:0}}*{{box-sizing:border-box}}body{{margin:0;width:1240px;height:1754px;background:#fffdf7;color:{K};font:500 18px/1.4 BV;-webkit-print-color-adjust:exact;position:relative;overflow:hidden}}
header{{position:absolute;left:50px;right:50px;top:34px;display:flex;justify-content:space-between;align-items:flex-end}}h1{{font:800 58px/1 Baloo;margin:0;color:#7a3e6e}}header p{{margin:0;text-align:right;font-weight:700;font-size:17px;color:#5b6b7b}}
main{{position:absolute;left:50px;top:114px;display:grid;grid-template-columns:{PW}px {PW}px;gap:18px}}
.k{{position:relative;width:{PW}px;height:{PH}px;overflow:hidden;border-radius:10px;box-shadow:0 0 0 4px {K}}}.k svg{{position:absolute;inset:0;display:block}}
.cap{{position:absolute;left:0;right:0;top:0;margin:0;background:#fff2b8;border-bottom:3px solid {K};padding:6px 12px 7px 10px;font-size:15.5px;line-height:1.3;display:flex;gap:10px;align-items:center;min-height:54px}}.cap i{{flex:none;font:800 22px/30px Baloo;width:30px;height:30px;text-align:center;border-radius:50%;background:{K};color:#fff}}
.b{{position:absolute;background:#fff;border:3px solid {K};border-radius:22px;padding:5px 16px 6px;font:700 21px/1.22 Baloo;text-align:center;width:max-content;text-wrap:balance}}.b b{{color:#b03060}}
.ng{{position:absolute;left:50px;right:50px;top:1332px;bottom:58px;border:4px solid {K};border-radius:14px;background:#fff;padding:16px 28px}}
.ng h2{{font:800 31px/1.1 Baloo;margin:0 0 8px;color:#7a3e6e}}.ng h2 small{{font:700 18px BV;color:#5b6b7b}}.ng p{{margin:0 0 12px;font-size:19.5px;line-height:1.42}}
.bc{{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-bottom:14px}}.bc div{{background:#f4eef3;border-radius:10px;padding:11px 14px;font-size:17px;line-height:1.38}}.bc b.n{{font:800 20px Baloo;color:#7a3e6e;display:block;margin-bottom:2px}}
.hq{{background:#fff2b8;border-radius:10px;padding:11px 16px;font-size:18px;line-height:1.42}}footer{{position:absolute;left:50px;right:50px;bottom:22px;font-size:13.5px;color:#5b6b7b;display:flex;justify-content:space-between}}
</style></head><body><header><h1>Ai làm trước?</h1><p>Đơn giản hóa ngành Răng - Hàm - Mặt<br>Mô phôi răng miệng</p></header>
<main>{''.join(khung(i + 1, *p) for i, p in enumerate(P))}</main>
<section class="ng"><h2>Cảm ứng tương hỗ <small>(reciprocal induction)</small></h2>
<p><b>Định nghĩa:</b> là hiện tượng biểu mô và ngoại trung mô lần lượt truyền tín hiệu cho nhau, nhờ đó tế bào của mỗi bên biệt hóa.</p>
<div class="bc"><div><b class="n">1. Tín hiệu đi</b>Biểu mô men lớp trong cảm ứng tế bào ngoại vi nhú răng biệt hóa thành <b>nguyên bào ngà</b>.</div><div><b class="n">2. Tạo ngà</b>Nguyên bào ngà chế tiết <b>tiền ngà</b>. Tiền ngà khoáng hóa thành ngà.</div><div><b class="n">3. Tín hiệu về</b>Lớp ngà đầu tiên cảm ứng tiền nguyên bào men biệt hóa thành <b>nguyên bào men</b>, bắt đầu tạo men.</div></div>
<div class="hq"><b>Hệ quả:</b> ngà tạo trước, men tạo sau. Men không tự tái tạo vì nguyên bào men không còn khi răng đã mọc. Nguyên bào ngà vẫn tồn tại khi tủy còn sống, nên răng tạo thêm được ngà thứ phát và ngà thứ ba.</div></section>
<footer><span>Nguồn: Bài giảng Mô phôi răng miệng; Ten Cate’s Oral Histology, 9th ed. (2018)</span><span>Trang mẫu</span></footer>
<script>
document.fonts.ready.then(()=>{{document.querySelectorAll('.b').forEach(b=>{{const k=b.parentNode,s=k.querySelector('.tl'),x=b.offsetLeft,y=b.offsetTop,w=b.offsetWidth,h=b.offsetHeight,tx=+b.dataset.tx,ty=+b.dataset.ty;
const L=b.dataset.s==='left',bx=L?x+4:x+w-4,cy=Math.max(y+16,Math.min(y+h-16,ty)),p=`M${{bx}} ${{cy-10}} L${{tx}} ${{ty}} L${{bx}} ${{cy+10}}`;
s.innerHTML+=`<path d="${{p}}Z" fill="#fff" stroke="{K}" stroke-width="3" stroke-linejoin="round"/>`;b.insertAdjacentHTML('afterend',`<svg width="{PW}" height="{PH}" style="pointer-events:none"><path d="M${{L?bx-2.6:bx+2.6}} ${{cy-8.2}} V${{cy+8.2}}" stroke="#fff" stroke-width="5"/></svg>`)}});document.body.dataset.ok=1}});
</script></body></html>'''
open(D + '/out/cam-ung-tuong-ho.html', 'w', encoding='utf8').write(H)
JS = '''const{chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1240,height:1754}});await p.goto('file://'+process.argv[2]+'.html');await p.waitForSelector('body[data-ok]');
console.log(await p.evaluate(()=>{const n=document.querySelector('.ng');const r=[...document.querySelectorAll('.b')].map(b=>[b.offsetLeft+b.offsetWidth,b.offsetTop+b.offsetHeight]).filter(a=>a[0]>558||a[1]>384);return 'ô kiến thức tràn: '+(n.scrollHeight>n.clientHeight)+' | bóng tràn: '+JSON.stringify(r)}));
await p.screenshot({path:process.argv[2]+'.png'});await p.pdf({path:process.argv[2]+'.pdf',width:'1240px',height:'1754px',printBackground:true});await b.close()})()'''
open('/home/claude/work261/truyen.js', 'w').write(JS)
subprocess.run(['node', '/home/claude/work261/truyen.js', D + '/out/cam-ung-tuong-ho'], check=True, cwd='/home/claude/work261')
