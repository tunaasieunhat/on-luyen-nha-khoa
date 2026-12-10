# Hình phần lý thuyết (Bài 1–7)
from ui import *

BOX = 'border:2px solid {c};border-radius:8px;background:{b};padding:10px 12px;text-align:center;font-weight:600'


def box(t, c='#2F5C9A', b='#EAF1FB', w=150, sub=''):
    return f'<div style="{BOX.format(c=c, b=b)};width:{w}px">{t}<div style="font-weight:400;font-size:11px;color:#444;margin-top:4px">{sub}</div></div>'


@shot('lt-maytinh', 760)
def _():
    arr = '<div style="font-size:26px;color:#666;align-self:center">➜</div>'
    cpu = (f'<div style="border:2px dashed #888;border-radius:10px;padding:10px;display:flex;flex-direction:column;gap:8px;align-items:center">'
           f'{box("CPU – Bộ xử lý trung tâm", "#B03A2E", "#FBEDEB", 190, "Khối điều khiển (CU) · Khối tính toán (ALU) · Thanh ghi")}'
           f'{box("Bộ nhớ trong", "#7A5C00", "#FFF6DA", 190, "ROM (chỉ đọc) · RAM (đọc/ghi, mất khi tắt điện)")}</div>')
    return (f'<div style="display:flex;gap:14px;align-items:stretch;padding:6px">'
            f'{box("Thiết bị nhập", "#2E7D32", "#EAF6EA", 130, "Bàn phím, chuột, máy quét, micro")}{arr}{cpu}{arr}'
            f'{box("Thiết bị xuất", "#2F5C9A", "#EAF1FB", 130, "Màn hình, máy in, loa")}</div>'
            f'<div style="display:flex;justify-content:center;margin-top:8px">{box("Bộ nhớ ngoài (lưu trữ lâu dài)", "#555", "#F2F2F2", 420, "Đĩa cứng HDD/SSD · USB · thẻ nhớ · đĩa quang CD/DVD")}</div>')


def desktop_bg(w, h, inner):
    return f'<div style="width:{w}px;height:{h}px;position:relative;background:linear-gradient(160deg,#1F6FB2,#5BA7DE 55%,#2C7A3F);overflow:hidden;font-family:Inter,sans-serif">{inner}</div>'


def dicon(x, y, name, i, label_hl=None):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:70px;text-align:center;color:#fff;font-size:11px;text-shadow:0 1px 2px #000">'
            f'<div style="display:flex;justify-content:center">{ic(i, 34, "#fff")}</div>{name}</div>')


def taskbar(w, extra='', hl_start=False):
    st = 'width:40px;height:40px;border-radius:50%;background:radial-gradient(#5DB4F5,#1A5FA8);display:flex;align-items:center;justify-content:center;margin:0 8px'
    s = f'<div style="{st}">{ic("layout-grid", 20, "#fff")}</div>'
    if hl_start: s = f'<div class="hl" style="{st}">{badge(1)}{ic("layout-grid", 20, "#fff")}</div>'
    apps = ''.join(f'<div style="width:46px;height:36px;margin:0 2px;border-radius:3px;background:rgba(255,255,255,.18);display:flex;align-items:center;justify-content:center">{ic(i, 20, "#fff")}</div>' for i in ('folder', 'globe', 'file-text'))
    tray = f'<div style="margin-left:auto;display:flex;align-items:center;gap:8px;color:#fff;font-size:11px;padding-right:10px"><b style="background:#C00;padding:1px 4px;border-radius:2px">V</b>{ic("volume-2", 15, "#fff")}{ic("wifi", 15, "#fff")}<span style="text-align:center;line-height:1.2">10:30<br>08/12/2026</span></div>'
    return f'<div style="position:absolute;left:0;right:0;bottom:0;height:42px;background:rgba(20,40,70,.85);display:flex;align-items:center">{s}{apps}{extra}{tray}</div>'


