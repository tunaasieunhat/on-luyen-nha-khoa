# Đổi tên mức câu hỏi theo form chuẩn: Dễ -> Hiểu, Nâng cao -> Vận dụng cao; đề thi chia 50/30/20.
#   python3 -I patchlv.py <html>…
import sys
REP = [
    ("<b>60% Dễ</b>, <b>30% Vận dụng</b>, <b>10% Nâng cao</b>", "<b>50% Hiểu</b>, <b>30% Vận dụng</b>, <b>20% Vận dụng cao</b>"),
    ("// Câu có sẵn từ trước là mức Dễ;", "// Câu không có level là mức Hiểu;"),
    ("(Vận dụng) hoặc 'nc' (Nâng cao)", "(Vận dụng) hoặc 'nc' (Vận dụng cao)"),
    ("const LEVELS = [['de', 'Dễ'], ['vd', 'Vận dụng'], ['nc', 'Nâng cao']];", "const LEVELS = [['de', 'Hiểu'], ['vd', 'Vận dụng'], ['nc', 'Vận dụng cao']];"),
    ("const LV_NAME = { de: 'Dễ', vd: 'Vận dụng', nc: 'Nâng cao',", "const LV_NAME = { de: 'Hiểu', vd: 'Vận dụng', nc: 'Vận dụng cao',"),
    ("// Đề luôn gồm 60% câu Dễ, 30% Vận dụng, 10% Nâng cao;", "// Đề luôn gồm 50% câu Hiểu, 30% Vận dụng, 20% Vận dụng cao;"),
    ("const de = Math.round(n * .6), vd = Math.round(n * .3);", "const de = Math.round(n * .5), vd = Math.round(n * .3);"),
    ('<span class="lv-tag lv-de">Dễ</span>', '<span class="lv-tag lv-de">Hiểu</span>'),
    ('<span class="lv-tag lv-nc">Nâng cao</span>', '<span class="lv-tag lv-nc">Vận dụng cao</span>'),
    ("${av.de} câu Dễ, ${av.vd} câu Vận dụng, ${av.nc} câu Nâng cao", "${av.de} câu Hiểu, ${av.vd} câu Vận dụng, ${av.nc} câu Vận dụng cao"),
    ("` · Dễ ${h.lv.de[0]}", "` · Hiểu ${h.lv.de[0]}"),
    ("câu Vận dụng · Nâng cao</span>", "câu Vận dụng · Vận dụng cao</span>"),
    ("Ôn thêm vài câu Nâng cao là hoàn hảo.", "Ôn thêm vài câu Vận dụng cao là hoàn hảo."),
    ("Vận dụng / Nâng cao", "Vận dụng / Vận dụng cao"),
    ("câu Vận dụng, Nâng cao ở bản sau", "câu Vận dụng, Vận dụng cao ở bản sau"),
]
for f in sys.argv[1:]:
    s = open(f, encoding='utf8').read(); n = 0
    for a, b in REP:
        c = s.count(a)
        if c: s = s.replace(a, b); n += c
        elif b not in s: print('  không thấy:', a[:60], '|', f)
    open(f, 'w', encoding='utf8').write(s); print(f, n, 'chỗ')
