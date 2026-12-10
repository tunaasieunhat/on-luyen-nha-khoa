# Bộ vẽ giao diện mô phỏng Microsoft Office 2010 (Word, Excel, PowerPoint) + hộp thoại Windows 7
# để làm hình hướng dẫn từng bước cho giáo trình "Ôn thi chứng chỉ Tin học cơ bản".
# Hình là MÔ PHỎNG (không phải ảnh chụp Office thật). Khoanh đỏ + số thứ tự = chỗ cần bấm.
import os, re, html
E = lambda s: html.escape(str(s), quote=False)
ICONS = os.environ.get('LUCIDE', '/home/claude/work261/node_modules/lucide-static/icons')
_ic = {}


def ic(name, sz=16, col=None):
    if name not in _ic:
        p = f'{ICONS}/{name}.svg'
        s = open(p).read() if os.path.exists(p) else open(f'{ICONS}/square.svg').read()
        s = re.sub(r'<!--.*?-->', '', s, flags=re.S).strip()
        _ic[name] = s
    s = _ic[name]
    s = re.sub(r'width="\d+"', f'width="{sz}"', s, 1); s = re.sub(r'height="\d+"', f'height="{sz}"', s, 1)
    if col: s = s.replace('stroke="currentColor"', f'stroke="{col}"')
    return s


APP = {'word': ('Microsoft Word', '#2B579A', 'W', ['File', 'Home', 'Insert', 'Page Layout', 'References', 'Mailings', 'Review', 'View']),
       'excel': ('Microsoft Excel', '#217346', 'X', ['File', 'Home', 'Insert', 'Page Layout', 'Formulas', 'Data', 'Review', 'View']),
       'ppt': ('Microsoft PowerPoint', '#C43E1C', 'P', ['File', 'Home', 'Insert', 'Design', 'Transitions', 'Animations', 'Slide Show', 'Review', 'View'])}