def lbl(x, y, t, ax, ay):
    """nhãn chú thích có đường chỉ"""
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;background:#FFF7D6;border:1.5px solid #E0201B;color:#000;padding:2px 6px;border-radius:4px;font-size:11.5px;font-weight:600;white-space:nowrap;z-index:5">{t}</div>'
            f'<svg style="position:absolute;left:0;top:0;overflow:visible;z-index:4" width="1" height="1"><line x1="{x + 10}" y1="{y + 10}" x2="{ax}" y2="{ay}" stroke="#E0201B" stroke-width="1.6"/><circle cx="{ax}" cy="{ay}" r="3" fill="#E0201B"/></svg>')


@shot('lt-desktop', 700)
def _():
    inner = (dicon(14, 14, 'Computer', 'monitor') + dicon(14, 90, 'Recycle Bin', 'trash-2') + dicon(14, 166, 'Học tập', 'folder') +
             dicon(14, 242, 'Word 2010', 'file-text') + taskbar(660) +
             lbl(150, 30, 'Biểu tượng (Icon)', 70, 40) + lbl(150, 110, 'Thùng rác Recycle Bin', 70, 112) + lbl(180, 240, 'Shortcut (mũi tên nhỏ ở góc)', 72, 262) +
             lbl(40, 330, 'Nút Start', 28, 377) + lbl(200, 330, 'Thanh Taskbar – chương trình đang mở', 200, 380) + lbl(470, 320, 'Khay hệ thống, đồng hồ, bộ gõ', 600, 380) +
             '<div style="position:absolute;left:56px;top:262px;width:12px;height:12px;background:#fff;border:1px solid #333;font-size:9px;line-height:10px;text-align:center">↗</div>')
    return desktop_bg(660, 420, inner)


@shot('lt-cuaso', 700)
def _():
    body = page('<p style="margin:0">Vùng làm việc của chương trình…</p>', 380, '20px 26px')
    w = window('word', 'Home', None, body, 150, 640, 'Baitap')
    ann = (lbl(170, -2, 'Thanh tiêu đề (kéo để di chuyển)', 300, 30) + lbl(420, 70, 'Minimize – Maximize – Close', 600, 30))
    return f'<div style="position:relative;padding:20px 0 0">{w}{ann}</div>'


def explorer(content, hl_item=None, w=720, h=300, menu_html='', path='Computer ▸ Local Disk (D:) ▸ HOCTAP', title='HOCTAP'):
    tree = ''.join(f'<div style="padding:3px 6px;display:flex;gap:5px;align-items:center;{"background:#CCE8FF" if t == "HOCTAP" else ""}">{ic(i, 14, c)}{t}</div>' for t, i, c in
                   [('Favorites', 'star', '#D9A400'), ('Desktop', 'monitor', '#2F5C9A'), ('Libraries', 'library', '#7A5C00'), ('Computer', 'hard-drive', '#555'), ('  Local Disk (C:)', 'hard-drive', '#555'), ('  Local Disk (D:)', 'hard-drive', '#555'), ('HOCTAP', 'folder', '#E0A000'), ('Recycle Bin', 'trash-2', '#555')])
    bar = (f'<div style="display:flex;gap:6px;align-items:center;padding:5px 8px;background:linear-gradient(#EEF4FB,#DCE7F5);border-bottom:1px solid #B8C9E0">'
           f'<span style="display:flex;gap:3px">{ic("arrow-left", 16, "#2F5C9A")}{ic("arrow-right", 16, "#999")}</span><span class="tx" style="flex:1">{E(path)}</span><span class="tx" style="width:150px;color:#888">{ic("search", 12)} Search HOCTAP</span></div>'
           f'<div style="display:flex;gap:14px;padding:4px 10px;background:#F4F8FC;border-bottom:1px solid #D5DEEA;font-size:11px;color:#1e395b"><span>Organize ▾</span><span>Include in library ▾</span><span>Share with ▾</span><span>New folder</span><span style="margin-left:auto">View ▾</span></div>')
    return (f'<div class="win" style="width:{w}px;position:relative"><div class="tb"><span style="width:18px">{ic("folder", 15, "#E0A000")}</span><span class="tt">{E(title)}</span><span class="wb"><span>–</span><span>□</span><span class="x">✕</span></span></div>{bar}'
            f'<div style="display:flex;height:{h}px"><div style="width:170px;border-right:1px solid #D5DEEA;padding-top:4px;background:#fff">{tree}</div><div style="flex:1;padding:10px;position:relative;background:#fff">{content}{menu_html}</div></div>'
            f'<div class="sbar">4 items</div></div>')


