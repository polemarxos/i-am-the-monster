from shot import run
BOT="""()=>{const K=['claw','stomp','fire','charge'];let n=0;while(G.on&&n++<12000){const m=G.m,i=__inp;m.hp=m.max;const bl=G.B.filter(b=>HB(b)&&!b.dead).sort((a,b)=>Math.hypot(a.x-m.x,a.z-m.z)-Math.hypot(b.x-m.x,b.z-m.z))[0];const t=live().find(h=>h.rv&&h.wait<=0)||bl||near();i.x=i.z=0;i.b=null;if(t){const a=t.x-m.x,b=t.z-m.z,d=Math.hypot(a,b)||.01;if(d>(t.rad||0)+1.4){i.x=a/d;i.z=b/d}else{i.x=a/d*.05;i.z=b/d*.05;i.b=K[(n/5|0)%4]}}__tick(.04)}__inp.b=null;__inp.x=__inp.z=0;for(let q=0;q<6;q++)__tick(.04);return[!!G.win,n]}"""

def f(g):
    g.evaluate("window.__nr=1;window.__stop=1;sv.runs=9;sv.tut=1;sv.v12=sv.v13=sv.v14=1;sv.xp={drak:LVX[14]};sv.wq=Date.now()+9e6")
    print(g.evaluate("(()=>{const o=ev;window.__L=[];ev=(k,e)=>{__L.push(k+':'+(G.t|0)+':'+(G.m?G.m.hp|0:0));if(__L.length>60)__L.shift();return o(k,e)};return typeof o})()"))
    for k in range(9):
        g.evaluate("()=>{__L.length=0;sv.wm=11;sv.wt=Date.now();sv.wr={};__menu();document.getElementById('wmob').click();document.querySelector('.wmn[data-i=\"10\"]').click();document.getElementById('wmg').click()}");g.wait_for_timeout(300)
        r=g.evaluate(BOT);print(r,flush=True)
        if not r[0]:print(g.evaluate("__L.slice(-25).join(' ')"));break
run(f,(393,780),1,'index.html')
