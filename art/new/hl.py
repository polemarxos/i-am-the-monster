import sys
from shot import run,SET
from PIL import Image
ims=[]
def f(g):
    print(g.evaluate("CLS.mom.n+' '+CN.war[1]") if 0 else '')
    H=sys.argv[2].split(',')
    for i in range(0,len(H),4):
        W=H[i:i+4]
        g.evaluate("W=>{sv.own.drak=1;window.__nr=1;begin();for(const c of W)__needH(c)}",W)
        for _ in range(60):
            g.wait_for_timeout(150)
            if g.evaluate("W=>W.every(c=>ART.M[c])",W):break
        g.evaluate("document.querySelectorAll('.scr').forEach(e=>e.classList.remove('on'))");g.evaluate(SET,['drak',1,W,{},[(-1.6,2.6),(1.6,2.6),(-1.6,5.2),(1.6,5.2)],0]);g.wait_for_timeout(500)
        g.evaluate("window.__nr=1;G.m.x=0;G.m.z=7.4;for(let i=0;i<3;i++){G.H.forEach(h=>{h.cd=5;h.gt=5;h.dir=0});G.m.hp=G.m.max;__tick(.02)}G.H.forEach(h=>h.dir=0);window.__nr=0;__tick(.01)");g.wait_for_timeout(500);g.evaluate("G.H.forEach(h=>h.dir=0);__tick(.01)");g.screenshot(path='tmp.png',clip=dict(x=0,y=60,width=420,height=560));ims.append(Image.open('tmp.png').convert('RGB'))
run(f,(420,860),1.6)
w,h=ims[0].size;o=Image.new('RGB',(4*w,-(-len(ims)//4)*h))
for i,m in enumerate(ims):o.paste(m,(i%4*w,i//4*h))
if o.width>2000:o=o.resize((2000,o.height*2000//o.width))
o.save(sys.argv[1],quality=88)
