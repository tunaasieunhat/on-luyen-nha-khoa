# Bộ sách "Đơn giản hóa ngành Răng - Hàm - Mặt" (truyện vui) – nhân vật vẽ SVG, do Claude tự thiết kế theo hình thái tế bào thật.
#   Nguyên bào men: hình trụ cao, nhân ở phía trên (xa men), chân nhọn là nhú Tomes, đội mũ bảo hộ.
#   Nguyên bào ngà: hình trụ, nhân ở phía dưới (phía tủy), "ăng-ten" trên đầu là đuôi nguyên bào ngà.
K = '#1f2a37'; SW = 3.4
def face(cx, cy, eyes='open', mouth='smile', s=1.0):
    e = []; dx = 15 * s
    for sg in (-1, 1):
        x = cx + sg * dx
        if eyes == 'open': e.append(f'<ellipse cx="{x}" cy="{cy}" rx="{4.4*s}" ry="{6*s}" fill="{K}"/><circle cx="{x+1.5*s}" cy="{cy-2*s}" r="{1.6*s}" fill="#fff"/>')
        elif eyes == 'big': e.append(f'<circle cx="{x}" cy="{cy}" r="{9.5*s}" fill="#fff" stroke="{K}" stroke-width="2.4"/><circle cx="{x}" cy="{cy}" r="{4*s}" fill="{K}"/>')
        elif eyes == 'happy': e.append(f'<path d="M{x-6*s} {cy+3*s} Q{x} {cy-7*s} {x+6*s} {cy+3*s}" fill="none" stroke="{K}" stroke-width="3.2" stroke-linecap="round"/>')
        elif eyes == 'sleep': e.append(f'<path d="M{x-6*s} {cy-1*s} Q{x} {cy+6*s} {x+6*s} {cy-1*s}" fill="none" stroke="{K}" stroke-width="3" stroke-linecap="round"/>')
        elif eyes == 'flat': e.append(f'<path d="M{x-7*s} {cy-4*s} H{x+7*s}" stroke="{K}" stroke-width="3" stroke-linecap="round"/><circle cx="{x}" cy="{cy+1*s}" r="{4*s}" fill="{K}"/>')
        e.append(f'<ellipse cx="{cx+sg*25*s}" cy="{cy+11*s}" rx="{6*s}" ry="{4*s}" fill="#f58ea0" opacity=".65"/>')
    y = cy + 14 * s
    m = {'smile': f'<path d="M{cx-9*s} {y-2} Q{cx} {y+9*s} {cx+9*s} {y-2}" fill="none" stroke="{K}" stroke-width="3" stroke-linecap="round"/>',
         'laugh': f'<path d="M{cx-11*s} {y-3} H{cx+11*s} Q{cx+9*s} {y+13*s} {cx} {y+13*s} Q{cx-9*s} {y+13*s} {cx-11*s} {y-3}Z" fill="#8c1d34" stroke="{K}" stroke-width="2.6" stroke-linejoin="round"/><path d="M{cx-6*s} {y+9*s} Q{cx} {y+4*s} {cx+6*s} {y+9*s}" fill="#f58ea0"/>',
         'o': f'<ellipse cx="{cx}" cy="{y+3}" rx="{5.5*s}" ry="{7*s}" fill="#8c1d34" stroke="{K}" stroke-width="2.4"/>',
         'sad': f'<path d="M{cx-9*s} {y+6*s} Q{cx} {y-5*s} {cx+9*s} {y+6*s}" fill="none" stroke="{K}" stroke-width="3" stroke-linecap="round"/>',
         'flat': f'<path d="M{cx-8*s} {y+2} H{cx+8*s}" stroke="{K}" stroke-width="3" stroke-linecap="round"/>'}[mouth]
    return ''.join(e) + m
def arm(x1, y1, cx, cy, x2, y2, col):
    return (f'<path d="M{x1} {y1} Q{cx} {cy} {x2} {y2}" fill="none" stroke="{K}" stroke-width="13" stroke-linecap="round"/><path d="M{x1} {y1} Q{cx} {cy} {x2} {y2}" fill="none" stroke="{col}" stroke-width="7" stroke-linecap="round"/>'
            f'<circle cx="{x2}" cy="{y2}" r="9" fill="#fff" stroke="{K}" stroke-width="3"/>')
