from shot import run
def f(g):
    g.evaluate("window.__nr=1;sv.runs=9;sv.tut=1;sv.v12=sv.v13=sv.v14=1;sv.wm=28;for(const k in GOF){sv.gd=sv.gd||{};sv.gd[k]=1;sv.own[k]=1}sv.xp={cerb:LVX[19]};sv.mon='cerb';__menu();document.querySelector('[data-m=cerb]').click()");g.wait_for_timeout(500)
    g.evaluate("document.getElementById('tyb').click()")
    for _ in range(80):
        g.wait_for_timeout(120);g.evaluate("__tick(.001)")
        if g.evaluate("!!ARTM.cerb&&__room()==11&&!!__god()"):break
    for q in range(24):
        r=g.evaluate("""()=>{const K=['claw','stomp','claw','charge'];const h0=G.gd.hp;let hn=0;for(let n=0;n<500&&G.on;n++){const m=G.m,g=G.gd;m.hp=m.max;const t=g.hnd||near(),i=__inp;if(g.hnd)hn++;i.x=i.z=0;i.b=null;if(t){const a=t.x-m.x,b=t.z-m.z,d=Math.hypot(a,b)||.01,k=(t.rad||0)+1.4;if(d>k){i.x=a/d;i.z=b/d}else{i.x=a/d*.05;i.z=b/d*.05;i.b=K[(n/5|0)%4]}}__tick(.04)}const g=G.gd,m=G.m;return JSON.stringify([g.ph,g.fin,h0-g.hp|0,hn,g.act,g.i,G.t,m.x,m.z,m.act,g.hnd&&[g.hnd.x,g.hnd.z],G.on,Object.keys(g).join()])}""")
        print(r[:420])
        if 'false,"' in r[-200:]:break
run(f,(360,740),1,'index.html')
