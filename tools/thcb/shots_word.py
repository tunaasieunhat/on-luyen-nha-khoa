# Hình kỹ năng Word 2010
from ui import *

DOCBODY = page('<p style="margin:0">Đây là văn bản mẫu…</p>', 520, '30px 40px')


@shot('w-pagesetup-1')
def _():
    return window('word', 'Page Layout*', ribbon_word_layout({'psdlg': 2}), '', 0)


@shot('w-pagesetup-2', 470)
def _():
    b = (fs('Margins', row(lab('Top:', 50), spin('2 cm', 90, 1), lab('Bottom:', 55), spin('2 cm', 90, 2)) +
            row(lab('Left:', 50), spin('2.5 cm', 90, 3), lab('Right:', 55), spin('2 cm', 90, 4)) +
            row(lab('Gutter:', 50), spin('0 cm', 90), lab('Gutter position:', 95), combo('Left', 70))) +
         fs('Orientation', row(f'<span class="prev" style="width:34px;height:42px">{ic("file", 26)}</span>', rad('Portrait', True), f'<span class="prev" style="width:42px;height:34px">{ic("rectangle-horizontal", 26)}</span>', rad('Landscape'))) +
         fs('Preview', row(lab('Apply to:'), combo('Whole document', 140))))
    return dlg('Page Setup', b, 440, ['Margins', 'Paper', 'Layout'], 0, hl_ok=5, extra_bts=btn('Set As Default'))


def para_dlg(al='Justified', before='3 pt', after='3 pt', ls='Multiple', at='1.2', special='(none)', by='', hl=None):
    hl = hl or {}
    b = (fs('General', row(lab('Alignment:', 80), combo(al, 120, hl.get('al'))) + row(lab('Outline level:', 80), combo('Body Text', 120))) +
         fs('Indentation', row(lab('Left:', 50), spin('0 cm', 80), lab('Special:', 60), lab('By:', 30)) +
            row(lab('Right:', 50), spin('0 cm', 80), combo(special, 100, hl.get('sp')), spin(by, 70, hl.get('by')))) +
         fs('Spacing', row(lab('Before:', 50), spin(before, 80, hl.get('b')), lab('Line spacing:', 85), lab('At:', 30)) +
            row(lab('After:', 50), spin(after, 80, hl.get('a')), combo(ls, 100, hl.get('ls')), spin(at, 70, hl.get('at'))) +
            row(chk("Don't add space between paragraphs of the same style"))) +
         fs('Preview', '<div class="prev" style="height:46px;font-size:7px;color:#999;padding:4px;align-items:flex-start;justify-content:flex-start">Previous Paragraph… <b style="color:#000">Sample Text Sample Text Sample Text</b>…</div>'))
    return dlg('Paragraph', b, 440, ['Indents and Spacing', 'Line and Page Breaks'], 0, hl_ok=hl.get('ok'), extra_bts=btn('Tabs...', hl.get('tabs')) + btn('Set As Default', hl.get('def')))


@shot('w-para-dlg', 470)
def _():
    return para_dlg(hl={'al': 1, 'b': 2, 'a': 3, 'ls': 4, 'at': 5, 'ok': 6})


@shot('w-pagesetup-3', 470)
def _():
    b = (fs('Paper size', row(combo('A4', 160, 1)) + row(lab('Width:', 50), spin('21 cm', 90)) + row(lab('Height:', 50), spin('29.7 cm', 90))) +
         fs('Paper source', row(lab('First page:', 120), lab('Other pages:')) + row(lst(['Default tray', 'Auto Select'], 0, 170, 48), lst(['Default tray', 'Auto Select'], 0, 170, 48))) +
         fs('Preview', row(lab('Apply to:'), combo('Whole document', 140))))
    return dlg('Page Setup', b, 440, ['Margins', 'Paper', 'Layout'], 1, hl_ok=2, extra_bts=btn('Print Options...'))


