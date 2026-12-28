from shot import run
from PIL import Image
I=[]
def f(g):
    g.evaluate("window.__nr=1;sv.runs=9;sv.tut=1;sv.v12=sv.v13=sv.v14=1;sv.wm=13;sv.cy=1;sv.fm=12;sv.wr={};sv.wq=Date.now()+9e6;sv.wt=Date.now();sv.xp={drak:LVX[14]};__menu();document.getElementById('wmob').click()");g.wait_for_timeout(600);g.screenshot(path='tmp.png');I.append(Image.open('tmp.png').convert('RGB'))
    g.evaluate("document.getElementById('wmg').click()");g.wait_for_timeout(1500);g.evaluate("G.win=true;G.on=false;G.m.hp=G.m.max;__tick(.02);G.ev.push({k:'sto',w:true});__tick(.02)");g.wait_for_timeout(2600);g.screenshot(path='tmp.png');I.append(Image.open('tmp.png').convert('RGB'))
run(f,(360,740),1,'index.html')
o=Image.new('RGB',(720,740));o.paste(I[0],(0,0));o.paste(I[1],(360,0));o.save('/tmp/fm.jpg')
