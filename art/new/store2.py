from shot import run,SET
from PIL import Image
OUT='/home/claude/i-am-the-monster/hub/screens/%d.jpg';n=[0]
def f(g):
    def sh():g.wait_for_timeout(150);g.screenshot(path='tmp.png');n[0]+=1;Image.open('tmp.png').convert('RGB').save(OUT%n[0],quality=86)
    g.evaluate("sv.bones=0;for(const k of['drak','hydra','mino','medu'])sv.own[k]=1;sv.best.drak=6;sv.rank.mino=2");g.evaluate("sv.mon='drak';__menu()");g.wait_for_timeout(900)
    g.evaluate("document.querySelector('[data-m=hydra]').click()");g.wait_for_timeout(2500);g.evaluate("for(let i=0;i<4;i++)__tick(.03)");g.wait_for_timeout(500);g.evaluate("__tick(.03)");sh()
    W=['war','war','arc','heal','war'];V=['war','bar','kam','hun','thf']
    for k,wv,L,pos,pre,t in (('krak',4,W,[(-2.4,-1.2),(2.2,-1),(-.8,-3),(2.8,-3.2),(.4,-1.8)],"attack('fire')",8),('drak',1,V,[(-1.3,1.5),(2.2,-1.4),(1.3,1.7),(-2.4,-1.6),(-.1,.5)],"G.H[0].hp=8;attack('claw')",21),('joro',7,W,[(-1.6,.6),(1.7,.2),(-1.8,-1.8),(2.1,-2),(.2,-.6)],"G.H.forEach(h=>h.hp=60);attack('stomp')",13),('baba',4,V,[(-1.3,1.3),(1.5,-1.6),(1.5,1.4),(-2.2,-1.6),(.1,.4)],"G.H.forEach(h=>h.hp=26);attack('stomp')",15)):
        g.evaluate("k=>{sv.own[k]=1;sv.mon=k;window.__nr=1;begin()}",k)
        for _ in range(60):
            g.wait_for_timeout(100)
            if g.evaluate("k=>!!ARTM[k]",k):break
        g.evaluate("document.querySelectorAll('.scr').forEach(e=>e.classList.remove('on'))");g.evaluate(SET,[k,wv,L,{},pos,0]);g.wait_for_timeout(700)
        g.evaluate("window.__nr=1;for(let i=0;i<8;i++){G.H.forEach(h=>h.cd=5);G.m.hp=G.m.max;__tick(.02)}");g.evaluate("(()=>{"+pre+f";for(let i=0;i<{t};i++){{G.m.hp=G.m.max*.8;if(i=={t}-1)window.__nr=0;__tick(.03)}}}})()");sh()
run(f,(412,880),1.75)
o=Image.new('RGB',(2000,854))
for i in range(5):o.paste(Image.open(OUT%(i+1)).resize((400,854)),(i*400,0))
o.save('/home/claude/t/scr.png')
