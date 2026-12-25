# python3 dainhat.py <sách> : liệt kê câu trắc nghiệm có đáp án đúng dài nhất (dễ đoán), để thêm chữ cho một lựa chọn sai
import sys, re, glob
S = sys.argv[1]
for f in sorted(glob.glob(f'{S}/bai/*.txt'), key=lambda x: int(re.findall(r'(\d+)\.txt', x)[0])):
    t = open(f).read().split('\n'); n = re.findall(r'(\d+)\.txt', f)[0]
    for i, l in enumerate(t):
        if l[:1] == '?' and l[:2] != '??':
            a = [x[3:] for x in t[i+1:i+5]]; m = [len(x) for x in a]
            if m[0] == max(m): print(f'--{n} {m}\n' + '\n'.join(a))
