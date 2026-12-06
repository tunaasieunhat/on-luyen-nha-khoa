# Thêm "bé răng" (mascot dễ thương như bìa Mắt) vào bìa các giáo trình chưa có.
# python3 -I mascot.py  -> sửa thẳng file nguồn bìa (khối <!-- @@MASCOT --> ... <!-- /@@MASCOT -->, chạy lại được)
# Sau đó: daitu/cover.py + cover-shot.js (bhm2, tmh, ckh), shot.js từng thư mục (nhi-th, gpr, shm, tmh-th, dl-th).
import os, re
R = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/..')
INK = '#1E2A30'

# Bé răng vẽ lại theo đúng bé răng bìa Mắt (đo từ art-mat-gt.png): thân cao, 2 chân thon, kính tròn tròng trắng xanh,
# con ngươi chấm đen ở giữa, má hồng tròn dưới kính, mũi tam giác nhỏ dưới cầu kính, vệt sáng xanh trên đỉnh.
# Hệ toạ độ: rộng 122, cao 130, tâm x = 60, mắt ở y = 50.
TOOTH = ('M2 40C0 14 12 2 28 2c12 0 18 6 30 6S80 0 94 0c18 0 28 16 26 40-2 22-10 36-12 58-2 18-6 32-16 32s-14-18-20-34'
         'c-4-10-8-19-12-19s-8 9-12 19c-6 16-10 34-20 34S14 116 12 98C10 76 4 62 2 40Z')


def face(eyes='glasses'):
    # eyes: glasses (kính, cười mở miệng) | happy (mắt híp cười) | kawaii (mắt đen long lanh, miệng ω) | wink (kính, nháy mắt)
    #       dots (dùng với kính bảo hộ)
    blush = '<ellipse cx="25" cy="70" rx="8" ry="6" fill="#F4A3AC" stroke="none"/><ellipse cx="95" cy="70" rx="8" ry="6" fill="#F4A3AC" stroke="none"/>'
    smile = ('<g transform="translate(0 -4)"><path d="M51 66h18c0 8-4 12-9 12s-9-4-9-12Z" fill="#7E2F3A" stroke-width="2.6"/>'
             '<path d="M55 74c2-3 8-3 10 0-2 3-8 3-10 0Z" fill="#F08A8A" stroke="none"/></g>')
    def pupil(x, y=51, r=6.4):
        return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{INK}" stroke="none"/>'
                f'<circle cx="{x+2.2}" cy="{y-2.4}" r="{r*.36:.1f}" fill="#fff" stroke="none"/>')
    glasses = ('<g stroke-width="3.2"><path d="M25 42L7 40M96 42l18-2" fill="none"/>'
               '<circle cx="42" cy="50" r="16" fill="#EAF6F8"/><circle cx="78" cy="50" r="16" fill="#EAF6F8"/></g>')
    s = blush
    if eyes == 'glasses':
        s += glasses + pupil(42) + pupil(78) + smile
    elif eyes == 'wink':
        s += glasses + pupil(42) + '<path d="M71 52q7-8 14 0" fill="none" stroke-width="3.2"/>' + smile
    elif eyes == 'happy':
        s += '<path d="M33 54q9-12 18 0M69 54q9-12 18 0" fill="none" stroke-width="3.6"/>' + smile
    elif eyes == 'kawaii':
        for x in (40, 80):
            s += (f'<ellipse cx="{x}" cy="52" rx="7.5" ry="9" fill="{INK}" stroke="none"/>'
                  f'<circle cx="{x+2.6}" cy="48" r="3" fill="#fff" stroke="none"/><circle cx="{x-2.6}" cy="56.5" r="1.5" fill="#fff" stroke="none"/>')
        s += '<path d="M50 63q5 6 10 0q5 6 10 0" fill="none" stroke-width="3"/>'
    else:
        s += pupil(42) + pupil(78) + smile
    return s


