import sys
from playwright.sync_api import sync_playwright
from PIL import Image
J=open('/home/claude/t/node_modules/three/build/three.min.js').read()
def run(fn,vp=(412,870),sc=2,html='index.html'):
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files']);c=b.new_context(viewport={'width':vp[0],'height':vp[1]},device_scale_factor=sc,has_touch=True);g=c.new_page()
        g.on('pageerror',lambda e:print('ERR',(e.stack or str(e))[:900]));g.on('console',lambda m:m.type in('error','warning')and'fonts'not in m.text and'ERR_'not in m.text and print('C',m.text[:500]))
        g.route('**/three.min.js',lambda r:r.fulfill(body=J,content_type='text/javascript'));g.route('**/fonts.g*',lambda r:r.abort());g.add_init_script('window.__stop=1');g.goto('file:///home/claude/teras2/'+html);g.wait_for_timeout(2500);fn(g);b.close()
SET="""([mon,wv,list,gear,pos,room])=>{sv.own={drak:1,mino:1,medu:1,cycl:1};sv.mon=mon;fresh(mon,0);__setMon(mon);G.wave=wv;G.next={list,gear:gear||{}};wave();document.getElementById('msg').style.display='none';G.H.forEach((h,i)=>{h.wait=0;h.coward=false;if(pos[i]){h.x=pos[i][0];h.z=pos[i][1]}})}"""
if __name__=='__main__':
    ims=[]
    def f(g):
        def sh(n):g.wait_for_timeout(200);g.screenshot(path=f'o_{n}.png');ims.append(Image.open(f'o_{n}.png').convert('RGB'))
        g.evaluate("for(let i=0;i<4;i++)__tick(.03)");sh('menu')
        g.evaluate("document.querySelectorAll('.scr').forEach(e=>e.classList.remove('on'))")
        for k,(mon,wv,L,ge,pos,at) in enumerate((('drak',1,['war','war','arc','mag','heal','scr'],{0:'fire',1:'claw'},[(-1.6,.6),(1.5,.4),(-2.6,-2),(2.4,-2.2),(.6,-3),(-.8,-3.6)],'claw'),('mino',2,['kni','war','arc'],{1:'stomp'},[(1.6,-.6),(-1.8,.6),(-2.4,-2)],'stomp'),('medu',4,['doc','war','war','mag'],{1:'charge'},[(0,-1.2),(-2,.6),(2,.8),(2.6,-2)],'fire'),('cycl',7,['boss','war','arc'],{},[(1.6,-.8),(-1.6,.8),(-2.4,-2)],'fire'))):
            g.evaluate(SET,[mon,wv,L,{str(a):b for a,b in ge.items()},pos,0]);g.wait_for_timeout(900);g.evaluate("for(let i=0;i<10;i++){G.m.hp=G.m.max;__tick(.03)}");sh(mon);g.evaluate(f"attack('{at}');for(let i=0;i<13;i++){{G.m.hp=G.m.max;__tick(.03)}}");sh(mon+'2')
    run(f);w,h=ims[0].size;n=len(ims);o=Image.new('RGB',(5*w//2,2*h//2))
    for i,m in enumerate(ims):o.paste(m.resize((w//2,h//2),Image.LANCZOS),(i%5*w//2,i//5*h//2))
    o.save('o.png');print(o.size)
