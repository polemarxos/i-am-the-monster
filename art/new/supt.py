import sys
from shot import run,SET
from PIL import Image
ims=[]
T=dict(drak=.75,medu=1.05,cycl=.75,kali=.8,harp=.9,chup=.6,yeti=.75,kram=.8,joro=.6,ammit=.6,krak=.75,skyl=.7,mant=.3)
def f(g):
    print(g.evaluate("typeof __grow"))
    for k in sys.argv[2].split(','):
        g.evaluate("k=>{sv.own[k]=1;sv.mon=k;window.__nr=1;begin()}",k)
        for _ in range(60):
            g.wait_for_timeout(120);g.evaluate("__tick(.001)")
            if g.evaluate("k=>!!ARTM[k]&&__room()==HOME[k]",k):break
        g.evaluate("document.querySelectorAll('.scr').forEach(e=>e.classList.remove('on'))");g.evaluate(SET,[k,1,['war','arc','heal','war','thf','war','arc'],{},[(-2.6,-1.5),(0,-2.6),(2.6,-1.6),(1.7,.7),(-2.2,1.4),(3.6,-4),(-3.4,-4.4)],0])
        t=T.get(k,.7)
        r=g.evaluate("t=>{document.getElementById('msg').style.display='';window.__nr=1;for(let i=0;i<4;i++)__tick(.03);G.rage=100;berserk();window.__nr=0;const n=Math.round(t/.045);for(let i=0;i<n;i++)__tick(.045);return[live().length,!!G.m.sup]}",t);g.screenshot(path='tmp.png');ims.append(Image.open('tmp.png').convert('RGB'))
        r2=g.evaluate("()=>{window.__nr=1;for(let i=0;i<60;i++)__tick(.04);return[live().length,!!G.m.sup,isFinite(G.m.x)]}");print(k,r,r2)
        g.evaluate("G.on=false")
run(f,(330,680),1)
w,h=ims[0].size;C=8;o=Image.new('RGB',(C*w,-(-len(ims)//C)*h))
for i,m in enumerate(ims):o.paste(m,(i%C*w,i//C*h))
o=o.resize((2000,o.height*2000//o.width));o.save(sys.argv[1],quality=88)