CSS = r'''
*{box-sizing:border-box}
body{margin:0;padding:14px;background:#fff;font-family:Inter,'DejaVu Sans',sans-serif;font-size:11.5px;color:#1e1e1e}
#s{display:inline-block}
.hl{overflow:visible!important;outline:2.6px solid #E0201B!important;outline-offset:1px;border-radius:3px;position:relative;z-index:3}
.hl>.bd{position:absolute;top:-11px;left:-11px;width:19px;height:19px;border-radius:50%;background:#E0201B;color:#fff;font:700 11px/19px Inter,sans-serif;text-align:center;z-index:9;box-shadow:0 1px 2px rgba(0,0,0,.4)}
.hlb{background:#FDE5A6!important}
/* cửa sổ ứng dụng */
.win{border:1px solid #8DA4C4;background:#fff;box-shadow:0 2px 10px rgba(0,0,0,.25);overflow:hidden}
.tb{height:28px;background:linear-gradient(#E3EBF6,#CFDCEE);display:flex;align-items:center;padding:0 6px;gap:6px;border-bottom:1px solid #B8C9E0}
.tb .lg{width:18px;height:18px;border-radius:2px;color:#fff;font:700 12px/18px Inter;text-align:center}
.tb .qa{display:flex;gap:4px;color:#3B5A86}
.tb .tt{flex:1;text-align:center;color:#2b2b2b;font-size:12px}
.tb .wb{display:flex;gap:0}.tb .wb span{width:26px;height:18px;display:flex;align-items:center;justify-content:center;color:#333}
.tb .wb span.x{background:#C9483F;color:#fff;width:40px;border-radius:0 0 3px 3px}
.tabs{display:flex;align-items:flex-end;height:25px;background:linear-gradient(#DCE6F4,#D5E1F2);padding:0 4px;gap:1px}
.tabs span{padding:4px 11px 4px;color:#1e395b;border:1px solid transparent;border-bottom:none;border-radius:3px 3px 0 0;white-space:nowrap}
.tabs span.f{color:#fff;font-weight:600;border-radius:3px 3px 0 0;padding:4px 14px}
.tabs span.on{background:#F8FBFF;border-color:#A9BCD6;color:#15283f}
.tabs span.ctx{background:linear-gradient(#FBE9A8,#F7DB7A);border-color:#E3BE52;color:#5a4200;font-size:10.5px}
.tabs span.ctxh{background:none;color:#7b5c00;font-size:10px;padding:4px 4px;font-weight:600}
.rib{display:flex;background:linear-gradient(#F8FBFF,#E4EDF9);border-top:1px solid #A9BCD6;border-bottom:1px solid #A9BCD6;min-height:92px}
.grp{display:flex;flex-direction:column;border-right:1px solid #C5D3E6;padding:3px 4px 0}
.grp .gb{flex:1;display:flex;align-items:flex-start;gap:2px}
.grp .gn{text-align:center;color:#3d5778;font-size:10.5px;padding:2px 0 3px;display:flex;justify-content:center;align-items:center;gap:6px}
.grp .gn .lc{width:9px;height:9px;border:1px solid #6d86a8;font-size:7px;line-height:6px;color:#456}
.bb{display:flex;flex-direction:column;align-items:center;justify-content:flex-start;padding:3px 4px;min-width:42px;max-width:66px;text-align:center;line-height:1.15;color:#1b2b40;border:1px solid transparent;border-radius:2px}
.bb .i{height:32px;display:flex;align-items:center;justify-content:center}
.col{display:flex;flex-direction:column;gap:1px;padding-top:1px}
.sb{display:flex;align-items:center;gap:4px;padding:2px 4px;white-space:nowrap;color:#1b2b40;border:1px solid transparent;border-radius:2px;min-height:21px}
.ib{display:inline-flex;align-items:center;justify-content:center;width:22px;height:21px;border:1px solid transparent;border-radius:2px;color:#1b2b40;font-weight:700}
.irow{display:flex;gap:1px}
.cmb{white-space:nowrap;overflow:hidden;display:inline-flex;align-items:center;justify-content:space-between;border:1px solid #A9BCD6;background:#fff;height:20px;padding:0 3px 0 5px;font-size:11px;gap:4px}
.dd{font-size:7px;color:#555}
.gal{display:flex;gap:3px;border:1px solid #C5D3E6;background:#fff;padding:3px;align-items:center}
.gal .it{border:1px solid #ccd;display:flex;align-items:center;justify-content:center;font-size:9px;overflow:hidden;position:relative}
.body{background:#ABBAD0;position:relative;overflow:hidden}
.sbar{height:22px;background:linear-gradient(#DCE6F4,#C9D7EB);border-top:1px solid #A9BCD6;display:flex;align-items:center;padding:0 8px;gap:14px;color:#2d4566;font-size:10.5px}
/* trang giấy */
.paper{background:#fff;box-shadow:0 0 0 1px #9aa8bd,0 2px 6px rgba(0,0,0,.25);margin:14px auto;font-family:'Liberation Serif','Times New Roman',serif;color:#000}
/* hộp thoại Windows 7 */
.dlg{display:inline-block;border:1px solid #6E85A6;border-radius:6px 6px 3px 3px;background:#F0F0F0;box-shadow:0 4px 16px rgba(0,0,0,.35);overflow:hidden;vertical-align:top}
.dlg .dt{height:27px;background:linear-gradient(#DCE8F6,#C2D6EE);display:flex;align-items:center;padding:0 4px 0 9px;color:#1b1b1b;font-size:12px;border-bottom:1px solid #A7BCD8}
.dlg .dt .t{flex:1}.dlg .dt .q{width:20px;height:17px;border:1px solid #93A6C2;border-radius:3px;display:flex;align-items:center;justify-content:center;font-size:10px;margin-right:3px;background:#E8F0FA}
.dlg .dt .x{width:38px;height:17px;background:linear-gradient(#E7998E,#C9483F);border-radius:3px;color:#fff;display:flex;align-items:center;justify-content:center;font-size:11px;border:1px solid #9C3B33}
.dlg .db{padding:9px 11px 10px}
.dtabs{display:flex;gap:0;border-bottom:1px solid #A0A0A0;margin-bottom:8px;padding-left:2px}
.dtabs span{padding:3px 10px;border:1px solid #A0A0A0;border-bottom:none;background:#E3E3E3;margin-right:-1px;position:relative;top:1px}
.dtabs span.on{background:#F0F0F0;padding-top:5px;top:1px;z-index:2;border-bottom:1px solid #F0F0F0}
.fs{border:1px solid #CFCFCF;border-radius:3px;padding:10px 8px 7px;margin:9px 0 6px;position:relative}
.fs>.lg2{position:absolute;top:-8px;left:7px;background:#F0F0F0;padding:0 3px;color:#1C4E9B}
.row{display:flex;align-items:center;gap:7px;margin:4px 0;flex-wrap:nowrap}
.lab{white-space:nowrap}
.tx{display:inline-flex;align-items:center;height:21px;border:1px solid #ABADB3;background:#fff;padding:0 5px;font-size:11.5px;white-space:nowrap;overflow:hidden}
.spn{display:inline-flex;align-items:stretch;height:21px;border:1px solid #ABADB3;background:#fff}
.spn .v{padding:0 5px;display:flex;align-items:center;font-size:11.5px}
.spn .ar{width:13px;border-left:1px solid #ccc;display:flex;flex-direction:column;font-size:6px;line-height:9.5px;text-align:center;color:#444;background:#f4f4f4}
.cb{display:inline-flex;align-items:center;gap:5px;white-space:nowrap}
.cb i{width:13px;height:13px;border:1px solid #8F8F8F;background:#fff;display:inline-flex;align-items:center;justify-content:center;font-style:normal;font-size:10px;color:#1b3e8a;font-weight:700}
.rd i{border-radius:50%}.rd i b{width:7px;height:7px;border-radius:50%;background:#2a59b0}
.btn{display:inline-flex;align-items:center;justify-content:center;height:23px;min-width:75px;padding:0 9px;border:1px solid #707070;border-radius:3px;background:linear-gradient(#F2F2F2,#DDDDDD);white-space:nowrap}
.btn.def{border-color:#3C7FB1;box-shadow:inset 0 0 0 1px #9ED6F7}
.bts{display:flex;justify-content:flex-end;gap:7px;margin-top:10px}
.lst{border:1px solid #ABADB3;background:#fff;overflow:hidden}
.lst div{padding:1px 5px;white-space:nowrap}.lst div.on{background:#3399FF;color:#fff}
.prev{border:1px solid #ABADB3;background:#fff;display:flex;align-items:center;justify-content:center}
/* menu chuột phải */
.mnu{display:inline-block;background:#F5F5F5;border:1px solid #979797;box-shadow:2px 3px 6px rgba(0,0,0,.3);padding:2px;min-width:180px;vertical-align:top}
.mnu div{padding:3px 22px 3px 28px;position:relative;white-space:nowrap}
.mnu div.sep{height:1px;padding:0;margin:3px 2px 3px 26px;background:#D5D5D5}
.mnu div .mi{position:absolute;left:6px;top:3px}
.mnu div.sub::after{content:'▸';position:absolute;right:6px;font-size:10px}
/* Excel */
.fbar{display:flex;align-items:center;gap:4px;height:24px;background:#fff;border-bottom:1px solid #C5D3E6;padding:0 4px}
.fbar .nb{width:70px;height:19px;border:1px solid #ABADB3;padding:0 4px;display:flex;align-items:center;font-size:11px}
.fbar .fx{color:#666;font-style:italic;font-family:'Liberation Serif',serif;font-size:13px;padding:0 6px;border-right:1px solid #ddd;border-left:1px solid #ddd}
.fbar .fv{flex:1;height:19px;border:1px solid #ABADB3;padding:0 5px;display:flex;align-items:center;font-family:Carlito,'Liberation Sans',sans-serif;font-size:12px;white-space:nowrap;overflow:hidden}
table.xl{border-collapse:collapse;font-family:Carlito,'Liberation Sans',sans-serif;font-size:12px;background:#fff;table-layout:fixed}
table.xl td{border:1px solid #D4D4D4;height:19px;padding:0 3px;white-space:nowrap;overflow:hidden}
table.xl td.h{background:linear-gradient(#F8F8F8,#E4E8EE);color:#333;text-align:center;font-family:Inter,sans-serif;font-size:10.5px;border-color:#B6BCC6}
table.xl td.hs{background:linear-gradient(#F9DA9C,#F1C15F);color:#000}
table.xl td.sel{outline:2px solid #1E1E1E;outline-offset:-2px}
table.xl td.rng{background:#DCE6F4}
table.xl td.bd{border:1px solid #444}
table.xl td.c{text-align:center}table.xl td.r{text-align:right}table.xl td.b{font-weight:700}
.sheets{height:21px;background:linear-gradient(#DCE6F4,#C9D7EB);display:flex;align-items:flex-end;padding-left:60px;gap:2px;font-size:10.5px}
.sheets span{padding:2px 12px;background:#E6EDF7;border:1px solid #A9BCD6;border-top:none}.sheets span.on{background:#fff;font-weight:600}
/* PowerPoint */
.slide{position:relative;overflow:hidden;font-family:Carlito,'Liberation Sans',sans-serif;box-shadow:0 0 0 1px #8a99b0,0 2px 6px rgba(0,0,0,.25);background:#fff}
.pane{background:#fff;border-right:1px solid #A9BCD6;padding:6px}
.thumb{border:1px solid #bbb;margin:4px 0 8px 14px;position:relative}
.thumb::before{content:attr(data-n);position:absolute;left:-13px;top:0;font-size:10px;color:#444}
.cap{font-family:Inter,sans-serif;font-size:11px;color:#444;margin-top:5px}
.arrow{font-size:22px;color:#E0201B;font-weight:700;display:inline-block;margin:0 6px;vertical-align:middle}
'''