def mu(cx, y, col='#ffc531'):
    return (f'<path d="M{cx-34} {y} Q{cx-34} {y-34} {cx} {y-34} Q{cx+34} {y-34} {cx+34} {y}Z" fill="{col}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
            f'<path d="M{cx-7} {y-33} V{y-4} M{cx+7} {y-33} V{y-4}" stroke="{K}" stroke-width="2.2"/><rect x="{cx-44}" y="{y-5}" width="88" height="10" rx="5" fill="{col}" stroke="{K}" stroke-width="{SW}"/>')
def men(cx, base, eyes='open', mouth='smile', tomes=False, arms='', hat=True, h=116):
    """base = mặt tiếp giáp phía dưới (màng đáy / mặt men)."""
    t = base - h; w = 39; col = '#cfeaf8'
    foot = (f'L{cx+w} {base-24} L{cx+15} {base-14} L{cx} {base} L{cx-20} {base-14} L{cx-w} {base-24}' if tomes else f'L{cx+w} {base-8} Q{cx+w} {base} {cx+w-10} {base} H{cx-w+10} Q{cx-w} {base} {cx-w} {base-8}')
    b = f'<path d="M{cx-w} {t+20} Q{cx-w} {t} {cx} {t} Q{cx+w} {t} {cx+w} {t+20} {foot} Z" fill="{col}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
    b += f'<ellipse cx="{cx}" cy="{t+30}" rx="20" ry="13" fill="#9a86cf" stroke="{K}" stroke-width="2"/><circle cx="{cx+5}" cy="{t+29}" r="4" fill="#5d4a94"/>'
    return arms + b + face(cx, t + 63, eyes, mouth) + (mu(cx, t + 12) if hat else '')
def nga(cx, top, tail=0, eyes='open', mouth='smile', arms='', h=104):
    """top = mặt trên thân tế bào; tail = chiều dài đuôi bào tương đi lên trong ống ngà."""
    w = 38; col = '#ffd98c'; b = ''
    if tail:
        d = f'M{cx} {top+8} C{cx-9} {top-tail*.35} {cx+9} {top-tail*.65} {cx} {top-tail}'
        b += f'<path d="{d}" fill="none" stroke="{K}" stroke-width="15" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{col}" stroke-width="8.5" stroke-linecap="round"/>'
    b += f'<path d="M{cx-w} {top+16} Q{cx-w} {top} {cx-14} {top} H{cx+14} Q{cx+w} {top} {cx+w} {top+16} V{top+h-26} Q{cx+w} {top+h} {cx} {top+h} Q{cx-w} {top+h} {cx-w} {top+h-26}Z" fill="{col}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
    b += f'<ellipse cx="{cx}" cy="{top+h-21}" rx="19" ry="12" fill="#e58a4e" stroke="{K}" stroke-width="2"/><circle cx="{cx+4}" cy="{top+h-22}" r="4" fill="#9c4a1a"/>'
    return arms + b + face(cx, top + 34, eyes, mouth)
def nhurang(cx, cy, eyes='sleep', mouth='o'):
    """Tế bào nhú răng chưa biệt hóa: hình sao, nhánh ngắn."""
    import math
    p = []
    for i in range(12):
        a = math.pi * 2 * i / 12 - math.pi / 2; r = 58 if i % 2 == 0 else 41
        p.append((cx + r * math.cos(a) * 1.12, cy + r * math.sin(a) * .92))
    d = f'M{(p[0][0]+p[-1][0])/2} {(p[0][1]+p[-1][1])/2} ' + ' '.join(f'Q{p[i][0]} {p[i][1]} {(p[i][0]+p[(i+1)%12][0])/2} {(p[i][1]+p[(i+1)%12][1])/2}' for i in range(12)) + 'Z'
    return f'<path d="{d}" fill="#fbe6c3" stroke="{K}" stroke-width="{SW}"/><ellipse cx="{cx}" cy="{cy+27}" rx="14" ry="8" fill="#e9ae7c" stroke="{K}" stroke-width="1.8"/>' + face(cx, cy - 8, eyes, mouth, .92)
