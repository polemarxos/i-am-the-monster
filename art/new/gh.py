from shot import run
from PIL import Image
I=[]
def f(g):
    for m,d,st in(('drak',0,0),('chup',2,0),('cerb',1,4)):
        g.evaluate("([m,d,s])=>{window.__nr=1;sv.runs=9;sv.tut=1;sv.wm=28;sv.own[m]=1;sv.mon=m;sv.dn=d;sv.sr={[m]:s};sv.xp={[m]:LVX[9]};__menu();document.querySelector('[data-m='+m+']').click();document.getElementById('start').click();document.querySelector('[data-d=\"'+d+'\"]').click()}",[m,d,st])
        for _ in range(60):
            g.wait_for_timeout(120);g.evaluate("__tick(.001)")
            if g.evaluate("k=>!!ARTM[k]&&__room()==G.room",m):break
        for h in(0,1):
            g.evaluate("h=>{for(let i=0;i<50;i++){G.H.forEach(q=>q.cd=5);G.m.hp=G.m.max;G.m.hid=h*2;__tick(.03)}window.__nr=0;__tick(.02);window.__nr=1}",h);g.wait_for_timeout(200);g.screenshot(path='tmp.png');I.append(Image.open('tmp.png').convert('RGB').crop((0,150,390,640)))
        g.evaluate("for(let i=0;i<60;i++){G.m.hp=G.m.max;G.m.hid=0;__tick(.03)}");print(m,g.evaluate("G.on"))
        g.evaluate("G.on=false")
run(f,(390,800),1,'index.html')
o=Image.new('RGB',(390*6,490))
for i,m in enumerate(I):o.paste(m,(i*390,0))
o.save('/tmp/gh.jpg',quality=88)
