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
         {const c=document.createElement('canvas');c.width=c.height=64;const x=c.getContext('2d'),q=x.createRadialGradient(32,32,0,32,32,32);q.addColorStop(0,'rgba(255,255,255,.9)');q.addColorStop(.25,'rgba(255,255,255,.28)');q.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=q;x.fillRect(0,0,64,64);window.HT=new THREE.CanvasTexture(c)}
 const M2={l:[-1.0,-.1,-.5],r:[-.75,.1,.35],h:[.12,-.1,.08]};window.POS={drak:{l:[-1.25,.2,-.1],r:[-.3,0,.2],h:[.0,.25,.0]},mino:{l:[-1.1,0,-.4],h:[.2,-.1,0]},cycl:{l:[-1.3,0,-.4],r:[-.4,0,.15],h:[.1,-.15,0]},talos:{l:[-.9,0,-.3],r:[-.5,0,.2]},oni:{l:[-1.0,0,-.4],r:[-.3,0,.2],h:[.12,-.1,0]},yeti:{l:[-1.9,0,-.45],r:[-1.6,0,.45],h:[-.1,0,0]},golem:{l:[-1.5,0,-.3],r:[-.4,0,.1]},kali:{l:[-1.3,0,-.4],r:[-.6,0,.2],h:[.1,-.1,.12]},kram:{l:[-1.3,0,-.45],r:[-.6,0,.25],h:[.12,-.1,0]},chup:{l:[-1.3,0,-.4],r:[-1.0,0,.4],h:[.15,-.1,.1]},medu:{l:[-.5,0,-.6],r:[-.7,0,.5]},cerb:{l:[-.35,0,0],r:[.12,0,0]},fenr:{l:[-.4,0,0],h:[.15,-.1,0]},nemea:{r:[-.5,0,0],h:[.1,-.1,0]},nian:{r:[-.4,0,0],h:[.1,-.1,0]},mant:{l:[-.4,0,0],h:[.1,-.12,.06]},ammit:{l:[-.4,0,0],h:[.05,-.12,0]}};
 window.C2=new THREE.PerspectiveCamera(30,1,.1,100);
         window.showM=(n,D,back)=>{if(window.__m)S.remove(__m);const g=new THREE.Group;window.__p={};for(const q of D.parts){const e=new THREE.BufferGeometry;e.setAttribute('position',new THREE.Float32BufferAttribute(q.v,3));e.setAttribute('normal',new THREE.Float32BufferAttribute(q.n,3));e.setAttribute('color',new THREE.Float32BufferAttribute(q.c,3));if(q.t)e.setAttribute('uv',new THREE.Float32BufferAttribute(q.t,2));e.setIndex(q.i);const m=new THREE.Mesh(e,(n=='drak'||n=='old'?{hair:VM.hairr}:{fur:VM.pelt,metal:VM.metal2})[q.k]||VM[q.k]);m.castShadow=m.receiveShadow=q.k!='glow';(__p[q.p]=__p[q.p]||g.add(new THREE.Group).children[g.children.length-1]).add(m)}for(const e of D.eyes||[]){const s=new THREE.Sprite(new THREE.SpriteMaterial({map:HT,color:new THREE.Color(e[4],e[5],e[6]),blending:THREE.AdditiveBlending,depthWrite:false,transparent:true,opacity:n=='drak'?.75:.5}));const v=D.piv[e[0]];s.position.set(e[1]-v[0],e[2]-v[1],e[3]-v[2]+.06);s.scale.setScalar(n=='drak'?.8:Math.min(.5,e[7]*7));(__p[e[0]]||g).add(s)}
          for(const p in __p)__p[p].position.fromArray(D.piv[p]);if(window.POSE!==0){const P0=POS[n]||{};for(const p in P0)if(__p[p])__p[p].rotation.set(...P0[p])};g.position.set(0,0,-5);S.add(g);window.__m=g;g.updateMatrixWorld(true);const B=(()=>{const b=new THREE.Box3;g.traverse(o=>{if(o.isMesh)b.expandByObject(o)});return b})(),c=B.getCenter(new THREE.Vector3),s=B.getSize(new THREE.Vector3),r=Math.max(s.y,s.x,s.z*.8)*.56;const a=back?Math.PI-.35:n=='drak'?.12:.42,d=r/Math.tan(15*Math.PI/180);C2.position.set(c.x+Math.sin(a)*d*.93,c.y+d*(n=='drak'?.2:.36),c.z+Math.cos(a)*d*.93);C2.lookAt(c);
 sun.position.set(-5,11,7);sun.intensity=.62;sun.color.set(0x9fb4e0);S.traverse(o=>{if(o.isHemisphereLight)o.intensity=.3});if(!window.RL){window.RL=new THREE.SpotLight(0xff1a10,5,30,.7,.6,1);S.add(RL,RL.target)}RL.intensity=n=='drak'?2.6:4.2;RL.position.set(c.x+2.5,c.y+4.2,c.z-4.5);RL.target.position.copy(c);RL.target.updateMatrixWorld();glow.position.set(c.x+3,c.y+.5,c.z+3.2);glow.color.set(0xff7a3a);glow.intensity=n=='drak'?.12:.4;ren.render(S,C2);return ren.domElement.toDataURL("image/png")}})()""")
        for n in L:
            D=json.load(open('mreal/drak.json')) if n=='drak' else json.load(open('models.json'))['drak'] if n in('drak','old') else json.load(open(f'mreal/{n}.json'))
            u=g.evaluate("([n,D,k])=>showM(n,D,k)",[n,D,back]);import base64,io;ims.append(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB'))
        b.close()
    w,h=ims[0].size;R=(len(L)+cols-1)//cols;S=Image.new('RGB',(cols*(w+8)+8,R*(h+8)+8),'#0c0a0c');f=ImageFont.truetype(glob.glob('/usr/share/fonts/**/*Sans*Bold.ttf',recursive=True)[0],34);d=ImageDraw.Draw(S)
    N['old']='Όπως το ενέκρινες';N['drak']='Με νέα γούνα' if 'old' in L else N['drak']
    for i,(n,m)in enumerate(zip(L,ims)):
        x,y=8+i%cols*(w+8),8+i//cols*(h+8);S.paste(m,(x,y))
        if label:t=N[n];q=d.textlength(t,font=f);d.rectangle((x,y+h-54,x+q+28,y+h),fill='#0c0a0c');d.text((x+14,y+h-27),t,fill='#f4efe6',font=f,anchor='lm')
    S.save(out);print(S.size)
if __name__=='__main__':shoot(sys.argv[2:],sys.argv[1])
