import sys
from shot import run
from PIL import Image
ims=[]
def f(g):
    for k in sys.argv[2].split(','):
        for xp in (0,) if 0 else ('LVX[4]','LVX[9]','LVX[19]'):
            g.evaluate("k=>{sv.own[k]=1;document.querySelector('[data-m='+k+']').click()}",k);g.evaluate(f"sv.xp=sv.xp||{{}};sv.xp['{k}']={xp}")
            for _ in range(40):
                g.wait_for_timeout(150);g.evaluate("window.__nr=1;__tick(.02)")
                if g.evaluate("k=>__grow().startsWith(k)&&__room()==HOME[k]",k):break
            g.evaluate("document.querySelector('.scr.on').style.opacity=0;for(let i=0;i<4;i++)__tick(.03);window.__nr=0;__tick(.01)");g.wait_for_timeout(300);g.evaluate("__tick(.01)");g.screenshot(path='tmp.png',clip=dict(x=0,y=0,width=420,height=420));ims.append(Image.open('tmp.png').convert('RGB'));print(k,xp,g.evaluate("__grow()"))
run(f,(420,860),1.2)
w,h=ims[0].size;o=Image.new('RGB',(6*w,-(-len(ims)//6)*h))
for i,m in enumerate(ims):o.paste(m,(i%6*w,i//6*h))
if o.width>2000:o=o.resize((2000,o.height*2000//o.width))
o.save(sys.argv[1],quality=88)
