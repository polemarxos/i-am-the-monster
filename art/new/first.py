from shot import run
from PIL import Image
I=[]
def f(g):
    def sh():g.evaluate("for(let i=0;i<20;i++)__tick(.03);window.__nr=0;__tick(.02)");g.wait_for_timeout(200);g.screenshot(path='tmp.png');I.append(Image.open('tmp.png').convert('RGB'))
    g.wait_for_timeout(1500);sh();g.tap('#nxt') if g.is_visible('#nxt') else print('χωρίς βελάκια');g.tap('#wmob');g.wait_for_timeout(1500);print(g.evaluate("JSON.stringify([!!G.tu,G.on])"));sh()
    g.evaluate("document.getElementById('tux').click()");g.evaluate("sv.own.mino=1;sv.own.kali=1;__menu()");g.wait_for_timeout(300)
    s=g.context.new_cdp_session(g);a=g.evaluate("look0=sv.mon")
    s.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':300,'y':250}]});s.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':150,'y':250}]});s.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});print('σύρσιμο:',a,'->',g.evaluate("sv.mon"));g.tap('#prv');print('βελάκι ->',g.evaluate("sv.mon"));g.tap('#setb');g.tap('[data-t=voi]');print('φωνές',g.evaluate("sv.vo"));sh()
    g.evaluate("__menu();document.getElementById('start').click();document.querySelector('[data-d=\"0\"]').click()");g.wait_for_timeout(800);g.tap('#pz');sh();g.evaluate("document.getElementById('pc').click();G.m.hp=1;for(let i=0;i<400&&G.on;i++){G.m.hp=Math.min(G.m.hp,1);__tick(.05)}");g.wait_for_timeout(3000);sh()
run(f,(393,780),1)
w,h=I[0].size;o=Image.new('RGB',(5*w,h))
for i,m in enumerate(I):o.paste(m,(i*w,0))
o.save('/tmp/first.jpg',quality=88)
