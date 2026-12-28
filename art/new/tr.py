from shot import run,SET
from PIL import Image
ims=[]
def f(g):
    def sh():g.evaluate("for(let i=0;i<3;i++)__tick(.03)");g.wait_for_timeout(250);g.evaluate("__tick(.03)");g.screenshot(path='tmp7.png');ims.append(Image.open('tmp7.png').convert('RGB'))
    g.evaluate("sv.runs=5;sv.own.hydra=1;sv.mon='hydra';sv.xp={hydra:1100};sv.tr={hydra:[0,2,10]};__menu()");g.evaluate("document.querySelector('[data-m=hydra]').click()");g.wait_for_timeout(1500);sh()
    g.evaluate("document.getElementById('lvb').click()");sh();g.evaluate("document.querySelectorAll('#tabs button')[1].click()");g.evaluate("document.querySelectorAll('.nd')[8].click()");sh()
    g.evaluate("sv.mon='drak';sv.tr.drak=[];begin()");g.wait_for_timeout(400);g.evaluate("document.querySelectorAll('.scr').forEach(e=>e.classList.remove('on'))");g.evaluate(SET,['drak',1,['war'],{},[(1,-1)],0]);g.wait_for_timeout(300);g.evaluate("window.__nr=1;for(let i=0;i<6;i++)__tick(.02);G.H[0].hp=5;attack('claw');for(let i=0;i<60&&live().length;i++)__tick(.02);for(let i=0;i<9;i++)__tick(.03);window.__nr=0;__tick(.03)");g.wait_for_timeout(200);g.screenshot(path='tmp7.png');ims.append(Image.open('tmp7.png').convert('RGB'))
    g.evaluate("G.wave=5;G.on=false;G.dead=true;over()");g.wait_for_timeout(300);sh()
run(f,(412,870),1.2)
w,h=ims[0].size;o=Image.new('RGB',(5*w,h))
for i,m in enumerate(ims):o.paste(m,(i*w,0))
o.save('tr.png')