def badge(n):
    return '' if (n is None or n is True or n == '') else f'<span class="bd">{n}</span>'


def H(content, n=None, cls=''):
    """bọc nội dung bằng khung đỏ + số thứ tự"""
    return f'<span class="hl {cls}" style="display:inline-flex">{badge(n)}{content}</span>'


def hlattr(b):
    v = b.get('hl')
    return (' hl', badge(v)) if v is not None and v is not False else ('', '')


# ---------- nút ribbon ----------
def big(t, i, hl=None, dd=False, col=None, w=None):
    c, bd = hlattr({'hl': hl})
    st = f' style="min-width:{w}px"' if w else ''
    return f'<div class="bb{c}"{st}>{bd}<div class="i">{ic(i, 30, col or "#2F5C9A")}</div><div>{E(t)}{" <span class=dd>▼</span>" if dd else ""}</div></div>'


def small(t, i, hl=None, dd=False, col=None):
    c, bd = hlattr({'hl': hl})
    return f'<div class="sb{c}">{bd}{ic(i, 14, col or "#2F5C9A")}<span>{E(t)}</span>{"<span class=dd>▼</span>" if dd else ""}</div>'


def ibtn(i, hl=None, txt=None, col=None, dd=False):
    c, bd = hlattr({'hl': hl})
    inner = f'<span style="font-family:Liberation Serif,serif;font-size:13px">{txt}</span>' if txt else ic(i, 14, col or '#2F5C9A')
    return f'<span class="ib{c}">{bd}{inner}{"<span class=dd>▼</span>" if dd else ""}</span>'


def cmb(v, w=90, hl=None):
    c, bd = hlattr({'hl': hl})
    return f'<span class="cmb{c}" style="width:{w}px">{bd}<span>{E(v)}</span><span class="dd">▼</span></span>'


def col(*items):
    return '<div class="col">' + ''.join(items) + '</div>'


def irow(*items):
    return '<div class="irow">' + ''.join(items) + '</div>'


def grp(name, *items, launcher=False, hl_l=None):
    lc = ''
    if launcher:
        lc = '<span class="lc">↘</span>'
        if hl_l is not None: lc = f'<span class="lc hl" style="width:13px;height:13px">{badge(hl_l)}↘</span>'
    return f'<div class="grp"><div class="gb">{"".join(items)}</div><div class="gn">{E(name)}{lc}</div></div>'


def gallery(items, w=60, h=44, hl_i=None, hl=None, more=True):
    out = []
    for k, it in enumerate(items):
        inner, st = (it if isinstance(it, tuple) else (it, ''))
        c = ' hl' if k == hl_i else ''
        out.append(f'<div class="it{c}" style="width:{w}px;height:{h}px;{st}">{badge(hl) if k == hl_i else ""}{inner}</div>')
    if more: out.append('<div style="display:flex;flex-direction:column;font-size:8px;color:#456;gap:6px;padding:0 2px">▲<br>▼<br>⊽</div>')
    return '<div class="gal">' + ''.join(out) + '</div>'


# ---------- ribbon theo ứng dụng ----------
def ribbon_word_home(hl=None):
    hl = hl or {}
    g = lambda k: hl.get(k)
    return [
        grp('Clipboard', big('Paste', 'clipboard-paste', g('paste'), True), col(small('Cut', 'scissors', g('cut')), small('Copy', 'copy', g('copy')), small('Format Painter', 'paintbrush', g('fp'))), launcher=True),
        grp('Font', col(irow(cmb(hl.get('fontv', 'Times New Roman'), 118, g('font')), cmb(hl.get('sizev', '13'), 38, g('size')), ibtn('a-large-small'), ibtn('a-arrow-down'), ibtn('case-sensitive', g('case'), dd=True)),
                        irow(ibtn('bold', g('b'), txt='<b>B</b>'), ibtn('italic', g('i'), txt='<i>I</i>'), ibtn('underline', g('u'), txt='<u>U</u>', dd=True), ibtn('strikethrough', g('strike')), ibtn('subscript', g('sub')), ibtn('superscript', g('sup')),
                             ibtn('sparkles', g('effect'), col='#2F7BD0', dd=True), ibtn('highlighter', g('hlc'), col='#D9B600', dd=True), ibtn('baseline', g('fc'), col='#C00000', dd=True))), launcher=True, hl_l=g('fontdlg')),
        grp('Paragraph', col(irow(ibtn('list', g('bul'), dd=True), ibtn('list-ordered', g('num'), dd=True), ibtn('list-tree', dd=True), ibtn('indent-decrease'), ibtn('indent-increase'), ibtn('arrow-down-a-z', g('sort')), ibtn('pilcrow', g('show'))),
                             irow(ibtn('align-left', g('left')), ibtn('align-center', g('center')), ibtn('align-right', g('right')), ibtn('align-justify', g('just')), ibtn('baseline', g('ls'), txt='↕', dd=True), ibtn('paint-bucket', g('shade'), col='#E0A000', dd=True), ibtn('square-dashed', g('border'), dd=True))), launcher=True, hl_l=g('paradlg')),
        grp('Styles', gallery([('<b style="font-size:12px">AaBbCcDc</b><br><span style="font-size:8px">¶ Normal</span>', 'flex-direction:column'), ('<span style="font-size:12px">AaBbCcDc</span><br><span style="font-size:8px">¶ No Spaci…</span>', 'flex-direction:column'), ('<span style="font-size:14px;color:#1F3864">AaBbCc</span><br><span style="font-size:8px">Heading 1</span>', 'flex-direction:column')], 62, 46), big('Change Styles', 'type', None, True)),
        grp('Editing', col(small('Find', 'search', g('find'), True), small('Replace', 'replace', g('replace')), small('Select', 'mouse-pointer-2', g('select'), True))),
    ]


