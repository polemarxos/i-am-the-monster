import sys,io
from flib import *
O=sys.argv[1];LG=sys.argv[2];NAMES=sys.argv[3].split(',');PRE=int(sys.argv[4]) if len(sys.argv)>4 else 0
V=O=='v'
OFF="document.querySelectorAll('.scr').forEach(e=>e.classList.remove('on'));window.__inv=1"
f=Film(LG,(412,732) if V else (960,540),(1 if PRE else 2.6214) if V else (.8 if PRE else 1.33334));f.PRE=PRE
BST='--bb:31%' if V else '--bb:9%;--bw:620px;--bf:26px'
def cls(nh=1,nb=0):f.ev(f"window.__nomark={nh};window.__hm=0;document.body.style.cssText='{BST}';FXX.mon.scale.setScalar(1);document.body.classList.toggle('nh',!!{nh});document.body.classList.toggle('nb',!!{nb});document.body.classList.remove('cine');0")
def cam(p,l):f.ev("window.__c0=performance.now();window.__cam=(c,dt,G,mp)=>{const m=G.m,t=(performance.now()-__c0)/1000,E=(a,b,d,s=0)=>{let u=Math.min(1,Math.max(0,(t-s)/d));u=u*u*(3-2*u);return a+(b-a)*u},H=G.H,q=window.__sh||0;c.position.set("+p+");c.lookAt("+l+")};0")
def c0():f.ev("window.__c0=performance.now();0")
def nocam():f.ev("window.__cam=null;0")
def say(h,id):return f"(()=>{{const c='{id[:-2]}';let t;for(const k in FXX.LN[c])for(const l of FXX.LN[c][k])if(l[0]=='{id}')t=l[1];window.__say=1;FXX.TK.end=0;FXX.TK.q=null;FXX.TK.rest.clear();FXX.say({h},t,0,3,'{id}');window.__say=0}})()"
def mon(m,lv=14,star=0,room=None):
    f.ev(f"window.__q=1;__inp.x=__inp.z=0;__inp.b=null;sv.own['{m}']=1;sv.xp['{m}']=LVX[{lv}];sv.sr={{'{m}':{star}}};sv.mon='{m}';FXX.begin();{OFF};0");f.wait(2.2)
    r=room if room is not None else f.ev(f"HOME['{m}']");f.ev(f"FXX.needP({r},()=>0);0");f.wait(1.5);f.ev(f"G.B=[];G.H=[];G.on=true;G.room={r};FXX.room({r});0");return r
# ένας αόρατος ήρωας μακριά κρατάει τη μάχη ζωντανή
HOLD="(()=>{const h=mkh('arc');G.H.push(h);h.x=0;h.z=-60;h.wait=1e9})()"
def party(L,P,gear={},gear2=None):
    f.ev("([L,P,g])=>{G.H=[];G.wave=1;G.next={list:L,gear:g,ri:-1};const r=G.room;wave();G.room=r;FXX.room(r);G.B=[];G.H.forEach((h,i)=>{h.wait=0;h.coward=false;h.x=P[i][0];h.z=P[i][1];h.raised=0})}",[L,P,gear]);f.wait(1.2)
def out(n):return f'c/{O}_{LG}_{n}.mp4'
def s_eyes():
    cls(1,1);mon('drak',14);f.ev(HOLD);cam("E(.9,.35,3.4),E(2.2,2.75,3.4),m.z-E(8.5,3.9,3.4)" if V else "E(1.6,.5,3.4),E(2,2.6,3.4),m.z-E(8,4.4,3.4)","m.x,E(2.1,2.6,3.4),m.z");f.ev("G.m.x=0;G.m.z=0;G.m.dir=Math.PI;0");f.tick(10);c0();f.start(out('eyes'));f.run(3.5,{2.1:"FXX.sfx('roar',1,1)",.05:"FXX.sfx('drip',.4,1)",1.1:"FXX.sfx('drip',.3,.8)"},each="G.m.dir=Math.PI;G.m.x=0;G.m.z=0");f.end()
def s_door():
    cls(1,0);mon('drak',14,room=0);party(['war','mag','arc','heal'],[(0,-3.2),(-1.35,-3.9),(1.35,-4),(.2,-5)]);f.ev("G.m.z=7.4;G.m.x=0;0")
    cam("E(1.5,.7,3.6),1.75,H[0].z+E(5.2,4.1,3.6)" if V else "E(2,1.1,3.6),1.6,H[0].z+E(5.8,5.1,3.6)","-.05,E(1.45,1.6,3),H[0].z" if V else "-.1,1.5,H[0].z");f.tick(2);f.start(out('door'));f.run(4,{.25:say('G.H[0]','war01')},each="G.m.x=0;G.m.z=9;G.H.forEach((h,i)=>{h.x=[0,-1.35,1.35,.2][i];h.z=Math.min(h.z,1.5-[0,.75,.8,1.8][i]);h.cd=9;h.wind=0;h.hp=h.max})",slow=.7);f.end()
