import glob,re,json,collections
from wordfreq import zipf_frequency as z
VI=set('trong cho theo thanh nhung khong cung hoac nhau tren duoi ngoai giua truoc sau rang ham mieng benh dieu hinh tham phan chan than mang xuong tang luoi moi nuou loi ranh vien song tren voi cach dong mach than kinh'.split())
res={}
for f in glob.glob('txt/*.txt'):
    t=open(f).read()
    w=[x for x in re.findall(r"[A-Za-z]{4,}",t)]
    en=[x for x in w if x.lower() not in VI and z(x.lower(),'en')>=2.8 and z(x.lower(),'vi')<2.5]
    key=f[4:-4].replace('__','/')
    res[key]=en
by=collections.defaultdict(list)
for k,v in res.items():
    if len(v)>=3: by[k.split('/')[0]].append((k,len(v),' '.join(v[:12])))
json.dump(res,open('res.json','w'))
for b,l in sorted(by.items()):
    print('==',b,len(l))
    for k,n,s in sorted(l,key=lambda x:-x[1])[:8]: print('  ',k.split('/')[-1],n,s[:110])
