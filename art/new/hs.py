from shot import run,SET
from PIL import Image
ims=[]
def f(g):
    g.evaluate("window.__nr=1;for(let i=0;i<3;i++)__tick(.03)");g.evaluate("document.querySelectorAll('.scr').forEach(e=>e.classList.remove('on'));document.getElementById('hud').style.opacity=0")
    for L in(['thf','bar','hun','kam'],):
        g.evaluate(SET,['drak',1,L,{},[(-2.4,-1.5),(-.8,-1.5),(.8,-1.5),(2.4,-1.5)],0]);g.wait_for_timeout(500)
        for ang in(0,2.6,):
            g.evaluate("a=>{G.H.forEach(h=>{h.stun=0;h.cd=9});window.__nr=0;G.m.z=30;__tick(.001);G.H.forEach((h,i)=>{h.x=[-2.4,-.8,.8,2.4][i];h.z=0;h.dir=a});for(let i=0;i<14;i++){G.H.forEach((h,i)=>{h.cd=9;h.fear=0;h.flee=false;h.x=[-2.4,-.8,.8,2.4][i];h.z=0;});window.__nr=i<13;__tick(.0001)}}",ang)
            g.evaluate("a=>{const v=__hv();G.H.forEach((h,i)=>{const o=v.get(h.id);o.rotation.y=a+.25;o.position.set([-2.4,-.8,.8,2.4][i],0,0)});__cam()}",ang);g.wait_for_timeout(300);g.screenshot(path='tmp.png');ims.append(Image.open('tmp.png').convert('RGB'))
run(f,(1000,560),1.4)
w,h=ims[0].size;o=Image.new('RGB',(w,h*len(ims)))
for i,m in enumerate(ims):o.paste(m,(0,i*h))
o.save('hs.png')
