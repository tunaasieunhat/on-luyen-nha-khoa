import sys,json,os
sys.path.insert(0,'.')
import importlib; m=importlib.import_module(sys.argv[1]); S=m.S
os.environ['VIBASE']=sys.argv[2]
import render
render.R=sys.argv[2]
od=sys.argv[3]; os.makedirs(od,exist_ok=True)
for k,v in S.items():
    if len(sys.argv)>4 and k not in sys.argv[4:]: continue
    render.render(k+'.jpg',v,f'{od}/{k}.jpg')
