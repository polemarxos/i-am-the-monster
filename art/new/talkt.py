# ακούει ποιος μιλάει και πότε, σε πραγματικό χρόνο: talkt.py page
import sys,json
from shot import run
def f(g):
    g.evaluate("""()=>{window.__nr=1;sv.runs=9;sv.tut=1;sv.v12=sv.v13=sv.v14=1;sv.wm=28;for(const k in GOF)sv.own[k]=1;sv.xp={drak:LVX[14]};sv.sy={drak:5};sv.mon='drak';window.__V=[];const P=AudioBufferSourceNode.prototype,o=P.start,t=P.stop;P.start=function(...a){if(this.buffer&&this.vc){__V.push([performance.now(),this.buffer.duration,this.vc]);this.__i=__V.length-1}return o.apply(this,a)};P.stop=function(...a){if(this.__i>=0)__V[this.__i][1]=Math.min(__V[this.__i][1],(performance.now()-__V[this.__i][0])/1000+.15);return t.apply(this,a)};window.__cur=1}""")
    for nm,go in(('Δίας',"__menu();document.querySelector('[data-m=drak]').click();document.getElementById('stob').click();document.querySelector('.gd button').click()"),('παρέα με αρχηγό',"document.querySelectorAll('.scr').forEach(e=>e.classList.remove('on'));__menu();document.getElementById('start').click();document.querySelector('[data-d=\"0\"]').click()")):
        g.evaluate(go);g.evaluate("__V.length=0;window.__B=0")
        for _ in range(60):
            g.wait_for_timeout(100);g.evaluate("__tick(.001)")
            if g.evaluate("!!ARTM.drak&&G.on"):break
        r=g.evaluate("""nm=>new Promise(res=>{const K=['claw','stomp','fire','charge'],t0=performance.now();let l=t0,n=0,mb=0;const f=()=>{const t=performance.now(),d=Math.min(.05,(t-l)/1000);l=t;const m=G.m,i=__inp;m.hp=m.max;if(G.gd)G.gd.hp=Math.max(G.gd.hp,G.gd.max*.3);const q=G.gd&&G.gd.hnd||near();i.x=i.z=0;i.b=null;if(q){const a=q.x-m.x,b=q.z-m.z,s=Math.hypot(a,b)||.01;if(s>(q.rad||0)+1.4){i.x=a/s;i.z=b/s}else{i.x=a/s*.05;i.z=b/s*.05;i.b=K[(n++/9|0)%4]}}if(!G.on&&!G.dead&&!G.win&&!G.gd){try{take(offers()[0]);wave()}catch(e){}}__tick(d);mb=Math.max(mb,document.querySelectorAll('.bub:not(.me)').length);if(t-t0<45000)setTimeout(f,16);else res([mb,__V.slice()])};f()})""",nm)
        V=sorted(r[1]);gaps=[round((b[0]-a[0])/1000-a[1],2) for a,b in zip(V,V[1:])]
        print(nm,'φωνές',len(V),'μικρότερο κενό',min(gaps) if gaps else None,'συννεφάκια μαζί',r[0],'κενά',gaps,[v[2] for v in V])
run(f,(393,780),1,sys.argv[1] if len(sys.argv)>1 else 'index.html')
