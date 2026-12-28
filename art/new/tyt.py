import sys
from shot import run
from PIL import Image
I=[]
def f(g):
    def sh():g.evaluate("window.__nr=0;__tick(.02);window.__nr=1");g.wait_for_timeout(200);g.screenshot(path='tmp.png');I.append(Image.open('tmp.png').convert('RGB'))
    g.evaluate("window.__nr=1;sv.runs=9;sv.tut=1;sv.v12=sv.v13=sv.v14=1;sv.wm=28;for(const k in GOF){sv.gd=sv.gd||{};sv.gd[k]=1;sv.own[k]=1}sv.xp={cerb:LVX[19]};sv.sr={cerb:3};sv.mon='cerb';__menu();document.querySelector('[data-m=cerb]').click()");g.wait_for_timeout(900);g.evaluate("for(let i=0;i<8;i++)__tick(.03)");sh()
    g.evaluate("document.getElementById('tyb').click()")
    for _ in range(80):
        g.wait_for_timeout(120);g.evaluate("__tick(.001)")
        if g.evaluate("!!ARTM.cerb&&__room()==11&&!!__god()"):break
    g.evaluate("for(let i=0;i<60;i++){G.m.hp=G.m.max;__tick(.04)}");sh()
    for ph in range(1,6):
        print(ph,g.evaluate("""()=>{const K=['claw','stomp','claw','charge'];let n=0;const p=G.gd.ph,f=G.gd.fin;while(G.on&&n++<9000){const m=G.m,g=G.gd;m.hp=m.max;G.rage=100;if(n%60==0)berserk();if(n%3==0)g.hp-=6;const t=g.hnd||near(),i=__inp;i.x=i.z=0;i.b=null;if(t){const a=t.x-m.x,b=t.z-m.z,d=Math.hypot(a,b)||.01,k=(t.rad||0)+1.4;if(d>k){i.x=a/d;i.z=b/d}else{i.x=a/d*.05;i.z=b/d*.05;i.b=K[(n/5|0)%4]}}__tick(.04);if(G.gd.ph!=p||G.gd.fin!=f)break}__inp.b=null;__inp.x=__inp.z=0;return[G.gd.ph,G.gd.fin,Math.round(G.gd.hp),n,G.on]}"""))
        g.evaluate("for(let i=0;i<%d;i++){G.m.hp=G.m.max;__tick(.05)}"%(110 if ph<5 else 12));sh()
    print(g.evaluate("()=>{let n=0;const i=__inp;while(G.on&&n++<800){const m=G.m,t=G.gd.hnd;m.hp=m.max;if(t){const a=t.x-m.x,b=t.z-m.z,d=Math.hypot(a,b);i.x=a/d*(d>3.4?1:.05);i.z=b/d*(d>3.4?1:.05);i.b=d>3.4?null:'claw'}__tick(.04)}i.b=null;i.x=i.z=0;for(let q=0;q<20;q++)__tick(.05);return[G.win,n]}"));sh();g.wait_for_timeout(6500);sh();print(g.evaluate("[G.win,G.banked,G.gd.gone,document.querySelector('.scr.on')&&document.querySelector('.scr.on').id]"));g.evaluate("document.getElementById('ov1')&&document.getElementById('ov1').click();for(let i=0;i<8;i++)__tick(.03)");sh()
run(f,(360,740),1,'index.html')
o=Image.new('RGB',(360*5,1480))
for i,m in enumerate(I[:10]):o.paste(m,(i%5*360,i//5*740))
o.save('/tmp/ty.jpg',quality=86)
