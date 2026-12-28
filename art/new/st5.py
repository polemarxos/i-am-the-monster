import sys
from shot import run
from PIL import Image
ims=[]
def f(g):
    g.evaluate("window.__nr=1;sv.runs=9;sv.tut=1;sv.gore=0;for(const k in MON)sv.own[k]=1;sv.sr={}");
    for k in g.evaluate("Object.keys(MON)"):
        g.evaluate("k=>{sv.sr[k]=5;sv.xp={[k]:LVX[19]};__menu();document.querySelector('[data-m='+k+']').click()}",k)
        for _ in range(60):
            g.wait_for_timeout(100);g.evaluate("__tick(.02)")
            if g.evaluate("k=>!!ARTM[k]&&__room()==HOME[k]",k):break
        g.evaluate("document.querySelectorAll('.scr').forEach(e=>e.style.opacity=0);for(let i=0;i<5;i++)__tick(.03);window.__nr=0;__tick(.01);window.__nr=1");g.wait_for_timeout(150);g.screenshot(path='tmp.png',clip=dict(x=0,y=0,width=400,height=400));ims.append(Image.open('tmp.png').convert('RGB'))
run(f,(400,860),1,'index.html')
o=Image.new('RGB',(2000,1332))
for i,m in enumerate(ims):o.paste(m.resize((333,333)),(i%6*333,i//6*333))
o.save(sys.argv[1],quality=86)
