from shot import run
from PIL import Image
OUT='/home/claude/i-am-the-monster/hub/screens/%d.jpg'
def f(g):
    def sh(n):g.screenshot(path='tmp.png');Image.open('tmp.png').convert('RGB').save(OUT%n,quality=86)
    g.evaluate("window.__nr=1;for(const k of['drak','fenr'])sv.own[k]=1;sv.runs=9;sv.wm=17;sv.wr={};sv.wq=Date.now()+9e6;sv.wt=Date.now();sv.xp={drak:LVX[8],fenr:LVX[14]};sv.sy={fenr:5,drak:5};sv.mon='drak';__menu();document.getElementById('wmob').click()");g.wait_for_timeout(1800);g.evaluate("document.getElementById('toast').style.display='none'");sh(4)
    g.evaluate("__menu();document.querySelector('[data-m=drak]').click();document.getElementById('stob').click();document.querySelector('.gd button').click()")
    for _ in range(80):
        g.wait_for_timeout(120);g.evaluate("__tick(.001)")
        if g.evaluate("!!ARTM.drak&&__room()==11&&!!__god()"):break
    print(g.evaluate("""()=>{const K=['claw','stomp','claw','charge'];let n=0;while(G.on&&n++<6000&&!(G.gd.ph==2&&!(G.gd.bow>0)&&n%9==0)){const m=G.m,g=G.gd;m.hp=m.max*.6;const t=g.hnd||near(),i=__inp;i.x=i.z=0;i.b=null;if(t){const a=t.x-m.x,b=t.z-m.z,d=Math.hypot(a,b)||.01,k=(t.rad||0)+1.4;if(d>k){i.x=a/d;i.z=b/d}else{i.x=a/d*.05;i.z=b/d*.05;i.b=K[(n/5|0)%4]}}__tick(.04)}__inp.b=null;__inp.x=__inp.z=0;return[n,G.gd.ph]}"""))
    g.evaluate("document.getElementById('msg').style.display='none';document.querySelectorAll('.lens').forEach(e=>e.remove());for(let i=0;i<90&&(i<45||!G.gd.hnd);i++){G.m.hp=G.m.max*.6;G.gd.bow=0;__tick(.03)}G.m.x=.6;G.m.z=.4;G.m.dir=3.1;document.querySelectorAll('.bub').forEach(e=>e.style.display='none');attack('claw');for(let i=0;i<4;i++)__tick(.03);window.__nr=0;__tick(.03)");g.wait_for_timeout(300);sh(2)
run(f,(412,880),1.75,'en.html')
o=Image.new('RGB',(2000,854))
for i in range(5):o.paste(Image.open(OUT%(i+1)).resize((400,854)),(i*400,0))
o.save('/tmp/scr.jpg',quality=88)
