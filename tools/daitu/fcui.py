# Flashcard theo bài: thêm ô chọn bài (#deck-lesson), nhãn loại thẻ (Định nghĩa / Dễ nhầm / Ý chính), xuống dòng ở mặt sau.
#   python3 -I fcui.py <html>…
import sys
KIND = "{ dn: 'Định nghĩa', nham: 'Dễ nhầm', tc: 'Ý chính' }"
REP = [
    ('.fc-def{margin:auto 0;font-size:1.02rem;line-height:1.55;max-width:48ch;font-weight:500}',
     '.fc-def{margin:auto 0;font-size:1.02rem;line-height:1.55;max-width:48ch;font-weight:500;white-space:pre-line}\n/* @@FC-CSS */#deck-lesson{margin-top:8px;width:100%}.deck .list-head{flex-wrap:wrap}'),
    ('<select class="input" id="deck-filter" aria-label="Chọn môn học để ôn"></select></div>',
     '<select class="input" id="deck-filter" aria-label="Chọn môn học để ôn"></select><select class="input" id="deck-lesson" aria-label="Chọn bài để ôn" hidden></select></div>'),
    ("deck: { filter: 'all', list: [], order: [], i: 0, flipped: false },", "deck: { filter: 'all', lesson: '', list: [], order: [], i: 0, flipped: false },"),
    ("  sel.value = S.deck.filter;\n}",
     "  sel.value = S.deck.filter;\n  /* @@FC-JS: chọn bài */\n  const ls = $('#deck-lesson'), tops = [...new Set(allCards().filter(c => c.sk === S.deck.filter).map(c => c.topic))].sort((x, y) => x.localeCompare(y, 'vi', { numeric: true }));\n"
     "  ls.hidden = S.deck.filter === 'all' || tops.length < 2;\n  if (!tops.includes(S.deck.lesson)) S.deck.lesson = '';\n"
     "  ls.innerHTML = '<option value=\"\">Tất cả bài</option>' + tops.map(t => `<option value=\"${esc(t)}\">${esc(t)} (${allCards().filter(c => c.sk === S.deck.filter && c.topic === t).length})</option>`).join('');\n"
     "  ls.value = S.deck.lesson;\n}"),
    ("const cards = allCards().filter(c => d.filter === 'all' || c.sk === d.filter);",
     "const cards = allCards().filter(c => (d.filter === 'all' || c.sk === d.filter) && (!d.lesson || c.topic === d.lesson));"),
    ("$('#fc-src').textContent = c.fixed ? 'Thẻ hệ thống' : `Thêm bởi ${c.by || 'ẩn danh'}`;",
     f"$('#fc-src').textContent = c.fixed ? ({KIND}[c.kind] || 'Thẻ hệ thống') : `Thêm bởi ${{c.by || 'ẩn danh'}}`;"),
    ("$('#deck-filter').addEventListener('change', e => { S.deck.filter = e.target.value; renderDeck(false); });",
     "$('#deck-filter').addEventListener('change', e => { S.deck.filter = e.target.value; S.deck.lesson = ''; renderDeckFilter(); renderDeck(false); });\n"
     "  $('#deck-lesson').addEventListener('change', e => { S.deck.lesson = e.target.value; renderDeck(false); });"),
]
for f in sys.argv[1:]:
    s = open(f, encoding='utf8').read()
    if '@@FC-JS' in s: print(f, 'đã vá'); continue
    for a, b in REP:
        assert s.count(a) == 1, (f, a[:60]); s = s.replace(a, b)
    open(f, 'w', encoding='utf8').write(s); print(f, 'xong')
