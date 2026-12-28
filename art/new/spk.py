import sys
from shot import run
from PIL import Image
ims=[]
def f(g):
    def sh():g.evaluate("for(let i=0;i<5;i++)__tick(.03);window.__nr=0;__tick(.01);window.__nr=1");g.wait_for_timeout(250);g.screenshot(path='tmp.png');ims.append(Image.open('tmp.png').convert('RGB'))
    g.evaluate("window.__nr=1;sv.runs=9;sv.tut=1;sv.v12=1;sv.v13=1;sv.fx1=1;sv.wm=28;sv.wq=Date.now()+9e6;sv.wt=Date.now();sv.bones=5000;sv.sk=9;sv.own.mino=1;sv.own.cerb=1;sv.xp={mino:LVX[19],cerb:LVX[3]};sv.sr={mino:2,cerb:5};sv.ks={mino:[0,10],cerb:[1]};sv.tr={mino:[0,2,10,12,20].filter(i=>i!=0&&i!=10)};sv.nest={hp:10,pw:7,sp:4,rev:1};sv.mon='mino';look='mino';__menu();document.querySelector('[data-m=mino]').click()")
    for _ in range(50):
        g.wait_for_timeout(120);g.evaluate("__tick(.02)")
        if g.evaluate("!!ARTM.mino&&__room()==HOME.mino"):break
    sh();g.evaluate("document.getElementById('stb').click()");sh();g.evaluate("document.querySelector('.sg button').click()");g.evaluate("document.getElementById('srg').click()");g.evaluate("for(let i=0;i<4;i++)__tick(.03)");sh();print(g.evaluate("JSON.stringify([sv.sr,sv.ks,sv.xp,sv.tr,sv.bones,sv.sk])"))
    g.evaluate("document.getElementById('nestb').click()");g.wait_for_timeout(600);sh();g.evaluate("document.getElementById('nest').scrollTop=520");sh()
    g.evaluate("__menu();document.getElementById('wmob').click()");g.wait_for_timeout(500);sh()
    g.evaluate("()=>{const b=document.getElementById('wmcy');b.click();b.click()}");g.wait_for_timeout(300);sh();print(g.evaluate("[sv.cy,sv.wm]"))
    g.evaluate("__menu();document.querySelector('[data-m=cerb]').click();document.getElementById('start').click();document.querySelector('[data-d=\"6\"]').click()")
    for _ in range(80):
        g.wait_for_timeout(120);g.evaluate("__tick(.001)")
        if g.evaluate("!!ARTM.cerb&&__room()==G.room"):break
    g.evaluate("for(let i=0;i<70;i++){G.m.hp=G.m.max;__tick(.03)}");sh();print(g.evaluate("[G.m.max,G.pw]"))
run(f,(390,800),1,sys.argv[2])
w,h=ims[0].size;o=Image.new('RGB',(4*w,2*h))
for i,m in enumerate(ims[:8]):o.paste(m,(i%4*w,i//4*h))
o.save(sys.argv[1],quality=86)
