import sys
from shot import run
from PIL import Image
P=sys.argv[1] if len(sys.argv)>1 else 'index.html';W=int(sys.argv[2]) if len(sys.argv)>2 else 393;H=int(sys.argv[3]) if len(sys.argv)>3 else 780;OUT=sys.argv[4] if len(sys.argv)>4 else '/tmp/gui.jpg'
I=[]
def f(g):
    def sh(w=500):
        g.evaluate("for(let i=0;i<3;i++)__tick(.03)");g.wait_for_timeout(w);g.evaluate("window.__nr=0;__tick(.03);window.__nr=1");g.wait_for_timeout(80);g.screenshot(path='tmp.png');I.append(Image.open('tmp.png').convert('RGB'))
    g.evaluate("""window.__nr=1;sv.runs=9;sv.tut=1;sv.v12=sv.v13=sv.v14=1;sv.wm=9;for(const k of['drak','kali','chup','harp','cerb','mino'])sv.own[k]=1;sv.xp={drak:LVX[19],chup:LVX[5],harp:300};sv.sr={drak:2};sv.ks={drak:[0,2]};sv.tr={drak:[0,2,5]};sv.gd={drak:1};sv.sk=14;sv.bones=1050;sv.nest={skin:3,claw:2};sv.st=sv.st||{};sv.st.kill=214;sv.mon='drak';__menu()""")
    g.wait_for_timeout(2500);sh()
    B=lambda:g.evaluate("window.BACKKEY?BACKKEY():__menu()")
    for q in(['#monb'],['#mythb'],['#lvb'],['#stb'],['#missb'],['#nestb'],['#stob'],['#wmob'],['#start'],['#setb']):
        e=next((x for x in q if g.query_selector(x)),None)
        if not e:print('no',q);continue
        g.evaluate("e=>document.querySelector(e).click()",e);sh(700)
        g.evaluate("__menu()")
run(f,(W,H),1.4,P)
w,h=I[0].size;C=5 if h>w else 3;o=Image.new('RGB',(C*w,-(-len(I)//C)*h))
for i,m in enumerate(I):o.paste(m,(i%C*w,i//C*h))
o=o.resize((min(2400,o.width),o.height*min(2400,o.width)//o.width));o.save(OUT,quality=88);print(o.size,len(I))
