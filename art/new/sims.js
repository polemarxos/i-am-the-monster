// node simv.js N τέρατα επίπεδο_χωριού LV : ποσοστό νικών στο χωριό
const s0=require('fs').readFileSync('index.html','utf8'),s=[...s0.matchAll(/<script>([\s\S]*?)<\/script>/g)][0][1];
new Function('N','only','VL','LV',s+`
const rnd=()=>{const L=[];let g=0;while(L.length<LV&&g++<900){const i=R()*30|0;if(!L.includes(i)&&canT(L,i))L.push(i)}return L};
function play(mon){sv.tr={[mon]:rnd()};story(mon,VL-1);const K=['claw','fire','stomp','charge'];let n=0,why='';
 while(G.on&&n++<9000){const m=G.m,foe=live().filter(h=>h.wait<=0),bl=G.B.filter(b=>HB(b)&&!b.dead);const nf=foe.filter(h=>h.flee).sort((a,b)=>a.z-b.z)[0]||foe.sort((a,b)=>Math.hypot(a.x-m.x,a.z-m.z)-Math.hypot(b.x-m.x,b.z-m.z))[0];
  const nb=bl.sort((a,b)=>Math.hypot(a.x-m.x,a.z-m.z)-Math.hypot(b.x-m.x,b.z-m.z))[0];const t=nf&&Math.hypot(nf.x-m.x,nf.z-m.z)<99?nf:nb;const i={x:0,z:0,b:null};
  if(t){const a=t.x-m.x,b=t.z-m.z,d=Math.hypot(a,b)||.01,k=(t.rad||0)+1.7;m.dir=m.act?m.dir:Math.atan2(a,b);if(d>k){i.x=a/d;i.z=b/d}else{i.x=a/d*.05;i.z=b/d*.05;i.b=K[(n/7|0)%4]}}
  {const f=foe[0];if(G.st_.k=='a'&&i.b&&nf&&nf.hp<nf.max*.45)i.b=G.st_.a;else if(G.st_.k=='a'&&i.b==G.st_.a&&nf&&nf.hp<nf.max*.6&&!isB(nf))i.b=i.b}if(G.rage>=100)berserk();if(i.b)attack(i.b);step(1/30,i.x,i.z);G.ev.length=0;if(!isFinite(m.x+m.hp+G.bones))return 'NaN'}
 const w=!!G.win,t=G.t,B=G.B.filter(b=>HB(b)&&b.dead).length,p=0;bankS();return{w,t,B,p,b:G.bones,e:G.tot}}
for(const o in MON)if(!only.length||only.includes(o)){let W=0,T=0,B=0,P=0,BN=0,E=0;for(let i=0;i<N;i++){const r=play(o);if(r=='NaN'){console.log(o,'NaN');break}W+=r.w;T+=r.t;B+=r.B;P+=r.p;BN+=r.b;E+=r.e}console.log(o,'win',Math.round(W/N*100)+'%','t',(T/N).toFixed(0),'B',(B/N).toFixed(1),'par',(P/N).toFixed(1),'bones',(BN/N).toFixed(0),'ate',(E/N).toFixed(0))}`)(+process.argv[2],(process.argv[3]||'').split(',').filter(Boolean),+process.argv[4]||1,+process.argv[5]||0);
