from shot import run
from PIL import Image
I=[]
def f(g):
    g.evaluate("""window.__nr=1;sv.runs=9;sv.tut=1;sv.v12=sv.v13=sv.v14=1;sv.wm=28;sv.xp={};let q=0;for(const k in GOF){sv.gd=sv.gd||{};sv.gd[k]=1;sv.own[k]=1;sv.xp[k]=LVX[[19,14,11,16,17][q++%5]]}sv.sr={drak:3,cerb:1,hydra:2};sv.ty={drak:1};sv.bones=8240;sv.sk=41;sv.mon='drak';sv.kb=22;sv.kd={f:29,out:['kali','yeti','oni','mant'],hp:{drak:.8,mino:.3,medu:.55,cerb:.9,golem:.62},sd:9,bh:[.62]};__menu();document.getElementById('kdb').click()""")
    g.wait_for_timeout(900);g.screenshot(path='tmp.png');I.append(Image.open('tmp.png').convert('RGB'))
    g.evaluate("sv.kd=null;document.getElementById('kax').click();document.getElementById('kdb').click()");g.wait_for_timeout(300);g.screenshot(path='tmp.png');I.append(Image.open('tmp.png').convert('RGB'))
for p in('index.html','en.html'):run(f,(393,780),1.4,p)
w,h=I[0].size;o=Image.new('RGB',(4*w,h))
for i,m in enumerate(I):o.paste(m,(i*w,0))
o.save('/tmp/kshot.jpg',quality=88)
