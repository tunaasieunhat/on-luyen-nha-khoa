# Hình mô phỏng cho phần lý thuyết mới (Bài 3, 4, 5, 18, 19) – vẽ tay, không chụp máy người dùng
from ui import *
from shots_lt import explorer, files, FILES, desktop_bg, dicon, taskbar, lbl

S_CSS = 'font-family:Inter,sans-serif;background:#fff;border:1px solid #9aa;box-shadow:0 2px 10px rgba(0,0,0,.25)'


def settings(title, nav_on, content, w=720, h=360):
    nav = ['Home', 'Display', 'Sound', 'Notifications', 'Personalization', 'Background', 'Themes', 'Taskbar', 'Apps']
    items = ''.join(f'<div style="padding:6px 12px;border-left:3px solid {"#0067C0" if t == nav_on else "transparent"};{"background:#E5EEF7;font-weight:600" if t == nav_on else ""}">{t}</div>' for t in nav)
    return (f'<div style="width:{w}px;{S_CSS}"><div style="height:30px;display:flex;align-items:center;padding:0 10px;font-size:12px;border-bottom:1px solid #e3e3e3">Settings<span style="margin-left:auto;letter-spacing:14px">–□✕</span></div>'
            f'<div style="display:flex;height:{h}px"><div style="width:170px;background:#F3F3F3;font-size:12px;padding-top:6px">{items}</div>'
            f'<div style="flex:1;padding:14px 20px;font-size:12px"><div style="font-size:22px;font-weight:600;margin-bottom:12px">{title}</div>{content}</div></div></div>')


def sel(v, w=230, hl=None):
    c, bd = hlattr({'hl': hl})
    return f'<span class="{c.strip()}" style="display:inline-flex;justify-content:space-between;align-items:center;width:{w}px;height:28px;border:1px solid #bbb;border-radius:4px;padding:0 8px;background:#fff;position:relative">{bd}<span>{E(v)}</span><span>⌄</span></span>'


def tog(on=True, hl=None):
    c, bd = hlattr({'hl': hl})
    bg = '#0067C0' if on else '#fff'
    knob = 'right:3px;background:#fff' if on else 'left:3px;background:#555'
    return f'<span class="{c.strip()}" style="display:inline-block;position:relative;width:40px;height:20px;border-radius:10px;border:1px solid #555;background:{bg};vertical-align:middle">{bd}<span style="position:absolute;top:3px;{knob};width:12px;height:12px;border-radius:50%"></span></span>'


def srow(label, ctrl, sub=''):
    s = f'<div style="color:#666;font-size:11px">{sub}</div>' if sub else ''
    return f'<div style="display:flex;align-items:center;justify-content:space-between;padding:8px 10px;margin:4px 0;background:#F9F9F9;border:1px solid #eee;border-radius:5px"><div>{label}{s}</div>{ctrl}</div>'


@shot('lt-rc-desktop', 620)
def _():
    m = menu(['View>', 'Sort by>', 'Refresh', '-', 'Paste', 'Paste shortcut', '-', 'New>', '-', 'Display settings', 'Personalize'], 9, 1)
    m = m.replace('<div class="">Personalize</div>', '<div class="hl hlb"><span class="bd">2</span>Personalize</div>')
    inner = dicon(14, 14, 'This PC', 'monitor') + dicon(14, 90, 'Recycle Bin', 'trash-2') + f'<div style="position:absolute;left:230px;top:40px">{m}</div>' + taskbar(600)
    return desktop_bg(600, 360, inner)


@shot('lt-display', 720)
def _():
    c = (srow('<b>Scale</b> – cỡ chữ, ứng dụng', sel('125% (Recommended)', 200)) +
         srow('<b>Display resolution</b> – độ phân giải', sel('1920 × 1080 (Recommended)', 220, 1)) +
         srow('<b>Display orientation</b> – hướng màn hình', sel('Landscape', 200)) +
         '<div style="margin-top:14px;padding:10px;border:1px solid #ddd;border-radius:6px;background:#FFFBEA">Keep these display settings? &nbsp; <span class="btn hl"><span class="bd">2</span>Keep changes</span> <span class="btn">Revert</span></div>')
    return settings('System › Display', 'Display', c)


