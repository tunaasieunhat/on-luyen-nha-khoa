import pikepdf,io,sys
from pikepdf import PdfImage
from PIL import Image
p=pikepdf.open(sys.argv[1]); M,Q=int(sys.argv[3]),int(sys.argv[4])
for o in p.objects:
    if isinstance(o,pikepdf.Stream) and o.get('/Subtype')=='/Image' and '/SMask' not in o and int(o.Width)>200:
        r=len(o.read_raw_bytes())
        if r<30000: continue
        im=PdfImage(o).as_pil_image().convert('RGB'); m=max(im.size)
        if m>M: im=im.resize((round(im.width*M/m),round(im.height*M/m)),Image.LANCZOS)
        t=io.BytesIO(); im.save(t,'JPEG',quality=Q,optimize=True,progressive=True); t=t.getvalue()
        if len(t)<r*.92:
            o.write(t,filter=pikepdf.Name.DCTDecode); o.Width,o.Height=im.size; o.ColorSpace=pikepdf.Name.DeviceRGB; o.BitsPerComponent=8
            if '/DecodeParms' in o: del o['/DecodeParms']
p.save(sys.argv[2])
