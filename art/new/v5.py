from shot import run,SET
from PIL import Image
ims=[]
def f(g):
    def sh():g.wait_for_timeout(120);g.screenshot(path='tmp5.png');ims.append(Image.open('tmp5.png').convert('RGB'))
    g.evaluate("for(const k in MON)sv.own[k]=1;sv.ret={c:'war',nm:'Μπάμπης',n:2,at:0}")
    W=['war','war','arc','bar','kam']
    for k,wv,L,pos,pre,t in (('mino',7,['the','war','arc'],[(-1.4,-1),(2,-1),(-2.5,-3)],"G.H[0].gt=.05",9),('medu',7,['per','war','arc'],[(-1.2,0),(2,-1),(-2.5,-3)],"G.H[0].mir=2;G.H[0].gt=9",9),('hydra',7,['her','war','arc'],[(-1.4,-1),(2,-1),(-2.5,-3)],"G.H[0].gt=.05",12),('cycl',7,['ody','war','arc'],[(-1.4,-2),(2,-1),(-2.5,-3)],"G.H[0].cd=0",22),('drak',1,W,[(-1.4,1),(1.8,1),(-2.5,-2),(2,-2.4),(0,-1)],"G.rage=100;berserk()",12),('drak',1,W,[(-1.4,1),(1.8,1),(-2.5,-2),(2,-2.4),(0,-1)],"G.H[0].rv=sv.ret;G.rage=70;G.B.push({id:9001,r:0,k:'tnt',x:2.6,z:2.4,a:0},{id:9002,r:0,k:'pot',x:-2.8,z:2.6,a:0},{id:9003,r:0,k:'meat',x:2.9,z:5,a:1})",8)):
        g.evaluate("k=>{sv.mon=k;window.__nr=1;begin()}",k)
        for _ in range(60):
            g.wait_for_timeout(100)
            if g.evaluate("k=>!!ARTM[k]",k):break
        g.evaluate("document.querySelectorAll('.scr').forEach(e=>e.classList.remove('on'))");g.evaluate(SET,[k,wv,L,{},pos,0]);g.wait_for_timeout(500)
        g.evaluate("window.__nr=1;for(let i=0;i<8;i++){G.H.forEach(h=>h.cd=5);G.m.hp=G.m.max;__tick(.02)}");g.evaluate("(()=>{"+pre+f";for(let i=0;i<{t};i++){{G.m.hp=G.m.max*.8;if(i=={t}-1)window.__nr=0;__tick(.03)}}}})()");sh()
    g.evaluate("G.on=false;G.m.act=null;__menu()");g.wait_for_timeout(300);g.evaluate("__tick(.03);__tick(.03)");sh();g.evaluate("sv.st.exec=20;document.getElementById('missb').click()");sh()
    g.evaluate("sv.mon='mino';begin();G.wave=6;G.know.claw=2;G.esc=1;G.H.forEach(h=>{h.dead=true});G.sworn={c:'heal',nm:'Τασία',n:1};G.next=null");g.evaluate("G.on=true;endWave();events()");g.wait_for_timeout(1300);sh()
run(f,(412,870),1.2)
w,h=ims[0].size;o=Image.new('RGB',(5*w,2*h))
for i,m in enumerate(ims):o.paste(m,(i%5*w,i//5*h))
o.save('v5.png');print(o.size)
