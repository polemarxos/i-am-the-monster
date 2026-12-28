// node simg.js N τέρατα LV : μάχη με τον θεό, ρομπότ που αποφεύγει μέτρια
const s0=require('fs').readFileSync('index.html','utf8'),s=[...s0.matchAll(/<script>([\s\S]*?)<\/script>/g)][0][1];
new Function('N','only','LV','SK',s+`
const rnd=()=>{const L=[];let g=0;while(L.length<LV&&g++<900){const i=R()*30|0;if(!L.includes(i)&&canT(L,i))L.push(i)}return L};
function play(mon){sv.tr={[mon]:rnd()};god_(mon);const K=['claw','fire','stomp','charge'];let n=0,seen=new Set;
 while(G.on&&n++<9000){const m=G.m,g=G.gd,foe=live().filter(h=>h.wait<=0).sort((a,b)=>hyp(a.x-m.x,a.z-m.z)-hyp(b.x-m.x,b.z-m.z))[0],mt=G.B.find(b=>b.k=='meat'&&!b.dead);let i={x:0,z:0,b:null},t=g.hnd||(m.hp<m.max*.5&&mt?mt:foe);
  let z=null;for(const q of G.Z)if(hyp(q.x-m.x,q.z-m.z)<q.r+.7&&q.t<.75){q.sn=q.sn===undefined?R()<SK:q.sn;if(q.sn)z=q}
  if(z){let a=m.x-z.x,b=m.z-z.z,d=hyp(a,b)||.01;i.x=a/d;i.z=b/d}else if(t){const a=t.x-m.x,b=t.z-m.z,d=hyp(a,b)||.01,k=(t.rad||0)+1.5;if(!m.act)m.dir=Math.atan2(a,b);if(d>k){i.x=a/d;i.z=b/d}else i.b=K[(n/6|0)%4]}
  if(G.rage>=100&&g.hnd)berserk();if(i.b)attack(i.b);step(1/30,i.x,i.z);G.ev.length=0;if(!isFinite(m.x+m.hp+g.hp))return'NaN'}
 return{w:!!G.win,t:G.t,p:G.gd.hp/G.gd.max,ph:G.gd.ph,e:G.tot}}
for(const o in MON)if(!only.length||only.includes(o)){let W=0,T=0,P=0,E=0;for(let i=0;i<N;i++){const r=play(o);if(r=='NaN'){console.log(o,'NaN');break}W+=r.w;T+=r.t;P+=r.p;E+=r.e}console.log(o,GOF[o],'νίκες',Math.round(W/N*100)+'%','δευτ',(T/N).toFixed(0),'έμεινε',(P/N*100).toFixed(0)+'%','έφαγε',(E/N).toFixed(0))}`)(+process.argv[2],(process.argv[3]||'').split(',').filter(Boolean),+process.argv[4]||0,+process.argv[5]||.75);