def font_dlg(font='Times New Roman', style='Regular', size='13', hl=None, eff=None):
    hl = hl or {}; eff = eff or {}
    b = (row(f'<div>{lab("Font:")}<br>{tx(font, 170, hl.get("font"))}{lst([font, "Times New Roman", "Arial", "Tahoma", "Wingdings"], 0, 170, 70)}</div>',
             f'<div>{lab("Font style:")}<br>{tx(style, 100, hl.get("style"))}{lst(["Regular", "Italic", "Bold", "Bold Italic"], ["Regular", "Italic", "Bold", "Bold Italic"].index(style) if style in ["Regular", "Italic", "Bold", "Bold Italic"] else None, 100, 70)}</div>',
             f'<div>{lab("Size:")}<br>{tx(size, 60, hl.get("size"))}{lst(["10", "11", "12", "13", "14"], ["10", "11", "12", "13", "14"].index(size) if size in ["10", "11", "12", "13", "14"] else None, 60, 70)}</div>', gap=10) +
         row(f'<div>{lab("Font color:")}<br>{combo("Automatic", 110, hl.get("color"))}</div>', f'<div>{lab("Underline style:")}<br>{combo(eff.get("ul", "(none)"), 110, hl.get("ul"))}</div>', f'<div>{lab("Underline color:")}<br>{combo("Automatic", 110)}</div>') +
         fs('Effects', row(chk('Strikethrough', eff.get('strike')), chk('Small caps', eff.get('sc'))) + row(chk('Double strikethrough'), chk('All caps', eff.get('caps'), hl.get('caps'))) +
            row(chk('Superscript', eff.get('sup'), hl.get('sup')), chk('Hidden')) + row(chk('Subscript', eff.get('sub'), hl.get('sub')))) +
         fs('Preview', f'<div class="prev" style="height:40px;font-family:Liberation Serif;font-size:18px">{E(font)}</div>'))
    return dlg('Font', b, 440, ['Font', 'Advanced'], 0, hl_ok=hl.get('ok'), extra_bts=btn('Set As Default', hl.get('def')) + btn('Text Effects...', hl.get('te')))


@shot('w-font-dlg', 470)
def _():
    return font_dlg(hl={'font': 1, 'size': 2, 'ok': 3})


@shot('w-setdefault', 760)
def _():
    d = dlg('Microsoft Word', f'<div class="row" style="align-items:flex-start;gap:10px">{ic("circle-help", 30, "#2F5C9A")}<div>Do you want to set the default font to Times New Roman, 13 pt for:<br><br>{rad("This document only?", True, 1)}<br>{rad("All documents based on the Normal.dotm template?")}</div></div>', 380, hl_ok=2)
    return hstack(font_dlg(hl={'def': 'A'}), d, gap=18)


@shot('w-tabs-dlg', 420)
def _():
    b = (row(f'<div>{lab("Tab stop position:")}<br>{tx("16 cm", 140, 1)}{lst(["9 cm", "16 cm"], 1, 140, 60)}</div>',
             f'<div style="padding-left:8px">{lab("Default tab stops:")}<br>{spin("1.27 cm", 100)}<br><br>{lab("Tab stops to be cleared:")}</div>') +
         fs('Alignment', row(rad('Left'), rad('Center'), rad('Right', True, 2)) + row(rad('Decimal'), rad('Bar'))) +
         fs('Leader', row(rad('1 None'), rad('2 .......', True, 3), rad('3 -------')) + row(rad('4 ____'))) +
         row(btn('Set', 4), btn('Clear'), btn('Clear All')))
    return dlg('Tabs', b, 380, hl_ok=5)


@shot('w-wordart', 900)
def _():
    styles = [('<b style="font:700 22px Carlito;color:#4F81BD">A</b>', ''), ('<b style="font:700 22px Carlito;color:#C0504D;text-shadow:1px 1px #999">A</b>', ''), ('<b style="font:700 22px Carlito;color:#fff;-webkit-text-stroke:1px #1F497D">A</b>', ''),
              ('<b style="font:700 22px Carlito;color:#F79646">A</b>', ''), ('<b style="font:700 22px Carlito;background:linear-gradient(#9BBB59,#4F6228);-webkit-background-clip:text;color:transparent">A</b>', ''),
              ('<b style="font:700 22px Carlito;color:#000;text-shadow:2px 2px 2px #888">A</b>', ''), ('<b style="font:700 22px Carlito;color:#8064A2">A</b>', ''), ('<b style="font:700 22px Carlito;color:#4BACC6;-webkit-text-stroke:.6px #000">A</b>', '')]
    gal = '<div style="background:#fff;border:1px solid #9aa8bd;box-shadow:2px 3px 6px rgba(0,0,0,.3);padding:6px;display:grid;grid-template-columns:repeat(4,40px);gap:4px;position:absolute;left:640px;top:150px;z-index:8">' + ''.join(
        f'<div class="{"hl" if i == 5 else ""}" style="width:40px;height:36px;border:1px solid #ddd;display:flex;align-items:center;justify-content:center">{badge(3) if i == 5 else ""}{s}</div>' for i, (s, _) in enumerate(styles)) + '</div>'
    w = window('word', 'Insert*', ribbon_word_insert({'wordart': 2}), '', 0, 900)
    return f'<div style="position:relative;height:330px">{w}{gal}</div>'


