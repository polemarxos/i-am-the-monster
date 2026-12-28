# φωτογραφίες: κάθε τόπος με το τέρας του σε μάχη
import sys
from shot import run,SET
from PIL import Image
ims=[]
def f(g):
    W=['war','arc','heal','thf','war']
    for k in sys.argv[2].split(','):
        g.evaluate("k=>{sv.own[k]=1;sv.mon=k;window.__nr=1;begin()}",k)
        for _ in range(60):
            g.wait_for_timeout(150)
            if g.evaluate("k=>!!ARTM[k]&&(HOME[k]<3||!!PLC[HOME[k]])",k):break
        g.evaluate("document.querySelectorAll('.scr').forEach(e=>e.classList.remove('on'))");g.evaluate(SET,[k,1,W,{},[(-2.4,-1.2),(2.2,-1),(-1.8,-3),(2.8,-3.2),(.4,-2.8)],0]);g.wait_for_timeout(900)
        g.evaluate("window.__nr=1;for(let i=0;i<6;i++){G.H.forEach(h=>h.cd=5);G.m.hp=G.m.max;__tick(.02)}window.__nr=0;__tick(.02)");g.wait_for_timeout(900);g.evaluate("__tick(.02)");g.screenshot(path='tmp.png');ims.append(Image.open('tmp.png').convert('RGB'))
run(f,(400,800),1.2)
w,h=ims[0].size;C=4;o=Image.new('RGB',(C*w,-(-len(ims)//C)*h))
for i,m in enumerate(ims):o.paste(m,(i%C*w,i//C*h))
o.save(sys.argv[1],quality=88)
