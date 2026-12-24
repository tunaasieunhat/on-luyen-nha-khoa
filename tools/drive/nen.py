# Nén bản đưa lên Drive: làm tròn tọa độ nét vẽ (không đụng chữ, ma trận, ảnh), nén lại luồng
import pikepdf,re,sys,collections
src,dst,nd=sys.argv[1],sys.argv[2],int(sys.argv[3])
pdf=pikepdf.open(src); k=collections.Counter()
num=re.compile(rb'-?\d*\.\d+')
def rnd(m):
    v=b'%.*f'%(nd,float(m.group())); v=v.rstrip(b'0').rstrip(b'.') if b'.' in v else v
    if v in(b'-0',b'',b'-'): return b'0'
    return v.replace(b'0.',b'.',1) if v.startswith((b'0.',b'-0.')) else v
op=re.compile(rb'^[-\d. ]+ (?:m|l|c|v|y|re)$')
for o in pdf.objects:
    if not isinstance(o,pikepdf.Stream): continue
    n=len(o.read_raw_bytes()); t=str(o.get('/Subtype',o.get('/Type','noi dung'))); 
    if '/Length1' in o or '/FontFile2' in o: t='font'
    k[t]+=n
    if t in('noi dung','/Form') and '/Length1' not in o and '/N' not in o:
        b=o.read_bytes()
        if b' c\n' not in b and b' l\n' not in b: continue
        L=b.split(b'\n'); L=[num.sub(rnd,x) if op.match(x) else x for x in L]; o.write(b'\n'.join(L))
print({a:b for a,b in k.most_common(8)})
pdf.save(dst,object_stream_mode=pikepdf.ObjectStreamMode.generate,recompress_flate=True,compress_streams=True)
