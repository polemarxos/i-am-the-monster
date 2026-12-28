// node simv.js N τέρατα επίπεδο_χωριού LV : ποσοστό νικών στο χωριό
const s0=require('fs').readFileSync('index.html','utf8'),s=[...s0.matchAll(/<script>([\s\S]*?)<\/script>/g)][0][1];
new Function("process",'N','only','VL0','LV',s+`let VL;
const rnd=()=>{const L=[];let g=0;while(L.length<LV&&g++<900){const i=R()*30|0;if(!L.includes(i)&&canT(L,i))L.push(i)}return L};
function play(mon){sv.tr={[mon]:rnd()};sv.xp={[mon]:LVX[Math.max(0,LV-1)]};map_(VL,mon);if(G.st_&&'xp'.includes(G.st_.k))G.st_.k='k';const K=['claw','fire','stomp','charge'];let n=0,why='';
 while(G.on&&n++<9000){const m=G.m,foe=live().filter(h=>!isV(h)&&!h.flee&&h.z>-7),bl=G.B.filter(b=>HB(b)&&!b.dead);const nf=G.st_&&live().filter(h=>h.flee&&h.wait<=0).sort((a,b)=>a.z-b.z)[0]||foe.sort((a,b)=>Math.hypot(a.x-m.x,a.z-m.z)-Math.hypot(b.x-m.x,b.z-m.z))[0];
  const nb=bl.sort((a,b)=>Math.hypot(a.x-m.x,a.z-m.z)-Math.hypot(b.x-m.x,b.z-m.z))[0];const t=nf&&Math.hypot(nf.x-m.x,nf.z-m.z)<4?nf:nb||nf;const i={x:0,z:0,b:null};
  if(t){const a=t.x-m.x,b=t.z-m.z,d=Math.hypot(a,b)||.01,k=(t.rad||0)+1.7;m.dir=m.act?m.dir:Math.atan2(a,b);if(d>k){i.x=a/d;i.z=b/d}else{i.x=a/d*.05;i.z=b/d*.05;i.b=K[(n/7|0)%4]}}
  if(G.rage>=100)berserk();if(i.b)attack(i.b);step(1/30,i.x,i.z);G.ev.length=0;if(!isFinite(m.x+m.hp+G.bones))return 'NaN'}
 const w=!!G.win,t=G.t,B=G.B.filter(b=>HB(b)&&b.dead).length,p=G.esc;bankM();return{w,t,B,p,b:G.bones,e:G.tot}}
const o1=only.length?only:Object.keys(MON);const rate=(nd)=>{VL=nd;LV=wmLv(nd);let W=0,T=0,c=0,F={};for(const o of o1)for(let i=0;i<N;i++){const r=play(o);if(r=='NaN')throw o;W+=r.w;T+=r.t;c++;}return[W/c,T/c]};
const lo0=+VL0;for(const nd of process.argv[5].split(",").map(Number)){let a=-4,b=5,m,r;const tg=[96,92,88,86,83,81,78,76,74,72,70,68,65,63,61,59,57,55,54,53,52,51,50,49,48,47,43][nd]/100;for(let i=0;i<6;i++){m=(a+b)/2;XK[nd]=m;r=rate(nd);if(r[0]>tg)a=m;else b=m}XK[nd]=(a+b)/2;r=rate(nd);console.log(nd,XK[nd].toFixed(2),'win',Math.round(r[0]*100),'tg',Math.round(tg*100),'t',Math.round(r[1]))}`)(process,+process.argv[2],(process.argv[3]||'').split(',').filter(Boolean),+process.argv[4],0);