# πορτρέτα των 24 τεράτων -> art/por.js
import base64,io,json,sys
from shot import run
from PIL import Image,ImageDraw
s=open('index.html').read();a="if(menu){const st=";assert s.count(a)==1
s=s.replace(a,"if(menu&&window.__por){if(!window.__pl){const l=window.__pl=new THREE.DirectionalLight(0xffe6d0,1.5);l.position.set(3,5,8);S.add(l);S.add(l.target);const q=new THREE.HemisphereLight(0xffffff,0x604040,.55);S.add(q);window.__ph=q}S.fog=null;S.background=new THREE.Color(0x2a1d22);for(const o of S.children)if(!o.isLight){let a=0;o.traverse(x=>{if(x==mp.root)a=1});o.visible=!!a}window.__pl.target.position.set(0,2,-4.4);const b=new THREE.Box3();mp.h.updateWorldMatrix(true,true);b.setFromObject(mp.h);const c=b.getCenter(new THREE.Vector3),z=b.getSize(new THREE.Vector3);window.__pz=[z.x,z.y,z.z,c.x,c.y,c.z];const d=Math.min(3.1,Math.max(1.5,Math.max(z.y,Math.min(z.x,z.y*1.7)))),f=window.__por[0]||1;cam.clearViewOffset();cam.aspect=1;cam.position.set(c.x+d*.75*f,c.y+d*.22,c.z+d*2.1*f);cam.lookAt(c.x,c.y-d*.1+window.__por[1]*d,c.z);cam.updateProjectionMatrix();camP.copy(cam.position);return}\n"+a)
open('port.html','w').write(s)
F={}
try:F=json.load(open('por.json'))
except:pass
O=json.loads(open('art/por.js').read()[12:]);S=[]
def f(g):
    g.add_style_tag(content='.scr,#hud,#toast,#rv{display:none!important}')
    ks=sys.argv[1:] or g.evaluate("Object.keys(MON)");g.evaluate("window.__nr=1;for(const k in MON)sv.own[k]=1;sv.runs=9;window.__por=[1,0]")
    for k in ks:
        g.evaluate("([k,p])=>{window.__por=p;document.querySelector('[data-m='+k+']').click()}",[k,F.get(k,[1,0])])
        for _ in range(60):
            g.wait_for_timeout(100);g.evaluate("__tick(.001)")
            if g.evaluate("k=>!!ARTM[k]",k):break
        g.wait_for_timeout(500);g.evaluate("for(let i=0;i<6;i++)__tick(.03);window.__nr=0;__tick(.02);window.__nr=1");g.wait_for_timeout(100);g.screenshot(path='tmp.png')
        m=Image.open('tmp.png').convert('RGB').resize((168,168),Image.LANCZOS);b=io.BytesIO();m.save(b,'WEBP',quality=82);O[k]='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode();S.append((k,m));print(k,[round(x,2) for x in g.evaluate("window.__pz")],flush=True)
run(f,(420,420),1,'port.html')
open('art/por.js','w').write('window.PORI='+json.dumps(O))
o=Image.new('RGB',(168*8,168*3))
for i,(k,m) in enumerate(S):ImageDraw.Draw(m).text((4,4),k,fill='yellow');o.paste(m,(i%8*168,i//8*168))
o.save('/tmp/por.jpg',quality=88);import os;print(os.path.getsize('art/por.js'))
