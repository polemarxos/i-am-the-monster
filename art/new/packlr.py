import io,base64,json
from PIL import Image
L={}
for k in 'hp,pw,sp,rev,spike,oil,door,bat,spy'.split(','):
    L[k]=[]
    for s in range(5):
        o=io.BytesIO();Image.open(f'/home/claude/gfx/lair/{k}{s}.png').convert('RGB').save(o,'WEBP',quality=68,method=5);L[k].append('data:image/webp;base64,'+base64.b64encode(o.getvalue()).decode())
s='window.LRI='+json.dumps(L)+';';open('/home/claude/teras2/art/lr.js','w').write(s);print(len(s)//1024,'KB')
