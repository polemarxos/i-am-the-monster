import sys,json
from playwright.sync_api import sync_playwright
J=open('/home/claude/t/node_modules/three/build/three.min.js').read()
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for sv in ({'bones':50,'own':{'drak':1,'mino':1},'mon':'mino','runs':5,'tut':1,'st':{'wm':9},'rank':{'mino':2}},{'bones':50,'own':{'drak':1},'mon':'drak','runs':5,'tut':1,'st':{'wm':9},'wm':3},{}):
        c=b.new_context(viewport={'width':360,'height':740});g=c.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
        g.route('**/three.min.js',lambda r:r.fulfill(body=J,content_type='text/javascript'));g.route('**/fonts.g*',lambda r:r.abort())
        g.goto('file:///home/claude/teras2/index.html');g.evaluate("s=>localStorage.teras2=JSON.stringify(s)",sv);g.reload();g.evaluate('window.__stop=1')
        print(g.evaluate("[sv.wm,Object.keys(sv.own).join(),JSON.stringify(sv.dc||0),sv.rank]"))
    b.close()
