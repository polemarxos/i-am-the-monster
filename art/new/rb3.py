from shot import run
BOT="""()=>{const K=['claw','stomp','fire','charge'];let n=0;while(G.on&&n++<12000){const m=G.m,i=__inp;m.hp=m.max;const bl=G.B.filter(b=>HB(b)&&!b.dead).sort((a,b)=>Math.hypot(a.x-m.x,a.z-m.z)-Math.hypot(b.x-m.x,b.z-m.z))[0];const t=bl||live().find(h=>h.rv&&h.wait<=0)||near();i.x=i.z=0;i.b=null;if(t){const a=t.x-m.x,b=t.z-m.z,d=Math.hypot(a,b)||.01;if(d>(t.rad||0)+1.4){i.x=a/d;i.z=b/d}else{i.x=a/d*.05;i.z=b/d*.05;i.b=K[(n/5|0)%4]}}__tick(.04)}__inp.b=null;__inp.x=__inp.z=0;for(let q=0;q<6;q++)__tick(.04);return[!!G.win,n]}"""

R0=()
R1=(1,3,5,7,8,10,11,12,14,16,17,19,20,22,24,25,26)
def f(g):
    g.evaluate("window.__nr=1;window.__stop=1;sv.runs=9;sv.tut=1;sv.v12=sv.v13=sv.v14=1;sv.xp={drak:LVX[14]};sv.wq=Date.now()+9e6")
    for rb in(0,1):
        for n in(R0 if rb==0 else R1):
            g.evaluate("([n,rb])=>{sv.wm=28;sv.wt=Date.now();sv.wr=rb?{[n]:1}:{};__menu();document.getElementById('wmob').click();document.querySelector(`.wmn[data-i=\"${n}\"]`).click();document.getElementById('wmg').click()}",[n,rb]);g.wait_for_timeout(300)
            r=g.evaluate(BOT);print(rb,n,r,g.evaluate("JSON.stringify({hp:G.m.hp,t:G.t,st:G.st&&Object.fromEntries(Object.entries(G.st).filter(e=>typeof e[1]!='object')),live:live().length,rv:G.H.filter(h=>h.rv).map(h=>[h.hp|0,h.dead])})"),flush=True)
run(f,(393,780),1,'index.html')