def ribbon_word_insert(hl=None):
    hl = hl or {}; g = lambda k: hl.get(k)
    return [
        grp('Pages', col(small('Cover Page', 'file-text', None, True), small('Blank Page', 'file'), small('Page Break', 'file-minus', g('break')))),
        grp('Tables', big('Table', 'table', g('table'), True)),
        grp('Illustrations', big('Picture', 'image', g('picture')), big('Clip Art', 'image-play', g('clip')), big('Shapes', 'shapes', g('shapes'), True), big('SmartArt', 'workflow', g('smart')), big('Chart', 'chart-column', g('chart')), big('Screenshot', 'monitor', None, True)),
        grp('Links', col(small('Hyperlink', 'link', g('link')), small('Bookmark', 'bookmark'), small('Cross-reference', 'link-2'))),
        grp('Header & Footer', col(small('Header', 'panel-top', g('header'), True), small('Footer', 'panel-bottom', g('footer'), True), small('Page Number', 'hash', g('pagenum'), True))),
        grp('Text', big('Text Box', 'text-cursor-input', g('textbox'), True), col(small('Quick Parts', 'blocks', None, True), small('WordArt', 'wand-sparkles', g('wordart'), True, '#2F7BD0'), small('Drop Cap', 'letter-text', g('dropcap'), True))),
        grp('Symbols', col(small('Equation', 'sigma', g('eq'), True), small('Symbol', 'omega', g('symbol'), True))),
    ]


def ribbon_word_layout(hl=None):
    hl = hl or {}; g = lambda k: hl.get(k)
    return [
        grp('Themes', big('Themes', 'palette', None, True)),
        grp('Page Setup', big('Margins', 'square-dashed-bottom', g('margins'), True), big('Orientation', 'rectangle-vertical', g('orient'), True), big('Size', 'file', g('size'), True), big('Columns', 'columns-2', g('columns'), True),
            col(small('Breaks', 'separator-horizontal', g('breaks'), True), small('Line Numbers', 'list-ordered', None, True), small('Hyphenation', 'minus', None, True)), launcher=True, hl_l=g('psdlg')),
        grp('Page Background', big('Watermark', 'droplet', g('wm'), True), big('Page Color', 'paint-bucket', g('pcolor'), True, '#E0A000'), big('Page Borders', 'square-dashed', g('pborder'))),
        grp('Paragraph', col(irow('<span class="lab" style="padding:2px">Indent</span>'), irow('<span style="width:38px;padding-left:2px">Left:</span>', '<span class="spn"><span class="v" style="white-space:nowrap">0 cm</span><span class="ar">▲<br>▼</span></span>'), irow('<span style="width:38px;padding-left:2px">Right:</span>', '<span class="spn"><span class="v" style="white-space:nowrap">0 cm</span><span class="ar">▲<br>▼</span></span>')),
            col(irow('<span class="lab" style="padding:2px">Spacing</span>'), irow('<span style="width:42px;padding-left:2px">Before:</span>', '<span class="spn"><span class="v" style="white-space:nowrap">0 pt</span><span class="ar">▲<br>▼</span></span>'), irow('<span style="width:42px;padding-left:2px">After:</span>', '<span class="spn"><span class="v" style="white-space:nowrap">0 pt</span><span class="ar">▲<br>▼</span></span>')), launcher=True),
        grp('Arrange', big('Position', 'layout-dashboard', g('pos'), True), big('Wrap Text', 'wrap-text', g('wrap'), True), col(small('Bring Forward', 'bring-to-front', None, True), small('Send Backward', 'send-to-back', None, True), small('Align', 'align-center-horizontal', None, True))),
    ]


def ribbon_excel_home(hl=None):
    hl = hl or {}; g = lambda k: hl.get(k)
    return [
        grp('Clipboard', big('Paste', 'clipboard-paste', g('paste'), True), col(small('Cut', 'scissors'), small('Copy', 'copy'), small('Format Painter', 'paintbrush', g('fp')))),
        grp('Font', col(irow(cmb('Times New Roman', 110, g('font')), cmb('12', 36, g('size')), ibtn('a-large-small'), ibtn('a-arrow-down')),
                        irow(ibtn('bold', g('b'), txt='<b>B</b>'), ibtn('italic', g('i'), txt='<i>I</i>'), ibtn('underline', g('u'), txt='<u>U</u>'), ibtn('square-dashed', g('border'), dd=True), ibtn('paint-bucket', g('fill'), col='#E0A000', dd=True), ibtn('baseline', g('fc'), col='#C00000', dd=True))), launcher=True),
        grp('Alignment', col(irow(ibtn('align-vertical-justify-start'), ibtn('align-vertical-justify-center', g('mid')), ibtn('align-vertical-justify-end'), ibtn('rotate-ccw', None, dd=True), small('Wrap Text', 'wrap-text', g('wrap'))),
                             irow(ibtn('align-left'), ibtn('align-center', g('center')), ibtn('align-right'), ibtn('indent-decrease'), ibtn('indent-increase'), small('Merge & Center', 'table-cells-merge', g('merge'), True))), launcher=True, hl_l=g('aligndlg')),
        grp('Number', col(irow(cmb('General', 100, g('numfmt'))), irow(ibtn('dollar-sign', None, dd=True), ibtn('percent', g('pct')), ibtn('x', None, txt=','), ibtn('x', None, txt='<small>.0←</small>'), ibtn('x', None, txt='<small>.00→</small>'))), launcher=True, hl_l=g('numdlg')),
        grp('Styles', big('Conditional Formatting', 'layout-grid', None, True, w=70), big('Format as Table', 'table', None, True), big('Cell Styles', 'paintbrush', None, True)),
        grp('Cells', col(small('Insert', 'table-rows-split', g('ins'), True), small('Delete', 'table-rows-split', g('del'), True), small('Format', 'table-properties', g('fmt'), True))),
        grp('Editing', col(small('AutoSum', 'sigma', g('sum'), True), small('Fill', 'arrow-down-to-line', None, True), small('Clear', 'eraser', None, True)), big('Sort & Filter', 'arrow-down-a-z', g('sortf'), True), big('Find & Select', 'search', None, True)),
    ]


