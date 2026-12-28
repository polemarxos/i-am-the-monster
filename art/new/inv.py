import sys
from shot import run
from PIL import Image
ims=[]
def f(g):
    g.evaluate("window.__nr=1;sv.runs=9;sv.wm=26;sv.wr={};sv.wq=Date.now()+9e6;sv.wt=Date.now();sv.xp={drak:LVX[14]};__menu()")
    for n in (3,4,0,6,9):
        g.evaluate("document.getElementById('wmob').click()");g.wait_for_timeout(200);g.evaluate("n=>document.querySelectorAll('.wmn')[n].click()",n);g.evaluate("document.getElementById('wmg').click()");g.wait_for_timeout(1500)
        g.evaluate("for(let i=0;i<8;i++)__tick(.02);window.__nr=0;__tick(.02);window.__nr=1")
        g.screenshot(path='tmp.png');ims.append(Image.open('tmp.png').convert('RGB'))
        g.evaluate("()=>{const i=__inp,s=['claw','stomp','charge'];let n=0;while(G.on&&n++<900){G.m.hp=G.m.max;const D=o=>Math.hypot(o.x-G.m.x,o.z-G.m.z),t=G.B.filter(b=>HB(b)&&!b.dead).sort((a,b)=>D(a)-D(b))[0]||near();if(t){const d=D(t)||1,k=(t.rad||0)+1.5;i.x=(t.x-G.m.x)/d*(d>k?1:.05);i.z=(t.z-G.m.z)/d*(d>k?1:.05);i.b=d>k?null:s[(n/4|0)%3]}__tick(.05)}i.b=null;i.x=i.z=0;G.on=false}")
run(f,(360,740),1,'index.html')
w,h=ims[0].size;o=Image.new('RGB',(len(ims)*w,h))
for i,m in enumerate(ims):o.paste(m,(i*w,0))
o.save(sys.argv[1],quality=88)
