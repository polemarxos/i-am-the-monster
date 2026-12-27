import sys
from shot import run,SET
from PIL import Image
ims=[]
def f(g):
    def sh(n):g.wait_for_timeout(150);g.screenshot(path='tmp.png');ims.append(Image.open('tmp.png').convert('RGB'))
    g.evaluate("for(let i=0;i<4;i++)__tick(.03)");g.wait_for_timeout(1500);g.evaluate("for(let i=0;i<2;i++)__tick(.03)");sh('m')
    g.evaluate("document.querySelectorAll('.scr').forEach(e=>e.classList.remove('on'))")
    W=['war','war','arc','heal','war']
    for mon,wv,L,ge,pos,pre,n in (
      ('drak',1,W,{},[(-1.2,1.6),(1.5,.9),(-2.6,-1),(2.6,-1.2),(.2,.2)],"G.H[0].hp=8;G.m.dir=Math.PI;attack('claw')",12),
      ('drak',1,W,{},[(-1.2,1.6),(1.5,.9),(-2.6,-1),(2.6,-1.2),(.2,.2)],"G.H[0].hp=8;attack('claw')",21),
      ('drak',1,W,{},[(-1.2,1.6),(1.5,1.3),(-1.6,3.6),(2,3.9),(.2,.6)],"attack('fire')",15),
      ('drak',1,W,{},[(-1.2,1.6),(1.5,1.3),(-1.6,.2),(2,0),(.2,.6)],"attack('fire')",34),
      ('cycl',7,W,{},[(-1.2,1.6),(1.5,1.3),(-1.6,-1),(2,-1),(.2,.6)],"attack('fire')",18),
      ('cycl',7,W,{},[(-1.2,1.6),(1.5,1.3),(-1.6,-1),(2,-1),(.2,.6)],"G.H.forEach(h=>h.hp=40);attack('fire')",26),
      ('mino',4,W,{},[(-1.2,1.6),(1.5,1.3),(-1.6,-1),(2,-1),(.2,.6)],"G.H.forEach(h=>h.hp=10);attack('claw')",9),
      ('mino',4,W,{},[(0,-1),(1.5,1.3),(-1.6,-1),(2,-1),(.2,.6)],"G.H.forEach(h=>{h.hp=10});G.H[2].flee=G.H[3].flee=true;G.H[2].z=-8;G.H[3].z=-7;G.m.z=7;attack('charge')",9),
      ('medu',6,W,{},[(-1.2,1.6),(1.5,1.3),(-1.6,-1),(2,-1),(.2,.6)],"attack('stomp')",22)):
        g.evaluate("m=>{sv.own={drak:1,mino:1,medu:1,cycl:1};sv.mon=m;window.__nr=1;begin()}",mon);g.wait_for_timeout(300);g.evaluate("document.querySelectorAll(\".scr\").forEach(e=>e.classList.remove(\"on\"))");g.evaluate(SET,[mon,wv,L,ge,pos,0]);g.wait_for_timeout(1200);g.evaluate("window.__nr=1;for(let i=0;i<8;i++){G.m.hp=G.m.max;__tick(.02)}");g.evaluate("(()=>{"+pre+f";for(let i=0;i<{n};i++){{G.m.hp=G.m.max;if(i=={n}-1)window.__nr=0;__tick(.03)}}}})()");sh(mon)
run(f,(412,880),1.75);w,h=ims[0].size;n=len(ims);C=5 if h>w else 3;o=Image.new('RGB',(C*w//2,-(-n//C)*h//2))
for i,m in enumerate(ims):o.paste(m.resize((w//2,h//2),Image.LANCZOS),(i%C*w//2,i//C*h//2))
o.save('oa.png');print(o.size)

import os
for j,i in enumerate((0,2,7,6,9)):ims[i].save(f'/home/claude/i-am-the-monster/hub/screens/{j+1}.jpg',quality=86)