def files(items):
    return '<div style="display:flex;flex-wrap:wrap;gap:12px">' + ''.join(
        f'<div style="width:78px;text-align:center;font-size:11px;padding:4px;{st}">{ic(i, 36, c)}<div>{E(n)}</div></div>' for n, i, c, st in items) + '</div>'


FILES = [('TINHOC', 'folder', '#E0A000', ''), ('Baitap.docx', 'file-text', '#2B579A', ''), ('Diem.xlsx', 'file-spreadsheet', '#217346', ''), ('Thuyettrinh.pptx', 'presentation', '#C43E1C', ''), ('Tailieu.rar', 'file-archive', '#7B3FA0', '')]


@shot('lt-explorer', 760)
def _():
    c = files(FILES)
    return f'<div style="position:relative">{explorer(c)}{lbl(40, 330, "Cây thư mục (Navigation pane)", 90, 300)}{lbl(360, 330, "Nội dung thư mục đang chọn", 420, 160)}{lbl(260, 18, "Thanh địa chỉ (đường dẫn)", 300, 50)}</div>'


@shot('lt-newfolder', 760)
def _():
    m1 = menu(['View>', 'Sort by>', 'Group by>', 'Refresh', '-', 'Paste', 'Paste shortcut', '-', 'New>', '-', 'Properties'], 8, 1)
    m2 = menu(['Folder', 'Shortcut', '-', 'Microsoft Word Document', 'Microsoft Excel Worksheet', 'Microsoft PowerPoint Presentation', 'Text Document', 'Compressed (zipped) Folder'], 0, 2)
    mh = f'<div style="position:absolute;left:120px;top:40px;display:flex;align-items:flex-start;gap:0">{m1}<div style="margin-top:150px">{m2}</div></div>'
    return explorer(files(FILES[:3]), menu_html=mh, h=340)


@shot('lt-shortcut', 760)
def _():
    items = [('Open', 'Run as administrator', '-', 'Add to archive...', '-', 'Send to>', '-', 'Cut', 'Copy', '-', 'Create shortcut', 'Delete', 'Rename', '-', 'Properties')]
    m1 = menu(list(items[0]), 5, 1)
    m2 = menu(['Compressed (zipped) folder', 'Desktop (create shortcut)', 'Documents', 'Mail recipient', 'DVD RW Drive (E:)'], 1, 2)
    content = files([('WINWORD.EXE', 'file-text', '#2B579A', 'background:#CCE8FF;border:1px solid #7DA2CE'), ('EXCEL.EXE', 'file-spreadsheet', '#217346', '')])
    mh = f'<div style="position:absolute;left:70px;top:30px;display:flex;align-items:flex-start">{m1}<div style="margin-top:118px">{m2}</div></div>'
    return explorer(content, menu_html=mh, h=330, path='Computer ▸ Local Disk (C:) ▸ Program Files ▸ Microsoft Office ▸ Office14', title='Office14')


@shot('lt-word', 900)
def _():
    ruler = '<div style="height:18px;background:#fff;border-bottom:1px solid #C5D3E6;margin:0 60px;font-size:8px;color:#777;display:flex;justify-content:space-between;padding:3px 4px">' + ''.join(f'<span>{i}</span>' for i in range(1, 17)) + '</div>'
    body = ruler + page('<p style="margin:0;text-indent:28px">Vùng soạn thảo – nơi gõ nội dung văn bản. Con trỏ nhấp nháy cho biết vị trí sẽ gõ chữ.</p>', 520, '26px 40px')
    w = window('word', 'Home', ribbon_word_home(), body, 170, 900, status='Page: 1 of 1 &nbsp; Words: 18 &nbsp; Vietnamese')
    ann = (lbl(110, -4, 'Thanh lệnh nhanh (Quick Access)', 80, 30) + lbl(400, -4, 'Các thẻ (Tab)', 300, 63) + lbl(590, 110, 'Dải lệnh (Ribbon) – chia thành nhóm', 560, 125) +
           lbl(250, 168, 'Nút mở hộp thoại ↘', 395, 165) + lbl(40, 218, 'Thước (Ruler)', 90, 225) + lbl(720, 300, 'Vùng soạn thảo', 640, 300) + lbl(600, 388, 'Thanh trạng thái', 520, 405))
    return f'<div style="position:relative;padding-top:18px">{w}{ann}</div>'