def ribbon_excel_data(hl=None):
    hl = hl or {}; g = lambda k: hl.get(k)
    return [
        grp('Get External Data', big('From Access', 'database'), big('From Web', 'globe'), big('From Text', 'file-text'), big('Other Sources', 'database-zap', None, True)),
        grp('Connections', big('Refresh All', 'refresh-cw', None, True), col(small('Connections', 'link'), small('Properties', 'list'), small('Edit Links', 'link-2'))),
        grp('Sort & Filter', col(ibtn('arrow-down-a-z', g('az')), ibtn('arrow-down-z-a', g('za'))), big('Sort', 'arrow-down-wide-narrow', g('sort')), big('Filter', 'filter', g('filter')), col(small('Clear', 'filter-x'), small('Reapply', 'refresh-cw'), small('Advanced', 'funnel', g('adv')))),
        grp('Data Tools', big('Text to Columns', 'columns-2', None, w=58), big('Remove Duplicates', 'copy-x', None, w=62), col(small('Data Validation', 'check-check', None, True), small('Consolidate', 'combine'), small('What-If Analysis', 'circle-help', None, True))),
        grp('Outline', big('Group', 'group', None, True), big('Ungroup', 'ungroup', None, True), big('Subtotal', 'sigma-square', g('subtotal'))),
    ]


def ribbon_excel_insert(hl=None):
    hl = hl or {}; g = lambda k: hl.get(k)
    return [
        grp('Tables', big('PivotTable', 'table-2', None, True), big('Table', 'table')),
        grp('Illustrations', big('Picture', 'image', g('picture')), big('Clip Art', 'image-play'), big('Shapes', 'shapes', None, True), big('SmartArt', 'workflow'), big('Screenshot', 'monitor', None, True)),
        grp('Charts', big('Column', 'chart-column', g('column'), True), big('Line', 'chart-line', g('line'), True), big('Pie', 'chart-pie', g('pie'), True), big('Bar', 'chart-bar', g('bar'), True), col(small('Area', 'chart-area', None, True), small('Scatter', 'chart-scatter', None, True), small('Other Charts', 'chart-no-axes-combined', None, True)), launcher=True),
        grp('Text', big('Text Box', 'text-cursor-input'), big('Header & Footer', 'panel-top', None, w=56), big('WordArt', 'wand-sparkles', g('wordart'), True, '#2F7BD0'), col(small('Signature Line', 'pen-line', None, True), small('Object', 'box'))),
        grp('Symbols', col(small('Equation', 'sigma', None, True), small('Symbol', 'omega'))),
    ]


def ribbon_excel_formulas(hl=None):
    hl = hl or {}; g = lambda k: hl.get(k)
    return [
        grp('Function Library', big('Insert Function', 'square-function', g('fx'), w=52), big('AutoSum', 'sigma', g('sum'), True), big('Recently Used', 'star', None, True, w=52), big('Financial', 'circle-dollar-sign', None, True),
            big('Logical', 'circle-help', g('logical'), True), big('Text', 'type', g('text'), True), big('Date & Time', 'calendar', g('date'), True), big('Lookup & Reference', 'search', g('lookup'), True, w=60), big('Math & Trig', 'sigma-square', g('math'), True)),
        grp('Defined Names', big('Name Manager', 'tag', None, w=52), col(small('Define Name', 'tag', None, True), small('Use in Formula', 'tags', None, True), small('Create from Selection', 'table'))),
        grp('Formula Auditing', col(small('Trace Precedents', 'arrow-left-to-line'), small('Trace Dependents', 'arrow-right-to-line'), small('Remove Arrows', 'x', None, True)), col(small('Show Formulas', 'square-function', g('show')), small('Error Checking', 'triangle-alert', None, True), small('Evaluate Formula', 'calculator'))),
    ]


def ribbon_ppt_home(hl=None):
    hl = hl or {}; g = lambda k: hl.get(k)
    return [
        grp('Clipboard', big('Paste', 'clipboard-paste', None, True), col(small('Cut', 'scissors'), small('Copy', 'copy'), small('Format Painter', 'paintbrush', g('fp')))),
        grp('Slides', big('New Slide', 'gallery-vertical-end', g('new'), True), col(small('Layout', 'layout-template', g('layout'), True), small('Reset', 'rotate-ccw'), small('Section', 'rows-3', None, True))),
        grp('Font', col(irow(cmb('Calibri (Body)', 100, g('font')), cmb('28', 36, g('size')), ibtn('a-large-small'), ibtn('a-arrow-down'), ibtn('remove-formatting')),
                        irow(ibtn('bold', g('b'), txt='<b>B</b>'), ibtn('italic', g('i'), txt='<i>I</i>'), ibtn('underline', g('u'), txt='<u>U</u>'), ibtn('x', g('shadowt'), txt='<span style="text-shadow:1px 1px #999">S</span>'), ibtn('strikethrough'), ibtn('case-sensitive', None, dd=True), ibtn('baseline', g('fc'), col='#C00000', dd=True))), launcher=True),
        grp('Paragraph', col(irow(ibtn('list', g('bul'), dd=True), ibtn('list-ordered', g('num'), dd=True), ibtn('indent-decrease'), ibtn('indent-increase'), ibtn('arrow-up-down', None, dd=True)),
                             irow(ibtn('align-left', g('left')), ibtn('align-center', g('center')), ibtn('align-right'), ibtn('align-justify'), ibtn('columns-2', None, dd=True), small('Convert to SmartArt', 'workflow', g('tosmart'), True))), launcher=True),
        grp('Drawing', gallery(['▭', '○', '△', '⬠', '➝', '☆'], 20, 18, more=True), col(small('Arrange', 'layers', None, True), small('Quick Styles', 'palette', g('qs'), True)), col(small('Shape Fill', 'paint-bucket', g('sfill'), True, '#E0A000'), small('Shape Outline', 'square', g('sline'), True), small('Shape Effects', 'sparkles', None, True))),
    ]


