import sys
from shot import run
from PIL import Image
ims=[]
def f(g):
    def sh(n=3):g.evaluate("n=>{window.__nr=0;for(let i=0;i<n;i++)__tick(.03);window.__nr=1}",n);g.screenshot(path='tmp.png');ims.append(Image.open('tmp.png').convert('RGB'))
    PL="""N=>{const K=['claw','stomp','claw','charge'];let n=0;while(G.on&&n++<N){const m=G.m,g=G.gd;m.hp=m.max;const t=g.hnd||near();const i=__inp;i.x=i.z=0;i.b=null;if(t){const a=t.x-m.x,b=t.z-m.z,d=Math.hypot(a,b)||.01,k=(t.rad||0)+1.4;if(d>k){i.x=a/d;i.z=b/d}else{i.x=a/d*.05;i.z=b/d*.05;i.b=K[(n/5|0)%4]}}const p=g.ph,f=g.fin;__tick(.04);if(g.ph!=p||g.fin!=f)break}__inp.b=null;__inp.x=__inp.z=0;return[G.gd.ph,G.gd.fin,Math.round(G.gd.hp/G.gd.max*100),G.on]}"""
    for k in sys.argv[2].split(','):
        g.evaluate("k=>{sv.own[k]=1;sv.mon=k;sv.sy={[k]:5};sv.xp={[k]:LVX[9]};window.__nr=1;look=k;document.querySelectorAll('.scr').forEach(e=>e.classList.remove('on'));__menu();document.querySelector('[data-m='+k+']').click();document.getElementById('stob').click()}",k);g.wait_for_timeout(300)
        if len(sys.argv)>3:g.screenshot(path='tmp.png');ims.append(Image.open('tmp.png').convert('RGB'))
        g.evaluate("document.querySelector('.gd button').click()")
        for _ in range(60):
            g.wait_for_timeout(150);g.evaluate("__tick(.001)")
            if g.evaluate("k=>!!ARTM[k]&&__room()==11&&!!__god()",k):break
        g.evaluate("for(let i=0;i<50;i++){G.m.hp=G.m.max;__tick(.03)}");sh()
        if len(sys.argv)>3:
            g.evaluate("for(let i=0;i<34;i++){G.m.hp=G.m.max;__tick(.05);if(G.gd.hnd)break}");sh()
        for q in range(4):
            r=g.evaluate(PL,1500);print(k,r)
            g.evaluate("for(let i=0;i<%d;i++){G.m.hp=G.m.max;__tick(.05)}"%(7 if q<2 else 14));sh()
        r=g.evaluate(PL,900);print(k,r);g.evaluate("for(let i=0;i<9;i++)__tick(.04)");sh();g.evaluate("for(let i=0;i<30;i++)__tick(.05)");sh()
        if len(sys.argv)>3:g.wait_for_timeout(5800);g.screenshot(path='tmp.png');ims.append(Image.open('tmp.png').convert('RGB'))
run(f,(360,780),1)
w,h=ims[0].size;C=min(len(ims),10 if len(sys.argv)>3 else 7);o=Image.new('RGB',(C*w,-(-len(ims)//C)*h))
for i,m in enumerate(ims):o.paste(m,(i%C*w,i//C*h))
if o.width>2200:o=o.resize((2200,o.height*2200//o.width))
o.save(sys.argv[1],quality=88)
