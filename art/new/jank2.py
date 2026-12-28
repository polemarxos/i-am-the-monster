# ποια καρέ αργούν: κανονικό παιχνίδι με ρολόι, και τι έγινε σε αυτά
import sys,json
from shot import run
def f(g):
    g.evaluate("""()=>{sv.runs=9;sv.tut=1;sv.v12=sv.v13=sv.v14=1;sv.wm=28;sv.nest={bat:3};sv.own.mino=1;window.__nr=0}""")
    g.evaluate("([m,d])=>{sv.own[m]=1;sv.mon=m;sv.dn=d;sv.xp={[m]:LVX[9]};__menu();document.querySelector('[data-m='+m+']').click()}",[sys.argv[1],int(sys.argv[2])]);g.wait_for_timeout(1500);print('προθέρμανση',g.evaluate('(()=>{const a=__prog();let m=0,s=0;for(let i=0;i<120;i++){const t=performance.now();__warm();const d=performance.now()-t;m=Math.max(m,d);s+=d}return[a,__prog(),Math.round(m),Math.round(s)]})()'))
    g.evaluate("document.getElementById('start').click();document.querySelector('[data-d=\"%s\"]').click()"%sys.argv[2])
    r=g.evaluate("""async()=>{const K=['claw','stomp','fire','charge'],out=[];let n=0;const t00=performance.now();while(n++<700&&performance.now()-t00<100000){if(!G.on){if(G.win||G.dead)break;const b=document.querySelector('#news.on button');if(b)b.click();await new Promise(r=>setTimeout(r,60));continue}const m=G.m,i=__inp;m.hp=m.max;const t=near();i.x=i.z=0;i.b=null;if(t){const a=t.x-m.x,b=t.z-m.z,d=Math.hypot(a,b)||1;i.x=a/d*(d>1.6?1:.05);i.z=b/d*(d>1.6?1:.05);if(d<2)i.b=K[(n/5|0)%4]}if(G.rage>=100)berserk();const w=G.wave,L=G.H.length,ev0=G.ev.map(e=>e.k);const p0=window.__prog?__prog():0,t0=performance.now();__tick(.04);const t1=performance.now();if(window.__prog&&__prog()>p0&&n>3)(window.PL=window.PL||[]).push(n+' '+(window.__evs||[]).join(',')+' -> '+__last(__prog()-p0));const mm=__mem();if(mm!=window.MMm){(window.ML=window.ML||[]).push(n+':'+mm);window.MMm=mm}out.push([+(t1-t0).toFixed(1),w,n,[...new Set(window.__evs||[])].join(','),(window.__prog?__prog():0)-p0]);await new Promise(r=>setTimeout(r,0))}return out}""")
    ts=sorted(x[0] for x in r);print('καρέ',len(r),'μέσο',ts[len(ts)//2],'95%',ts[int(len(ts)*.95)],'μέγιστο',ts[-1]);med=ts[len(ts)//2]
    print('ΝΕΑ:','\n'.join(x[:60]+x[-330:] for x in g.evaluate('window.PL||[]')));print(sorted(r,reverse=True)[:5]);print(' '.join(g.evaluate('ML'))[:900])
run(f,(300,600),.5,'jk.html')