def ribbon_ppt_insert(hl=None):
    hl = hl or {}; g = lambda k: hl.get(k)
    return [
        grp('Tables', big('Table', 'table', g('table'), True)),
        grp('Images', big('Picture', 'image', g('picture')), big('Clip Art', 'image-play', g('clip')), big('Screenshot', 'monitor', None, True), big('Photo Album', 'images', None, True)),
        grp('Illustrations', big('Shapes', 'shapes', g('shapes'), True), big('SmartArt', 'workflow', g('smart')), big('Chart', 'chart-column', g('chart'))),
        grp('Links', big('Hyperlink', 'link', g('link')), big('Action', 'mouse-pointer-click', g('action'))),
        grp('Text', big('Text Box', 'text-cursor-input', g('textbox')), big('Header & Footer', 'panel-top', g('hf'), w=56), big('WordArt', 'wand-sparkles', g('wordart'), True, '#2F7BD0'), col(small('Date & Time', 'calendar'), small('Slide Number', 'hash', g('slnum')), small('Object', 'box'))),
        grp('Symbols', col(small('Equation', 'sigma', None, True), small('Symbol', 'omega', g('symbol')))),
        grp('Media', big('Video', 'film', g('video'), True), big('Audio', 'volume-2', g('audio'), True)),
    ]


THEMES = {  # mô phỏng gần đúng màu các theme Office 2010 hay gặp trong đề
    'Office Theme': ('#FFFFFF', '#000000', '#4F81BD', 'linear-gradient(#fff,#fff)'),
    'Clarity': ('#FFFFFF', '#292934', '#93A299', 'linear-gradient(#ffffff,#f4f3ef)'),
    'Opulent': ('#FFFFFF', '#B13F9A', '#B83D68', 'linear-gradient(135deg,#ffffff 70%,#f3dcef)'),
    'Civic': ('#FFFFFF', '#646B86', '#D16349', 'linear-gradient(#ffffff 0%,#ffffff 30%,#D7D4C8 30%)'),
    'Flow': ('#FFFFFF', '#04617B', '#0F6FC6', 'linear-gradient(#e9f4fb,#ffffff)'),
    'Austin': ('#FFFFFF', '#3E3D2D', '#94C600', 'linear-gradient(#f3f8e2,#fff)'),
    'Apex': ('#FFFFFF', '#69676D', '#CEB966', 'linear-gradient(#fff,#f0eee8)'),
    'Aspect': ('#FFFFFF', '#323232', '#F07F09', 'linear-gradient(#fff,#fff)'),
    'Concourse': ('#FFFFFF', '#464646', '#2DA2BF', 'linear-gradient(#fff,#fff)'),
}


def theme_thumb(name, w=50, h=38):
    bg, fg, ac, grad = THEMES.get(name, THEMES['Office Theme'])
    return (f'<div style="width:100%;height:100%;background:{grad};position:relative">'
            f'<div style="position:absolute;left:4px;top:6px;font:700 13px Carlito;color:{fg}">Aa</div>'
            f'<div style="position:absolute;left:0;right:0;bottom:0;height:7px;display:flex">' +
            ''.join(f'<span style="flex:1;background:{c}"></span>' for c in (ac, fg, '#9BBB59', '#F79646')) + '</div></div>', 'padding:0')


def ribbon_ppt_design(hl=None, themes=None, sel=None):
    hl = hl or {}; g = lambda k: hl.get(k)
    themes = themes or ['Office Theme', 'Apex', 'Aspect', 'Austin', 'Civic', 'Clarity', 'Concourse', 'Flow']
    k = themes.index(sel) if sel in themes else None
    return [
        grp('Page Setup', big('Page Setup', 'file-cog', g('ps')), big('Slide Orientation', 'rectangle-vertical', g('orient'), True, w=58)),
        grp('Themes', gallery([theme_thumb(t) for t in themes], 50, 40, hl_i=k, hl=g('theme')), col(small('Colors', 'palette', g('colors'), True), small('Fonts', 'type', g('fonts'), True), small('Effects', 'sparkles', None, True))),
        grp('Background', col(small('Background Styles', 'paint-bucket', g('bgs'), True), small('Hide Background Graphics', 'square', g('hidebg'))), launcher=True, hl_l=g('fmtbg')),
    ]


def ribbon_ppt_trans(hl=None, sel=None):
    hl = hl or {}; g = lambda k: hl.get(k)
    names = ['None', 'Cut', 'Fade', 'Push', 'Wipe', 'Split', 'Reveal', 'Random Bars', 'Shape', 'Cube']
    k = names.index(sel) if sel in names else None
    items = [(f'<div style="display:flex;flex-direction:column;align-items:center;gap:1px">{ic("square-play", 18, "#C43E1C")}<span>{E(n)}</span></div>', '') for n in names]
    return [
        grp('Preview', big('Preview', 'play', None)),
        grp('Transition to This Slide', gallery(items, 46, 42, hl_i=k, hl=g('t')), big('Effect Options', 'settings-2', g('opt'), True, w=52)),
        grp('Timing', col(irow(small('Sound:', 'volume-2'), cmb('[No Sound]', 90)), irow(small('Duration:', 'clock'), '<span class="spn"><span class="v">01.00</span><span class="ar">▲<br>▼</span></span>'), small('Apply To All', 'copy-check', g('all'))),
            col('<div class="sb"><b style="font-weight:500">Advance Slide</b></div>', f'<div class="sb">{"<span class=cb><i>✓</i>On Mouse Click</span>"}</div>', '<div class="sb"><span class="cb"><i></i>After:</span> <span class="spn"><span class="v">00:00.00</span><span class="ar">▲<br>▼</span></span></div>')),
    ]


