from shot import run
from PIL import Image
I=[]
s=open('index.html').read();a="if(menu){const st=";assert s.count(a)==1
s=s.replace(a,"if(window.__cl&&!menu){const h=G.H.find(h=>h.c=='xar');if(h){cam.clearViewOffset();cam.aspect=VW/VH;const c=window.__cl;cam.position.set(h.x+c[0],c[1],h.z+c[2]);cam.lookAt(h.x+c[4],c[3],h.z);cam.updateProjectionMatrix();camP.copy(cam.position);return}}\n"+a);open('port.html','w').write(s)
def f(g):
    def sh(h):
        g.evaluate("h=>{for(const e of document.querySelectorAll('#hud,#rv,#toast,#vg'))e.style.visibility=h?'hidden':'visible';window.__nr=0;__tick(.01);window.__nr=1}",h);g.wait_for_timeout(200);g.screenshot(path='tmp.png');I.append(Image.open('tmp.png').convert('RGB'))
    g.evaluate("window.__nr=1;sv.runs=9;sv.tut=1;sv.v12=sv.v13=sv.v14=1;sv.own.cerb=1;sv.xp={cerb:LVX[19]};sv.ty={cerb:1};sv.mon='cerb';sv.kd={f:29,out:[],hp:{},sd:5};__menu();document.getElementById('kdb').click();document.getElementById('kag').click()")
    for _ in range(100):
        g.wait_for_timeout(100);g.evaluate("__tick(.001)")
        if g.evaluate("!!ARTM.cerb&&__room()==11&&!!ART.M.xar"):break
    g.evaluate("for(let i=0;i<60;i++){G.m.hp=G.m.max;G.m.x=0;G.m.z=4;__tick(.04)}const h=G.H[0];h.x=0;h.z=-2;h.dir=0;h.stun=2;window.__cl=[.9,3.2,11,3,0]");g.evaluate("for(let i=0;i<4;i++)__tick(.03);G.H[0].dir=.1");sh(1)
    g.evaluate("window.__cl=[.5,5,5.2,4.4,.1]");sh(1)
    g.evaluate("window.__cl=null;const h=G.H[0];h.stun=0;h.hp=h.max*.45;for(let i=0;i<70;i++){G.m.hp=G.m.max;G.m.x=1;G.m.z=3;__tick(.04)}");sh(0)
    g.evaluate("for(let i=0;i<50;i++){G.m.hp=G.m.max;G.m.x=1;G.m.z=3;__tick(.04);if(G.Z.length>8&&i>20)break}document.getElementById('msg').style.opacity=0");sh(0)
run(f,(560,780),1.3,'port.html')
w,h=I[0].size;o=Image.new('RGB',(4*w,h))
for i,m in enumerate(I):o.paste(m,(i*w,0))
o.resize((2200,h*2200//(4*w))).save('/tmp/xar.jpg',quality=90);I[0].save('/tmp/xar0.png');I[1].save('/tmp/xar1.png')
