import sys
from shot import run
def f(g):
    c=g.context.new_cdp_session(g)
    def drag(x,y,dy):
        c.send('Input.dispatchTouchEvent',dict(type='touchStart',touchPoints=[dict(x=x,y=y)]))
        for i in range(1,13):c.send('Input.dispatchTouchEvent',dict(type='touchMove',touchPoints=[dict(x=x,y=y+dy*i/12)]));g.wait_for_timeout(16)
        c.send('Input.dispatchTouchEvent',dict(type='touchEnd',touchPoints=[]));g.wait_for_timeout(400)
    g.evaluate("window.__nr=1;sv.runs=3;sv.own.mino=1;sv.wm=13;sv.wq=Date.now()+9e6;sv.xp={drak:300};__menu();window.t0=JSON.stringify(sv.tr)")
    g.tap('#wmob');g.wait_for_timeout(500);T="document.getElementById('wms').scrollTop"
    r=g.evaluate("[...document.querySelectorAll('.wmn')].map(b=>b.getBoundingClientRect()).filter(r=>r.top>200&&r.bottom<innerHeight-240).map(r=>[r.left+20,r.top+20])[0]")
    a=g.evaluate(T);s=g.evaluate("+document.querySelector('.wmn.se').dataset.i");drag(r[0],r[1],150);b=g.evaluate(T);print('σύρσιμο πάνω σε κόμβο',a,'->',b,'επιλογή ίδια',s==g.evaluate("+document.querySelector('.wmn.se').dataset.i"))
    for _ in range(12):drag(150,150,280)
    print('κορυφή',g.evaluate(T));g.screenshot(path='/tmp/ws1.png')
    for _ in range(12):drag(150,480,-300)
    e=g.evaluate("(()=>{const e=document.getElementById('wms');return e.scrollHeight-e.clientHeight-e.scrollTop})()");print('κάτω υπόλοιπο',e);g.screenshot(path='/tmp/ws2.png')
    n=g.query_selector_all('.wmn')[1];n.tap();print('πάτημα κόμβου',g.evaluate("+document.querySelector('.wmn.se').dataset.i"));m=g.evaluate("sv.mon");g.tap('#wmq');print(m,'->',g.evaluate("sv.mon"));g.tap('#wmg');g.wait_for_timeout(300);print('μάχη',g.evaluate("[G.on,G.mp&&G.mp.n]"))
    g.evaluate("G.on=false;__menu()");print('tr',g.evaluate("[t0,JSON.stringify(sv.tr)]"))
run(f,(360,740),1,sys.argv[1])
