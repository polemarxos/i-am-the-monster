import glob,json
from shot import run
V=[f[6:-3] for f in glob.glob('art/v_*.js')]
def f(g):
    g.evaluate("(()=>{window.__dec=0;const q=BaseAudioContext.prototype.decodeAudioData;BaseAudioContext.prototype.decodeAudioData=function(...a){window.__dec++;return q.call(this,...a)}})()")
    g.click('#start');g.evaluate("window.__nr=1;for(const k of AK)0")
    for i in range(12):g.evaluate("for(let i=0;i<40;i++){G.m.hp=G.m.max;const t=near();if(t){const d=Math.hypot(t.x-G.m.x,t.z-G.m.z);__inp.x=(t.x-G.m.x)/d;__inp.z=(t.z-G.m.z)/d}__inp.b=AK[i%4];if(G.on)__tick(.04)}");g.wait_for_timeout(700)
    print('φωνές που έπαιξαν μέσα στη μάχη',g.evaluate("__dec"),g.evaluate("Object.keys(VO)"))
    r=g.evaluate("""async(L)=>{const T0=performance.now();for(const c of L)if(!VO[c])await new Promise(r=>{const s=document.createElement('script');s.src='art/v_'+c+'.js';s.onload=r;document.head.append(s)});const a=new AudioContext();let n=0,bad=[],d=0;for(const c in VO)for(const k in VO[c]){if(performance.now()-T0>60000)return[n,"χρόνος",bad];const s=atob(VO[c][k]),u=new Uint8Array(s.length);for(let i=0;i<s.length;i++)u[i]=s.charCodeAt(i);try{const b=await Promise.race([a.decodeAudioData(u.buffer),new Promise((_,j)=>setTimeout(()=>j(1),4000))]),x=b.getChannelData(0);let m=0;for(const v of x)m=Math.max(m,Math.abs(v));n++;d+=b.duration;if(m<.15||b.duration>8||b.duration<.35)bad.push([k,m.toFixed(2),b.duration.toFixed(1)])}catch(e){bad.push(k)}}return[n,d.toFixed(0),bad]}""",V);print(r)
run(f)
