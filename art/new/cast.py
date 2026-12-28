import sys
from playwright.sync_api import sync_playwright
from PIL import Image
J=open('/home/claude/t/node_modules/three/build/three.min.js').read();ims=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_context(viewport={'width':390,'height':780},has_touch=True).new_page();E=[]
    g.on('pageerror',lambda e:(E.append(1),print('ERR',e.stack[:500])))
    g.route('**/three.min.js',lambda r:r.fulfill(body=J,content_type='text/javascript'));g.route('**/fonts.g*',lambda r:r.abort())
    g.goto('file:///home/claude/teras2/'+(sys.argv[3] if len(sys.argv)>3 else 'index.html'));g.evaluate('window.__stop=1;window.__nr=1;window.VLV=5')
    def sh():
        g.evaluate("window.__nr=0;__tick(.02)");g.screenshot(path='/tmp/v.png');ims.append(Image.open('/tmp/v.png').convert('RGB'));g.evaluate('window.__nr=1;window.VLV=5')
    M=sys.argv[1]
    g.evaluate("m=>{sv.own[m]=1;sv.mon=m;sv.best[m]=5;sv.vl=+(window.VLV||1);document.querySelector('[data-m='+m+']').click()}",M);g.wait_for_timeout(2500)
    g.evaluate("__tick(.03)");sh()
    g.evaluate("document.getElementById('vilb').click()");g.wait_for_timeout(3500);g.evaluate("for(let i=0;i<20;i++)__tick(.05)");g.wait_for_timeout(2500);sh()
    BOT="""N=>{let n=0;const s=['claw','fire','stomp','charge'];while(G.on&&n++<N){G.m.hp=G.m.max;const f=live().filter(h=>h.c!='vil'&&h.c!='vig'),B=G.B.filter(b=>b.max&&!b.dead);const D=o=>Math.hypot(o.x-G.m.x,o.z-G.m.z);f.sort((a,b)=>D(a)-D(b));B.sort((a,b)=>D(a)-D(b));const t=f[0]&&D(f[0])<3?f[0]:B[0],i=__inp;if(t){const a=t.x-G.m.x,b=t.z-G.m.z,d=Math.hypot(a,b)||.01,k=(t.rad||0)+1.6;i.x=a/d*(d>k?1:.05);i.z=b/d*(d>k?1:.05);i.b=d>k?null:s[(n/3|0)%4]}__tick(.05)}__inp.b=null;__inp.x=__inp.z=0;__tick(.03);return[G.on,G.win,G.t|0,G.B.filter(b=>b.max&&b.dead).length,G.tot]}"""
    for k in range(4):print(g.evaluate(BOT,220));sh()
    print(g.evaluate(BOT,5000));sh();g.wait_for_timeout(2600);g.evaluate("over();for(let i=0;i<9;i++)__tick(.05)");sh()
    print('errors',len(E));b.close()
w,h=ims[0].size;o=Image.new('RGB',(4*w,2*h))
for i,m in enumerate(ims):o.paste(m,(i%4*w,i//4*h))
o.save(sys.argv[2],quality=85)
