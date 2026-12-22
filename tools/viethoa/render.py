# Việt hóa hình: S[key] = dict(crop=(l,t,r,b) tuỳ chọn, L=[(x0,y0,x1,y1,'chữ Việt',align,size?)...])
import sys, json, statistics, textwrap
from PIL import Image, ImageDraw, ImageFont
import os
R=os.environ.get('VIBASE','/home/claude/on-luyen-nha-khoa/slides/')
FONT=os.environ.get('VIFONT','/home/claude/on-luyen-nha-khoa/tools/shm/BeVietnamPro-Medium.ttf')
def bg(im,x0,y0,x1,y1):
    px=[]
    W,H=im.size
    for x in range(max(0,x0-3),min(W,x1+3)):
        for y in (max(0,y0-3),min(H-1,y1+2)): px.append(im.getpixel((x,y)))
    for y in range(max(0,y0-3),min(H,y1+3)):
        for x in (max(0,x0-3),min(W-1,x1+2)): px.append(im.getpixel((x,y)))
    return tuple(int(statistics.median(c[i] for c in px)) for i in range(3))
def wraps(text,n):
    w=text.split()
    if n==1 or len(w)<n: return [text] if n==1 else None
    best=None
    import itertools
    for cut in itertools.combinations(range(1,len(w)),n-1):
        parts=[' '.join(w[i:j]) for i,j in zip((0,)+cut,cut+(len(w),))]
        m=max(len(p) for p in parts)
        if best is None or m<best[0]: best=(m,parts)
    return best[1]
def fit(d,text,w,h,size):
    for s in range(size,8,-1):
        f=ImageFont.truetype(FONT,s)
        for n in (1,2,3):
            lines=text.split('\n') if '\n' in text else wraps(text,n)
            if not lines: continue
            lw=max(d.textlength(l,font=f) for l in lines); lh=s*1.18*len(lines)
            if lw<=w and lh<=h+s*0.4: return f,lines,s
    f=ImageFont.truetype(FONT,9); return f,wraps(text,2) or [text],9
_W={}
def words(path):
    if path not in _W:
        import vgrp; _W[path]=vgrp.ocr(path)[1]
    return _W[path]
def snap(path,b,m=14):
    x0,y0,x1,y1=b
    for w in words(path):
        cx,cy=(w[0]+w[2])/2,(w[1]+w[3])/2
        if x0-m<=cx<=x1+m and y0-m<=cy<=y1+m and (w[3]-w[1])<120:
            x0,y0,x1,y1=min(x0,w[0]),min(y0,w[1]),max(x1,w[2]),max(y1,w[3])
    return x0,y0,x1,y1
def render(key,spec,out):
    im=Image.open(R+key).convert('RGB')
    IP=spec.get('inpaint')
    if IP:
        import cv2,numpy as np
        a=cv2.cvtColor(np.array(im),cv2.COLOR_RGB2BGR); g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY)
        M=np.zeros(g.shape,np.uint8)
        for it in spec['L']:
            x0,y0,x1,y1=it[:4]
            if spec.get('snap',True): x0,y0,x1,y1=snap(R+key,(x0,y0,x1,y1))
            x0,y0,x1,y1=[max(0,int(v)) for v in (x0-3,y0-3,x1+3,y1+3)]
            r=g[y0:y1,x0:x1].astype(int); md=np.median(r)
            M[y0:y1,x0:x1]=(abs(r-md)>45).astype(np.uint8)*255
        M=cv2.dilate(M,np.ones((3,3) if spec.get('dil') else (5,5),np.uint8),iterations=spec.get('dil',2))
        a=cv2.inpaint(a,M,7,cv2.INPAINT_TELEA)
        im=Image.fromarray(cv2.cvtColor(a,cv2.COLOR_BGR2RGB))
    d=ImageDraw.Draw(im)
    for it in spec['L']:
        x0,y0,x1,y1,t=it[:5]
        if spec.get('snap',True): x0,y0,x1,y1=snap(R+key,(x0,y0,x1,y1))
        al=it[5] if len(it)>5 else 'c'; sz=it[6] if len(it)>6 else None
        ex=it[7] if len(it)>7 else 0   # cho phép nới rộng ngang (px) mỗi bên
        c=bg(im,x0,y0,x1,y1)
        if not IP: d.rectangle([x0-2,y0-2,x1+2,y1+2],fill=c)
        lum=sum(c)/3; col=(20,20,20) if lum>110 else (250,250,250)
        if len(it)>8 and it[8]: col=tuple(it[8])
        X0,X1={'l':(x0,x1+ex),'r':(x0-ex,x1)}.get(al,(x0-ex,x1+ex))
        if not t.strip(): continue
        if len(it)>9 and it[9]:
            f=ImageFont.truetype(FONT,sz or spec.get('fs') or 16); ls=t.split('\n')
            tw=int(max(d.textlength(l,font=f) for l in ls))+4; th=int(f.size*1.2*len(ls))+4
            lay=Image.new('RGBA',(tw,th),(0,0,0,0)); dl=ImageDraw.Draw(lay)
            for i,l in enumerate(ls): dl.text(((tw-dl.textlength(l,font=f))/2,2+i*f.size*1.2),l,font=f,fill=col+(255,))
            lay=lay.rotate(it[9],expand=True,resample=Image.BICUBIC)
            im.paste(lay,(int((x0+x1)/2-lay.width/2),int((y0+y1)/2-lay.height/2)),lay); continue
        f,lines,s=fit(d,t,X1-X0,y1-y0,sz or spec.get('fs') or max(10,int((y1-y0)/ (1 if (y1-y0)<34 else 2) *0.85)))
        if ex and not IP and spec.get('paintex',True): d.rectangle([X0-2,y0-2,X1+2,y1+2],fill=c)
        tot=s*1.18*len(lines); y=(y0+y1)/2-tot/2
        for l in lines:
            lw=d.textlength(l,font=f); x={'l':X0,'r':X1-lw}.get(al,(X0+X1)/2-lw/2)
            d.text((x,y),l,font=f,fill=col,**({'stroke_width':max(2,s//10),'stroke_fill':(255,255,255)} if IP=='halo' else {})); y+=s*1.18
    if spec.get('crop'): im=im.crop(spec['crop'])
    im.save(out,quality=92)
if __name__=='__main__':
    S=json.load(open(sys.argv[1]))
    od=sys.argv[2] if len(sys.argv)>2 else 'vi'; os.makedirs(od,exist_ok=True)
    only=sys.argv[3:] 
    for k,v in S.items():
        if only and k not in only: continue
        render(k+('.jpg' if '.' not in k else ''),v,od+'/'+os.path.basename(k)+('.jpg' if '.' not in k else ''))
