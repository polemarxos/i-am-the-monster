# αληθινό σύρσιμο με δάχτυλο που ξεκινάει πάνω σε κουμπί, σε κάθε οθόνη
import sys
from shot import run
from PIL import Image
P=sys.argv[1] if len(sys.argv)>1 else 'index.html'
def f(g):
    c=g.context.new_cdp_session(g);ims=[]
    def drag(x,y,dy):
        c.send('Input.dispatchTouchEvent',dict(type='touchStart',touchPoints=[dict(x=x,y=y)]))
        for i in range(1,13):c.send('Input.dispatchTouchEvent',dict(type='touchMove',touchPoints=[dict(x=x,y=y+dy*i/12)]));g.wait_for_timeout(16)
        c.send('Input.dispatchTouchEvent',dict(type='touchEnd',touchPoints=[]));g.wait_for_timeout(350)
    g.evaluate("window.__nr=1;sv.bones=900;sv.runs=2;sv.wm=12;sv.xp={drak:300};sv.sy={drak:4};__menu()");tr0=g.evaluate("JSON.stringify(sv.tr||{})")
    def go(n,op,sel):
        g.evaluate("()=>__menu()");
        if op:g.evaluate(op)
        g.wait_for_timeout(250)
        r=g.evaluate("([n,s])=>{const e=document.getElementById(n),L=[...e.querySelectorAll(s)].filter(b=>{const r=b.getBoundingClientRect();return r.top>150&&r.bottom<innerHeight-90&&r.height});const b=L[L.length>>1]||L[0],r=b&&b.getBoundingClientRect();return[e.scrollHeight-e.clientHeight,r?r.left+r.width/2:200,r?r.top+r.height/2:300]}",[n,sel])
        drag(r[1],r[2],-min(260,r[2]-20));a=g.evaluate("n=>document.getElementById(n).scrollTop",n);bot=None
        for _ in range(5):drag(r[1],r[2],-min(260,r[2]-20))
        e=g.evaluate("n=>{const e=document.getElementById(n);return Math.round(e.scrollHeight-e.clientHeight-e.scrollTop)}",n)
        print(n,'κυλάει',round(r[0]),'μετά από ένα σύρσιμο',round(a),'υπόλοιπο',e,'ΟΚ' if r[0]<3 or (a>5 and e<3) else 'ΟΧΙ');g.screenshot(path='tmp.png');ims.append(Image.open('tmp.png').convert('RGB'))
    ck=lambda i:f"document.getElementById('{i}').click()"
    go('menu','', '#mons button');go('menu','','.two button,#rankb,#lvb');go('tree',ck('lvb'),'#trl button');go('nest',ck('nestb'),'button');go('dung',ck('start'),'.dg');go('miss',ck('missb'),'.ms');go('story',ck('stob'),'button');go('myth',ck('mythb'),'p')
    print(g.evaluate('JSON.stringify(sv.tr||{})'),'πόντοι ίδιοι:',tr0==g.evaluate("JSON.stringify(sv.tr||{})"))
    w,h=ims[0].size;o=Image.new('RGB',(7*w,h))
    for i,m in enumerate(ims):o.paste(m,(i*w,0))
    o.save('/tmp/scroll.png')
run(f,(395,int(sys.argv[2]) if len(sys.argv)>2 else 620),1,P)