@shot('w-transform', 900)
def _():
    shapes = ['⌒ Arch Up', '⌣ Arch Down', '◯ Circle', '▭ Square', '〰 Wave 1', '▱ Slant', '⏜ Inflate', '⏝ Deflate', '△ Triangle Up', '▽ Triangle Down', '⌂ Chevron Up', '⬭ Can Up']
    menu_ = ('<div style="position:absolute;left:470px;top:140px;z-index:8;display:flex;align-items:flex-start">' +
             menu(['Shadow>', 'Reflection>', 'Glow>', 'Bevel>', '3-D Rotation>', '-', 'Transform>'], 6, 2) +
             '<div style="margin-top:118px;background:#fff;border:1px solid #979797;box-shadow:2px 3px 6px rgba(0,0,0,.3);padding:6px;width:230px"><div style="font-weight:600;font-size:11px;margin-bottom:4px">Follow Path</div>'
             '<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:4px;margin-bottom:6px">' + ''.join(f'<div style="border:1px solid #ddd;font-size:9px;text-align:center;padding:3px">{s}</div>' for s in shapes[:4]) + '</div>'
             '<div style="font-weight:600;font-size:11px;margin-bottom:4px">Warp</div><div style="display:grid;grid-template-columns:repeat(4,1fr);gap:4px">' +
             ''.join(f'<div class="{"hl" if i == 6 else ""}" style="border:1px solid #ddd;font-size:9px;text-align:center;padding:3px;position:relative">{badge(3) if i == 6 else ""}{s}</div>' for i, s in enumerate(shapes[4:] + ['⌓ Cascade', '◠ Double Wave'])) + '</div></div></div>')
    g = [grp('Insert Shapes', gallery(['▭', '○', '△', '➝', '☆', '⬭'], 20, 18)),
         grp('Shape Styles', gallery(['', '', ''], 36, 30), col(small('Shape Fill', 'paint-bucket', None, True, '#E0A000'), small('Shape Outline', 'square', None, True), small('Shape Effects', 'sparkles', None, True))),
         grp('WordArt Styles', gallery(['<b style="font:700 18px Carlito;color:#4F81BD">A</b>', '<b style="font:700 18px Carlito;color:#C0504D">A</b>', '<b style="font:700 18px Carlito;color:#9BBB59">A</b>'], 34, 30),
             col(small('Text Fill', 'baseline', None, True, '#C00000'), small('Text Outline', 'pen-line', None, True), small('Text Effects', 'sparkles', 1, True, '#2F7BD0'))),
         grp('Arrange', big('Position', 'layout-dashboard', None, True), big('Wrap Text', 'wrap-text', None, True))]
    w = window('word', 'Home', g, '', 0, 900, ctx=('Drawing Tools', ['Format'], 'Format', None))
    return f'<div style="position:relative;height:420px">{w}{menu_}</div>'


@shot('w-dropcap', 760)
def _():
    m = menu(['None', 'Dropped', 'In margin', '-', 'Drop Cap Options...'], 4, 2)
    b = (fs('Position', row(*[f'<div style="text-align:center"><div class="prev{" hl" if t == "Dropped" else ""}" style="width:56px;height:46px;font:700 20px Liberation Serif;position:relative">{badge(3) if t == "Dropped" else ""}{c}</div>{rad(t, t == "Dropped")}</div>' for t, c in (('None', 'W'), ('Dropped', 'W≡'), ('In margin', 'W|'))], gap=14)) +
         fs('Options', row(lab('Font:', 110)) + row(combo('Times New Roman', 200)) + row(lab('Lines to drop:', 120), spin('3', 70, 4)) + row(lab('Distance from text:', 120), spin('0 cm', 70))))
    d = dlg('Drop Cap', b, 270, hl_ok=5)
    w = window('word', 'Insert*', ribbon_word_insert({'dropcap': 2}), '', 0, 880)
    return vstack(w, hstack(f'<div style="margin-left:600px">{m}</div>', d, gap=18))


