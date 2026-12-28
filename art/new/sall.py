# παίζει ένα κεφάλαιο με αρχηγό και ένα κάστρο με κάθε τέρας στην αγγλική σελίδα
from shot import run
def f(g):
    B="""()=>{let n=0;const s=['claw','fire','stomp','charge'];while(G.on&&n++<2600){G.m.hp=G.m.max;const t=near(),i=__inp;if(t){const a=t.x-G.m.x,b=t.z-G.m.z,d=Math.hypot(a,b)||.01;i.x=d>1.6?a/d:0;i.z=d>1.6?b/d:0}i.b=s[n%4];__tick(.05);if(!isFinite(G.m.x+G.m.hp+G.bones))return'NaN'}__inp.b=null;__inp.x=__inp.z=0;return[G.win,n]}"""
    r=[]
    for m in g.evaluate('Object.keys(MON)'):
        g.evaluate("m=>{sv.own[m]=1;sv.mon=m;sv.sy={[m]:4};sv.xp={[m]:LVX[14]};document.querySelectorAll('.scr').forEach(e=>e.classList.remove('on'));__menu();document.querySelector('[data-m='+m+']').click();document.getElementById('stob').click();window.__nr=1;document.querySelector('#syl button:not(.re)').click()}",m);g.wait_for_timeout(500)
        x=g.evaluate(B);r.append((m,x));g.evaluate("window.__nr=0;__tick(.02);window.__nr=1");g.wait_for_timeout(100)
    print(r)
run(f,(360,700),1,'en.html')