@shot('lt-personalize', 720)
def _():
    thumbs = ''.join(f'<span style="display:inline-block;width:70px;height:44px;margin-right:6px;border-radius:4px;background:{g}"></span>' for g in ('linear-gradient(135deg,#1F6FB2,#8BC5F0)', 'linear-gradient(135deg,#2C7A3F,#B9E29A)', 'linear-gradient(135deg,#B03A2E,#F2B23A)', 'linear-gradient(135deg,#333,#888)', 'linear-gradient(135deg,#7B3FA0,#E6A1D8)'))
    c = (f'<div style="height:110px;border-radius:6px;background:linear-gradient(160deg,#1F6FB2,#5BA7DE 55%,#2C7A3F);margin-bottom:8px"></div>'
         + srow('<b>Personalize your background</b>', sel('Picture', 150, 1)) +
         f'<div style="padding:6px 10px">Choose your picture <span style="margin-left:6px">{thumbs}</span> <span class="btn hl"><span class="bd">2</span>Browse photos</span></div>' +
         srow('<b>Choose a fit</b> for your desktop image', sel('Fill', 150, 3)))
    return settings('Personalization › Background', 'Background', c, h=380)


@shot('lt-uninstall', 760)
def _():
    rows = [('Adobe Acrobat Reader', 'Adobe', '12/10/2026', '520 MB'), ('Google Chrome', 'Google LLC', '01/12/2026', '410 MB'),
            ('Microsoft Office Home and Student 2021', 'Microsoft Corporation', '05/09/2026', '2,1 GB'), ('UniKey 4.6', 'Pham Kim Long', '20/08/2026', '2 MB'), ('VLC media player', 'VideoLAN', '02/07/2026', '160 MB')]
    tr = ''.join(f'<tr style="{"background:#CCE8FF" if i == 3 else ""}"><td style="padding:4px 8px">{a}</td><td>{b}</td><td>{c}</td><td style="text-align:right;padding-right:8px">{d}</td></tr>' for i, (a, b, c, d) in enumerate(rows))
    tb = f'<table style="width:100%;border-collapse:collapse;font-size:11.5px"><tr style="color:#1e395b;border-bottom:1px solid #ccd"><td style="padding:4px 8px">Name</td><td>Publisher</td><td>Installed On</td><td style="text-align:right;padding-right:8px">Size</td></tr>{tr}</table>'
    bar = f'<div style="display:flex;gap:16px;padding:5px 10px;background:#F4F8FC;border-bottom:1px solid #D5DEEA;font-size:11.5px">Organize ▾ <span class="hl" style="padding:0 4px"><span class="bd">2</span>Uninstall</span><span class="hl" style="padding:0 4px"><span class="bd">3</span>Change</span></div>'
    return (f'<div class="win" style="width:760px"><div class="tb"><span class="tt">Programs and Features</span><span class="wb"><span>–</span><span>□</span><span class="x">✕</span></span></div>'
            f'<div style="display:flex;gap:6px;align-items:center;padding:5px 8px;background:linear-gradient(#EEF4FB,#DCE7F5);border-bottom:1px solid #B8C9E0"><span class="tx" style="flex:1">Control Panel ▸ Programs ▸ Programs and Features</span></div>'
            f'<div style="padding:10px 14px"><div style="font-size:16px;color:#1e395b">Uninstall or change a program</div><div style="color:#555;margin:3px 0 8px">To uninstall a program, select it from the list and then click Uninstall, Change, or Repair.</div>'
            f'{bar}<div style="position:relative">{tb}<span style="position:absolute;left:-6px;top:93px" class="hl"><span class="bd">1</span></span></div></div></div>')