def s_loom():
    cls(1,1);mon('drak',14,room=0);party(['war','mag','arc'],[(0,-1.3),(-1.35,-1.7),(1.35,-1.8)]);f.ev("G.m.z=2.6;0");cam("E(.5,.2,1.6),E(2.6,3,1.6),-5.6" if V else "E(1,.5,1.6),E(2.4,2.7,1.6),-5.6","0,E(2.2,2.9,1.6),2.4");f.tick(2);c0();f.start(out('loom'))
    f.run(2,{.1:"FXX.sfx('roar',1,.9)"},each="G.m.dir=Math.PI;G.m.x=0;G.m.z=2.6;G.H.forEach((h,i)=>{h.x=[0,-1.35,1.35][i];h.z=[-1.3,-1.7,-1.8][i];h.cd=9;h.wind=0})");f.end()
def s_fight():
    cls(0,0);f.ev("document.body.classList.add('nm');0");nocam();mon('drak',14,room=0);party(['war','war','arc','heal','war','mag'],[(-.9,1.2),(1,.8),(-2.2,-1.6),(2.2,-1.7),(.1,-.4),(0,-3)]);f.ev("G.m.z=3;G.m.x=0;G.H.forEach(h=>h.hp*=.6);0");f.ev('__adv(2500)');f.tick(3);f.start(out('fight'));f.ev("window.__n=0;0")
    f.run(4.5,{.2:say('G.H[0]','war58'),2.6:say('(G.H.find(h=>!h.dead&&h.c==\"war\")||live()[0]||G.H[0])','war47')},each="__BOT(__n++);if(__n<14)__inp.b='fire'");f.end()
def s_flee():
    cls(1,0);mon('drak',14,room=0);party(['war','war'],[(0,2),(0,-60)]);f.ev("G.H[1].wait=1e9;G.H[0].flee=true;G.m.z=6;0");cam("E(.9,.5,3),1.7,H[0].z-4.6","0,1.5,H[0].z+1");f.tick(3);f.start(out('flee'))
    f.run(3,{.15:say('G.H[0]','war38')},each="G.H[0].flee=true;G.H[0].sp=2.6;G.m.x=.2;G.m.z=G.H[0].z+4.2;G.m.dir=Math.PI;G.H[0].hp=G.H[0].max");f.end()
def s_shield():
    cls(1,0);mon('drak',14,room=0);party(['arc','war','war','war'],[(0,-.9),(-1.0,.3),(1.0,.3),(0,-2.6)],{'1':'claw','2':'claw','3':'claw'});f.ev("G.m.z=2.7;0");cam("E(-.5,.3,3),E(2.2,1.9,3),E(6.3,5.5,3)" if V else "E(-1,.4,3),E(2.1,1.8,3),E(5.6,4.9,3)","0,1.25,-.4");f.tick(2);f.start(out('shield'))
    f.run(3,{.2:"attack('claw')",.6:"attack('claw')",1.0:say('G.H[0]','arc29')},each="window.__hm=1;G.m.x=0;G.m.z=2.7;G.m.dir=Math.PI;G.H.forEach((h,i)=>{h.x=[0,-1,1,0][i];h.z=[-.9,.3,.3,-2.6][i];h.hp=h.max;h.cd=9;h.wind=0;h.stun=0})");f.end()
MM=['medu','cerb','krak','baba','hydra','mino','fenr','oni']
def s_mons():
    cls(1,1)
    for i,m in enumerate(MM):
        r=mon(m,14,room=0 if m in('medu','hydra','mino','oni') else None);f.ev(HOLD);f.ev("G.m.x=0;G.m.z=0;G.m.dir=0;0");d=(8.6 if m in('krak','hydra','baba','oni') else 7.4) if V else 7.2;sx=1 if i%2 else -1
        cam(f"{sx}*E(1.6,.7,.6),1.35,E({d+.9},{d},.6)","0,1.95,0");
        for _ in range(8):f.ev("G.m.dir=0;0");f.tick(1)
        c0();f.start(out(f'm{i}'));f.run(.5 if i<7 else 1,{0:"FXX.sfx('roar',.75,1)"} if i in(0,3,7) else {0:"FXX.sfx('crack',.5,.7)"},each="G.m.dir=0;G.m.x=0;G.m.z=0");f.end()
def s_burn():
    cls(1,1);nocam();mon('drak',19,0,0);f.ev(f"FXX.needP(VR,()=>0);village('drak',3);{OFF};0");f.wait(3);f.ev("window.__n=0;0")
    for i in range(420 if V else 330):f.ev("G.m.hp=G.m.max;__BOT(__n++);0");f.tick(1)
    cam("m.x*.75+E(-1,1,3.4),E(11,9.5,3.4),m.z+E(13.5,12.5,3.4)" if V else "m.x*.6+E(-1.6,1.6,3.4),E(10,8.4,3.4),m.z+E(9.5,8.6,3.4)","m.x*.75,1.2,m.z-1");f.start(out('burn'));f.run(3,each="__BOT(__n++)");f.end()
