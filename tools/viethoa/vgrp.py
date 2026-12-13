import sys,subprocess,csv,io,json
from PIL import Image
def ocr(path):
    im=Image.open(path).convert('RGB'); s=2 if im.width<1600 else 1
    g=im.resize((im.width*s,im.height*s)).convert('L'); g.save('/tmp/o.png')
    t=subprocess.run(['tesseract','/tmp/o.png','-','-l','eng','--psm','11','tsv'],capture_output=True,text=True).stdout
    W=[]
    for r in csv.DictReader(io.StringIO(t),delimiter='\t',quoting=csv.QUOTE_NONE):
        if r['level']!='5' or not r['text'].strip() or float(r['conf'])<40: continue
        if not any(c.isalpha() for c in r['text']): continue
        x,y,w,h=[int(r[a])//s for a in ('left','top','width','height')]
        W.append([x,y,x+w,y+h,r['text']])
    return im.size,W
def group(W):
    # gộp từ thành dòng (cùng hàng, cách nhau < 1.2*h), rồi dòng thành nhãn (dòng dưới sát, chồng x)
    W.sort(key=lambda a:(a[1],a[0])); L=[]
    for w in W:
        h=w[3]-w[1]
        for l in L:
            lh=l[3]-l[1]
            if abs((l[1]+l[3])/2-(w[1]+w[3])/2)<0.5*max(h,lh) and 0<=w[0]-l[2]<1.3*max(h,lh):
                l[2]=max(l[2],w[2]);l[1]=min(l[1],w[1]);l[3]=max(l[3],w[3]);l[4]+=' '+w[4];break
        else: L.append(list(w))
    L.sort(key=lambda a:(a[1],a[0])); G=[]
    for l in L:
        h=l[3]-l[1]
        for g in G:
            last=g['lines'][-1]
            if 0<=l[1]-last[3]<0.9*h and min(l[2],g['b'][2])-max(l[0],g['b'][0])>0.3*min(l[2]-l[0],g['b'][2]-g['b'][0]):
                g['lines'].append(l); b=g['b']; g['b']=[min(b[0],l[0]),b[1],max(b[2],l[2]),l[3]]; break
        else: G.append(dict(lines=[l],b=l[:4]))
    return [dict(b=g['b'],t=' '.join(x[4] for x in g['lines']),n=len(g['lines'])) for g in G]
if __name__=='__main__':
    for p in sys.argv[1:]:
        sz,W=ocr(p); G=group(W); print('##',p.split('/')[-1],sz)
        for i,g in enumerate(G): print(i,g['b'],g['n'],g['t'][:90])
        json.dump(G,open('/home/claude/viet/g/'+p.split('/')[-1]+'.json','w'))
