import sys, os, subprocess, json, glob
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
R='/home/claude/on-luyen-nha-khoa/slides'
fs=sorted(f for d in sorted(glob.glob(R+'/*/fig')) if not d.endswith('/thcb/fig') for f in glob.glob(d+'/*.webp'))
os.makedirs('png',exist_ok=True)
def run(f):
    key=f[len(R)+1:]; out='txt/'+key.replace('/','__')+'.txt'
    if os.path.exists(out): return
    im=Image.open(f).convert('L'); 
    if im.width<1400: im=im.resize((im.width*2,im.height*2))
    p='png/'+key.replace('/','__')+'.png'; im.save(p)
    t=subprocess.run(['tesseract',p,'-','-l','eng','--psm','11'],capture_output=True,text=True).stdout
    os.makedirs('txt',exist_ok=True); open(out,'w').write(t); os.remove(p)
os.makedirs('txt',exist_ok=True)
with ThreadPoolExecutor(2) as ex: list(ex.map(run,fs))
print('xong',len(fs))
