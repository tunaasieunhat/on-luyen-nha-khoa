# Hình kỹ năng PowerPoint 2010
from ui import *


@shot('p-theme', 900)
def _():
    m = menu(['Apply to All Slides', 'Apply to Selected Slides', '-', 'Set as Default Theme', 'Add Gallery to Quick Access Toolbar'], 0, 3)
    w = window('ppt', 'Design*', ribbon_ppt_design({'theme': 2}, sel='Clarity'), '', 0, 900)
    tip = '<div style="position:absolute;left:470px;top:150px;background:#FFFFE1;border:1px solid #767676;padding:2px 6px;font-size:11px;z-index:9">Clarity</div>'
    return f'<div style="position:relative">{w}{tip}<div style="margin-left:470px;margin-top:4px">{m}</div></div>'


@shot('p-layout', 900)
def _():
    lays = ['Title Slide', 'Title and Content', 'Section Header', 'Two Content', 'Comparison', 'Title Only', 'Blank', 'Content with Caption', 'Picture with Caption']
    pnl = ('<div style="background:#fff;border:1px solid #979797;box-shadow:2px 3px 6px rgba(0,0,0,.3);padding:6px;display:grid;grid-template-columns:repeat(3,96px);gap:6px;position:absolute;left:150px;top:150px;z-index:8">' +
           ''.join(f'<div class="{"hl" if i == 0 else ""}" style="text-align:center;font-size:10px;position:relative">{badge(2) if i == 0 else ""}<div style="height:54px;border:1px solid #bbb;margin-bottom:2px;display:flex;flex-direction:column;justify-content:center;gap:4px;padding:6px">'
                   f'<div style="height:8px;background:#ccc"></div><div style="height:5px;background:#e3e3e3;margin:0 14px"></div></div>{t}</div>' for i, t in enumerate(lays)) + '</div>')
    w = window('ppt', 'Home', ribbon_ppt_home({'layout': 1}), '', 0, 900)
    return f'<div style="position:relative;height:420px">{w}{pnl}</div>'


@shot('p-smartart', 760)
def _():
    cats = ['All', 'List', 'Process', 'Cycle', 'Hierarchy', 'Relationship', 'Matrix', 'Pyramid', 'Picture']
    tiles = ''.join(f'<div class="{"hl" if i == 2 else ""}" style="height:52px;border:1px solid #ccc;background:#fff;display:flex;align-items:center;justify-content:center;position:relative">{badge(2) if i == 2 else ""}{ic(n, 28, "#4F81BD")}</div>'
                    for i, n in enumerate(['list', 'rows-3', 'list-tree', 'layout-list', 'gallery-vertical', 'panels-top-left', 'list-ordered', 'kanban', 'table-of-contents', 'list-checks', 'align-justify', 'list-video']))
    b = (f'<div style="display:flex;gap:10px"><div>{lst(cats, 1, 110, 260, 1)}</div><div style="width:300px;height:260px;overflow:hidden;border:1px solid #ABADB3;background:#fff;padding:6px;display:grid;grid-template-columns:repeat(4,1fr);gap:6px;align-content:start">{tiles}</div>'
         f'<div style="width:190px;border:1px solid #ABADB3;background:#fff;padding:8px;font-size:11px"><div style="height:90px;display:flex;align-items:center;justify-content:center">{ic("list-tree", 60, "#4F81BD")}</div><b>Vertical Bullet List</b><br>Dùng cho các khối nội dung có tiêu đề…</div></div>')
    return dlg('Choose a SmartArt Graphic', b, 660, hl_ok=3)


@shot('p-trans', 900)
def _():
    return window('ppt', 'Transitions*', ribbon_ppt_trans({'t': 2, 'all': 3}, sel='Wipe'), '', 0, 900)


@shot('p-anim', 900)
def _():
    return window('ppt', 'Animations*', ribbon_ppt_anim({'a': 2}, sel='Fly In'), '<div style="padding:8px;font-size:12px;background:#fff">① Chọn đối tượng trên slide (khung chữ, hình) trước rồi mới chọn hiệu ứng.</div>', 0, 900).replace('Animations</span>', 'Animations</span>', 1)


