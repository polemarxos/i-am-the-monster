from shot import run
from PIL import Image
I=[]
def f(g):
    def sh():g.evaluate("window.__nr=0;__tick(.01);window.__nr=1");g.wait_for_timeout(200);g.screenshot(path='tmp.png');I.append(Image.open('tmp.png').convert('RGB'))
    g.evaluate("window.__nr=1;sv.runs=9;sv.tut=1;sv.v12=sv.v13=sv.v14=1;sv.own.baba=1;sv.xp={baba:LVX[19]};sv.sr={baba:0};sv.mon='baba';__menu();document.querySelector('[data-m=baba]').click();document.getElementById('start').click();document.querySelector('[data-d=\"0\"]').click()")
    for _ in range(60):
        g.wait_for_timeout(100);g.evaluate("__tick(.001)")
        if g.evaluate("!!ARTM.baba"):break
    g.evaluate("for(let i=0;i<70;i++)__tick(.04);document.getElementById('msg').style.opacity=0");sh()
    for k,t in(('claw',4),('fire',12),('stomp',7),('charge',7)):
        g.evaluate("([k,t])=>{const m=G.m;for(let i=0;i<60;i++){m.hp=m.max;__tick(.04)}m.x=0;m.z=0;m.dir=.5;const h=G.H.find(h=>!h.dead&&h.wait<=0);if(h){h.x=.9;h.z=1.7;h.hp=h.max;h.stun=3}m.cd&&(m.cd={claw:0,fire:0,stomp:0,charge:0});__inp.b=k;__tick(.03);__inp.b=null;for(let i=0;i<t;i++)__tick(.03)}",[k,t]);sh()
    g.evaluate("G.rage=100;berserk();for(let i=0;i<16;i++)__tick(.04)");sh()
run(f,(393,780),1.2)
M=Image.open('/tmp/gm.jpg');h=I[0].height;M=M.resize((M.width*h//M.height,h));w=I[0].width;P=Image.open('/tmp/por.jpg')
o=Image.new('RGB',(M.width+w*3,h*2));o.paste(M,(0,0))
for i,m in enumerate(I):o.paste(m,(M.width+(i%3)*w,i//3*h))
P=P.crop((168,336,336,504)) if 0 else P;o.paste(P.resize((M.width,P.height*M.width//P.width)),(0,h));o.save('/tmp/bt.jpg',quality=88)
