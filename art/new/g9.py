import sys
from shot import run
from PIL import Image
ims=[]
def f(g):
    for m,ph in (('cerb',1),('fenr',3),('ammit',2),('baba',3),('hydra',2),('chup',3),('medu',3)):
        g.evaluate("k=>{sv.own[k]=1;sv.mon=k;look=k;sv.sy={[k]:5};window.__nr=1;document.querySelectorAll('.scr').forEach(e=>e.classList.remove('on'));__menu();document.querySelector('[data-m='+k+']').click();document.getElementById('stob').click();document.querySelector('.gd button').click()}",m)
        for _ in range(60):
            g.wait_for_timeout(150);g.evaluate("__tick(.001)")
            if g.evaluate("k=>!!ARTM[k]&&__room()==11&&!!__god()",m):break
        g.evaluate("p=>{G.gd.ph=p;G.gd.hp*=1-p*.25;G.gd.cd=9;for(let i=0;i<54;i++){G.m.hp=G.m.max;__tick(.04)}document.getElementById('msg').style.opacity=0;window.__nr=0;__tick(.02);__tick(.02);window.__nr=1}",ph);g.screenshot(path='tmp.png');ims.append(Image.open('tmp.png').convert('RGB').crop((0,0,360,470)))
run(f,(360,780),1,sys.argv[2])
w,h=ims[0].size;o=Image.new('RGB',(7*w,h))
for i,m in enumerate(ims):o.paste(m,(i*w,0))
o=o.resize((2200,h*2200//o.width));o.save(sys.argv[1],quality=88)