def excel_sample(sel=(2, 2), formula='=C3*D3'):
    data = [[{'v': 'BẢNG LƯƠNG', 'cls': 'b c', 'cs': 4}, '', '', '', '', ''],
            [{'v': 'Họ tên', 'cls': 'b c'}, {'v': 'Ngày công', 'cls': 'b c'}, {'v': 'Lương ngày', 'cls': 'b c'}, {'v': 'Thành tiền', 'cls': 'b c'}, '', ''],
            ['An', 26, 300000, 7800000, '', ''], ['Bình', 24, 320000, 7680000, '', ''], ['Chi', 25, 310000, 7750000, '', ''], ['', '', '', '', '', ''], ['', '', '', '', '', '']]
    return data


@shot('lt-excel', 900)
def _():
    data = excel_sample()
    data[2][3] = {'v': 7800000, 'cls': 'r'}
    g = grid(data, [110, 80, 90, 100, 70, 70], sel=(2, 3), hsel=[3])
    body = f'<div style="background:#fff">{g}</div>{sheets()}'
    w = window('excel', 'Home', ribbon_excel_home(), body, 0, 900, fbar=fbar('D3', '=B3*C3'), status='Ready')
    ann = (lbl(20, 128, 'Hộp tên (Name Box)', 40, 181) + lbl(330, 128, 'Thanh công thức (Formula Bar)', 300, 181) + lbl(600, 196, 'Tên cột', 450, 203) +
           lbl(600, 250, 'Ô hiện hành D3', 410, 260) + lbl(70, 322, 'Số dòng', 16, 316) + lbl(560, 352, 'Các trang tính (Sheet)', 240, 358))
    return f'<div style="position:relative">{w}{ann}</div>'


def slide_box(w, h, theme, inner):
    bg, fg, ac, grad = THEMES.get(theme, THEMES['Office Theme'])
    return f'<div class="slide" style="width:{w}px;height:{h}px;background:{grad}">{inner}</div>'


@shot('lt-ppt', 900)
def _():
    thumbs = ''.join(f'<div class="thumb" data-n="{i}" style="width:110px;height:82px;background:#fff;{"outline:2px solid #F2B23A" if i == 1 else ""}"><div style="font:700 8px Carlito;padding:22px 6px;text-align:center">{t}</div></div>' for i, t in [(1, 'BÀI THUYẾT TRÌNH'), (2, 'Nội dung'), (3, 'Kết luận')])
    sl = slide_box(480, 300, 'Office Theme', '<div style="position:absolute;left:50px;right:50px;top:80px;height:70px;border:1px dashed #999;display:flex;align-items:center;justify-content:center;font:700 30px Carlito">BÀI THUYẾT TRÌNH</div><div style="position:absolute;left:90px;right:90px;top:170px;height:40px;border:1px dashed #999;display:flex;align-items:center;justify-content:center;font:18px Carlito;color:#888">Click to add subtitle</div>')
    body = (f'<div style="display:flex;background:#D9E3F0"><div class="pane" style="width:150px;height:380px">{thumbs}</div><div style="flex:1;display:flex;flex-direction:column;align-items:center;padding:14px">{sl}'
            f'<div style="width:480px;height:40px;background:#fff;border:1px solid #A9BCD6;margin-top:10px;color:#888;padding:6px;font-size:11px">Click to add notes</div></div></div>')
    w = window('ppt', 'Home', ribbon_ppt_home(), body, 0, 900, status='Slide 1 of 3 &nbsp; "Office Theme"')
    ann = (lbl(160, 150, 'Khung các slide thu nhỏ', 80, 180) + lbl(640, 170, 'Slide đang soạn (placeholder)', 600, 230) + lbl(600, 518, 'Khung ghi chú (Notes)', 560, 512) + lbl(400, 46, 'Thẻ Design, Transitions, Animations…', 420, 63))
    return f'<div style="position:relative;padding-top:12px">{w}{ann}</div>'
