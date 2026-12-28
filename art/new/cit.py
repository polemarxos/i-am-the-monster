from shot import run
from PIL import Image
I=[]
def f(g):
    g.evaluate("window.__nr=1;sv.runs=9;sv.tut=1;sv.v12=sv.v13=sv.v14=1;sv.wm=28;for(const k in GOF)sv.own[k]=1;sv.xp={};for(const k in GOF)sv.xp[k]=LVX[19]")
    for mon,nd in(('fenr',8),('mino',17),('cerb',26)):
        g.evaluate("([m,n])=>{sv.mon=m;__menu();document.querySelector('[data-m='+m+']').click();sv.mon=m;beginM(n)}",[mon,nd]) if g.evaluate("typeof beginM=='function'") else g.evaluate("([m,n])=>{sv.mon=m;__menu();document.querySelector('[data-m='+m+']').click();window.__bm&&__bm(n)}",[mon,nd])
        for _ in range(60):
            g.wait_for_timeout(120);g.evaluate("__tick(.001)")
            if g.evaluate("m=>!!ARTM[m]",mon):break
        g.wait_for_timeout(1500)
        print(g.evaluate("()=>{const v=G.vil;if(!v)return 'no vil';v.ci=__CI;city_(2);G.vil.ci=__CI;for(let i=0;i<4;i++)__tick(.03);for(const b of G.B)b.dead=true;G.on=false;G.win=true;G.ev.push({k:'vwin'});return[v.ci,G.room]}".replace('__CI',str((8,17,26).index(nd)))) )
        g.evaluate("for(let i=0;i<8;i++)__tick(.05)");g.wait_for_timeout(1000)
        for t in(1.0,1.0,1.6,1.9):
            g.evaluate("t=>{for(let i=0;i<t*20;i++)__tick(.05)}",t);g.wait_for_timeout(900);g.evaluate("window.__nr=0;__tick(.02);window.__nr=1");g.wait_for_timeout(150);g.screenshot(path='tmp.png');I.append(Image.open('tmp.png').convert('RGB'))
        g.evaluate("document.getElementById('cine').dispatchEvent(new Event('pointerdown'))");g.wait_for_timeout(300)
        print(g.evaluate("[!!G.cine,document.body.className,G.banked,(document.querySelector('#pap h2')||{}).textContent]"))
run(f,(360,740),1,'index.html')
o=Image.new('RGB',(270*4,555*3))
for i,m in enumerate(I):o.paste(m.resize((270,555)),(i%4*270,i//4*555))
o.save('/tmp/cit.jpg',quality=86)
