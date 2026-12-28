import sys
from shot import run,SET
from PIL import Image
ims=[]
B={'drak':'dig','oni':'mom','joro':'rai','mant':'ros'}
def f(g):
    for k,l in (('drak','LVX[9]'),('oni','LVX[19]'),('joro','LVX[14]'),('mant','LVX[19]')):
        c=B[k];g.evaluate("([k,c])=>{sv.own[k]=1;sv.mon=k;window.__nr=1;begin();__needH(c)}",[k,c]);g.evaluate(f"sv.xp=sv.xp||{{}};sv.xp['{k}']={l}")
        for _ in range(60):
            g.wait_for_timeout(150);g.evaluate("__tick(.001)")
            if g.evaluate("([k,c])=>!!ARTM[k]&&!!ART.M[c]&&__room()==HOME[k]",[k,c]):break
        g.evaluate("document.querySelectorAll('.scr').forEach(e=>e.classList.remove('on'))");g.evaluate(SET,[k,1,['war',c,'arc'],{},[(-2.6,-1.5),(0,-2.6),(2.6,-1.6)],0]);g.wait_for_timeout(400)
        g.evaluate("window.__nr=1;G.H[1].gt=.2;for(let i=0;i<16;i++){G.H.forEach(h=>h.cd=5);G.m.hp=G.m.max;__tick(.05)}window.__nr=0;__tick(.01)");g.wait_for_timeout(400);g.evaluate("__tick(.01)");g.screenshot(path='tmp.png');ims.append(Image.open('tmp.png').convert('RGB'))
    g.evaluate("G.on=false;look='mant';sv.sm={mant:{k:213,b:14,g:9,w:3,v:2,t:372,m:61,x:33,a:{claw:90,fire:120}}};__menu()");g.evaluate("document.querySelector('[data-m=mant]').click();document.getElementById('mythb').click()");g.wait_for_timeout(500);g.screenshot(path='tmp.png');ims.append(Image.open('tmp.png').convert('RGB'))
run(f,(400,800),1.2)
w,h=ims[0].size;o=Image.new('RGB',(5*w,h))
for i,m in enumerate(ims):o.paste(m,(i*w,0))
o=o.resize((2000,h*2000//o.width));o.save(sys.argv[1],quality=88)
