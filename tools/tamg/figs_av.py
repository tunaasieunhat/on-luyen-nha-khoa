# Vẽ chân dung nhân vật (SVG) cho hội thoại: fig/av-*.svg
import os
D = os.path.dirname(os.path.abspath(__file__))
def face(bg, skin, shirt, hair_back, hair_front, extra='', eyes='#2B2B2B', blush='#F4A3A3'):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><circle cx="32" cy="32" r="32" fill="{bg}"/>
{hair_back}<path d="M14 64c1-11 8-17 18-17s17 6 18 17z" fill="{shirt}"/><rect x="27" y="40" width="10" height="9" rx="3" fill="{skin}"/>
<ellipse cx="32" cy="30" rx="13" ry="14.5" fill="{skin}"/>{hair_front}
<ellipse cx="26.5" cy="31" rx="1.8" ry="2.2" fill="{eyes}"/><ellipse cx="37.5" cy="31" rx="1.8" ry="2.2" fill="{eyes}"/>
<circle cx="23.5" cy="36" r="2.3" fill="{blush}" opacity=".55"/><circle cx="40.5" cy="36" r="2.3" fill="{blush}" opacity=".55"/>
<path d="M28.5 37.5q3.5 3 7 0" fill="none" stroke="#7A3B2E" stroke-width="1.6" stroke-linecap="round"/>{extra}</svg>'''
AV = {
 # Minh: tóc đen ngắn dựng, áo xanh dương, kính
 'minh': face('#DDE8F8', '#F1C9A5', '#2F63B8', '',
   '<path d="M18.5 27c-1-10 6-16 14-16 9 0 15 6 13 16-2-4-5-7-9-7-1 2-4 3-7 2-3 1-7 2-11 5z" fill="#1E1E24"/>',
   '<g fill="none" stroke="#2B2B2B" stroke-width="1.4"><circle cx="26.5" cy="31" r="4.3"/><circle cx="37.5" cy="31" r="4.3"/><path d="M30.8 31h2.4"/></g>'),
 # Emma: tóc vàng dài, áo cam, tàn nhang
 'emma': face('#FCE9D8', '#F7D6BF', '#E57A3C',
   '<path d="M15 34c-2-15 6-24 17-24s19 9 17 24c0 9-2 15-5 17H20c-3-2-5-8-5-17z" fill="#E8B84A"/>',
   '<path d="M18.5 29c0-10 6-16 13.5-16S45.5 19 45.5 29c-4-1-10-5-12-10-3 5-9 9-15 10z" fill="#F0C45A"/>',
   '<g fill="#C98B5E" opacity=".7"><circle cx="24" cy="34" r=".7"/><circle cx="26" cy="35" r=".7"/><circle cx="40" cy="34" r=".7"/><circle cx="38" cy="35" r=".7"/></g>', eyes='#2D5C8A'),
 # Linh: tóc đen dài buộc đuôi, áo hồng, kẹp tóc
 'linh': face('#FBE1EA', '#F1C9A5', '#D9537A',
   '<path d="M44 20c8 3 9 16 4 24-1-7-3-12-6-15z" fill="#22222A"/>',
   '<path d="M18.5 30c-1-11 5-18 13.5-18S46 19 45.5 30c-3-6-8-9-13.5-10-1 4-6 8-13.5 10z" fill="#22222A"/>',
   '<path d="M38 15l5-2 1 3-5 2z" fill="#F7C948"/>'),
 # Jack: tóc nâu, râu nhẹ, áo xanh lá, mũ lưỡi trai
 'jack': face('#E2F1E0', '#E9BB93', '#3E8E5A', '',
   '<path d="M17 26c0-9 7-15 15-15s15 6 15 15z" fill="#3C6E9E"/><path d="M42 25h12c0 3-4 4-12 4z" fill="#2E5980"/><path d="M19 27c2 1 4 1 6 0" stroke="#7A4E2A" stroke-width="2"/><path d="M20 36c1 8 6 11 12 11s11-3 12-11c-3 2-6 2-8 1-2 3-6 3-8 0-2 1-5 1-8-1z" fill="#9A6A40" opacity=".5"/>'),
 # người khác (nhân viên, khách…): dáng trung tính
 'x': face('#ECECEC', '#EBC7A6', '#7B8794', '',
   '<path d="M19 28c-1-9 5-15 13-15s14 6 13 15c-3-4-7-6-13-6s-10 2-13 6z" fill="#5B4636"/>'),
}
for k, v in AV.items():
    open(f'{D}/fig/av-{k}.svg', 'w').write(v)
print('ok', list(AV))
