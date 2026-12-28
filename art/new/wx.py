import sys
from shot import run,SET
from PIL import Image
ims=[]
def f(g):
    for k,w in (('yeti','sno'),('skyl','sto'),('baba','fog'),('mant','san'),('joro','rai_'),('cerb','dar')):
        g.evaluate("k=>{sv.own[k]=1;sv.mon=k;window.__nr=1;begin()}",k)
        for _ in range(60):
            g.wait_for_timeout(150);g.evaluate("__tick(.001)")
            if g.evaluate("k=>!!ARTM[k]&&__room()==HOME[k]",k):break
        g.evaluate("document.querySelectorAll('.scr').forEach(e=>e.classList.remove('on'))");g.evaluate(SET,[k,1,['war','arc','heal','war'],{},[(-2.6,-1.5),(0,-2.6),(2.6,-1.6),(1.5,.5)],0]);g.evaluate("w=>__wx(w)",w)
        g.evaluate("window.__nr=1;for(let i=0;i<30;i++){G.H.forEach(h=>h.cd=5);G.m.hp=G.m.max;__tick(.05)}window.__nr=0;for(let i=0;i<9;i++)__tick(.1)");g.wait_for_timeout(400);g.evaluate("__tick(.01)");g.screenshot(path='tmp.png');ims.append(Image.open('tmp.png').convert('RGB'))
    g.evaluate("__wx('');G.on=false;sv.runs=5;sv.own.skyl=1;look='skyl';sv.sy={skyl:2};__menu()");g.evaluate("document.querySelector('[data-m=skyl]').click()");g.wait_for_timeout(300);g.evaluate("window.__nr=0;__tick(.02)");g.screenshot(path='tmp.png');ims.append(Image.open('tmp.png').convert('RGB'))
    g.evaluate("document.getElementById('stob').click()");g.wait_for_timeout(500);g.screenshot(path='tmp.png');ims.append(Image.open('tmp.png').convert('RGB'))
    g.evaluate("window.__nr=1;document.querySelector('#syl button:not(.re)').click()");g.wait_for_timeout(1000);g.evaluate("for(let i=0;i<60;i++){G.m.hp=G.m.max;__tick(.05)}window.__nr=0;__tick(.02)");g.wait_for_timeout(300);g.screenshot(path='tmp.png');ims.append(Image.open('tmp.png').convert('RGB'))
    g.evaluate("window.__nr=1;for(let i=0;i<4000&&G.on;i++){G.m.hp=G.m.max;const t=near();if(t){__inp.x=t.x-G.m.x>0?1:-1;__inp.z=t.z-G.m.z>0?1:-1;__inp.b=['claw','fire','stomp','charge'][i%4]}__tick(.05)}__inp.b=null");g.wait_for_timeout(2600);g.screenshot(path='tmp.png');ims.append(Image.open('tmp.png').convert('RGB'))
run(f,(400,800),1.2)
w,h=ims[0].size;o=Image.new('RGB',(5*w,2*h))
for i,m in enumerate(ims):o.paste(m,(i%5*w,i//5*h))
o=o.resize((2000,2*h*2000//o.width));o.save(sys.argv[1],quality=88)
