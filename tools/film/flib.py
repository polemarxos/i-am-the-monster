import sys,os,subprocess,json,base64,time
from playwright.sync_api import sync_playwright
J=open('/home/claude/t/node_modules/three/build/three.min.js').read()
T2='/home/claude/teras2/'
# εικονικός χρόνος και ήχος που γράφεται εκτός πραγματικού χρόνου
INIT=r"""(()=>{window.__stop=1;let vt=0,id=1;const Q=new Map,rst=window.setTimeout.bind(window);window.__rst=rst;const D0=Date.now();
performance.now=()=>vt;Date.now=()=>D0+vt;
window.setTimeout=(f,ms=0,...a)=>{const i=id++;Q.set(i,{f:()=>typeof f=='function'?f(...a):eval(f),t:vt+Math.max(0,ms||0)});return i};window.clearTimeout=i=>Q.delete(i);
window.setInterval=(f,ms)=>{const i=id++;const g=()=>{Q.set(i,{f:()=>{g();f()},t:vt+ms})};g();return i};window.clearInterval=i=>Q.delete(i);
const RA=new Map;window.requestAnimationFrame=f=>{const i=id++;RA.set(i,f);return i};window.cancelAnimationFrame=i=>RA.delete(i);
window.__adv=ms=>{const e=vt+ms;for(let g=0;g<5000;g++){let b=null,bi;for(const[i,q]of Q)if(q.t<=e&&(!b||q.t<b.t)){b=q;bi=i}if(!b)break;Q.delete(bi);vt=Math.max(vt,b.t);try{b.f()}catch(x){console.error('T',x.stack)}}vt=e;const L=[...RA];RA.clear();for(const[,f]of L)try{f(vt)}catch(x){console.error('R',x.stack)}
 for(const a of document.getAnimations()){if(a.__s===undefined){a.__s=vt;a.pause()}const t=vt-a.__s,k=a.effect.getComputedTiming();if(t>=k.endTime&&k.endTime!==Infinity)a.finish();else a.currentTime=t}};
window.__vt=()=>vt;let OC=null,base=0;const RE=window.OfflineAudioContext;
window.__rec=(sec)=>{base=vt;OC.t0=vt};
window.AudioContext=window.webkitAudioContext=function(){const o=new RE(2,44100*240,44100);OC=o;o.t0=0;window.__oc=o;return new Proxy(o,{get(t,k){if(k=='currentTime')return vt/1000;if(k=='state')return'running';if(k=='resume')return()=>Promise.resolve();if(k=='createBufferSource')return()=>{const s=t.createBufferSource(),st=s.start.bind(s),sp=s.stop.bind(s);let en=0;const done=()=>{if(en)return;en=1;const f=s.__e;f&&f()};Object.defineProperty(s,'onended',{set(f){s.__e=f},get(){return s.__e}});
 s.start=(w,...a)=>{w=Math.max(w===undefined?0:w,vt/1000);st(w,...a);if(s.buffer&&!s.loop)setTimeout(done,(w-vt/1000)*1000+s.buffer.duration/s.playbackRate.value*1000)};s.stop=w=>{w=w===undefined?vt/1000:w;sp(w);setTimeout(done,Math.max(0,w*1000-vt))};return s};if(k=='createOscillator')return()=>{const o=t.createOscillator(),st=o.start.bind(o);o.start=w=>st(Math.max(w===undefined?0:w,vt/1000));return o};const v=t[k];return typeof v=='function'?v.bind(t):v}})};
let OU=null;window.__wav=async(a,b)=>{const u=OU=OU||await OC.startRendering(),i0=Math.round(a*44100),n=Math.round((b-a)*44100),L=u.getChannelData(0),R=u.getChannelData(1),o=new Float32Array(n*2);for(let i=0;i<n;i++){o[i*2]=L[i0+i]||0;o[i*2+1]=R[i0+i]||0}const y=new Uint8Array(o.buffer);let s='';for(let i=0;i<y.length;i+=32768)s+=String.fromCharCode.apply(null,y.subarray(i,i+32768));return btoa(s)};
let sd=7;window.__seed=n=>sd=n;Math.random=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};
})()"""
def page(lang):
    s=open(T2+('index' if lang=='el' else 'en')+'.html').read()
    a='function eye(dt,menu){';assert a in s
    s=s.replace(a,a+'if(window.__cam&&!menu){cam.setViewOffset(VW,fit.h,0,window.__vy||0,VW,VH);cam.updateProjectionMatrix();window.__cam(cam,dt,G,mp);if(window.__hm)mon.visible=false;camP.copy(cam.position);return}')
    b='window.__inf=()=>ren.info.render;';assert b in s
    s=s.replace(b,b+"window.FXX={LN,S,cam,ren,msg,talk,say,sfx,speak,bub,show,clean,setMon,bts,needH,needP,needV,need,room,splat,initS,loadR,begin,beginG,draw,cutV,snd,mon,sun,hemi,TK,go(){ac=ac||new AudioContext();initS();loadR(sv.mon)},rac(){return ac},vb(){return VB},over(){over()}};")
    a='function say(o,t,me,pr,id,x){';assert a in s;s=s.replace(a,a+'if(window.__q&&!window.__say)return;')
    a="p.hb.position.y=3.05;";assert a in s;s=s.replace(a,a+"if(window.__nomark){p.hb.scale.setScalar(.001);p.ring.material.colorWrite=false}")
    a='p.sk.visible=wo;';assert a in s;s=s.replace(a,'p.sk.visible=wo&&!window.__nomark;')
    p=T2+f'_film_{lang}.html';open(p,'w').write(s);return p