@shot('lt-taskbar-set', 720)
def _():
    c = (srow('Lock the taskbar', tog(True)) + srow('Automatically hide the taskbar in desktop mode', tog(False, 1)) +
         srow('Use small taskbar buttons', tog(False)) + srow('Show badges on taskbar buttons', tog(True)) +
         srow('Taskbar location on screen', sel('Bottom', 140, 2)) + srow('Combine taskbar buttons', sel('Always, hide labels', 170)))
    return settings('Taskbar', 'Taskbar', c, h=380)


# ---------- File Explorer ----------
FSEL = 'background:#CCE8FF;border:1px solid #7DA2CE'


@shot('lt-views', 760)
def _():
    m1 = menu(['View>', 'Sort by>', 'Group by>', 'Refresh', '-', 'Paste', '-', 'New>', '-', 'Properties'], 0, 1)
    m2 = menu(['Extra large icons', 'Large icons', 'Medium icons', 'Small icons', 'List', 'Details', 'Tiles', 'Content'], 5, 2)
    mh = f'<div style="position:absolute;left:150px;top:30px;display:flex;align-items:flex-start">{m1}<div>{m2}</div></div>'
    return explorer(files(FILES[:4]), menu_html=mh, h=300)


@shot('lt-select', 820)
def _():
    a = [(n, i, c, FSEL if k in (1, 2, 3) else '') for k, (n, i, c, s) in enumerate(FILES)]
    b = [(n, i, c, FSEL if k in (0, 2, 4) else '') for k, (n, i, c, s) in enumerate(FILES)]
    box = lambda t, f: f'<div style="width:390px;border:1px solid #ccd;background:#fff;padding:10px"><div style="font-weight:600;margin-bottom:8px;color:#1e395b">{t}</div>{files(f)}</div>'
    return hstack(box('Shift + nhấp: chọn Baitap → Thuyettrinh (liền nhau)', a), box('Ctrl + nhấp: chọn TINHOC, Diem, Tailieu (rời nhau)', b))


@shot('lt-rename', 760)
def _():
    it = [FILES[0], ('', 'file-text', '#2B579A', FSEL), FILES[2]]
    c = files(it).replace('<div></div>', '<div><span style="background:#3399FF;color:#fff;padding:0 2px;border:1px solid #333">Baitap_TinHoc</span>.docx</div>')
    return f'<div style="position:relative">{explorer(c, h=200)}{lbl(330, 175, "F2 (hoặc Rename) → gõ tên mới → Enter", 250, 140)}</div>'


@shot('lt-delete', 520)
def _():
    body = (f'<div style="display:flex;gap:12px;align-items:flex-start">{ic("trash-2", 40, "#555")}<div style="font-size:12px;line-height:1.5">Are you sure you want to permanently delete this file?<br><br>'
            f'<b>Baitap.docx</b><br>Type: Microsoft Word Document<br>Size: 18,2 KB</div></div>')
    return dlg('Delete File', body, 460, bts=('Yes', 'No'), hl_ok=1)


@shot('lt-restore', 760)
def _():
    m = menu(['Restore', '-', 'Cut', '-', 'Delete', '-', 'Properties'], 0, 1)
    content = files([('Baitap.docx', 'file-text', '#2B579A', FSEL), ('Diem.xlsx', 'file-spreadsheet', '#217346', '')])
    mh = f'<div style="position:absolute;left:80px;top:40px">{m}</div>'
    return explorer(content, menu_html=mh, h=230, path='Recycle Bin', title='Recycle Bin')


@shot('lt-copy', 760)
def _():
    m = menu(['Open', '-', 'Send to>', '-', 'Cut', 'Copy', '-', 'Create shortcut', 'Delete', 'Rename', '-', 'Properties'], 5, 1)
    m = m.replace('<div class="">Cut</div>', '<div class="hl hlb">Cut</div>')
    content = files([FILES[0], ('Baitap.docx', 'file-text', '#2B579A', FSEL), FILES[2]])
    mh = f'<div style="position:absolute;left:150px;top:30px">{m}</div>'
    return f'<div style="position:relative">{explorer(content, menu_html=mh, h=310)}{lbl(560, 120, "Copy = sao chép · Cut = di chuyển", 395, 170)}</div>'


