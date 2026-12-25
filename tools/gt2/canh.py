# Tự chọn khổ hình/truyện để bài khỏi chừa trang cuối gần trống: python3 canh.py <sách> [bài…] -> ghi CHINH trong <sách>/meta.py
import sys, os, re, subprocess, ast
D = os.path.dirname(os.path.abspath(__file__)); S = sys.argv[1]; meta = f'{D}/{S}/meta.py'; m = open(meta, encoding='utf8').read()
g = {}; exec(m, g); B = [int(x) for x in sys.argv[2:]] or [l[0] for l in g['LESSONS'] if os.path.exists(f'{D}/{S}/bai/{l[0]}.txt')]
def chay(ch): r = subprocess.run([sys.executable, 'build.py', S, *map(str, B)], cwd=D, env={**os.environ, 'CH': ch}, capture_output=True, text=True); return ast.literal_eval(re.search(r'trang (\{.*?\})', r.stdout)[1])
MUC = ['60,84', '55,80', '50,77', '46,74', '42,70', '38,66']; kq = {c: chay(c) for c in MUC}; C = {k: v for k, v in g.get('CHINH', {}).items() if k not in B}
for b in B:
    it = min(kq[c][b] for c in MUC); c = next(c for c in MUC if kq[c][b] == it); print(b, [kq[x][b] for x in MUC], c)
    if c != MUC[0]: C[b] = tuple(int(x) for x in c.split(','))
m = re.sub(r'\nCHINH = .*', '', m).rstrip() + '\nCHINH = ' + repr(dict(sorted(C.items()))) + '   # (cao hình mm, rộng truyện %), do canh.py ghi\n'; open(meta, 'w', encoding='utf8').write(m)
