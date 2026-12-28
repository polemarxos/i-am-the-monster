import sys
from shot import run
from PIL import Image
ims=[]
def f(g):
    def sh():g.wait_for_timeout(250);g.screenshot(path='tmp.png');ims.append(Image.open('tmp.png').convert('RGB'))
    g.evaluate("window.__nr=1;sv.runs=9;sv.tut=1;sv.v12=1;sv.wm=8;sv.wr={};sv.wq=Date.now()+9e6;sv.wt=Date.now();sv.bones=500;sv.own.mino=1;sv.own.kali=1;sv.xp={mino:LVX[9]};sv.dc={0:1};sv.own.golem=1;__menu()");sh()
    g.evaluate("document.querySelector('[data-m=krak]').click()");sh();g.evaluate("document.querySelector('[data-m=mino]').click()")
    g.evaluate("document.getElementById('start').click()");g.wait_for_timeout(600);sh();g.evaluate("document.getElementById('dung').scrollTop=620");sh()
    g.evaluate("__menu();document.getElementById('nestb').click()");sh()
    g.evaluate("__menu();document.getElementById('wmob').click()");g.wait_for_timeout(600);sh();g.evaluate("document.getElementById('wmg').click()");g.wait_for_timeout(2500)
    for q in range(3):
        for _ in range(60):
            g.wait_for_timeout(100);g.evaluate("__tick(.001)")
            if g.evaluate("__room()==G.room&&!!ART.M.castle"):break
        g.evaluate("for(let i=0;i<30;i++){G.m.hp=G.m.max;__tick(.03)}window.__nr=0;__tick(.02);window.__nr=1");sh()
        print(g.evaluate("""()=>{const i=__inp,s=['claw','stomp','charge'],c=G.vil.city;let n=0;while(G.on&&n++<6000&&G.vil.city==c){G.m.hp=G.m.max;const D=o=>Math.hypot(o.x-G.m.x,o.z-G.m.z),t=G.B.filter(b=>HB(b)&&!b.dead).sort((a,b)=>D(a)-D(b))[0]||near();i.b=null;if(t){const d=D(t)||1,k=(t.rad||0)+1.5;i.x=(t.x-G.m.x)/d*(d>k?1:.05);i.z=(t.z-G.m.z)/d*(d>k?1:.05);i.b=d>k?null:s[(n/4|0)%3]}__tick(.05)}i.b=null;i.x=i.z=0;return[c,G.vil.city,n,G.on,G.win,G.tot]}"""))
    for _ in range(60):g.evaluate("__tick(.05)")
    g.wait_for_timeout(2600);sh()
run(f,(360,760),1,sys.argv[2])
w,h=ims[0].size;o=Image.new('RGB',(5*w,2*h))
for i,m in enumerate(ims[:10]):o.paste(m,(i%5*w,i//5*h))
o.save(sys.argv[1],quality=86)
