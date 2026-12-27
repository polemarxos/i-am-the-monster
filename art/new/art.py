from PIL import Image
import base64,io,json
def w(f,q,sz=None):
    im=Image.open(f);im=im.convert('RGBA' if 'cam' in f else 'RGB')
    if sz:im=im.resize(sz,Image.LANCZOS)
    b=io.BytesIO();im.save(b,'WEBP',quality=q);print(f,im.size,len(b.getvalue())//1024,'KB');return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
TX={k:'data:image/webp;base64,'+base64.b64encode(open(f'tex_{k}.webp','rb').read()).decode()for k in('skin','scale','fur','stone','wood','metal','hair')}
open('art.js','w').write('window.ART={floor:"%s",cam:"%s",models:%s,tex:%s};'%(w('floor0.png',86),w('cam0.png',86),open('models.json').read(),json.dumps(TX)))
