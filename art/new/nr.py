import sys
from shot import run
from PIL import Image
I=[]
def f(g):
    def sh():g.evaluate("window.__nr=0;__tick(.02);window.__nr=1");g.wait_for_timeout(250);g.screenshot(path='tmp.png');I.append(Image.open('tmp.png').convert('RGB'))
    g.evaluate("window.__stop=1;window.__nr=1;Object.assign(sv,{runs:9,tut:1,v12:1,v13:1,v14:1,wm:11,wt:Date.now()-36e5*3,xp:{drak:LVX[14]},wr:{6:{c:'arc',nm:'Λευτέρης',n:2,rb:1,old:1}},wq:1});localStorage.setItem('teras2',JSON.stringify(sv))")
    g.reload();g.wait_for_timeout(2500);g.evaluate("window.__stop=1;window.__nr=1")
    print('μετά τη φόρτωση:',g.evaluate("JSON.stringify([sv.wm,sv.wr,sv.wq,sv.bones])"));sh()
    g.evaluate("document.getElementById('wmob').click()");g.wait_for_timeout(1500);sh()
    print('επόμενη ανοιχτή:',g.evaluate("!document.getElementById('wmg').disabled"),g.evaluate("document.getElementById('wmc').innerText.slice(0,160)"),g.evaluate("JSON.stringify([sv.wr,sv.wq,document.querySelectorAll('.wmn.rb').length,sv.bones])"))
    for n in(6,11):
        g.evaluate("n=>{document.querySelector(`.wmn[data-i=\"${n}\"]`).click()}",n);print(n,g.evaluate("document.getElementById('wmg').textContent"));g.evaluate("document.getElementById('wmg').click()");g.wait_for_timeout(2500)
        r=g.evaluate("""()=>{const K=['claw','stomp','fire','charge'];let n=0;while(G.on&&n++<12000){const m=G.m,i=__inp;m.hp=m.max;const t=G.B.filter(b=>HB(b)&&!b.dead).sort((a,b)=>Math.hypot(a.x-m.x,a.z-m.z)-Math.hypot(b.x-m.x,b.z-m.z))[0]||near();i.x=i.z=0;i.b=null;if(t){const a=t.x-m.x,b=t.z-m.z,d=Math.hypot(a,b)||.01;if(d>(t.rad||0)+1.4){i.x=a/d;i.z=b/d}else{i.x=a/d*.05;i.z=b/d*.05;i.b=K[(n/5|0)%4]}}__tick(.04)}__inp.b=null;__inp.x=__inp.z=0;for(let q=0;q<6;q++)__tick(.04);return[!!G.win,n]}""");g.wait_for_timeout(2600)
        print(n,r,g.evaluate("JSON.stringify([sv.wm,sv.sk,sv.wr])"));sh();g.evaluate("__menu();document.getElementById('wmob').click()");g.wait_for_timeout(900)
    sh();g.evaluate("sv.wm=28;sv.cy=0;wmap()");g.wait_for_timeout(700);g.evaluate("(()=>{document.getElementById('wmcy').click();document.getElementById('wmcy').click()})()");print('νέος κύκλος:',g.evaluate("JSON.stringify([sv.cy,sv.wm,sv.wr])"))
run(f,(393,780),1.2,sys.argv[1])
w,h=I[0].size;o=Image.new('RGB',(len(I)*w,h))
for i,m in enumerate(I):o.paste(m,(i*w,0))
o.save('/tmp/nr.jpg',quality=86)
