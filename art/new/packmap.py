import base64,io
from PIL import Image
o={}
for k,f in(('l','/tmp/WL.png'),('b','/tmp/WB.png')):
    i=Image.open(f).convert('RGB');b=io.BytesIO();i.save(b,'WEBP',quality=70,method=5);o[k]='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
s='window.WMAPI={l:"'+o['l']+'",b:"'+o['b']+'"};';open('art/wmap.js','w').write(s);print('wmap',len(s)//1024,'KB')
