# Dựng bản cho Trang Claude của app (giới hạn 511 file/phiên bản):
# gom ảnh hình minh họa (slides/*/fig/*) vào 1 file figpack.json, chèn đoạn nạp ảnh vào index.html.
# python3 -I artpack.py <offline.html> <thư mục ra>   -> in danh sách file cần đăng (files.json)
import sys, os, re, json, base64, glob, shutil
src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
h = open(src, encoding='utf8').read()
figs = sorted(glob.glob('slides/*/fig/*.webp'))
# mỗi file đăng ≤ 32 MiB -> tách figpack thành nhiều file (figpack.json, figpack2.json, …) ~28 MB/file
packs, cur, sz = [], {}, 0
for p in figs:
    b = base64.b64encode(open(p, 'rb').read()).decode()
    if cur and sz + len(b) > 28_000_000: packs.append(cur); cur, sz = {}, 0
    cur[p] = b; sz += len(b)
packs.append(cur)
PN = ['figpack.json'] + [f'figpack{i + 1}.json' for i in range(1, len(packs))]
for n, pk in zip(PN, packs): json.dump(pk, open(os.path.join(out, n), 'w'))
JS = r'''<script>/* @@FIGPACK */(function(){var M={},R=/(?:^|\/)(slides\/[^\/]+\/fig\/[^?#]+\.webp)$/;
function k(s){var m=R.exec(s||'');return m?m[1]:null}
function fix(i){var a=i.getAttribute('src'),p=k(a);if(!p||!M||!M[p])return;var v=M[p];if(typeof v==='string'){try{var b=atob(v),u=new Uint8Array(b.length);for(var j=0;j<b.length;j++)u[j]=b.charCodeAt(j);v=M[p]=URL.createObjectURL(new Blob([u],{type:'image/webp'}));}catch(e){return}}i.setAttribute('src',v)}
function scan(n){if(!n||n.nodeType!==1)return;if(n.tagName==='IMG')fix(n);var l=n.querySelectorAll?n.querySelectorAll('img'):[];for(var j=0;j<l.length;j++)fix(l[j])}
new MutationObserver(function(r){r.forEach(function(x){if(x.type==='attributes')fix(x.target);else x.addedNodes.forEach(scan)})}).observe(document.documentElement,{subtree:true,childList:true,attributes:true,attributeFilter:['src']});
PNLIST.forEach(function(f){fetch(f).then(function(r){return r.json()}).then(function(j){for(var x in j)M[x]=j[x];scan(document.body)}).catch(function(){})});})();</script>
'''.replace('PNLIST', json.dumps(PN))
anchor = '<body>' if h.count('<body>') == 1 else '<div id="app">'
assert h.count(anchor) == 1
h = h.replace(anchor, (anchor + '\n' + JS) if anchor == '<body>' else (JS + anchor), 1)
open(os.path.join(out, 'index.html'), 'w', encoding='utf8').write(h)
refs = set(re.findall(r'(?:slides|pdf|music)/[A-Za-z0-9_./\-]+\.(?:pdf|webp|png|jpg|mp3)', h))
refs |= set(glob.glob('slides/vlnk/img/*/*')) | set(glob.glob('slides/avcn2/*BanIn.pdf')) | set(glob.glob('slides/vlnk/*BanIn.pdf'))
refs = sorted(r for r in refs if os.path.isfile(r) and '/fig/' not in r)
files = [{'as': 'index.html', 'path': os.path.abspath(os.path.join(out, 'index.html'))},
         ] + [{'as': n, 'path': os.path.abspath(os.path.join(out, n))} for n in PN] + \
        [{'as': r, 'path': os.path.abspath(r)} for r in refs]
json.dump(files, open(os.path.join(out, 'files.json'), 'w'), ensure_ascii=False)
print('hình gom', len(figs), 'file đăng', len(files), 'figpack', [os.path.getsize(os.path.join(out, n))//1024 for n in PN], 'KB')
