from shot import run
from PIL import Image
OUT='/home/claude/i-am-the-monster/hub/screens/1.jpg'
def f(g):
    g.evaluate("window.__nr=1;sv.runs=9;sv.tut=1;sv.v12=1;sv.wm=12;sv.wr={};sv.wq=Date.now()+9e6;sv.own.mino=1;sv.own.golem=1;sv.own.cerb=1;sv.dc={0:1,1:1};sv.xp={mino:LVX[9]};sv.mon='mino';__menu();document.querySelector('[data-m=mino]').click();document.getElementById('start').click()");g.wait_for_timeout(900);g.evaluate("document.getElementById('dung').scrollTop=0");g.wait_for_timeout(300);g.screenshot(path='tmp.png');Image.open('tmp.png').convert('RGB').save(OUT,quality=86)
run(f,(412,880),1.75,'en.html')
o=Image.new('RGB',(2000,854))
for i in range(5):o.paste(Image.open(OUT.replace('1.jpg','%d.jpg'%(i+1))).resize((400,854)),(i*400,0))
o.save('/tmp/scr.jpg',quality=88)
