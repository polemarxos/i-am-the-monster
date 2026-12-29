# μενού με πολλά τέρατα: gm.py W H out τέρατα
import sys
from shot import run
from PIL import Image
W,H,OUT=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];L=sys.argv[4].split(',');I=[]
def f(g):
    g.evaluate("""window.__nr=1;sv.runs=9;sv.tut=1;sv.v12=sv.v13=sv.v14=1;sv.wm=9;for(const k of['drak','kali','chup','harp','cerb','mino','nemea','nian','krak','hydra','joro','baba','oni'])sv.own[k]=1;if(window.__ALL!==0)for(const k in MON)sv.own[k]=1;sv.xp={drak:LVX[19],chup:LVX[5]+40,cerb:LVX[19],hydra:LVX[14]};sv.sr={drak:2};sv.gd={drak:1};sv.sk=14;sv.bones=1050;sv.dc={0:1,1:1};sv.sy={chup:2};__menu()""")
    for k in L:
        g.evaluate("k=>{document.querySelector('[data-m='+k+']').click()}",k)
        for _ in range(40):
            g.wait_for_timeout(100);g.evaluate("__tick(.001)")
            if g.evaluate("k=>!!ARTM[k]",k):break
        g.wait_for_timeout(900);g.evaluate("for(let i=0;i<30;i++)__tick(.03);window.__nr=0;__tick(.02);window.__nr=1");g.wait_for_timeout(100);g.screenshot(path='tmp.png');I.append(Image.open('tmp.png').convert('RGB'))
run(f,(W,H),1.4,'index.html')
w,h=I[0].size;C=5 if h>w else 2;o=Image.new('RGB',(C*w,-(-len(I)//C)*h))
for i,m in enumerate(I):o.paste(m,(i%C*w,i//C*h))
o.resize((min(2300,o.width),o.height*min(2300,o.width)//o.width)).save(OUT,quality=88)
