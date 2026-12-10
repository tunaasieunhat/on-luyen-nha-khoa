# Hình kỹ năng Excel 2010
from ui import *


def fa_dlg(fn, args, result, desc='', hl_start=1):
    """hộp thoại Function Arguments; args = [(tên, giá trị, kết quả xem trước)]"""
    rows = ''
    for k, (n, v, r) in enumerate(args):
        rows += row(lab(n, 110), tx(v, 230, hl_start + k if hl_start else None), f'<span style="font-size:11px;color:#333">= {E(r)}</span>')
    b = (fs(fn, rows) + f'<div style="font-size:11px;color:#333;margin:6px 2px;min-height:30px">{desc}</div>' +
         row(lab(f'Formula result = <b>{E(result)}</b>')) + row(f'<span style="color:#1C4E9B;text-decoration:underline;font-size:11px">Help on this function</span>'))
    return dlg('Function Arguments', b, 520, hl_ok=(hl_start + len(args)) if hl_start else None)


@shot('x-merge', 900)
def _():
    data = [[{'v': 'DANH MỤC XE MÁY', 'cls': 'b', 'hl': 1}, '', '', '', '', '', '', ''],
            ['STT', 'Mã hàng', 'Tên xe', 'Màu xe', 'Số lượng', 'Đơn giá', 'Phụ thu', 'Tổng tiền']]
    g = grid(data, [40, 70, 80, 70, 70, 70, 70, 80], rng=((0, 0), (0, 7)), sel=(0, 0))
    return window('excel', 'Home', ribbon_excel_home({'merge': 2}), f'<div style="background:#fff">{g}</div>', 0, 900, fbar=fbar('A1', 'DANH MỤC XE MÁY'))


@shot('x-borders', 900)
def _():
    m = menu(['Bottom Border', 'Top Border', 'Left Border', 'Right Border', '-', 'No Border', 'All Borders', 'Outside Borders', 'Thick Box Border', '-', 'More Borders...'], 6, 2)
    w = window('excel', 'Home', ribbon_excel_home({'border': 1}), '', 0, 900)
    return vstack(w, f'<div style="margin-left:440px;margin-top:-6px">{m}</div>', gap=0)


def fc_dlg(tab, body, hl_ok=None):
    return dlg('Format Cells', body, 520, ['Number', 'Alignment', 'Font', 'Border', 'Fill', 'Protection'], tab, hl_ok=hl_ok)


@shot('x-fmt-number', 560)
def _():
    cats = ['General', 'Number', 'Currency', 'Accounting', 'Date', 'Time', 'Percentage', 'Fraction', 'Scientific', 'Text', 'Special', 'Custom']
    b = (f'<div style="display:flex;gap:12px"><div>{lab("Category:")}{lst(cats, 1, 120, 230, 1)}</div><div style="flex:1">'
         f'{fs("Sample", "<div style=font-size:13px>15,000,000</div>")}{row(lab("Decimal places:"), spin("0", 70, 2))}{row(chk("Use 1000 Separator (,)", True, 3))}'
         f'{lab("Negative numbers:")}{lst(["-1,234", "1,234", "(1,234)"], 0, 200, 60)}</div></div>')
    return fc_dlg(0, b, 4)


@shot('x-fmt-date', 560)
def _():
    cats = ['General', 'Number', 'Currency', 'Accounting', 'Date', 'Time', 'Percentage', 'Fraction', 'Scientific', 'Text', 'Special', 'Custom']
    b = (f'<div style="display:flex;gap:12px"><div>{lab("Category:")}{lst(cats, 11, 120, 230, 1)}</div><div style="flex:1">'
         f'{fs("Sample", "<div style=font-size:13px>15/04/2026</div>")}{lab("Type:")}<br>{tx("dd/mm/yyyy", 240, 2)}'
         f'{lst(["General", "0", "#,##0", "0%", "d/m/yyyy", "dd/mm/yyyy", "mmm-yy"], 5, 240, 120)}</div></div>')
    return fc_dlg(0, b, 3)


@shot('x-fmt-align', 560)
def _():
    b = (fs('Text alignment', row(lab('Horizontal:', 80), combo('Center', 160, 1)) + row(lab('Vertical:', 80), combo('Center', 160, 2))) +
         fs('Text control', row(chk('Wrap text', True, 3)) + row(chk('Shrink to fit')) + row(chk('Merge cells', False))) +
         fs('Right-to-left', row(lab('Text direction:'), combo('Context', 120))))
    return fc_dlg(1, b, 4)