@shot('w-columns', 470)
def _():
    pres = ''.join(f'<div style="text-align:center"><div class="prev{" hl" if t == "Two" else ""}" style="width:48px;height:52px;position:relative">{badge(1) if t == "Two" else ""}{ic(i, 26, "#2F5C9A")}</div>{t}</div>' for t, i in (('One', 'square'), ('Two', 'columns-2'), ('Three', 'columns-3'), ('Left', 'panel-left'), ('Right', 'panel-right')))
    b = (fs('Presets', f'<div class="row" style="gap:12px">{pres}</div>') + row(lab('Number of columns:'), spin('2', 60, 2), '<span style="flex:1"></span>', chk('Line between', True, 3)) +
         fs('Width and spacing', row(lab('Col #:', 40), lab('Width:', 90), lab('Spacing:', 90)) + row(lab('1:', 40), spin('7.6 cm', 90), spin('1.27 cm', 90)) + row(lab('2:', 40), spin('7.6 cm', 90), spin('', 90))) +
         row(chk('Equal column width', True)) + row(lab('Apply to:'), combo('Selected text', 140, 4)))
    return dlg('Columns', b, 440, hl_ok=5)


def bs_dlg(tab, hl=None, setting='Shadow', style='────', apply='Paragraph', fill='No Color', pat='10%'):
    hl = hl or {}
    if tab in (0, 1):
        sets = ''.join(f'<div class="row" style="margin:3px 0">{"<span class=hl style=display:inline-flex>" + badge(hl.get("set")) if s == setting and hl.get("set") else ""}<span class="prev" style="width:30px;height:26px">{ic(i, 18)}</span>{"</span>" if s == setting and hl.get("set") else ""}{E(s)}</div>' for s, i in
                       (('None', 'square-dashed'), ('Box', 'square'), ('Shadow', 'copy'), ('3-D', 'box'), ('Custom', 'square-pen')))
        mid = (lab('Style:') + lst(['────────', '- - - - - -', '·········', '════════', '━━━━━━━'], 0, 150, 80) + '<br>' + lab('Color:') + '<br>' + combo('Automatic', 150, hl.get('color')) +
               '<br>' + lab('Width:') + '<br>' + combo('½ pt', 150, hl.get('w')) + ('<br>' + lab('Art:') + '<br>' + combo('(none)', 150, hl.get('art')) if tab == 1 else ''))
        b = (f'<div style="display:flex;gap:14px"><div style="width:96px">{lab("Setting:")}{sets}</div><div style="width:160px">{mid}</div>'
             f'<div style="flex:1">{lab("Preview")}<div class="prev" style="height:120px;margin-top:4px"><div style="width:90px;height:70px;border:1px solid #000;box-shadow:3px 3px 0 #000"></div></div><br>{lab("Apply to:")}<br>{combo(apply, 140, hl.get("apply"))}</div></div>')
    else:
        b = (fs('Fill', row(combo(fill, 180, hl.get('fill')))) + fs('Patterns', row(lab('Style:', 50), combo(pat, 150, hl.get('pat'))) + row(lab('Color:', 50), combo('Automatic', 150, hl.get('pcol')))) +
             f'<div style="display:flex;justify-content:space-between"><div style="width:200px">{lab("Apply to:")}<br>{combo(apply, 140, hl.get("apply"))}</div><div class="prev" style="width:150px;height:70px;background:repeating-linear-gradient(45deg,#ddd 0 2px,#fff 2px 6px)">Preview</div></div>')
    return dlg('Borders and Shading', b, 470, ['Borders', 'Page Border', 'Shading'], tab, hl_ok=hl.get('ok'), extra_bts=btn('Horizontal Line...'))


