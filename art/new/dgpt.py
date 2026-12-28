# εικόνες για τα μπουντρούμια
import base64,io
from shot import run
from PIL import Image
T=[];M='golem cerb hydra mant mino skyl groot fenr oni'.split()
def f(g):
    g.evaluate("window.__nr=1;sv.runs=5;sv.tut=1;sv.wm=28;sv.v12=1")
    for d,m in enumerate(M):
        g.evaluate("([d,m])=>{sv.own[m]=1;sv.mon=m;sv.dn=d;sv.xp={[m]:LVX[9]};window.__nr=1;document.querySelectorAll('.scr').forEach(e=>e.classList.remove('on'));__menu();document.querySelector('[data-m='+m+']').click();document.getElementById('start').click();document.querySelector('[data-d=\"'+d+'\"]').click()}",[d,m])
        for _ in range(80):
            g.wait_for_timeout(120);g.evaluate("__tick(.001)")
            if g.evaluate("([m,d])=>!!ARTM[m]&&__room()==G.room",[m,d]):break
        g.evaluate("()=>{for(let i=0;i<70;i++){G.H.forEach(h=>h.cd=5);G.m.hp=G.m.max;__tick(.03)}G.m.dir=.3;for(const s of['#msg','#hud','#btns','#toast'])document.querySelectorAll(s).forEach(e=>e.style.visibility='hidden');document.querySelectorAll('.bub').forEach(e=>e.style.display='none');window.__nr=0;__tick(.02);window.__nr=1}")
        g.wait_for_timeout(200);g.screenshot(path='tmp.png');i=Image.open('tmp.png').convert('RGB');T.append(i)
run(f,(620,900),1)
w,h=T[0].size;o=Image.new('RGB',(w*3,h*3))
for i,t in enumerate(T):o.paste(t,(i%3*w,i//3*h))
o.resize((1240,1800)).save('/tmp/dg.jpg',quality=85)
import pickle;pickle.dump([(t.size,t.tobytes()) for t in T],open('/tmp/dg.pkl','wb'))
