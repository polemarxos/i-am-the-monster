import sys
from playwright.sync_api import sync_playwright
J=open('/home/claude/t/node_modules/three/build/three.min.js').read()
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);c=b.new_context(viewport={'width':360,'height':700});g=c.new_page()
    g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    g.route('**/three.min.js',lambda r:r.fulfill(body=J,content_type='text/javascript'));g.route('**/fonts.g*',lambda r:r.abort())
    g.goto(f'file:///home/claude/teras2/{sys.argv[1]}');g.evaluate("window.__stop=1;Object.assign(sv,{wm:7,st:{wm:9},wr:{2:1},wt:Date.now(),wq:Date.now()+9e6,xp:{drak:300},gd:{drak:1},v12:1,v13:1,fx1:1,fm:3,v14:1,sr:{drak:2},ty:{drak:1},cu:{},kb:12,kw:1,kd:{f:7,out:[1],hp:{mino:.4},sd:77,bh:[.4]},ks:{drak:[0,2]},sk:5,cy:1,runs:4,tut:1,bones:77});document.getElementById(\"wmob\").click()")
    a=g.evaluate("JSON.stringify(sv)");g.reload();print('ίδιο μετά το κλείσιμο:',a==g.evaluate("JSON.stringify(sv)"));print(g.evaluate("JSON.stringify(sv)")[:300]);b.close()
