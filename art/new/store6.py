from shot import run
from PIL import Image
OUT='/home/claude/i-am-the-monster/hub/screens/1.jpg'
def f(g):
    g.evaluate("""window.__nr=1;sv.runs=9;sv.tut=1;sv.v12=sv.v13=sv.v14=1;sv.wm=12;sv.wr={};sv.wq=Date.now()+9e6;for(const k of['mino','cerb','harp','hydra'])sv.own[k]=1;sv.dc={0:1,1:1,2:1};sv.xp={cerb:LVX[13]+90};sv.sy={cerb:3};sv.bones=1840;sv.sk=22;sv.gd={drak:1,mino:1};sv.mon='cerb';__menu();document.querySelector('[data-m=cerb]').click()""")
    for _ in range(60):
        g.wait_for_timeout(100);g.evaluate("__tick(.001)")
        if g.evaluate("!!ARTM.cerb"):break
    g.wait_for_timeout(1200);g.evaluate("for(let i=0;i<40;i++)__tick(.03);window.__nr=0;__tick(.02)");g.wait_for_timeout(200);g.screenshot(path=OUT,type='jpeg',quality=88)
run(f,(412,880),1.75,'en.html')
o=Image.new('RGB',(2000,854))
for i in range(5):o.paste(Image.open(OUT.replace('1.jpg','%d.jpg'%(i+1))).resize((400,854)),(i*400,0))
o.save('/tmp/scr.jpg',quality=88)