@shot('x-fill', 820)
def _():
    data = [['STT', 'Mã hàng', 'Tên xe'], [1, 'WD33', {'v': 'Wave RS', 'cls': 'l'}], [2, 'SD25', ''], [3, 'AD20', ''], [4, 'FB16', ''], [5, 'AB16', '']]
    data[1][2] = {'v': 'Wave RS', 'st': 'position:relative;outline:2px solid #1e1e1e;outline-offset:-2px', 'raw': True}
    data[1][2]['v'] = 'Wave RS<span class="hl" style="position:absolute;right:-4px;bottom:-4px;width:7px;height:7px;background:#1e1e1e;display:block">' + badge(1) + '</span>'
    for r in range(2, 6): data[r][2] = {'v': '', 'cls': 'rng'}
    g = grid(data, [40, 80, 110])
    note = ('<div style="font-size:12px;max-width:330px;line-height:1.5"><b>Sao chép công thức xuống các dòng dưới:</b><br>① Chọn ô đã có công thức (C4).<br>'
            '② Trỏ chuột vào <b>nút điền</b> – ô vuông nhỏ ở góc dưới phải – đến khi con trỏ thành dấu <b>+ đen</b>.<br>③ <b>Kéo xuống</b> đến dòng cuối của bảng (vùng tô xanh) hoặc <b>nhắp đúp</b> vào nút điền.</div>')
    return hstack(f'<div class="win" style="padding:0">{fbar("C4", "=HLOOKUP(LEFT(B4,1),$C$19:$H$20,2,0)")}{g}</div>', note, gap=22, align='center')


@shot('x-f4', 760)
def _():
    steps = [('Gõ địa chỉ vùng', '=VLOOKUP(LEFT(B3,1),B14:C16'), ('Nhấn F4 lần 1', '=VLOOKUP(LEFT(B3,1),$B$14:$C$16'), ('Nhấn F4 lần 2', '…B$14:C$16 (khóa dòng)'), ('Nhấn F4 lần 3', '…$B14:$C16 (khóa cột)')]
    out = ''
    for k, (t, f) in enumerate(steps):
        out += f'<div style="display:flex;align-items:center;gap:10px;margin:5px 0"><span style="width:110px;font-weight:600">{t}</span><div class="win" style="width:520px">{fbar("C3", f, 1 if k == 1 else None)}</div></div>'
    return out


@shot('x-insert-fn', 900)
def _():
    return window('excel', 'Formulas*', ribbon_excel_formulas({'fx': 2}), '', 0, 900)


@shot('x-sort', 620)
def _():
    hdr = row(btn('+ Add Level', 1, 90), btn('✕ Delete Level', None, 90), btn('Copy Level', None, 80), btn('Options...', None, 70), '<span style="flex:1"></span>', chk('My data has headers', True, 2))
    tab = ('<div style="border:1px solid #ABADB3;background:#fff;margin-top:6px">'
           '<div class="row" style="background:#F2F2F2;padding:3px 6px;margin:0"><span style="width:80px"></span><b style="width:170px">Column</b><b style="width:130px">Sort On</b><b>Order</b></div>'
           f'<div class="row" style="padding:3px 6px"><span style="width:80px">Sort by</span>{combo("Số lượng", 160, 3)}{combo("Values", 120)}{combo("Largest to Smallest", 150, 4)}</div>'
           f'<div class="row" style="padding:3px 6px"><span style="width:80px">Then by</span>{combo("Đơn giá", 160, 5)}{combo("Values", 120)}{combo("Smallest to Largest", 150, 6)}</div>'
           '<div style="height:40px"></div></div>')
    return dlg('Sort', hdr + tab, 600, hl_ok=7)


@shot('x-sort-ribbon', 900)
def _():
    return window('excel', 'Data*', ribbon_excel_data({'sort': 2}), '', 0, 900)


@shot('x-pie', 900)
def _():
    pies = ''.join(f'<div class="{"hl" if i == 0 else ""}" style="width:50px;height:46px;border:1px solid #ddd;display:flex;align-items:center;justify-content:center;position:relative">{badge(2) if i == 0 else ""}'
                   f'<div style="width:34px;height:34px;border-radius:50%;background:conic-gradient(#4F81BD 0 40%,#C0504D 0 70%,#9BBB59 0)"></div></div>' for i in range(4))
    pnl = f'<div style="background:#fff;border:1px solid #979797;box-shadow:2px 3px 6px rgba(0,0,0,.3);padding:6px;position:absolute;left:330px;top:150px;z-index:8"><div style="font-weight:600;font-size:11px">2-D Pie</div><div style="display:flex;gap:4px;margin:4px 0">{pies}</div><div style="font-weight:600;font-size:11px">3-D Pie</div></div>'
    w = window('excel', 'Insert', ribbon_excel_insert({'pie': 1}), '', 0, 900)
    return f'<div style="position:relative;height:260px">{w}{pnl}</div>'


@shot('x-chart-layout', 900)
def _():
    g = [grp('Current Selection', col(cmb('Chart Area', 120), small('Format Selection', 'settings-2'), small('Reset to Match Style', 'rotate-ccw'))),
         grp('Insert', big('Picture', 'image'), big('Shapes', 'shapes', None, True), big('Text Box', 'text-cursor-input')),
         grp('Labels', big('Chart Title', 'heading', 1, True), big('Axis Titles', 'type', None, True), big('Legend', 'list', 2, True), big('Data Labels', 'tag', 3, True), big('Data Table', 'table', None, True)),
         grp('Axes', big('Axes', 'move', None, True), big('Gridlines', 'grid-3x3', None, True))]
    m = menu(['None', 'Center', 'Inside End', 'Outside End', 'Best Fit', '-', 'More Data Label Options...'], 6, 4)
    w = window('excel', 'Home', g, '', 0, 900, ctx=('Chart Tools', ['Design', 'Layout', 'Format'], 'Layout', None))
    return vstack(w, f'<div style="margin-left:430px;margin-top:-6px">{m}</div>', gap=0)
