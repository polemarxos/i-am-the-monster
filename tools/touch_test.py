import sys
from playwright.sync_api import sync_playwright
J=open('web/three.min.js').read()
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for m in ('drak','mino','medu','cycl','kali','harp','chup','cerb','nemea','yeti','golem','kram','talos','joro','oni','fenr','hydra','nian','mant','skyl','ammit','baba','groot','krak'):
        c=b.new_context(viewport={'width':392,'height':800},has_touch=True,is_mobile=True);g=c.new_page();g.on('pageerror',lambda e:print('ERR',e.stack[:300]))
        g.route('**/three.min.js',lambda r:r.fulfill(body=J,content_type='text/javascript'));g.route('**/fonts.g*',lambda r:r.abort())
        g.add_init_script("window.__stop=1;localStorage.teras2=JSON.stringify({own:new Proxy({},{}),tut:1,bones:0,mon:'"+m+"'}).replace('\"own\":{}','\"own\":{\"drak\":1,\""+m+"\":1}')");g.goto('file://'+sys.argv[1]);s=c.new_cdp_session(g)
        T=lambda t,pts:s.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[{'x':x,'y':y,'id':i} for i,x,y in pts]})
        g.tap('#monb');g.tap(f'[data-m={m}]');g.tap('#start');g.tap('[data-d="0"]');g.evaluate('__tick(.03)');out=[]
        for held in (0,1):
            for a in ('claw','fire','stomp','charge'):
                g.evaluate("G.m.act=null;for(const a of AK)G.m.cd[a]=0;G.m.stun=0;G.m.hp=G.m.max;__inp.q=null;__inp.qt=0")
                q=g.locator('#b_'+a).bounding_box();x,y=q['x']+q['width']/2,q['y']+q['height']/2
                if held:T('touchStart',[(1,80,600)]);T('touchMove',[(1,110,600)])
                T('touchStart',([(1,110,600)] if held else [])+[(2,x,y)]);r=g.evaluate("(__tick(.03),[G.m.act&&G.m.act.a,__inp.x>.3])");T('touchEnd',[(2,x,y)])
                out.append((r[0]==a) and (bool(r[1])==bool(held)));
                rel=g.evaluate("__inp.b");out.append(rel is None)
                if held:T('touchEnd',[(1,110,600)])
        g.evaluate("G.rage=100;G.m.act=null");q=g.locator('#b_rage').bounding_box();T('touchStart',[(3,q['x']+20,q['y']+30)]);out.append(g.evaluate('G.m.rg>5&&!!G.m.sup'));T('touchEnd',[(3,q['x']+20,q['y']+30)])
        print(m,all(out),out if not all(out) else '');c.close()
    b.close()
