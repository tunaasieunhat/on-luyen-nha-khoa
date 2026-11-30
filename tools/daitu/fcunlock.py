# Mở lại Flashcard (bỏ FLASH_LOCKED và nhãn TẠM KHÓA ở nút #go-flash).   python3 -I fcunlock.py <html>…
import sys
REP = [
    ('const FLASH_LOCKED = true;', 'const FLASH_LOCKED = false;'),
    ('<button class="menu-btn locked" id="go-flash" type="button" aria-disabled="true">', '<button class="menu-btn" id="go-flash" type="button">'),
    ('<strong>Flashcard<span class="new lock">TẠM KHÓA</span></strong><span class="d">Đang được làm lại, sẽ mở sau.</span>',
     '<strong>Flashcard<span class="new">MỚI</span></strong><span class="d">Định nghĩa, thuật ngữ dễ nhầm, ý chính từng bài.</span>'),
]
for f in sys.argv[1:]:
    s = open(f, encoding='utf8').read()
    for a, b in REP:
        assert s.count(a) == 1, (f, a[:50]); s = s.replace(a, b)
    open(f, 'w', encoding='utf8').write(s); print(f, 'đã mở Flashcard')
