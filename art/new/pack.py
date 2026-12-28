# art/base.js (αίθουσες, υφές, ήρωες) και art/m_<τέρας>.js
import json,base64,io,sys,numpy as np
from PIL import Image
G='/home/claude/gfx/'
b64=lambda b:base64.b64encode(b).decode()
def model(D):
    B=bytearray();P=[]
    for q in D['parts']:
        v=np.array(q['v'],np.float32);s=float(np.abs(v).max())or 1;n=len(v)//3;ix=np.array(q['i'],np.uint32);assert n<65536
        P.append([q['p'],q['k'],n,len(ix),round(s,5),1 if'n'in q and't'in q else 0])
        B+=(v/s*32767).round().astype('<i2').tobytes();B+=ix.astype('<u2').tobytes()
        B+=(np.array(q['n'])*127).round().astype(np.int8).tobytes();B+=(np.sqrt(np.clip(np.array(q['c']),0,1))*255).round().astype(np.uint8).tobytes()
        if't'in q:B+=(np.array(q['t'])*255).round().astype(np.uint8).tobytes()
        while len(B)%2:B+=b'\0'
    return dict(piv=D['piv'],eyes=D.get('eyes',[]),parts=P,bin=b64(bytes(B)))
def lava(im):
    # η λάβα βγήκε κάτασπρη από το Blender: της δίνω χρώμα και ροή
    from scipy.ndimage import gaussian_filter,zoom
    a=np.asarray(im).astype(np.float32)/255;h,w=a.shape[:2];rs=np.random.RandomState(5);n=np.zeros((h,w),np.float32)
    for k,g in((10,1),(26,.6),(70,.4)):n+=zoom(rs.uniform(size=(h*k//w+4,k+4)),(h/(h*k//w+4)*1.0,w/(k+4)*1.0),order=3)[:h,:w]*g
    n=(n-n.min())/(n.max()-n.min());rid=1-np.abs(n*2-1)**.7;t=np.clip(.15+.85*rid**1.6,0,1)[...,None]
    L=np.where(t<.5,np.array([.42,.035,.008])+(np.array([.95,.22,.02])-np.array([.42,.035,.008]))*t*2,np.array([.95,.22,.02])+(np.array([1,.72,.2])-np.array([.95,.22,.02]))*(t*2-1))
    m=np.clip((a.min(2)-.34)/.3,0,1);m=gaussian_filter(m,.8)[...,None];return Image.fromarray(((a*(1-m)+L*1.35*m).clip(0,1)*255).astype(np.uint8))
def img(f,q,rgba=0,sz=None):
    im=Image.open(G+f).convert('RGBA'if rgba else'RGB')
    if f=='floor2.png':im=lava(im)
    if sz:im=im.resize(sz,Image.LANCZOS)
    o=io.BytesIO();im.save(o,'WEBP',quality=q);return'data:image/webp;base64,'+b64(o.getvalue())
HX='dig zet mdi vid bru mom rai zho ros stn iva hei unp beo tel gsr bas xar'.split()
def main(W,mons):
    if'heroes'in mons:
        H=json.load(open(G+'heroes.json'))
        for k in HX:s=f'ART.M.{k}='+json.dumps(model(H[k]),separators=(',',':'))+';';open(W+f'h_{k}.js','w').write(s);print(k,len(s)//1024,end=' ')
        open(W+'castle.js','w').write('ART.M.castle='+json.dumps(model(H['castle']),separators=(',',':'))+';');print();return
    if'base'in mons:
        H=json.load(open(G+'heroes.json'));T={k:'data:image/webp;base64,'+b64(open(G+f'tex_{k}.webp','rb').read())for k in('skin','scale','fur','stone','wood','metal','hair')}
        s='window.ART='+json.dumps(dict(floor=[img(f'floor{i}.png',84)for i in range(3)],cam=[img(f'cam{i}.png',84,1)for i in range(3)],tex=T,M={k:model(v)for k,v in H.items()if k not in HX and k!='castle'}),separators=(',',':'))+';window.ARTM={};'
        open(W+'base.js','w').write(s);print('base',len(s)//1024,'KB')
    for k in mons:
        if k[:2]=='g_':s=f'ARTG.{k[2:]}='+json.dumps(model(json.load(open(G+f'glite/{k[2:]}.json'))),separators=(',',':'))+';';open(W+f'{k}.js','w').write(s);print(k,len(s)//1024,'KB');continue
        if k=='base':continue
        if k[0]=='p'and k[1:].isdigit():
            s=f'PLC[{k[1:]}]='+json.dumps(dict(f=img(f'floor{k[1:]}.png',82),c=img(f'cam{k[1:]}.png',82,1)),separators=(',',':'))+';';open(W+f'{k}.js','w').write(s);print(k,len(s)//1024,'KB');continue  # startswith('p')
        s=f'ARTM.{k}='+json.dumps(model(json.load(open(G+f'mlite/{k}.json'))),separators=(',',':'))+';';open(W+f'm_{k}.js','w').write(s);print(k,len(s)//1024,'KB')
if __name__=='__main__':main('/home/claude/teras2/art/',sys.argv[1:]or['base','drak','mino','medu','cycl'])
