// node sim4.js N τέρατα : επίπεδο 1 και 20 (τυχαίοι πόντοι)
const fs=require('fs'),src=fs.readFileSync(__dirname+'/sim.js','utf8');let b=src.slice(src.indexOf('`')+1,src.indexOf('const full={}')).replace('G.ev.length=0;react','G.ev.length=0;if(G.rage>=100&&live().length>2)berserk();react').replace(/\bclr\(\);?/g,m=>m);
const s0=fs.readFileSync('index.html','utf8'),s=[...s0.matchAll(/<script>([\s\S]*?)<\/script>/g)][0][1];
fs.writeFileSync('/tmp/b.txt',b);
new Function('process','DGN','N','only','LV',s+b+`
const rnd=()=>{const L=[];let g=0;while(L.length<LV&&g++<900){const i=R()*30|0;if(!L.includes(i)&&canT(L,i))L.push(i)}return L};let CUR='drak';const _f=fresh;fresh=function(mon,rank){sv.tr={[mon]:LV?rnd():[]};sv.sr={[mon]:+process.env.SR||0};_f(mon,rank);if(DGN>=0){G.dg=DGN;G.xk=DK[DGN]}};
const full={};for(const k in NEST)full[k]=NEST[k][2];for(const o in MON)if(!only.length||only.includes(o)){if(!LV)row(o+' '+MON[o].cost,o,0,AK,1,mid);else{const h={};for(const k in full)h[k]=Math.min(10,+process.env.LR||Math.min(5,DGN));row(o+' L'+LV+' r'+(process.env.RK||0),o,+process.env.RK||0,AK,1,mid,h);}}`)(process,+process.env.D,+process.argv[2],(process.argv[3]||'').split(',').filter(Boolean),+process.argv[4]||0);
