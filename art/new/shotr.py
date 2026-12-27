import sys,json
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont
import glob
J=open('/home/claude/t/node_modules/three/build/three.min.js').read()
N=dict(drak='Το Τέρας',mino='Μινώταυρος',medu='Μέδουσα',cycl='Κύκλωπας',hydra='Λερναία Ύδρα',cerb='Κέρβερος',harp='Άρπυια',talos='Τάλως',nemea='Λιοντάρι της Νεμέας',skyl='Σκύλλα',kali='Καλικάντζαρος',fenr='Φενρίρ',oni='Όνι',yeti='Γιέτι',krak='Κράκεν',baba='Μπάμπα Γιάγκα',golem='Γκόλεμ',joro='Γιορόγκουμο',ammit='Άμμιτ',kram='Κράμπους',nian='Νιάν',mant='Μαντικώρας',groot='Γκρούτσλανγκ',chup='Τσουπακάμπρα')
def shoot(L,out,cols=4,W=460,H=460,back=False,label=True):
    ims=[]
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport={'width':W,'height':H},device_scale_factor=1.5);g.on('pageerror',lambda e:print('ERR',e.stack[:500]))
        g.route('**/three.min.js',lambda r:r.fulfill(body=J,content_type='text/javascript'));g.route('**/fonts.g*',lambda r:r.abort());g.add_init_script("window.__stop=1");g.goto('file:///home/claude/gfx/lookm.html');g.wait_for_timeout(1500)
        g.evaluate("q=>__ev(q)","""(()=>{__tick(.03);for(const e of document.body.children)if(e.id!='c')e.style.display='none';window.__hid=[];S.traverse(o=>{if(o.userData&&o.userData.nw)__hid.push(o)});__hid.forEach(o=>o.visible=false);
         if(!VM.pelt)VM.pelt=new THREE.MeshStandardMaterial({vertexColors:true,roughness:.85,envMap:ENV,envMapIntensity:.3});
         window.C2=new THREE.PerspectiveCamera(30,1,.1,100);
         window.showM=(n,D,back)=>{if(window.__m)S.remove(__m);const g=new THREE.Group;for(const q of D.parts){const e=new THREE.BufferGeometry;e.setAttribute('position',new THREE.Float32BufferAttribute(q.v,3));e.setAttribute('normal',new THREE.Float32BufferAttribute(q.n,3));e.setAttribute('color',new THREE.Float32BufferAttribute(q.c,3));if(q.t)e.setAttribute('uv',new THREE.Float32BufferAttribute(q.t,2));e.setIndex(q.i);const m=new THREE.Mesh(e,(n=='drak'||n=='old'?{hair:VM.hairr}:{fur:VM.pelt,metal:VM.metal2})[q.k]||VM[q.k]);m.castShadow=m.receiveShadow=q.k!='glow';m.position.fromArray(D.piv[q.p]);g.add(m)}
          g.position.set(0,0,-5);S.add(g);window.__m=g;const B=new THREE.Box3().setFromObject(g),c=B.getCenter(new THREE.Vector3),s=B.getSize(new THREE.Vector3),r=Math.max(s.y,s.x,s.z*.8)*.62;const a=back?Math.PI-.35:.42,d=r/Math.tan(15*Math.PI/180);C2.position.set(c.x+Math.sin(a)*d*.93,c.y+d*.36,c.z+Math.cos(a)*d*.93);C2.lookAt(c);sun.position.set(6,13,6);sun.intensity=1.5;glow.position.set(c.x-3,c.y+1.5,c.z+3);glow.intensity=1.2;ren.render(S,C2);return ren.domElement.toDataURL("image/png")}})()""")
        for n in L:
            D=json.load(open('mreal/drak.json')) if n=='drak' and 'old' in L else json.load(open('models.json'))['drak'] if n in('drak','old') else json.load(open(f'mreal/{n}.json'))
            u=g.evaluate("([n,D,k])=>showM(n,D,k)",[n,D,back]);import base64,io;ims.append(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB'))
        b.close()
    w,h=ims[0].size;R=(len(L)+cols-1)//cols;S=Image.new('RGB',(cols*(w+8)+8,R*(h+8)+8),'#0c0a0c');f=ImageFont.truetype(glob.glob('/usr/share/fonts/**/*Sans*Bold.ttf',recursive=True)[0],34);d=ImageDraw.Draw(S)
    N['old']='Όπως το ενέκρινες';N['drak']='Με νέα γούνα' if 'old' in L else N['drak']
    for i,(n,m)in enumerate(zip(L,ims)):
        x,y=8+i%cols*(w+8),8+i//cols*(h+8);S.paste(m,(x,y))
        if label:t=N[n];q=d.textlength(t,font=f);d.rectangle((x,y+h-54,x+q+28,y+h),fill='#0c0a0c');d.text((x+14,y+h-27),t,fill='#f4efe6',font=f,anchor='lm')
    S.save(out);print(S.size)
if __name__=='__main__':shoot(sys.argv[2:],sys.argv[1])
