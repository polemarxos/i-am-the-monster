import sys
from shot import run
from PIL import Image
ims=[];J=[j.split(':') for j in sys.argv[2].split(',')]
def f(g):
    g.evaluate("window.__nr=1;sv.runs=5;sv.gore=0")
    for k,m,ss in J:
        g.evaluate("k=>{sv.own[k]=1;sv.xp={[k]:0};document.querySelector('[data-m='+k+']').click()}",k)
        for _ in range(60):
            g.wait_for_timeout(120);g.evaluate("__tick(.02)")
            if g.evaluate("k=>!!ARTM[k]&&__room()==HOME[k]",k):break
        for s in ss:
            g.evaluate("([s,m])=>{document.querySelectorAll('.scr').forEach(e=>e.style.opacity=0);document.querySelector('#hud')&&(document.querySelector('#hud').style.opacity=0);__star(s,m);for(let i=0;i<4;i++)__tick(.03);window.__nr=0;__tick(.01);window.__nr=1}",[int(s),int(m)]);g.wait_for_timeout(200);g.screenshot(path='tmp.png');ims.append(Image.open('tmp.png').convert('RGB'))
run(f,(470,860),1.2,'mock.html')
w,h=ims[0].size;C=int(sys.argv[3]);h2=int(h*.46);o=Image.new('RGB',(C*w,-(-len(ims)//C)*h2))
for i,m in enumerate(ims):o.paste(m.crop((0,0,w,h2)),(i%C*w,i//C*h2))
if o.width>2200:o=o.resize((2200,o.height*2200//o.width),3)
o.save(sys.argv[1],quality=88)
