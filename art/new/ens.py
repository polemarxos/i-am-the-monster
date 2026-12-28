import sys
from playwright.sync_api import sync_playwright
from PIL import Image
J=open('/home/claude/t/node_modules/three/build/three.min.js').read();ims=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_context(viewport={'width':360,'height':720},has_touch=True).new_page();E=[]
    g.on('pageerror',lambda e:(E.append(1),print('ERR',e.stack[:500])))
    g.route('**/three.min.js',lambda r:r.fulfill(body=J,content_type='text/javascript'));g.route('**/fonts.g*',lambda r:r.abort())
    g.goto('file:///home/claude/teras2/'+sys.argv[2]);g.evaluate('window.__stop=1;window.__nr=1')
    def sh():g.screenshot(path='/tmp/v.png');ims.append(Image.open('/tmp/v.png').convert('RGB'))
    def ck(q,t=300):g.evaluate("q=>document.querySelector(q).click()",q);g.wait_for_timeout(t)
    g.evaluate("sv.bones=900;sv.xp={cycl:900};sv.own.cycl=1;sv.best.cycl=6;sv.rank.cycl=3;document.querySelector('[data-m=cycl]').click()");g.wait_for_timeout(2500);g.evaluate("window.__nr=0;__tick(.03);window.__nr=1");sh()
    ck('#lvb');sh();ck('#trx');ck('#mythb');sh();ck('#myx');ck('#missb');sh();ck('#msx');ck('#nestb');sh();ck('#nx');ck('#start',1500)
    g.evaluate("G.n.spy=1");
    BOT="""()=>{let n=0;const s=['claw','fire','stomp','charge'];while(G.on&&n++<4000){G.m.hp=G.m.max;const t=near(),i=__inp;if(t){const a=t.x-G.m.x,b=t.z-G.m.z,d=Math.hypot(a,b)||.01;i.x=d>1.6?a/d:0;i.z=d>1.6?b/d:0}i.b=s[n%4];__tick(.05)}__inp.b=null;__inp.x=__inp.z=0;return G.wave}"""
    for w in range(7):
        r=g.evaluate(BOT);g.wait_for_timeout(1600 if w in(0,2,6) else 100)
        if w in(0,2,6):g.evaluate("for(let i=0;i<30;i++)__tick(.05)");g.wait_for_timeout(1500);sh()
        g.evaluate("take(offers()[0]);wave()")
    g.evaluate("G.m.hp=1;for(let i=0;i<400&&G.on;i++)__tick(.05)");g.evaluate("G.on=false;over()");g.wait_for_timeout(500);sh()
    print('save greek:',g.evaluate("(JSON.stringify(sv).match(/[Α-Ωα-ω]+/g)||[]).join()"),'errors',len(E));b.close()
w,h=ims[0].size;o=Image.new('RGB',(5*w,2*h))
for i,m in enumerate(ims[:10]):o.paste(m,(i%5*w,i//5*h))
o.save(sys.argv[1],quality=85)