@shot('w-borders', 900)
def _():
    m = menu(['Bottom Border', 'Top Border', 'Left Border', 'Right Border', '-', 'No Border', 'All Borders', 'Outside Borders', 'Inside Borders', '-', 'Horizontal Line', 'Draw Table', 'View Gridlines', 'Borders and Shading...'], 13, 2)
    w = window('word', 'Home', ribbon_word_home({'border': 1}), '', 0, 900)
    return vstack(w, f'<div style="margin-left:520px;margin-top:-6px">{m}</div>', gap=0)


@shot('w-border-dlg', 500)
def _():
    return bs_dlg(0, {'set': 1, 'apply': 2, 'ok': 3})


@shot('w-shading-dlg', 500)
def _():
    return bs_dlg(2, {'fill': 1, 'pat': 2, 'apply': 3, 'ok': 4}, fill='No Color', pat='20%')


@shot('w-pageborder-dlg', 500)
def _():
    return bs_dlg(1, {'set': 1, 'art': 2, 'ok': 3}, setting='Box', apply='Whole document')


@shot('w-symbol', 560)
def _():
    syms = '✍✏✂✁👓🕭🕮🕯🕿✆🖂🖃📪📫📬📭📁📂📄🗏🗐🗄⌛🖮🖰🖲🖳🖴🖫🖬✇✍🖎✌👌👍👎☜☞☝☟✋☺😐☹💣☠⚐🏱✈☼💧❄🕆✞🕈✠✡☪☯ॐ☸♈♉♊♋♌♍♎♏♐♑♒♓🙰🙵●🔾■□🞐❑❒⬧⧫◆❖⬥⌧⮹⌘🏵🏶🙶🙷'
    cells = ''.join(f'<div class="{"hl" if i == 0 else ""}" style="width:26px;height:26px;border:1px solid #ccc;display:flex;align-items:center;justify-content:center;font-size:16px;background:#fff;{"background:#3399FF;color:#fff" if i == 0 else ""};position:relative">{badge(2) if i == 0 else ""}{c}</div>' for i, c in enumerate(syms[:64]))
    b = (row(lab('Font:'), combo('Wingdings', 200, 1)) + f'<div style="display:grid;grid-template-columns:repeat(16,26px);gap:0;margin:8px 0">{cells}</div>' +
         row(lab('Recently used symbols:')) + row(lab('Character code: 63', 160), lab('from: Symbol (decimal)')))
    return dlg('Symbol', b, 470, ['Symbols', 'Special Characters'], 0, bts=('Insert', 'Cancel'), hl_ok=3, extra_bts=btn('AutoCorrect...') + btn('Shortcut Key...'))


@shot('w-wrap', 900)
def _():
    g = [grp('Adjust', big('Corrections', 'sun', None, True), big('Color', 'palette', None, True), big('Artistic Effects', 'brush', None, True, w=56)),
         grp('Picture Styles', gallery(['', '', '', ''], 40, 34), col(small('Picture Border', 'square', None, True), small('Picture Effects', 'sparkles', None, True), small('Picture Layout', 'layout-template', None, True))),
         grp('Arrange', big('Position', 'layout-dashboard', None, True), big('Wrap Text', 'wrap-text', 1, True), col(small('Bring Forward', 'bring-to-front', None, True), small('Send Backward', 'send-to-back', None, True), small('Align', 'align-center-horizontal', None, True))),
         grp('Size', big('Crop', 'crop', None, True), col(irow(small('Height:', 'move-vertical'), '<span class="spn"><span class="v">3.5 cm</span><span class="ar">▲<br>▼</span></span>'), irow(small('Width:', 'move-horizontal'), '<span class="spn"><span class="v">4.2 cm</span><span class="ar">▲<br>▼</span></span>')))]
    m = menu(['In Line with Text', 'Square', 'Tight', 'Through', 'Top and Bottom', 'Behind Text', 'In Front of Text', '-', 'Edit Wrap Points', 'More Layout Options...'], 1, 2)
    w = window('word', 'Home', g, '', 0, 900, ctx=('Picture Tools', ['Format'], 'Format', None))
    return vstack(w, f'<div style="margin-left:390px;margin-top:-6px">{m}</div>', gap=0)


