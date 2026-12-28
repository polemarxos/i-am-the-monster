// παίκτης σαν άνθρωπος: node hb.js N τέρατα κόμβοι|dN mode[rate|cal] ; env LVP (+επίπεδα), RT, DG_
const s0=require('fs').readFileSync('index.html','utf8'),s=[...s0.matchAll(/<script>([\s\S]*?)<\/script>/g)][0][1];
new Function('process','N','only','nodes','mode',s+`
const RT=+process.env.RT||.2,DO=+process.env.DO||.85,LP=process.env.LVP===undefined?3:+process.env.LVP,NK=Object.keys(NEST);
const rnd=n=>{const L=[];let g=0;while(L.length<n&&g++<900){const i=R()*30|0;if(!L.includes(i)&&canT(L,i))L.push(i)}return L};
function setup(mon,nd){if(nd[0]=='g'||nd[0]=='T'){const T=nd[0]=='T',lv=+process.env.LV||(T?19:12);sv.tr={[mon]:rnd(lv)};sv.xp={[mon]:LVX[lv-1]};sv.nest={};for(const k of NK)sv.nest[k]=k=='rev'?1:T?9:5;sv.sr={[mon]:+process.env.SR||0};sv.wm=20;god_(mon,T?'typh':undefined);if(T){G.ty=1;G.xk=8+FMK*.5*(sv.fm=+process.env.FM||0)}return}const d=typeof nd=='string',v=d?+nd.slice(1):nd,rec=d?dgLv(v):wmLv(v),lv=Math.min(20,rec+LP),nl=Math.min(10,Math.round((d?v*3+2:v)*.33)+1);sv.tr={[mon]:rnd(lv)};sv.xp={[mon]:LVX[lv-1]};sv.nest={};for(const k of NK)sv.nest[k]=k=='rev'?(nl>3?1:0):nl;sv.fm=+process.env.FM||0;if(d){fresh(mon,+process.env.RK||0);G.dg=v;G.xk=DK[v]+FMK*fm_();wave()}else map_(v,mon)}
function play(mon,nd){setup(mon,nd);const D=1/30,hb={n:0};let react=0,ix=0,iz=0,n=0;
 while(!G.dead&&!G.win&&n++<24000){if(!G.on){if(typeof nd=='string'&&nd[0]=='d'){take(offers()[0]);G.ev=[];wave();continue}break}
  G.ev.length=0;react-=D;const m=G.m;if(G.rage>=100&&live().filter(h=>h.wait<=0).length>1&&!(m.act))berserk();
  if(react<=0){react=RT*(.6+R()*.8);ix=iz=0;const L=live().filter(h=>h.wait<=0&&!h.grab),F=L.filter(h=>!isV(h)),bl=G.B.filter(b=>HB(b)&&!b.dead);
   let t=null,hz=(a)=>hyp(a.x-m.x,a.z-m.z);if(G.gd&&G.gd.hnd&&(hz(G.gd.hnd)<14))F.length=0;const fl=F.filter(h=>h.flee).sort((a,b)=>a.z-b.z)[0],wk=L.find(h=>weakOne(h)&&hz(h)<4&&G.exc<=0),cl=F.slice().sort((a,b)=>hz(a)-hz(b))[0];
   const meat=m.hp<m.max*.45&&G.B.filter(b=>b.k=='meat'&&!b.dead).sort((a,b)=>hz(a)-hz(b))[0];
   t=wk||(!G.vil&&fl)||meat||(cl&&(hz(cl)<3.6||!bl.length)?cl:null)||(G.vil&&(G.B.find(b=>b.k=='bel'&&!b.dead)||bl.sort((a,b)=>hz(a)-hz(b))[0]))||cl||L[0];
   if(G.st_&&G.st_.k=='p'&&G.st_.c<G.st_.n){const p=G.B.filter(b=>!HB(b)&&!b.dead).sort((a,b)=>hz(a)-hz(b))[0];if(p&&F.length<3)t=p}
   if(G.gd&&G.gd.hnd)t=G.gd.hnd;if(G.gd&&!t){ix=-m.x*.1;iz=(1-m.z)*.1}if(t){const dx=t.x-m.x,dz=t.z-m.z,d=hyp(dx,dz)||1,k=(t.rad||0)+1.6;m.act||(m.dir=Math.atan2(dx,dz));if(d>k){ix=dx/d;iz=dz/d}else{ix=dx/d*.05;iz=dz/d*.05}
    const rdy=AK.filter(a=>m.cd[a]<=0&&d<A[a].rng+(t.rad||0));
    if(!rdy.length&&F.some(h=>hz(h)<2.6)){const c=cl,a=m.x-c.x,b=m.z-c.z,l=hyp(a,b)||1;ix=a/l;iz=b/l}
    if(R()<DO){for(const q of[...G.Q.filter(q=>q.k=='spell'),...G.Z.filter(q=>q.by)])if(hyp(q.x-m.x,q.z-m.z)<q.r+.6){const a=m.x-q.x,b=m.z-q.z,l=hyp(a,b)||1;ix=l<.1?1:a/l;iz=b/l;rdy.length=0}
     for(const h of F)if(h.wind>0&&(h.c=='war'||isB(h))&&hz(h)<(h.mode=='dash'?9:3)){const a=m.x-h.x,b=m.z-h.z,l=hyp(a,b)||1;ix=a/l;iz=b/l;if(h.mode=='dash')[ix,iz]=[iz,-ix]}
     if(!ROOMS[G.room].web)for(const p of ROOMS[G.room].pit){const a=m.x-p[0],b=m.z-p[1],l=hyp(a,b)||1;if(l<p[2]+.5){ix=a/l+b/l*.4;iz=b/l-a/l*.4}}}
    if(wk&&t==wk&&d<2.7)attack('claw');else if(rdy.length){const sc=x=>t.gear==x?-5:t.gear&&GEAR[t.gear].weak==x?5:A[x].d/30;rdy.sort((p,q)=>sc(q)-sc(p));if(!(sc(rdy[0])<-1&&d>3))attack(rdy[0])}}}
  if(G.gd&&G.Z.length&&react>=0){const bad=(x,z)=>{let c=0;for(const q of G.Z)if(hyp(q.x-x,q.z-z)<q.r+.45)c+=1/(.15+(q.t||0));return c};if(bad(m.x,m.z)>.7&&n%4==0&&R()<DO){let bs=1e9;for(let a=0;a<12;a++)for(const d of[1.6,3.4]){const x=m.x+Math.sin(a*.52)*d,z=m.z+Math.cos(a*.52)*d,c=Math.abs(x)>6||z>8||z<-7.5?99:bad(x,z)+d*.05;if(c<bs){bs=c;hb.x=Math.sin(a*.52);hb.z=Math.cos(a*.52)}}hb.n=n+10}if(hb.n>n){ix=hb.x;iz=hb.z}}step(D,ix,iz);if(!isFinite(m.x+m.hp))throw 'NaN'}
 if(process.env.V)console.log(mon,!!G.win,G.t|0,G.gd&&[G.gd.ph,G.gd.hp|0]+'');return{w:!!G.win,t:G.gd?n/30:G.t,h:G.win?Math.max(0,G.m.hp/G.m.max):0}}
const O=only.length?only:Object.keys(MON),rate=nd=>{let W=0,T=0,H=0,c=0;for(const o of O)for(let i=0;i<N;i++){const r=play(o,nd);W+=r.w;T+=r.t;H+=r.h;c++}return[W/c,T/c,W?H/W:0]};
for(const x of nodes){const nd='dgT'.includes(x[0])?x:+x;if(mode=='rate'){const r=rate(nd);console.log(x,'win',Math.round(r[0]*100),'t',Math.round(r[1]),'hp',Math.round(r[2]*100))}
 else{const d=typeof nd=='string',v=d?+nd.slice(1):nd,T_=d?DK:XK,tg=d?.74-.045*v:[.94,.92,.90,.88,.86,.84,.82,.80,.78,.76,.74,.72,.70,.68,.66,.64,.62,.60,.58,.56,.54,.52,.50,.49,.48,.47,.42][v];let a=-3,b=+process.env.HI||16,r;for(let i=0;i<6;i++){T_[v]=(a+b)/2;r=rate(nd);if(r[0]>tg)a=T_[v];else b=T_[v]}T_[v]=(a+b)/2;r=rate(nd);console.log(x,T_[v].toFixed(2),'win',Math.round(r[0]*100),'tg',Math.round(tg*100),'t',Math.round(r[1]),'hp',Math.round(r[2]*100))}}`)(process,+process.argv[2],(process.argv[3]||'').split(',').filter(Boolean),process.argv[4].split(','),process.argv[5]||'rate');