def ribbon_ppt_anim(hl=None, sel=None, kind='entr'):
    hl = hl or {}; g = lambda k: hl.get(k)
    sets = {'entr': (['Appear', 'Fade', 'Fly In', 'Float In', 'Split', 'Wipe', 'Shape', 'Wheel'], '#3A9B3A'),
            'emph': (['Pulse', 'Color Pulse', 'Teeter', 'Spin', 'Grow/Shrink', 'Desaturate', 'Darken'], '#D9A400'),
            'exit': (['Disappear', 'Fade', 'Fly Out', 'Float Out', 'Split', 'Wipe', 'Shape', 'Wheel'], '#C0392B')}
    names, c = sets[kind]
    k = names.index(sel) if sel in names else None
    items = [(f'<div style="display:flex;flex-direction:column;align-items:center;gap:1px">{ic("star", 18, c)}<span>{E(n)}</span></div>', '') for n in names]
    return [
        grp('Preview', big('Preview', 'play')),
        grp('Animation', gallery(items, 46, 42, hl_i=k, hl=g('a')), big('Effect Options', 'settings-2', g('opt'), True, w=52)),
        grp('Advanced Animation', big('Add Animation', 'star', g('add'), True, '#D9A400', w=56), col(small('Animation Pane', 'panel-right', g('pane')), small('Trigger', 'zap', None, True), small('Animation Painter', 'paintbrush'))),
        grp('Timing', col(irow(small('Start:', 'play'), cmb('On Click', 80, g('start'))), irow(small('Duration:', 'clock'), '<span class="spn"><span class="v">00.50</span><span class="ar">▲<br>▼</span></span>'), irow(small('Delay:', 'hourglass'), '<span class="spn"><span class="v">00.00</span><span class="ar">▲<br>▼</span></span>'))),
    ]


def window(app, tab, groups, body='', bh=0, w=900, title=None, ctx=None, status=None, fbar=None):
    name, color, letter, tabs = APP[app]
    title = title or {'word': 'Document1', 'excel': 'Book1', 'ppt': 'Presentation1'}[app]
    tb = (f'<div class="tb"><span class="lg" style="background:{color}">{letter}</span><span class="qa">{ic("save", 13)}{ic("undo-2", 13)}{ic("redo-2", 13)}</span>'
          f'<span class="tt">{E(title)} - {name}</span><span class="wb"><span>–</span><span>□</span><span class="x">✕</span></span></div>')
    ts = []
    for t in tabs:
        if t == 'File': ts.append(f'<span class="f{" hl" if tab == "File*" else ""}" style="background:{color}">File</span>'); continue
        on = t == tab.rstrip('*'); hl = tab.endswith('*') and on
        ts.append(f'<span class="{"on" if on else ""}{" hl" if hl else ""}">{badge(1) if hl else ""}{E(t)}</span>')
    if ctx:  # ('Table Tools', ['Design','Layout'], 'Layout', hlnum)
        hn, cts, con, chl = ctx
        ts.append(f'<span class="ctxh">{E(hn)}</span>')
        for t in cts:
            on = t == con
            ts.append(f'<span class="ctx{" on" if on else ""}{" hl" if on and chl else ""}">{badge(chl) if on and chl else ""}{E(t)}</span>')
    rib = '<div class="rib">' + ''.join(groups) + '</div>' if groups is not None else ''
    fb = fbar or ''
    bd = f'<div class="body" style="height:{bh}px">{body}</div>' if bh else body
    st = f'<div class="sbar">{status}</div>' if status else ''
    return f'<div class="win" style="width:{w}px">{tb}<div class="tabs">{"".join(ts)}</div>{rib}{fb}{bd}{st}</div>'


# ---------- hộp thoại ----------
def dlg(title, body, w=420, tabs=None, on=0, bts=('OK', 'Cancel'), hl_ok=None, extra_bts=''):
    th = ''
    if tabs:
        th = '<div class="dtabs">' + ''.join(f'<span class="{"on" if i == on else ""}">{E(t)}</span>' for i, t in enumerate(tabs)) + '</div>'
    b = ''
    if bts:
        bl = []
        for i, t in enumerate(bts):
            c = ' def' if i == 0 else ''
            if i == 0 and hl_ok is not None: bl.append(f'<span class="btn{c} hl">{badge(hl_ok)}{E(t)}</span>')
            else: bl.append(f'<span class="btn{c}">{E(t)}</span>')
        b = f'<div class="bts">{extra_bts}<span style="flex:1"></span>{"".join(bl)}</div>'
    return (f'<div class="dlg" style="width:{w}px"><div class="dt"><span class="t">{E(title)}</span><span class="q">?</span><span class="x">✕</span></div>'
            f'<div class="db">{th}{body}{b}</div></div>')


def tx(v, w=90, hl=None):
    c, bd = hlattr({'hl': hl})
    return f'<span class="tx{c}" style="width:{w}px">{bd}{E(v)}</span>'


def spin(v, w=70, hl=None):
    c, bd = hlattr({'hl': hl})
    return f'<span class="spn{c}" style="width:{w}px">{bd}<span class="v" style="flex:1">{E(v)}</span><span class="ar">▲<br>▼</span></span>'


def combo(v, w=120, hl=None):
    c, bd = hlattr({'hl': hl})
    return f'<span class="tx{c}" style="width:{w}px;justify-content:space-between;padding-right:2px">{bd}<span>{E(v)}</span><span style="font-size:8px;border-left:1px solid #ddd;padding:0 3px">▼</span></span>'


def chk(t, on=False, hl=None):
    c, bd = hlattr({'hl': hl})
    return f'<span class="cb{c}">{bd}<i>{"✓" if on else ""}</i>{E(t)}</span>'