PROPS = {
    # kính tròn như bìa Mắt
    'glasses': '',
    # gương trán (đèn Clar) của bác sĩ TMH
    'mirror': '<path d="M14 34C26 14 94 14 106 34" fill="none" stroke-width="7"/><path d="M14 34C26 14 94 14 106 34" fill="none" stroke="#5A6B7A" stroke-width="3"/>'
              '<circle cx="60" cy="14" r="15" fill="#fff" stroke-width="3"/><circle cx="60" cy="14" r="8.5" fill="#FFE7A3" stroke-width="2"/><circle cx="60" cy="14" r="3" fill="#fff" stroke-width="1.6"/>',
    # ống nghe đeo cổ
    'steth': '<path d="M26 84c-2 18 12 28 34 28s36-10 34-28" fill="none" stroke-width="6"/><path d="M26 84c-2 18 12 28 34 28s36-10 34-28" fill="none" stroke="#2F6FB0" stroke-width="2.8"/>'
             '<path d="M60 112v6" stroke-width="3"/><circle cx="60" cy="124" r="8" fill="#C9D3DD" stroke-width="3"/><circle cx="60" cy="124" r="3.6" fill="#fff" stroke-width="1.6"/>',
    # mũ tốt nghiệp
    'cap': '<path d="M60 -12L110 6 60 24 10 6Z" fill="#2C3E50" stroke-width="3"/><path d="M32 14v12c12 9 44 9 56 0V14" fill="#2C3E50" stroke-width="3"/>'
           '<path d="M100 10v20" stroke-width="2.4"/><circle cx="100" cy="33" r="4.6" fill="#FFD66B" stroke-width="2"/>',
    # kính bảo hộ phòng thí nghiệm
    'goggles': '<path d="M18 42c0-7 5-10 12-10h60c7 0 12 3 12 10v12c0 7-5 10-12 10H70c-4 0-6-6-10-6s-6 6-10 6H30c-7 0-12-3-12-10Z" fill="#BFE6F2" fill-opacity=".55" stroke-width="3.2"/>'
               '<path d="M18 46H6M102 46h12" stroke-width="3.6"/><path d="M26 40l7-4M74 40l7-4" stroke="#fff" stroke-width="3"/>',
    # nơ + chỏm tóc (bé răng sữa cho Nhi)
    'bow': '<path d="M60 7c-4-12 3-18 10-13" fill="none" stroke-width="3"/>'
           '<g transform="translate(92 16) rotate(18)"><path d="M0 0L-16-10v20Z" fill="#F7A9B8" stroke-width="2.6"/><path d="M0 0L16-10v20Z" fill="#F7A9B8" stroke-width="2.6"/><circle r="4.6" fill="#E8738A" stroke-width="2"/></g>',
    # băng cá nhân trên trán
    'bandaid': '<g transform="translate(100 20) rotate(-30)"><rect x="-14" y="-6" width="28" height="12" rx="6" fill="#F3D3B0" stroke-width="2.4"/>'
               '<rect x="-5" y="-6" width="10" height="12" fill="#E6BB8E" stroke-width="1.8"/></g>',
    # tay vẫy
    'wave': '<path d="M102 76c10-6 14-16 12-26" fill="none" stroke-width="3.2"/><circle cx="114" cy="46" r="6" fill="#fff" stroke-width="3"/>'
            '<path d="M123 34q5 4 4 10M129 27q8 7 6 18" fill="none" stroke="#7BC4B8" stroke-width="2.8"/>',
}

# vẽ trước thân răng (sau lưng) hay sau (đè lên mặt)
BACK = set()


def tooth(x, y, s, props=(), eyes='glasses', fill='#fff'):
    if 'goggles' in props: eyes = 'dots'
    front = ''.join(PROPS[p] for p in props)
    return (f'<!-- @@MASCOT -->\n<g transform="translate({x} {y}) scale({s})" stroke="{INK}" stroke-width="3.4" stroke-linejoin="round" stroke-linecap="round">'
            f'<ellipse cx="60" cy="132" rx="48" ry="6" fill="{INK}" opacity=".10" stroke="none"/>'
            f'<path d="{TOOTH}" fill="{fill}"/>'
            '<path d="M25 30q8-16 28-17" fill="none" stroke="#9FD0E6" stroke-width="4.2"/>'
            f'{face(eyes)}{front}</g>\n<!-- /@@MASCOT -->\n')


def put(path, m, subs=()):
    h = open(path, encoding='utf8').read()
    h = re.sub(r'<!-- @@MASCOT -->.*?<!-- /@@MASCOT -->\n', '', h, flags=re.S)
    for a, b in subs:
        if a in h: h = h.replace(a, b, 1)
        elif b not in h: raise SystemExit(f'{path}: không thấy {a[:60]}')
    ms = list(re.finditer(r'</g>\s*</svg></div>', h))
    assert ms, path
    i = ms[-1].start()
    h = h[:i] + m + h[i:]
    open(path, 'w', encoding='utf8').write(h)
    print('ok', os.path.relpath(path, R))


if __name__ == '__main__':
    import json
    for k, v in json.load(open(os.path.dirname(os.path.abspath(__file__)) + '/plan.json', encoding='utf8')).items():
        put(R + '/' + v['file'], tooth(*v['at'], props=v.get('props', ()), eyes=v.get('eyes', 'glasses')), [tuple(x) for x in v.get('subs', [])])
