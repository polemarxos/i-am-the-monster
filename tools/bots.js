const fs=require('fs'),s0=fs.readFileSync(process.argv[3]||'web/index.html','utf8'),s=[...s0.matchAll(/<script>([\s\S]*?)<\/script>/g)][0][1],N=+process.argv[2]||30;
new Function('N',s+`
function play(mon,rank,set,smart,skill){fresh(mon,rank);wave();const D=1/30;let react=0,ix=0,iz=0;
 while(!G.dead&&!G.win&&G.t<1500){if(!G.on){take(offers()[0]);G.ev=[];wave();continue}
  G.ev.length=0;react-=D;if(react<=0){react=skill.r*(.7+R()*.6);const m=G.m,L=live().filter(h=>h.wait<=0);ix=iz=0;
   if(L.length){const fl=L.filter(h=>h.flee);let t=near();if(fl.length)t=fl.sort((a,b)=>a.z-b.z)[0];const bb=L.find(h=>h.c=='doc');if(bb&&smart)t=bb;
    const dx=t.x-m.x,dz=t.z-m.z,d=hyp(dx,dz)||1;if(d>1.8){ix=dx/d;iz=dz/d}
    if(R()<skill.dodge){for(const q of G.Q)if(q.k=='spell'&&hyp(q.x-m.x,q.z-m.z)<q.r+.6){const a=m.x-q.x,b=m.z-q.z,l=hyp(a,b)||1;ix=l<.1?1:a/l;iz=b/l}
     for(const h of L)if(h.wind>0&&(h.c=='war'||isB(h))&&hyp(h.x-m.x,h.z-m.z)<(h.mode=='dash'?9:3)){const a=m.x-h.x,b=m.z-h.z,l=hyp(a,b)||1;ix=a/l;iz=b/l;if(h.mode=='dash'){[ix,iz]=[iz,-ix]}}
     if(!ROOMS[G.room].web)for(const p of ROOMS[G.room].pit){const a=m.x-p[0],b=m.z-p[1],l=hyp(a,b)||1;if(l<p[2]+.5){ix=a/l+b/l*.4;iz=b/l-a/l*.4}}}
    const ok=set.filter(a=>m.cd[a]<=0&&d<A[a].rng);
    if(ok.length){let a=ok[R()*ok.length|0];if(smart){const sc=x=>t.gear==x?-5:t.gear&&GEAR[t.gear].weak==x?5:A[x].d/30;ok.sort((p,q)=>sc(q)-sc(p));a=ok[0];if(sc(a)<-1&&d>3)a=null}if(a)attack(a)}}}
  step(D,ix,iz)}return bank()}
const mid={r:.3,dodge:.45},good={r:.15,dodge:.8},clr=()=>{sv={bones:0,nest:{},own:{},rank:{},best:{},mem:{},mon:'drak',sel:{},runs:0}};
function row(l,mon,rank,set,sm,sk,nest,mem){let w=0,win=0,t=0,b=0;for(let i=0;i<N;i++){clr();sv.nest=nest||{};if(mem)sv.mem[mon]=mem;b+=play(mon,rank,set,sm,sk);w+=G.wave;win+=G.win;t+=G.t}console.log(l.padEnd(26),'waves',(w/N).toFixed(1),'win%',Math.round(win/N*100),'sec',Math.round(t/N),'bones',Math.round(b/N))}
const full={};for(const k in NEST)full[k]=NEST[k][2];const half={};for(const k in NEST)half[k]=Math.floor(NEST[k][2]/2);
for(const o in MON){row(o+' onlyClaw',o,0,['claw'],0,mid);row(o+' mash mid',o,0,AK,0,mid);row(o+' smart mid',o,0,AK,1,mid);row(o+' smart good',o,0,AK,1,good)}
row('drak smart mid half',"drak",0,AK,1,mid,half);
for(const r of[0,3,6,10])for(const o of r==10?Object.keys(MON):['drak'])row(o+' full nest r'+r+' good',o,r,AK,1,good,full);
let tot=0;for(const k in NEST)for(let i=1;i<=NEST[k][2];i++)tot+=NEST[k][3]*i;console.log('nest total',tot);
// συνεχόμενα παιχνίδια: πότε έρχεται η πρώτη νίκη, πότε γεμίζει η φωλιά
let fw=[],ff=[],r20=[];for(let i=0;i<8;i++){clr();let a=0,f=0;for(let g=1;g<=40;g++){play('drak',sv.rank.drak||0,AK,1,mid);if(G.win&&!a)a=g;for(;;){const k=Object.keys(NEST).filter(k=>price(k)&&price(k)<=sv.bones).sort((p,q)=>price(p)-price(q))[0];if(!k)break;sv.bones-=price(k);sv.nest[k]=(sv.nest[k]||0)+1}if(!f&&Object.keys(NEST).every(k=>!price(k)))f=g}fw.push(a);ff.push(f);r20.push(sv.rank.drak||0)}console.log('first win at run',fw.join(),'| nest full at run',ff.join(),'| rank after 40',r20.join())`)(N);