CSS="body.nm #msg{display:none!important}body.fm #wmap *{visibility:hidden}body.fm #wms,body.fm #wms *{visibility:visible}body.fm #wms{position:fixed!important;inset:0!important;z-index:9}body.fm #wmi{max-width:none!important}body.fm .wmr{font-size:var(--mr,40px)!important}body.nh #hud,body.nh #btns,body.nh #stick,body.nh #top,body.nh #boss,body.nh #wv,body.nh #tag,body.nh #msg,body.nh #toast,body.nh #life{display:none!important}body.nb #say{display:none!important}body.nh .bub{left:50%!important;top:auto!important;bottom:var(--bb,17%);transform:translateX(-50%)!important;font-size:var(--bf,25px);font-weight:600;padding:9px 18px;max-width:var(--bw,330px);border-radius:16px;line-height:1.15;text-align:center;box-shadow:0 6px 24px #000a}#updm,#upd{display:none!important}"
class Film:
    def __init__(s,lang='el',vp=(412,732),dpr=2.6214,out=None):
        s.pw=sync_playwright().start();s.b=s.pw.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files'])
        c=s.b.new_context(viewport={'width':vp[0],'height':vp[1]},device_scale_factor=dpr,has_touch=True);g=s.g=c.new_page()
        g.on('pageerror',lambda e:print('ERR',(e.stack or str(e))[:600]));g.on('console',lambda m:m.type=='error' and 'ERR_' not in m.text and print('C',m.text[:400]))
        g.route('**/three.min.js',lambda r:r.fulfill(body=J,content_type='text/javascript'));g.route('**/fonts.g*',lambda r:r.abort());g.add_init_script(INIT)
        g.goto('file://'+page(lang));g.add_style_tag(content=CSS);s.wait(2.5);g.evaluate("window.__nr=1;window.__BOT=n=>{const K=['claw','stomp','fire','charge'],m=G.m,i=__inp,bl=G.B.filter(b=>HB(b)&&!b.dead).sort((a,b)=>Math.hypot(a.x-m.x,a.z-m.z)-Math.hypot(b.x-m.x,b.z-m.z))[0],t=G.gd&&G.gd.hnd||bl||near();i.x=i.z=0;i.b=null;if(t){const a=t.x-m.x,b=t.z-m.z,d=Math.hypot(a,b)||.01;if(d>(t.rad||0)+1.4){i.x=a/d;i.z=b/d}else{i.x=a/d*.05;i.z=b/d*.05;i.b=K[(n/7|0)%4]}}};sv.tut=1;sv.runs=9;sv.gore=1;sv.v12=sv.v13=sv.v14=1;sv.xp=sv.xp||{};sv.sr=sv.sr||{};sv.tr=sv.tr||{};FXX.go();document.body.append(document.getElementById('say'))");s.wait(1)
        s.w,s.h=round(vp[0]*dpr)//2*2,round(vp[1]*dpr)//2*2;s.ff=None;s.n=0
    def ev(s,js,a=None):return s.g.evaluate(js,a)
    def wait(s,t):
        # φόρτωμα: ο πραγματικός χρόνος περνάει, ο εικονικός κι αυτός
        e=time.time()+t
        while time.time()<e:s.g.evaluate("__adv(60)");s.g.wait_for_timeout(50)
    def tick(s,n=1,dt=1/30):s.g.evaluate("([n,d])=>{window.__nr=1;for(let i=0;i<n;i++){__adv(d*1000);G.m&&window.__inv&&(G.m.hp=G.m.max);__tick(d)}}",[n,dt])
    def shot(s,p):s.g.evaluate("window.__nr=0;__tick(1/60);window.__nr=1");s.g.screenshot(path=p,type='jpeg',quality=92)
    PRE=0;AO=int(os.environ.get('AO','0'))
    def start(s,path):
        if s.PRE:
            s.sheet=s.__dict__.get('sheet',[]);s.n=0;s.nm=path;return
        s.path=path;s.tmp=path[:-4]+'.tmp.mp4';s.n=0;s.t0=s.g.evaluate("__vt()/1000")
        if s.AO:return
        s.ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-vf',f'scale={s.w}:{s.h}:out_range=tv,format=yuv420p','-c:v','libx264','-crf','16','-preset','veryfast',s.tmp],stdin=subprocess.PIPE)
    def frame(s,js=None,slow=1):
        if js:s.g.evaluate(js)
        s.g.evaluate("([k,r])=>{window.__nr=r?0:1;__adv(1000/30);window.__inv&&(G.m.hp=G.m.max);__tick(k/30);window.__nr=1}",[slow,not s.AO and(not s.PRE or s.n%s.PRE==0)])
        if s.AO:pass
        elif not s.PRE:s.ff.stdin.write(s.g.screenshot(type='jpeg',quality=92))
        elif s.n%s.PRE==0:s.sheet.append((s.nm,s.n/30,s.g.screenshot(type='jpeg',quality=85)))
        s.n+=1
    def run(s,sec,on={},each=None,slow=1):
        k={round(a*30):b for a,b in on.items()}
        for i in range(round(sec*30)):s.frame(";".join(x for x in(k.get(i),each) if x) or None,slow)
    def end(s):
        if s.PRE:return
        if not s.AO:s.ff.stdin.close();r=s.ff.wait();assert r==0
        s.__dict__.setdefault('clips',[]).append((s.t0,s.n,s.path,s.tmp))
    def close(s):
        for t0,n,p,tmp in s.__dict__.get('clips',[]):
            b=base64.b64decode(s.g.evaluate("([a,b])=>__wav(a,b)",[t0,t0+n/30]));subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar','44100','-ac','2','-i','-','-c:a','pcm_s16le',p[:-4]+'.wav'],input=b,check=True);s.AO or os.rename(tmp,p)
        s.b.close();s.pw.stop()