@shot('lt-paste', 760)
def _():
    m = menu(['View>', 'Sort by>', 'Refresh', '-', 'Paste', 'Paste shortcut', 'Undo Copy', '-', 'New>', '-', 'Properties'], 4, 2)
    mh = f'<div style="position:absolute;left:150px;top:60px">{m}</div>'
    return explorer(files([('Ghichu.txt', 'file', '#555', '')]), menu_html=mh, h=290, path='Computer ▸ Local Disk (D:) ▸ HOCTAP ▸ TINHOC', title='TINHOC')


@shot('lt-props', 440)
def _():
    r = lambda a, b: row(lab(a, 110), f'<span>{b}</span>')
    body = (f'<div style="display:flex;align-items:center;gap:10px;margin-bottom:8px">{ic("file-text", 32, "#2B579A")}{tx("Baitap.docx", 250)}</div>' + '<hr style="border:none;border-top:1px solid #ccc">' +
            r('Type of file:', 'Microsoft Word Document (.docx)') + r('Opens with:', 'Word') + '<hr style="border:none;border-top:1px solid #ccc">' +
            r('Location:', 'D:\\HOCTAP') + r('Size:', '18,2 KB (18 640 bytes)') + r('Size on disk:', '20,0 KB') + '<hr style="border:none;border-top:1px solid #ccc">' +
            r('Created:', '08/12/2026, 9:15') + r('Modified:', '10/12/2026, 14:02') + '<hr style="border:none;border-top:1px solid #ccc">' +
            row(lab('Attributes:', 110), chk('Read-only', True, 1), chk('Hidden', False, 2), btn('Advanced...')))
    return dlg('Baitap.docx Properties', body, 440, tabs=['General', 'Security', 'Details', 'Previous Versions'], bts=('OK', 'Cancel', 'Apply'), hl_ok=3)


@shot('lt-drive', 440)
def _():
    r = lambda col, a, b, c: row(f'<span style="width:14px;height:14px;background:{col};display:inline-block;border:1px solid #666"></span>', lab(a, 90), lab(b, 150), lab(c))
    pie = '<div style="width:110px;height:110px;border-radius:50%;background:conic-gradient(#2F7BD8 0 68%,#C6C6C6 68% 100%);margin:10px auto;border:1px solid #888"></div>'
    body = (f'<div style="display:flex;align-items:center;gap:10px;margin-bottom:8px">{ic("hard-drive", 32, "#555")}{tx("Data", 250)}</div><hr style="border:none;border-top:1px solid #ccc">'
            + row(lab('Type:', 110), 'Local Disk') + row(lab('File system:', 110), 'NTFS') + '<hr style="border:none;border-top:1px solid #ccc">' +
            r('#2F7BD8', '<b>Used space:</b>', '320 445 000 000 bytes', '298 GB') + r('#C6C6C6', '<b>Free space:</b>', '150 800 000 000 bytes', '140 GB') +
            '<hr style="border:none;border-top:1px solid #ccc">' + row(lab('<b>Capacity:</b>', 110), lab('471 245 000 000 bytes', 150), '438 GB') + pie + '<div style="text-align:center">Drive D:</div>')
    return dlg('Data (D:) Properties', body, 440, tabs=['General', 'Tools', 'Hardware', 'Sharing', 'Security'], bts=('OK', 'Cancel', 'Apply'))


@shot('lt-search', 760)
def _():
    it = [('Baitap.docx', 'file-text', '#2B579A', ''), ('Baitap_Excel.xlsx', 'file-spreadsheet', '#217346', ''), ('Baitap PowerPoint.pptx', 'presentation', '#C43E1C', '')]
    c = files(it).replace('>Baitap', '><span style="background:#FFE96B">Baitap</span>')
    ex = explorer(c, h=200, path='Search Results in HOCTAP', title='Search Results')
    ex = ex.replace('<span class="tx" style="width:150px;color:#888">', '<span class="tx hl" style="width:150px;color:#000"><span class="bd">1</span>').replace(' Search HOCTAP</span>', ' baitap</span>')
    return ex