@shot('w-shapes', 900)
def _():
    sec = [('Lines', '╲ ─ ↗ ⤴ ⌒ ∿ ✎'), ('Rectangles', '▭ ▢ ⬚ ▱'), ('Basic Shapes', '▭ ○ △ ◇ ⬠ ⬡ ⊙ ☺ ♡ ☼ ☾ ⌓'), ('Block Arrows', '➡ ⬅ ⬆ ⬇ ⬌ ⬍ ↻ ➥'),
           ('Flowchart', '▭ ◇ ▱ ⬭ ○ ▽'), ('Stars and Banners', '✶ ✷ ✸ ✹ ✺ ⬟ 🎗 ▭ 📜 📜'), ('Callouts', '💬 🗨 🗯 ▭ ◯')]
    pnl = '<div style="background:#fff;border:1px solid #979797;box-shadow:2px 3px 6px rgba(0,0,0,.3);padding:6px 8px;width:300px;position:absolute;left:330px;top:150px;z-index:8">'
    for k, (n, s) in enumerate(sec):
        items = s.split()
        pnl += f'<div style="font-weight:600;font-size:11px;background:#EEF2F7;padding:2px 4px;margin:3px 0">{n}</div><div style="display:flex;flex-wrap:wrap;gap:3px">'
        for j, c in enumerate(items):
            h = (n == 'Stars and Banners' and j == 8)
            pnl += f'<span class="{"hl" if h else ""}" style="width:22px;height:20px;display:inline-flex;align-items:center;justify-content:center;font-size:14px;position:relative">{badge(2) if h else ""}{c}</span>'
        pnl += '</div>'
    pnl += '</div>'
    w = window('word', 'Insert', ribbon_word_insert({'shapes': 1}), '', 0, 900)
    return f'<div style="position:relative;height:470px">{w}{pnl}</div>'


@shot('w-table-ins', 380)
def _():
    b = (fs('Table size', row(lab('Number of columns:', 140), spin('4', 70, 1)) + row(lab('Number of rows:', 140), spin('5', 70, 2))) +
         fs('AutoFit behavior', row(rad('Fixed column width:', True), spin('Auto', 80)) + row(rad('AutoFit to contents')) + row(rad('AutoFit to window'))) + row(chk('Remember dimensions for new tables')))
    return dlg('Insert Table', b, 340, hl_ok=3)


@shot('w-table-merge', 900)
def _():
    g = [grp('Table', col(small('Select', 'mouse-pointer-2', None, True), small('View Gridlines', 'grid-3x3'), small('Properties', 'settings-2'))),
         grp('Rows & Columns', big('Delete', 'trash-2', None, True), big('Insert Above', 'arrow-up-to-line'), col(small('Insert Below', 'arrow-down-to-line'), small('Insert Left', 'arrow-left-to-line'), small('Insert Right', 'arrow-right-to-line'))),
         grp('Merge', col(small('Merge Cells', 'table-cells-merge', 1), small('Split Cells', 'table-cells-split'), small('Split Table', 'table'))),
         grp('Cell Size', col(irow(small('Height', 'move-vertical'), '<span class="spn"><span class="v">0.6 cm</span><span class="ar">▲<br>▼</span></span>'), irow(small('Width', 'move-horizontal'), '<span class="spn"><span class="v">3 cm</span><span class="ar">▲<br>▼</span></span>'))),
         grp('Alignment', col(irow(ibtn('align-left'), ibtn('align-center', 2), ibtn('align-right')), irow(ibtn('align-left'), ibtn('align-center'), ibtn('align-right'))), big('Text Direction', 'type', None, w=52), big('Cell Margins', 'square-dashed'))]
    tbl = page('<table style="border-collapse:collapse;width:100%;font-size:12px"><tr><td style="border:1px solid #000;background:#B4D2F0;height:22px" colspan="1">Nhóm ứng dụng</td><td style="border:1px solid #000">Google Search</td></tr><tr><td style="border:1px solid #000;background:#B4D2F0;height:22px"></td><td style="border:1px solid #000">Google Map</td></tr><tr><td style="border:1px solid #000;background:#B4D2F0;height:22px"></td><td style="border:1px solid #000">Gmail</td></tr></table><p style="font-size:10px;color:#555;font-family:Inter">Bôi đen các ô cần trộn (vùng màu xanh) rồi bấm Merge Cells.</p>', 420, '20px 26px')
    return window('word', 'Home', g, tbl, 170, 900, ctx=('Table Tools', ['Design', 'Layout'], 'Layout', None))