def rad(t, on=False, hl=None):
    c, bd = hlattr({'hl': hl})
    return f'<span class="cb rd{c}">{bd}<i>{"<b></b>" if on else ""}</i>{E(t)}</span>'


def btn(t, hl=None, w=None):
    c, bd = hlattr({'hl': hl})
    st = f' style="min-width:{w}px"' if w else ''
    return f'<span class="btn{c}"{st}>{bd}{E(t)}</span>'


def lab(t, w=None):
    st = f' style="width:{w}px;display:inline-block"' if w else ''
    return f'<span class="lab"{st}>{t}</span>'


def row(*items, gap=7):
    return f'<div class="row" style="gap:{gap}px">' + ''.join(items) + '</div>'


def fs(legend, content):
    return f'<div class="fs"><span class="lg2">{E(legend)}</span>{content}</div>'


def lst(items, on=None, w=120, h=None, hl=None):
    c, bd = hlattr({'hl': hl})
    st = f'width:{w}px' + (f';height:{h}px' if h else '')
    return f'<div class="lst{c}" style="{st}">{bd}' + ''.join(f'<div class="{"on" if i == on else ""}">{E(t)}</div>' for i, t in enumerate(items)) + '</div>'


def menu(items, hl=None, n=None):
    """items: list of str ('-' = vạch ngăn, '>' cuối = có menu con); hl = chỉ số mục khoanh đỏ"""
    out = []
    for i, t in enumerate(items):
        if t == '-': out.append('<div class="sep"></div>'); continue
        sub = t.endswith('>'); t = t.rstrip('>')
        cls = ('sub ' if sub else '') + ('hl hlb' if i == hl else '')
        out.append(f'<div class="{cls}">{badge(n) if i == hl else ""}{E(t)}</div>')
    return '<div class="mnu">' + ''.join(out) + '</div>'


# ---------- Excel ----------
def colname(i):
    s = ''
    i += 1
    while i: i, r = divmod(i - 1, 26); s = chr(65 + r) + s
    return s


def grid(data, widths, r0=1, c0=0, sel=None, rng=None, hsel=None, merges=None, styles=None, hide_head=False):
    """data: list các dòng (list ô); ô = str/số hoặc dict(v=, cls=, st=, cs=colspan, rs=rowspan).
    sel=(r,c) ô chọn (chỉ số trong data); rng=((r1,c1),(r2,c2)) vùng tô xanh."""
    out = ['<table class="xl"><colgroup>' + ('' if hide_head else '<col style="width:30px">') + ''.join(f'<col style="width:{w}px">' for w in widths) + '</colgroup>']
    if not hide_head:
        out.append('<tr><td class="h"></td>' + ''.join(f'<td class="h{" hs" if hsel and (c0 + j) in hsel else ""}">{colname(c0 + j)}</td>' for j in range(len(widths))) + '</tr>')
    skip = set()
    for i, r in enumerate(data):
        cells = [] if hide_head else [f'<td class="h">{r0 + i}</td>']
        for j in range(len(widths)):
            if (i, j) in skip: continue
            v = r[j] if j < len(r) else ''
            d = v if isinstance(v, dict) else {'v': v}
            cls = d.get('cls', '').split()
            if isinstance(d.get('v'), (int, float)) and 'c' not in cls and 'l' not in cls: cls.append('r')
            if sel == (i, j): cls.append('sel')
            if rng and rng[0][0] <= i <= rng[1][0] and rng[0][1] <= j <= rng[1][1] and sel != (i, j): cls.append('rng')
            cs, rs = d.get('cs', 1), d.get('rs', 1)
            for a in range(rs):
                for b in range(cs):
                    if a or b: skip.add((i + a, j + b))
            val = d.get('v', '')
            if isinstance(val, float): val = f'{val:,.2f}'.rstrip('0').rstrip('.') if val % 1 else f'{int(val):,}'
            elif isinstance(val, int): val = f'{val:,}' if d.get('sep', True) and abs(val) >= 10000 else str(val)
            hl = d.get('hl')
            attrs = f' colspan="{cs}"' if cs > 1 else ''
            attrs += f' rowspan="{rs}"' if rs > 1 else ''
            st = d.get('st', '')
            if hl is not None: cls.append('hlcell'); st += ';outline:2.6px solid #E0201B;outline-offset:-2px;position:relative'
            cells.append(f'<td class="{" ".join(cls)}"{attrs} style="{st}">{badge(hl) if hl is not None else ""}{E(val) if not d.get("raw") else val}</td>')
        out.append('<tr>' + ''.join(cells) + '</tr>')
    out.append('</table>')
    return ''.join(out)


def fbar(namebox, formula, hl=None):
    fv = f'<span class="fv hl" style="display:flex">{badge(hl)}{E(formula)}</span>' if hl is not None else f'<span class="fv">{E(formula)}</span>'
    return f'<div class="fbar"><span class="nb">{E(namebox)}</span><span class="fx">fx</span>{fv}</div>'


def sheets(on='Sheet1'):
    return '<div class="sheets">' + ''.join(f'<span class="{"on" if s == on else ""}">{s}</span>' for s in ('Sheet1', 'Sheet2', 'Sheet3')) + '</div>'


def page(body, w=560, pad='34px 40px', fs=13):
    return f'<div class="paper" style="width:{w}px;padding:{pad};font-size:{fs}px;line-height:1.35">{body}</div>'


def doc_html(inner, w=900, extra=''):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}{extra}</style></head>'
            f'<body><div id="s">{inner}</div></body></html>')


def cap(t):
    return f'<div class="cap">{t}</div>'


def hstack(*items, gap=14, align='flex-start'):
    return f'<div style="display:flex;gap:{gap}px;align-items:{align}">' + ''.join(items) + '</div>'


def vstack(*items, gap=10):
    return f'<div style="display:flex;flex-direction:column;gap:{gap}px">' + ''.join(items) + '</div>'


ARROW = '<span class="arrow">➜</span>'


SHOTS = {}


def shot(name, w=900):
    def deco(f): SHOTS[name] = (f, w); return f
    return deco