# ---------- Unikey ----------
def ukbox(title, body, w=430):
    return (f'<div style="width:{w}px;background:#F0F0F0;border:1px solid #7A8DA8;box-shadow:0 3px 12px rgba(0,0,0,.3);font-family:Inter,sans-serif;font-size:12px">'
            f'<div style="height:26px;background:linear-gradient(#DCE8F6,#C2D6EE);display:flex;align-items:center;padding:0 8px">{title}<span style="margin-left:auto">✕</span></div><div style="padding:12px 14px">{body}</div></div>')


@shot('lt-unikey', 460)
def _():
    body = (fs('Điều khiển', row(lab('Bảng mã:', 80), combo('Unicode', 200, 1)) + row(lab('Kiểu gõ:', 80), combo('Telex', 200, 2)) +
               row(lab('Phím chuyển:', 80), rad('CTRL + SHIFT', True, 3), rad('ALT + Z'))) +
            '<div class="bts"><span class="btn">Mở rộng</span><span class="btn">Mặc định</span><span style="flex:1"></span><span class="btn def hl"><span class="bd">4</span>Đóng</span><span class="btn">Kết thúc</span></div>')
    return ukbox('UniKey 4.6 RC2', body)


@shot('lt-unikey-menu', 620)
def _():
    m = menu(['Bật tiếng Việt (CS+Z)', '-', 'Bảng điều khiển... [CS+F5]', 'Công cụ...[CS+F6]', '-', 'Unicode dựng sẵn', 'TCVN3 (ABC)', 'VNI Windows', 'Bảng mã khác...>', '-', 'Telex', 'VNI', 'Kiểu gõ khác...>', '-', 'Kết thúc'], 2, 1)
    m = m.replace('<div class="">Unicode dựng sẵn</div>', '<div class="">✓ Unicode dựng sẵn</div>').replace('<div class="">Telex</div>', '<div class="">✓ Telex</div>')
    m = m.replace('<div class="">Công cụ...[CS+F6]</div>', '<div class="hl hlb"><span class="bd">2</span>Công cụ...[CS+F6]</div>')
    tray = f'<div style="display:flex;align-items:center;gap:10px;background:rgba(20,40,70,.9);color:#fff;padding:6px 12px;font-size:11px;width:240px;margin-top:6px"><b class="hl" style="background:#C00;padding:1px 5px;border-radius:2px">V</b>{ic("volume-2", 14, "#fff")}{ic("wifi", 14, "#fff")}<span>10:30</span></div>'
    return f'<div style="display:flex;flex-direction:column;align-items:flex-start;padding:4px 0 0 60px">{m}{tray}</div>'


@shot('lt-unikey-toolkit', 460)
def _():
    body = (fs('Bảng mã', row(lab('Nguồn:', 60), combo('TCVN3 (ABC)', 210, 1), btn('Đảo')) + row(lab('Đích:', 60), combo('Unicode', 210, 2))) +
            fs('Lựa chọn', row(chk('Sang chữ hoa'), chk('Sang chữ thường')) + row(chk('Loại bỏ dấu'), chk('Chuyển mã clipboard', True, 3))) +
            '<div class="bts"><span class="btn hl"><span class="bd">4</span>Chuyển mã</span><span style="flex:1"></span><span class="btn">Đóng</span></div>')
    return ukbox('Unikey Toolkit', body)


