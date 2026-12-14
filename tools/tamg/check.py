# Soát bài tập: phân bố vị trí đáp án đúng, lựa chọn trùng, số câu mỗi bài
import sys, re, os, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render import _parse_quiz, D
pos = collections.Counter(); tot = 0; per = {}
for n in range(1, 81):
    p = f'{D}/bai/{n}.html'
    if not os.path.exists(p): continue
    s = open(p, encoding='utf8').read(); k = 0
    for m in re.finditer(r'<!--@(quiz|test)([^\n]*)\n(.*?)-->', s, re.S):
        for it in _parse_quiz(m.group(3)):
            if it[0] == 'm':
                k += 1; pos[(len(it[2]), it[3])] += 1
                if len(set(it[2])) != len(it[2]): print('trùng lựa chọn', n, it[1])
            elif it[0] == 'g': k += 1
    per[n] = k; tot += k
print('tổng câu', tot); print('mỗi bài', per)
for L in (2, 3, 4):
    print(L, 'lựa chọn:', [pos[(L, i)] for i in range(L)])