@shot('p-addanim', 760)
def _():
    def sec(t, c, names, hlname=None):
        it = ''.join(f'<div class="{"hl" if n == hlname else ""}" style="width:62px;text-align:center;font-size:10px;position:relative">{badge(3) if n == hlname else ""}{ic("star", 22, c)}<br>{n}</div>' for n in names)
        return f'<div style="font-weight:600;font-size:11px;background:#EEF2F7;padding:2px 4px;margin:3px 0">{t}</div><div style="display:flex;flex-wrap:wrap;gap:4px">{it}</div>'
    pnl = ('<div style="background:#fff;border:1px solid #979797;box-shadow:2px 3px 6px rgba(0,0,0,.3);padding:6px;width:330px">' +
           sec('Entrance (xuất hiện)', '#3A9B3A', ['Appear', 'Fade', 'Fly In', 'Float In', 'Split', 'Wipe', 'Shape', 'Wheel']) +
           sec('Emphasis (nhấn mạnh, nổi bật)', '#D9A400', ['Pulse', 'Color Pulse', 'Teeter', 'Spin', 'Grow/Shrink'], 'Teeter') +
           sec('Exit (biến mất)', '#C0392B', ['Disappear', 'Fade', 'Fly Out', 'Float Out', 'Split', 'Wipe']) +
           '<div style="border-top:1px solid #ddd;margin-top:4px;padding:3px">★ More Entrance Effects…<br>★ More Emphasis Effects…<br>★ More Exit Effects…</div></div>')
    g = ribbon_ppt_anim({'add': 2})
    w = window('ppt', 'Animations*', g, '', 0, 760)
    return vstack(w, f'<div style="margin-left:330px;margin-top:-6px">{pnl}</div>', gap=0)


@shot('p-action', 820)
def _():
    btns = ''.join(f'<span class="{"hl" if i == 0 else ""}" style="width:24px;height:22px;border:1px solid #888;display:inline-flex;align-items:center;justify-content:center;font-size:11px;background:#DCE6F2;position:relative">{badge(2) if i == 0 else ""}{c}</span>' for i, c in enumerate(['⏮', '◀', '▶', '⏭', '⌂', 'ℹ', '↩', '🎬', '📄', '🔊', '?', '□']))
    pnl = f'<div style="background:#fff;border:1px solid #979797;box-shadow:2px 3px 6px rgba(0,0,0,.3);padding:6px;width:330px"><div style="font-size:11px;color:#555">… Lines, Rectangles, Basic Shapes, …</div><div style="font-weight:600;font-size:11px;background:#EEF2F7;padding:2px 4px;margin:3px 0">Action Buttons</div><div style="display:flex;gap:3px">{btns}</div></div>'
    b = (row(rad('None')) + row(rad('Hyperlink to:', True)) + row('<span style="width:18px"></span>', combo('First Slide', 220, 3)) +
         row(rad('Run program:')) + row(rad('Run macro:')) + row(rad('Object action:')) + row(chk('Play sound:'), combo('[No Sound]', 150)))
    d = dlg('Action Settings', b, 330, ['Mouse Click', 'Mouse Over'], 0, hl_ok=4)
    w = window('ppt', 'Insert', ribbon_ppt_insert({'shapes': 1}), '', 0, 820)
    return vstack(w, hstack(f'<div style="margin-left:40px">{pnl}</div>', d, gap=20))


@shot('p-wordart', 900)
def _():
    return window('ppt', 'Insert*', ribbon_ppt_insert({'wordart': 2}), '', 0, 900)


@shot('p-picture', 900)
def _():
    return window('ppt', 'Insert*', ribbon_ppt_insert({'picture': 2}), '', 0, 900)


@shot('p-fmtbg', 560)
def _():
    b = (f'<div style="display:flex;gap:10px"><div>{lst(["Fill", "Picture Corrections", "Picture Color", "Artistic Effects"], 0, 120, 120)}</div><div style="flex:1">'
         f'<b>Fill</b>{row(rad("Solid fill"))}{row(rad("Gradient fill", True, 1))}{row(rad("Picture or texture fill"))}{row(rad("Pattern fill"))}{row(chk("Hide background graphics"))}'
         f'{row(lab("Preset colors:"), combo("Daybreak", 120, 2))}{row(lab("Type:"), combo("Linear", 120))}</div></div>')
    return dlg('Format Background', b, 520, bts=('Close',), extra_bts=btn('Reset Background') + btn('Apply to All', 3))


@shot('p-slideshow', 900)
def _():
    g = [grp('Start Slide Show', big('From Beginning', 'play', 2, w=56), big('From Current Slide', 'square-play', None, w=60), big('Broadcast Slide Show', 'radio', None, w=62), big('Custom Slide Show', 'list-video', None, True, w=56)),
         grp('Set Up', big('Set Up Slide Show', 'settings', None, w=56), big('Hide Slide', 'eye-off', None, w=46), big('Rehearse Timings', 'timer', None, w=56), col(chk('Play Narrations', True), chk('Use Timings', True), chk('Show Media Controls', True)))]
    return window('ppt', 'Slide Show*', g, '', 0, 900)