# ---------- Trình duyệt ----------
def browser(content, w=820, h=330, url='www.google.com', star=False, menu_html=''):
    st = '#F4B400' if star else '#666'
    return (f'<div style="width:{w}px;{S_CSS};position:relative">'
            f'<div style="display:flex;align-items:flex-end;height:34px;background:#DEE1E6;padding:0 8px;gap:4px;font-size:11.5px">'
            f'<span style="background:#fff;border-radius:8px 8px 0 0;padding:7px 14px;width:200px;display:flex;justify-content:space-between">Google<span>✕</span></span><span style="padding:7px 8px;font-size:15px">+</span><span style="margin-left:auto;padding:7px 4px;letter-spacing:14px">–□✕</span></div>'
            f'<div style="display:flex;align-items:center;gap:10px;height:38px;padding:0 10px;font-size:15px;color:#555;border-bottom:1px solid #ddd">← → ⟳'
            f'<div style="flex:1;height:28px;border-radius:14px;background:#F1F3F4;display:flex;align-items:center;padding:0 12px;font-size:12px;color:#222">{ic("lock", 12)}&nbsp; {url}<span style="margin-left:auto;color:{st};font-size:15px">{"★" if star else "☆"}</span></div>'
            f'<span style="font-size:18px">⋮</span></div>'
            f'<div style="height:{h}px;position:relative;overflow:hidden">{content}{menu_html}</div></div>')


GOOGLE = ('<div style="text-align:center;padding-top:60px"><div style="font:600 44px Inter;letter-spacing:-1px"><span style="color:#4285F4">G</span><span style="color:#EA4335">o</span><span style="color:#FBBC05">o</span><span style="color:#4285F4">g</span><span style="color:#34A853">l</span><span style="color:#EA4335">e</span></div>'
          '<div style="width:440px;height:38px;margin:18px auto;border:1px solid #ddd;border-radius:19px;display:flex;align-items:center;padding:0 14px;color:#888;font-size:12px">🔍&nbsp; Tìm trên Google hoặc nhập một URL<span style="margin-left:auto">🎤</span></div>'
          '<span class="btn" style="background:#F8F9FA;border-color:#eee">Tìm với Google</span></div>')


@shot('lt-chrome', 860)
def _():
    b = browser(GOOGLE)
    ann = (lbl(250, 6, 'Thẻ (tab) – nút + mở thẻ mới', 150, 40) + lbl(10, 100, 'Lùi · Tiến · Tải lại', 40, 70) + lbl(330, 120, 'Thanh địa chỉ: gõ URL hoặc từ khóa', 300, 70) +
           lbl(640, 110, '☆ Đánh dấu trang', 785, 70) + lbl(680, 160, '⋮ Menu, Cài đặt', 820, 72) + lbl(560, 6, 'Thu nhỏ · Phóng to · Đóng', 790, 38))
    return f'<div style="position:relative;padding:22px 16px 0 0">{b}{ann}</div>'


@shot('lt-bookmark', 820)
def _():
    pop = (f'<div style="position:absolute;right:36px;top:4px;width:330px;background:#fff;border-radius:8px;box-shadow:0 4px 16px rgba(0,0,0,.3);padding:14px 16px;font-size:12px;z-index:6">'
           f'<div style="font-size:14px;font-weight:600;margin-bottom:10px">Đã thêm dấu trang</div>'
           + row(lab('Tên', 60), tx('Google', 220, 1)) + row(lab('Thư mục', 60), combo('Thanh dấu trang', 220, 2)) +
           '<div style="display:flex;gap:8px;justify-content:flex-end;margin-top:12px"><span class="btn">Xóa</span><span class="btn">Chỉnh sửa...</span><span class="btn def hl"><span class="bd">3</span>Xong</span></div></div>')
    return browser(GOOGLE, star=True, menu_html=pop, h=300)


@shot('lt-clear-data', 560)
def _():
    body = (row(lab('Phạm vi thời gian', 120), combo('Từ trước đến nay', 200, 1)) + '<div style="height:8px"></div>' +
            row(chk('Lịch sử duyệt web', True, 2)) + '<div style="color:#666;margin:-2px 0 6px 20px;font-size:11px">Xóa lịch sử khỏi tất cả các thiết bị đã đồng bộ hóa</div>' +
            row(chk('Cookie và các dữ liệu khác của trang web', True)) + '<div style="color:#666;margin:-2px 0 6px 20px;font-size:11px">Đăng xuất bạn khỏi hầu hết các trang web</div>' +
            row(chk('Tệp và hình ảnh được lưu trong bộ nhớ đệm', True)) + '<div style="color:#666;margin:-2px 0 6px 20px;font-size:11px">Giải phóng bộ nhớ; một số trang có thể tải chậm hơn ở lần tới</div>')
    d = dlg('Xóa dữ liệu duyệt web', '<div class="dtabs"><span class="on">Cơ bản</span><span>Nâng cao</span></div>' + body, 520, bts=('Xóa dữ liệu', 'Hủy'), hl_ok=3)
    return d