@shot('w-bullets', 760)
def _():
    lib = '<div style="background:#fff;border:1px solid #979797;box-shadow:2px 3px 6px rgba(0,0,0,.3);padding:6px;width:230px">' \
          '<div style="font-weight:600;font-size:11px">Bullet Library</div><div style="display:grid;grid-template-columns:repeat(4,1fr);gap:4px;margin:6px 0">' + \
          ''.join(f'<div class="{"hl" if c == "✓" else ""}" style="height:36px;border:1px solid #ddd;display:flex;align-items:center;justify-content:center;font-size:18px;position:relative">{badge(2) if c == "✓" else ""}{c}</div>' for c in ['None', '●', '○', '■', '❖', '➢', '✓', '◆']) + \
          '</div><div style="border-top:1px solid #ddd;padding:4px 2px">Change List Level ▸</div><div class="hl" style="padding:4px 2px;position:relative">' + badge(3) + 'Define New Bullet...</div></div>'
    b = (fs('Bullet character', row(btn('Symbol...', 4), btn('Picture...'), btn('Font...'))) + row(lab('Alignment:'), combo('Left', 100)) + fs('Preview', '<div class="prev" style="height:80px;justify-content:flex-start;padding-left:20px;font-size:13px">✓ ━━━━━━━━━<br>✓ ━━━━━━━━━</div>'))
    return hstack(window('word', 'Home', ribbon_word_home({'bul': 1}), '', 0, 470).replace('width:470px', 'width:470px;overflow:hidden') if False else '', lib, dlg('Define New Bullet', b, 300, hl_ok=5), gap=16)


@shot('w-saveas', 640)
def _():
    side = ''.join(f'<div style="padding:3px 6px;display:flex;gap:5px;align-items:center;{"background:#CCE8FF" if t == "Local Disk (D:)" else ""}">{ic(i, 14, c)}{t}</div>' for t, i, c in
                   [('Desktop', 'monitor', '#2F5C9A'), ('Documents', 'file-text', '#7A5C00'), ('Computer', 'hard-drive', '#555'), ('Local Disk (C:)', 'hard-drive', '#555'), ('Local Disk (D:)', 'hard-drive', '#555')])
    b = (row(tx('Computer ▸ Local Disk (D:)', 400, 1)) +
         f'<div style="display:flex;border:1px solid #ABADB3;background:#fff;height:150px;margin:6px 0"><div style="width:150px;border-right:1px solid #ddd">{side}</div><div style="flex:1;padding:6px">{files_list()}</div></div>' +
         row(lab('File name:', 90), tx('NguyenVanAn.docx', 380, 2)) + row(lab('Save as type:', 90), combo('Word Document (*.docx)', 380, 3)))
    return dlg('Save As', b, 600, bts=('Save', 'Cancel'), hl_ok=4, extra_bts='<span>▴ Hide Folders</span><span style="width:60px"></span>' + btn('Tools ▾'))


def files_list():
    return ''.join(f'<div style="display:flex;gap:5px;align-items:center;padding:2px">{ic(i, 14, c)}{n}</div>' for n, i, c in [('HOCTAP', 'folder', '#E0A000'), ('DULIEU_WORD.docx', 'file-text', '#2B579A'), ('Maude02.pptx', 'presentation', '#C43E1C')])


@shot('w-texteffect', 760)
def _():
    d = dlg('Format Text Effects', f'<div style="display:flex;gap:12px"><div style="width:120px">{lst(["Text Fill", "Text Outline", "Outline Style", "Shadow", "Reflection", "Glow and Soft Edges", "3-D Format"], 1, 120, 130)}</div>'
            f'<div><b>Text Outline</b><br>{rad("No line")}<br>{rad("Solid line", True, 1)}<br>{rad("Gradient line")}<br><br>{lab("Color:")} {combo("Black", 80, 2)}<br><br><b>Shadow</b> (mục Shadow): Presets {combo("Offset Diagonal", 110)}</div></div>', 380, bts=('Close',))
    return hstack(font_dlg(style='Bold', hl={'style': 'A', 'te': 'B'}), d, gap=16)
