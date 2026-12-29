# το μενού μετά από κάθε τέλος μάχης: ήττα, εγκατάλειψη, νίκη, ζάλη, επίθεση στη μέση
import sys
from shot import run
from PIL import Image
I=[]
def f(g):
    g.evaluate("window.__stop=1;window.__nr=1;sv.runs=9;sv.tut=1;sv.v12=sv.v13=sv.v14=1;sv.wm=9;sv.bones=616;sv.sk=3;for(const k in MON){sv.own[k]=1;sv.xp=sv.xp||{};sv.xp[k]=LVX[19]};__menu()")
    for mon,how in(('drak','πρώτο'),('drak','ήττα'),('drak','εγκατάλειψη'),('mino','ζάλη'),('hydra','ήττα'),('baba','ήττα'),('harp','ήττα'),('drak','αόρατο')):
        if how!='πρώτο':
            g.evaluate("k=>{sv.mon=k;__menu();document.getElementById('wmob').click();document.querySelector('.wmn[data-i=\"9\"]').click();document.getElementById('wmg').click()}",mon);g.wait_for_timeout(2600)
            g.evaluate("""h=>{const n=()=>{for(let i=0;i<110;i++){G.m.hp=G.m.max;if(i==100)__inp.x=1,__inp.b='claw';__tick(.04)}};n();
              for(let i=0;i<3;i++)for(const k of ['arrow','orb'])0;
              if(h=='ήττα'){G.m.hp=1;for(let i=0;i<400&&!G.dead;i++){G.m.hp=Math.min(G.m.hp,1);__tick(.04)}for(let i=0;i<8;i++)__tick(.04)}
              if(h=='εγκατάλειψη')document.getElementById('pq').click();
              if(h=='ζάλη'){G.m.stun=3;document.getElementById('pq').click()}
              if(h=='αόρατο'){G.m.hid=3;document.getElementById('pq').click()}
              __inp.x=0;__inp.b=null}""",how);g.wait_for_timeout(2500)
        print(mon,how,g.evaluate("JSON.stringify({dead:G.dead,P:(G.P||[]).length,act:G.m&&G.m.act&&G.m.act.k,stun:G.m&&G.m.stun})"))
        g.evaluate("__menu();for(let i=0;i<50;i++)__tick(.03);window.__nr=0;__tick(.02);window.__nr=1");g.wait_for_timeout(250);g.screenshot(path='tmp.png');I.append(Image.open('tmp.png').convert('RGB'))
run(f,(393,780),1,sys.argv[1])
w,h=I[0].size;o=Image.new('RGB',(len(I)*w,h))
for i,m in enumerate(I):o.paste(m,(i*w,0))
o.resize((2400,h*2400//o.width)).save(sys.argv[2],quality=88)