@shot('lt-history', 820)
def _():
    items = [('15:42', 'Hàm VLOOKUP – Hỗ trợ của Microsoft', 'support.microsoft.com', True), ('15:30', 'Google', 'www.google.com', True), ('14:05', 'Cổng thông tin sinh viên', 'portal.truong.edu.vn', False), ('09:12', 'Từ điển Anh – Việt', 'tratu.example.vn', False)]
    rows = ''.join(f'<div style="display:flex;align-items:center;gap:12px;padding:8px 12px;border-top:1px solid #eee;{"background:#E8F0FE" if s else ""}">{chk("", s)}<span style="color:#666;width:40px">{t}</span><span style="flex:1">{n} <span style="color:#888">{u}</span></span>⋮</div>' for t, n, u, s in items)
    head = f'<div style="display:flex;align-items:center;padding:10px 14px;background:#1A73E8;color:#fff;font-size:13px"><span>2 mục đã được chọn</span><span style="margin-left:auto" class="hl"><span class="bd">2</span>&nbsp;Xóa&nbsp;</span></div>'
    c = (f'<div style="display:flex;height:100%"><div style="width:170px;padding:14px;font-size:12px;color:#1A73E8;border-right:1px solid #eee"><b>Lịch sử</b><br><br>Các thẻ từ thiết bị khác<br><br>Xóa dữ liệu duyệt web</div>'
         f'<div style="flex:1;padding:12px;font-size:12px">{head}<div style="padding:8px 12px;font-weight:600">Hôm nay – Thứ Năm, 10 tháng 12, 2026</div>'
         f'<div class="hl" style="display:block"><span class="bd">1</span>{rows}</div></div></div>')
    return browser(c, url='chrome://history', h=300)


@shot('lt-email', 640)
def _():
    r = lambda a, b, n=None: f'<div style="display:flex;gap:10px;padding:8px 12px;border-bottom:1px solid #eee;position:relative" class="{"hl" if n else ""}">{badge(n)}<span style="color:#666;width:60px">{a}</span><span>{b}</span></div>'
    body = (r('Đến', 'banhoc@gmail.com, giangvien@truong.edu.vn', 1) + r('Cc / Bcc', 'lop.rhm1@gmail.com', 2) + r('Tiêu đề', 'Nộp bài thực hành Tin học – Nhóm 3', 3) +
            '<div style="padding:12px;height:130px;line-height:1.5" class="hl"><span class="bd">4</span>Kính gửi Cô,<br>Nhóm 3 xin gửi bài thực hành Word và Excel trong tệp đính kèm.<br>Trân trọng.</div>' +
            '<div style="padding:6px 12px"><span style="background:#F1F3F4;border-radius:4px;padding:4px 8px">📎 BaiThucHanh_Nhom3.docx (45 KB)</span></div>' +
            '<div style="display:flex;align-items:center;gap:14px;padding:10px 12px"><span class="hl" style="background:#0B57D0;color:#fff;border-radius:16px;padding:6px 18px"><span class="bd">6</span>Gửi</span><span class="hl" style="font-size:16px"><span class="bd">5</span>📎</span><span style="color:#666">Đính kèm tệp</span></div>')
    return (f'<div style="padding:12px"><div style="width:620px;{S_CSS};border-radius:8px 8px 0 0;font-size:12px"><div style="background:#F2F6FC;padding:8px 12px;border-radius:8px 8px 0 0;font-weight:600;display:flex">Thư mới<span style="margin-left:auto">– ⤢ ✕</span></div>{body}</div></div>')
