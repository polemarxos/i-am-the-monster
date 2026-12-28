from shot import run
from PIL import Image
def f(g):
    g.evaluate("window.__nr=1;sv.runs=9;sv.tut=1;sv.v12=sv.v13=1;sv.own.cerb=1;sv.bones=4200;sv.sk=12;sv.xp={cerb:LVX[19]};sv.sr={cerb:4};sv.ks={cerb:[1]};sv.tr={cerb:[0,2,11,13]};sv.mon='cerb';__menu();document.querySelector('[data-m=cerb]').click()")
    for _ in range(60):
        g.wait_for_timeout(120);g.evaluate("__tick(.02)")
        if g.evaluate("!!ARTM.cerb&&__room()==HOME.cerb"):break
    g.evaluate("document.getElementById('stb').click();document.querySelector('.sg button').click();for(let i=0;i<6;i++)__tick(.03);window.__nr=0;__tick(.01);window.__nr=1");g.wait_for_timeout(400);g.screenshot(path='tmp.png');Image.open('tmp.png').convert('RGB').save('/home/claude/i-am-the-monster/hub/screens/5.jpg',quality=86)
run(f,(412,880),1.75,'en.html')
