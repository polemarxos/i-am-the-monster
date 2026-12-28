import sys
from shot import run
from PIL import Image
I=[]
def f(g):
    def sh():g.evaluate("window.__nr=0;__tick(.02);window.__nr=1");g.wait_for_timeout(150);g.screenshot(path='tmp.png');I.append(Image.open('tmp.png').convert('RGB'))
    g.evaluate("window.__nr=1;sv.runs=9;sv.tut=1;sv.v12=sv.v13=sv.v14=1;sv.wm=28;sv.own.mino=1;sv.xp={mino:LVX[14]};sv.mon='mino';look='mino';sv.cu=['glass','swarm'];__menu();document.querySelector('[data-m=mino]').click();document.getElementById('start').click();document.getElementById('cub').click()");g.wait_for_timeout(500);g.evaluate("document.getElementById('dung').scrollTop=330");sh()
    for d,b,dk in((4,'the',0),(1,'her',0),(7,'vid',0),(0,'boss',1)):
        g.evaluate("([d,b,k])=>{sv.cu=k?['dark','clock']:[];__menu();document.getElementById('start').click();document.querySelector('[data-d=\"'+d+'\"]').click();G.wave=7;G.next={list:[b,'war','arc'],gear:{},ri:-1};wave()}",[d,b,dk])
        for _ in range(60):
            g.wait_for_timeout(120);g.evaluate("G.H.forEach(h=>h.cd=3);G.m.hp=G.m.max;__tick(.02)")
            if g.evaluate("!!ARTM.mino&&__room()==G.room&&!!ART.M[G.H[0].c]"):break
        g.evaluate("()=>{const h=G.H[0];for(let i=0;i<70;i++){G.m.hp=G.m.max;h.cd=3;__tick(.03)}h.x=1.2;h.z=G.m.z-3.4;h.hp=h.max*.45;for(let i=0;i<14;i++){G.m.hp=G.m.max;__tick(.03)}}");sh()
        g.evaluate("()=>{const h=G.H[0];h.g2=.01;h.inv=0;for(let i=0;i<9;i++){G.m.hp=G.m.max;__tick(.03)}document.getElementById('msg').style.opacity=0}");sh()
run(f,(360,740),1,'index.html')
o=Image.new('RGB',(360*5,1480))
for i,m in enumerate(I[:10]):o.paste(m,(i%5*360,i//5*740))
o.save('/tmp/ph.jpg',quality=86)
