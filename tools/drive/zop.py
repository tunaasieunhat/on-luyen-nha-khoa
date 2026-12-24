import pikepdf,sys,zopfli.zlib as z
from concurrent.futures import ProcessPoolExecutor
def f(b): return z.compress(b,numiterations=5)
if __name__=='__main__':
    p=pikepdf.open(sys.argv[1]); S=[o for o in p.objects if isinstance(o,pikepdf.Stream) and str(o.get('/Filter',''))=='/FlateDecode' and '/DecodeParms' not in o and o.get('/Type') not in('/XRef','/ObjStm')]
    D=[o.read_bytes() for o in S]
    with ProcessPoolExecutor(2) as e: R=list(e.map(f,D,chunksize=4))
    for o,r in zip(S,R):
        if len(r)<len(o.read_raw_bytes()): o.write(r,filter=pikepdf.Name.FlateDecode)
    p.save(sys.argv[2],object_stream_mode=pikepdf.ObjectStreamMode.generate,compress_streams=True)