def s_god():
    cls(1,1);f.ev(f"window.__q=1;sv.mon='drak';sv.xp.drak=LVX[16];sv.sr={{}};FXX.beginG();{OFF};0");f.wait(5);cam("E(-1,1,4),E(9.6,8.4,4),E(16.5,14.5,4)" if V else "E(-1.4,1.4,4),E(7,6,4),E(13.5,12,4)","m.x*.25,2.5,-4")
    f.ev("window.__n=0;0")
    for i in range(400):
        f.ev("G.m.hp=G.m.max;__BOT(__n++);0");f.tick(1)
        if f.ev("!!(G.gd.hnd&&G.gd.ph==0&&Math.hypot(G.gd.hnd.x-G.m.x,G.gd.hnd.z-G.m.z)<3.4)"):break
    print('hand',i);f.ev("G.gd.hp=G.gd.max*.79;0");c0();f.start(out('god'));f.run(3.5,{.45:"G.gd.hp=G.gd.max*.751;__inp.b='claw'"},each="__BOT(__n++)");f.end()
def s_inf():
    cls(1,1);mon('drak',19,5,0);f.ev("__star(5);"+HOLD);cam("E(-1.8,1.2,2.6),E(1.2,2.2,2.6),E(8.6,6.4,2.6)","0,E(1.9,2.3,2.6),0")
    f.ev("G.m.x=0;G.m.z=0;G.m.dir=0;0")
    for _ in range(12):f.ev("G.m.dir=0;0");f.tick(1)
    c0();f.start(out('inf'));f.run(2.5,{.2:"FXX.sfx('roar',1,.85)"},each="G.m.dir=0;G.m.x=0;G.m.z=0");f.end()
def s_xar():
    cls(1,0);f.ev(f"window.__q=1;FXX.needH('xar');FXX.needV('xar');0");f.wait(3);mon('drak',19,0,1);f.ev("__star(0);G.H=[];(()=>{const h=mkh('xar');h.x=0;h.z=-2.2;h.wait=0;G.H.push(h)})();G.m.z=6.8;G.m.x=0;0");cam("E(1.4,.5,4),E(1.4,2,4),E(6.4,4.2,4)","0,E(1.9,2.35,4),-2.2");f.tick(3);f.start(out('xar'))
    f.run(4.5,{.4:say('G.H[0]','xar02')},each="G.H[0].x=0;G.H[0].z=-2.2;G.H[0].cd=9;G.H[0].wind=0;G.m.x=0;G.m.z=9;G.m.hid=1");f.end()
def s_city():
    cls(1,1);f.ev("window.__q=1;window.__cam=null;for(const k in GOF){sv.own[k]=1;sv.xp[k]=LVX[19]}sv.sr={};sv.wm=28;sv.wr={};sv.wq=Date.now()+9e6;sv.mon='drak';__menu();0");f.wait(1)
    f.ev("document.getElementById('wmob').click();document.querySelector('.wmn[data-i=\"26\"]').click();document.getElementById('wmg').click();0");f.wait(5)
    f.ev("(()=>{const v=G.vil;v.ci=2;city_(2);G.vil.ci=2})();0");f.tick(4);f.ev("for(const b of G.B)b.dead=true;G.on=false;G.win=true;G.ev.push({k:'vwin'});0");
    for i in range(140):
        f.tick(1)
        if f.ev("!!G.cine"):break
    f.wait(.5);f.ev("document.body.classList.remove('cine');document.body.classList.add('nh','nb');document.getElementById('cine').style.display='none';0");print('cine',i,f.ev("G.cine&&G.cine.t"));f.start(out('city'));f.run(3.5);f.end()
def s_map():
    cls(1,1);f.ev("document.body.classList.add('fm');window.__cam=null;window.__inv=0;sv.wm=14;sv.wr={};sv.wt=Date.now();sv.wq=Date.now()+9e6;__menu();document.getElementById('wmob').click();0");f.wait(2.5);f.ev("window.__c0=performance.now();window.__sc=(document.getElementById('wms').scrollHeight-document.getElementById('wms').clientHeight);0");f.start(out('map'));f.run(2.5,each="(()=>{const u=Math.min(1,(performance.now()-__c0)/2500),e=u*u*(3-2*u);document.getElementById('wms').scrollTop=__sc*(.92-.54*e)})()");f.end();f.ev("window.__inv=1;document.body.classList.remove('fm');0")
for n in NAMES:
    t=time.time()
    try:globals()['s_'+n]()
    except Exception as e:
        print('FAIL',n,str(e)[:300]);
        if not PRE:raise
    print(n,f.n,round(time.time()-t),flush=True)
f.close()
if PRE:
    from PIL import Image,ImageDraw
    L=[(a,b,Image.open(io.BytesIO(c)).convert('RGB')) for a,b,c in f.sheet];w,h=L[0][2].size;C=9 if V else 5;R=-(-len(L)//C);o=Image.new('RGB',(C*w,R*h));D=ImageDraw.Draw(o)
    for i,(a,b,m) in enumerate(L):o.paste(m,(i%C*w,i//C*h));D.text((i%C*w+6,i//C*h+4),f"{a[2:-4]} {b:.1f}",fill=(255,255,0),font_size=26)
    k=2500/o.width;o.resize((2500,int(o.height*k))).save(f'pre_{O}.jpg',quality=86)
