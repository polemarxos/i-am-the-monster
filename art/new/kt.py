# Κάθοδος: παίζει ορόφους και βγάζει εικόνες. kt.py page
import sys
from shot import run
from PIL import Image
I=[];PG=sys.argv[1] if len(sys.argv)>1 else 'index.html'
BOT="""()=>{const K=['claw','stomp','fire','charge'];let n=0;while(G.on&&n++<9000){const m=G.m,i=__inp;m.hp=Math.max(m.hp,m.max*__MN);if(n%80==0){G.rage=100;berserk()}for(const h of G.H)if(!h.dead&&h.wait<=0)h.hp=Math.max(1,h.hp-h.max*.0022);const t=near();i.x=i.z=0;i.b=null;if(t){const a=t.x-m.x,b=t.z-m.z,d=Math.hypot(a,b)||.01;if(d>1.5){i.x=a/d;i.z=b/d}else{i.x=a/d*.05;i.z=b/d*.05;i.b=K[(n/5|0)%4]}}__tick(.04);if(!isFinite(m.x+m.hp))return'NaN';if(n==8900)return JSON.stringify([G.H,m.act,m.sup,m.x,m.z,m.stun,m.net,G.st_])}i.b=null;i.x=i.z=0;for(let q=0;q<6;q++)__tick(.04);return[!!G.win,n,G.m.hp|0]}""".replace("i.b=null;i.x=i.z=0;for(let q","__inp.b=null;__inp.x=__inp.z=0;for(let q")
def f(g):
    def sh(w=300):g.evaluate("window.__nr=0;__tick(.02);window.__nr=1");g.wait_for_timeout(w);g.screenshot(path='tmp.png');I.append(Image.open('tmp.png').convert('RGB'))
    g.evaluate("""window.__nr=1;window.__MN=.5;window.__SD=1;sv.runs=9;sv.tut=1;sv.v12=sv.v13=sv.v14=1;sv.wm=28;sv.xp={};let q=0;for(const k in GOF){sv.gd=sv.gd||{};sv.gd[k]=1;if(k!='oni'&&k!='mant'){sv.own[k]=1;sv.xp[k]=LVX[[19,14,9,5,17][q++%5]]}}sv.sr={drak:3,cerb:1};sv.ty={drak:1};sv.mon='drak';__menu()""");g.wait_for_timeout(1200);g.evaluate("for(let i=0;i<20;i++)__tick(.03)");sh();g.evaluate("document.getElementById('kdb').click()");sh();g.evaluate("document.getElementById('kag').click()");sh(700)
    L=list(range(30)) if len(sys.argv)<3 else eval(sys.argv[2])
    for fl in L:
        g.evaluate("f=>{sv.kd=sv.kd||{out:[],hp:{}};if(__SD)sv.kd={out:[],hp:{},sd:Math.random()*1e6|0};sv.kd.f=f;document.querySelectorAll('.scr').forEach(e=>e.classList.remove('on'));__menu();document.getElementById('kdb').click()}",fl)
        lose=fl in(4,29) and fl!=L[-1] or fl==L[-1] and 0
        k=g.evaluate("()=>{const B=[...document.querySelectorAll('.kg button:not([disabled])')];const b=B[Math.random()*Math.min(5,B.length)|0];b.click();return b.dataset.k}")
        if fl in(4,29,12):g.wait_for_timeout(500);sh()
        g.evaluate("document.getElementById('kag').click()")
        for _ in range(100):
            g.wait_for_timeout(100);g.evaluate("__tick(.001)")
            if g.evaluate("k=>!!ARTM[k]&&__room()==G.room&&G.H.every(h=>ART.M[h.c])",k):break
        else:print('ROOM?',g.evaluate("[__room(),G.room,G.H.map(h=>h.c)]"))
        if fl in(4,29):
            g.evaluate("for(let i=0;i<70;i++){G.m.hp=G.m.max;__tick(.04)}document.getElementById('msg').style.opacity=0");sh()
        if fl==4:
            g.evaluate("for(const h of G.H)if(CLS[h.c].b)h.hp=h.max*.3;for(let i=0;i<30;i++){G.m.hp=G.m.max;__tick(.04)}G.m.hp=1;G.n.rev=0;for(let i=0;i<900&&G.on;i++){G.m.hp=Math.min(G.m.hp,1);__tick(.05)}");g.wait_for_timeout(2800);sh();print('έχασε',g.evaluate("JSON.stringify(sv.kd)"));g.evaluate("document.getElementById('ov1').click()");g.wait_for_timeout(500);sh();k=g.evaluate("()=>{const b=document.querySelector('.kg button:not([disabled])');b.click();return b.dataset.k}");g.evaluate("document.getElementById('kag').click()")
            for _ in range(60):
                g.wait_for_timeout(100);g.evaluate("__tick(.001)")
                if g.evaluate("k=>!!ARTM[k]&&__room()==G.room",k):break
            print('ξανά, ζωή αρχηγού',g.evaluate("G.kd.bs.map(h=>h.hp/h.max)"))
        r=g.evaluate(BOT);g.wait_for_timeout(2300);print(fl+1,k,r,g.evaluate("[sv.kd&&sv.kd.f,sv.sk,sv.kb,G.xg,(document.querySelector('#news.on h2')||{}).textContent]"),flush=True)
        if fl in(0,29):sh()
    g.evaluate("__menu()");g.wait_for_timeout(500);sh()
run(f,(393,780),1.2,PG)
w,h=I[0].size;C=6;o=Image.new('RGB',(C*w,-(-len(I)//C)*h))
for i,m in enumerate(I):o.paste(m,(i%C*w,i//C*h))
o.resize((2300,o.height*2300//o.width)).save('/tmp/kt.jpg',quality=88)
