import sys
from shot import run
from PIL import Image
I=[]
BOT="""()=>{const K=['claw','stomp','fire','charge'];let n=0;while(G.on&&n++<12000){const m=G.m,i=__inp;m.hp=m.max;const bl=G.B.filter(b=>HB(b)&&!b.dead).sort((a,b)=>Math.hypot(a.x-m.x,a.z-m.z)-Math.hypot(b.x-m.x,b.z-m.z))[0];const t=bl||live().find(h=>h.rv&&h.wait<=0)||near();i.x=i.z=0;i.b=null;if(t){const a=t.x-m.x,b=t.z-m.z,d=Math.hypot(a,b)||.01;if(d>(t.rad||0)+1.4){i.x=a/d;i.z=b/d}else{i.x=a/d*.05;i.z=b/d*.05;i.b=K[(n/5|0)%4]}}__tick(.04)}__inp.b=null;__inp.x=__inp.z=0;for(let q=0;q<6;q++)__tick(.04);return[!!G.win,n]}"""
def f(g):
    def sh():g.evaluate("window.__nr=0;__tick(.02);window.__nr=1");g.wait_for_timeout(250);g.screenshot(path='tmp.png');I.append(Image.open('tmp.png').convert('RGB'))
    g.evaluate("window.__nr=1;sv.runs=9;sv.tut=1;sv.v12=sv.v13=sv.v14=1;sv.wm=11;sv.wt=Date.now();sv.xp={drak:LVX[14]};sv.ret={c:'arc',nm:'Λευτέρης',n:2,at:3};sv.wr={6:1,10:1};sv.wq=Date.now()+9e6;__menu()");g.wait_for_timeout(900);sh()
    g.evaluate("document.getElementById('wmob').click()");g.wait_for_timeout(1200);sh();print(g.evaluate("JSON.stringify([sv.wr,sv.ret])"))
    g.evaluate("document.querySelector('.wmn[data-i=\"11\"]').click()");g.wait_for_timeout(300);sh();print('επόμενη κλειδωμένη:',g.evaluate("document.getElementById('wmg').disabled"),'παλιά ανοιχτή:',g.evaluate("(document.querySelector('.wmn[data-i=\"2\"]').click(),!document.getElementById('wmg').disabled)"))
    for n in(6,10):
        g.evaluate("n=>{document.querySelector(`.wmn[data-i=\"${n}\"]`).click();document.getElementById('wmg').click()}",n);g.wait_for_timeout(2500)
        g.evaluate("for(let i=0;i<55;i++){G.m.hp=G.m.max;__tick(.04)}");
        if n==6:sh()
        print(n,g.evaluate("G.H.filter(h=>h.rv).map(h=>[h.c,h.rv.nm,h.hp|0])"),g.evaluate(BOT));g.wait_for_timeout(2600)
        if n==6:sh()
        print(g.evaluate("JSON.stringify([sv.wr,sv.sk])"));g.evaluate("__menu();document.getElementById('wmob').click()");g.wait_for_timeout(500)
    sh();print('τώρα ανοιχτή:',g.evaluate("!document.getElementById('wmg').disabled"))
run(f,(393,780),1.2,sys.argv[1] if len(sys.argv)>1 else 'index.html')
w,h=I[0].size;o=Image.new('RGB',(6*w,h))
for i,m in enumerate(I):o.paste(m,(i*w,0))
o.save('/tmp/rb.jpg',quality=88)
