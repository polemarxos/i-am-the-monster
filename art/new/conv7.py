# έκτο στάδιο: κάθε τέρας στον τόπο του, και επίθεση στο χωριό
import re
# ---------- τόποι
r("""[4.4,3.4,1.5]]}];""","""[4.4,3.4,1.5]]},
 {n:'Το χιονισμένο πέρασμα',pil:[[3.9,-4.4],[-4.1,4.6]],pit:[[-4.4,-2.4,1.5],[4.3,3.2,1.6]],w:'νερό'},
 {n:'Το κατάστρωμα',pil:[[-4,-5.2],[4.1,4.9]],pit:[[-4.3,3,1.5],[4.4,-3.4,1.5]],w:'νερό'},
 {n:'Το σκοτεινό δάσος',pil:[[-3.6,-5.2],[4.1,-3],[-4.4,4.4]],pit:[[-4.5,-1.8,1.7],[4.5,2.6,1.8]],web:1},
 {n:'Ο τάφος στην έρημο',pil:[[-3.5,-4.4],[3.5,-4.4],[-3.5,4.6],[3.5,4.6]],pit:[[-4.4,.4,1.45],[4.4,.4,1.45]],w:'καρφιά'},
 {n:'Ο γκρεμισμένος ναός',pil:[[-4.1,-.6],[4.1,-.6],[-4.1,5],[4.1,5]],pit:[[-4.5,-4.6,1.3],[4.5,-4.6,1.3]]},
 {n:'Το ιερό στα βουνά',pil:[[-3.7,-3.8],[3.7,3.4]],pit:[[-4.6,1.8,1.7],[4.6,-3.4,1.7]],web:1},
 {n:'Το χωριό',pil:[],pit:[]}];
const HOME={yeti:3,fenr:3,kram:3,krak:4,skyl:4,baba:5,kali:5,chup:5,hydra:5,ammit:6,mant:6,medu:7,harp:7,nemea:7,cycl:7,talos:7,mino:7,joro:8,oni:8,nian:8,cerb:1,groot:2,golem:0,drak:0},VR=9;""")
r("const n=G.wave,r=n<3?0:n<6?1:2;","const n=G.wave,hm=HOME[G.mon],r=n<3?hm:n<6?(G.midR=G.midR||(hm==1?2:hm==2?1:hm==0?1:R()<.5?1:2)):hm==0?2:hm;")
# ---------- χωριό: κανόνες
r("kam:{hp:42,sp:3.3,keep:.6},","kam:{hp:42,sp:3.3,keep:.6},vil:{hp:17,sp:3,keep:99},vig:{hp:13,sp:2.5,keep:99},")
r("function wave(){",r'''const VNAMES=['Πάνω Κοτόπουλο','Κάτω Κοτόπουλο','Ραχούλα','Τρία Πηγάδια','Άγιος Πέτρος ο Βιαστικός','Μεγάλη Λάσπη','Μικρή Λάσπη','Ξεχασμένο','Κουτσοχώρι','Τελευταίο Χωριό'],vName=l=>VNAMES[(l-1)%10]+(l>10?' '+(Math.floor((l-1)/10)+1):'');
const isV=h=>h.c=='vil'||h.c=='vig',HB=b=>b.hp!==undefined;
function put_(c,o){const d=CLS[c],V=G.vil,hp=d.hp*(1+.045*(V.lv-1))*(d.b?.6:isV({c})?1:HPK*(1.1+.05*Math.min(8,V.par)));const h=Object.assign({id:G.id++,c,x:0,z:-Z-1.2,hp,max:hp,sp:d.sp*(.94+R()*.12),dir:0,wait:0,cd:1+R()*1.5,wind:0,stun:0,stone:0,burn:0,gear:null,flee:false,coward:R()<.3,hurt:0,kx:0,kz:0,dg:c=='thf'?1:0,loot:0,song:0,side:R()<.5?-1:1,air:0,gt:3,mv:0,tired:0,rt:6,sp0:0},o);G.H.push(h);return h}
// το χωριό: έξι σπίτια, το δημαρχείο και η καμπάνα. Όσο χτυπάει η καμπάνα, έρχεται πιο πολλή φρουρά
const VBF={hydra:2.7,skyl:2.7,mino:2.4,cerb:2.5,ammit:2.4,fenr:2.3,nian:2.3,joro:2.3,krak:2.2,groot:2.3,oni:2.2,yeti:2.2,drak:2.1,kali:2.1,kram:2.1,golem:2,talos:1.8,baba:1.7,nemea:1.6,cycl:1.4,medu:1.4,mant:1.3,harp:1.2,chup:1.1};
function village(mon,lv){fresh(mon,0);G.vil={lv,par:0,nx:7,bell:16};G.rank=0;G.room=VR;PIL=[];G.pw*=1;const m=G.m;m.x=0;m.z=5.6;const hp=l=>l*(1+.075*(lv-1))*(VBF[mon]||2);
 const L=[['hse',-4.7,-5.4,.25],['hsf',4.7,-5.2,-.2],['hsf',-4.9,-.4,.5],['hse',5,.4,-.55],['hse',-4.6,4.8,.9],['hsf',4.8,5.6,-.9],['hal',0,-3.1,0],['bel',1.9,1.6,.3]];
 for(const[k,x,z,a]of L){const q=hp(k=='hal'?250:k=='bel'?85:105);G.B.push({id:G.id++,r:VR,k,x,z,a,hp:q,max:q,rad:k=='hal'?1.75:k=='bel'?.85:1.35})}
 for(const[k,x,z]of[['pot',-2.6,-6.6],['meat',2.7,-6.3],['tnt',3,-2],['pot',-2.6,2.2],['tnt',-3.2,-2.6],['meat',2.5,5.8]])G.B.push({id:G.id++,r:VR,k,x,z,a:R()*6});
 for(let i=0;i<6;i++)put_(i%2?'vig':'vil',{x:(R()-.5)*6,z:-6+R()*8});G.on=true;ev('vil')}
function guards(){const V=G.vil,n=V.par++,bell=G.B.some(b=>b.k=='bel'&&!b.dead),P=[['war','arc'],['war','war','arc'],['war','thf','arc','heal'],['war','war','kam','arc'],['kni','war','arc'],['war','hun','mag','bar','war'],['war','war','kam','mag','arc','heal']],l=P[Math.min(P.length-1,n+Math.floor((V.lv-1)/2))].slice();if(V.lv>3)l.push('war');if(V.lv>6)l.push('mag','kam');if(bell)l.push('war');const room=9-live().filter(h=>!isV(h)).length;l.slice(0,Math.max(0,room)).forEach((c,i)=>put_(c,{wait:i*.5+.1}));ev('guard2',{bell})}
function vstep(dt){const V=G.vil;V.nx-=dt;const bell=G.B.some(b=>b.k=='bel'&&!b.dead);if(V.nx<=0){V.nx=(bell?13.5:19)-Math.min(4,V.lv*.4);guards()}if(bell&&(V.bell-=dt)<=0){V.bell=9;ev('ding')}
 if(!G.B.some(b=>HB(b)&&!b.dead)){G.on=false;G.win=true;G.vwin=true;ev('vwin')}}
function hurtB(b,d){if(b.dead)return;const k=(G.m.act?(G.m.act.uid=G.m.act.uid||G.id++)+'_'+(G.m.act.i||0)+'_'+(G.m.act.k=='spin'?G.m.act.t/.3|0:0):'t'+(G.t*2|0));if(b.key===k)return;b.key=k;b.hp-=d;b.sh=.25;ev('hitb',{b});if(!b.half&&b.hp<b.max*.5&&b.k!='bel'){b.half=1;b.fire=1;out(b,1)}if(b.hp<=0){b.dead=true;st('brk');st('hse');G.bones+=(b.k=='hal'?10:b.k=='bel'?4:4)*(1+.1*(G.vil.lv-1));rg(12);ev('fall',{b});if(b.k!='bel')out(b,b.k=='hal'?4:2)}}
function out(b,n){for(let i=0;i<n;i++){const a=R()*6.3;put_(R()<.5?'vil':'vig',{x:b.x+Math.cos(a)*(b.rad+.5),z:b.z+Math.sin(a)*(b.rad+.5),fear:.8,fi:0})}}
function wave(){''')
r("function smash(x,z,r){for(const b of G.B)if(!b.dead&&hyp(b.x-x,b.z-z)<r+.35){","function smash(x,z,r){for(const b of G.B)if(!b.dead&&hyp(b.x-x,b.z-z)<r+(b.rad||.35)){if(HB(b)){hurtB(b,(G.m.act&&A[G.m.act.a]?Math.max(14,A[G.m.act.a].d*(G.m.act.k=='flurry'?1.25:1)):24)*G.pw*(G.m.rg>0?1.5:1));continue}")
r("hyp(b.x-m.x,b.z-m.z)<R_+.3&&(k=='spin'","hyp(b.x-m.x,b.z-m.z)<R_+.3+(b.rad||0)&&(k=='spin'")
r("m.dir)<(D.W||1.2)+.25))","m.dir)<(D.W||1.2)+.25+(b.rad?.5:0)))")
r("f>0&&f<D.L&&q<D.W+.3)smash(","f>0&&f<D.L+(b.rad||0)&&q<D.W+.3+(b.rad||0))smash(")
r("d=hyp(dx,dz)||.01,k=.75+r;if(d<k)","d=hyp(dx,dz)||.01,k=.75+r;if(d<k)")
r("function push(o,r){let b=false;","function push(o,r){let b=false;if(G.vil)for(const h of G.B)if(h.rad&&!h.dead){const dx=o.x-h.x,dz=o.z-h.z,d=hyp(dx,dz)||.01,k=h.rad+r*.75;if(d<k){o.x=h.x+dx/d*k;o.z=h.z+dz/d*k;if(o===G.m&&G.m.act&&G.m.act.k=='dash')smash(h.x,h.z,.05);b=Math.abs(dx)>Math.abs(dz)?'x':'z'}}")
r(" if(G.on&&!live().length){G.on=false;endWave()}"," if(G.on&&G.vil)vstep(dt);else if(G.on&&!live().length){G.on=false;endWave()}")
r("fight=L.filter(h=>h.c!='scr'&&!h.flee).length;","fight=G.vil?9:L.filter(h=>h.c!='scr'&&!h.flee).length;")
r("  // ο Εκλεκτός αλλάζει εξοπλισμό","""  if(isV(h)){h.life=(h.life||0)+dt;if(h.life>14+h.id%7){h.flee=true;ev('flee',{h});continue}if(h.fear>0)h.fear-=dt;h.vt=(h.vt||0)-dt;if(h.vt<=0||h.wd===undefined){h.vt=1+R()*2;h.wd=R()*6.3}const run=d<4.6;let ax=run?-dx/d+Math.sin(h.wd)*.5:Math.sin(h.wd)*.45,az=run?-dz/d+Math.cos(h.wd)*.5:Math.cos(h.wd)*.45;const s=h.sp*(run?1:.6)*slow*dt;h.x+=ax*s;h.z=Math.max(-Z+1,h.z+az*s);h.dir=Math.atan2(ax,az);h.mv=run?1:.5;push(h,.35);continue}
  // ο Εκλεκτός αλλάζει εξοπλισμό""")
r("function vow(h){if(","function vow(h){if(G.vil)return;if(")
r("function bank(){if(G.banked)return;G.banked=true;","""function bankV(){if(G.banked)return;G.banked=true;const o=G.mon,V=G.vil;sv.xp=sv.xp||{};if(G.win)G.bones+=20+8*V.lv;{const x=sv.xp[o]||0,g=Math.round(G.tot*1.5+G.B.filter(b=>HB(b)&&b.dead).length*5*(1+.06*V.lv)+(G.win?22+6*V.lv:0));G.xp=g;G.lv0=lvOf(x);sv.xp[o]=Math.min(LVX[19],x+g);G.lv1=lvOf(sv.xp[o])}const b=Math.round(G.bones);sv.bones+=b;sv.runs++;if(G.win){st('vil');sv.vl=(sv.vl||1)+1;sv.mem[o]=zero()}return b}
function bank(){if(G.banked)return;G.banked=true;""")
r("['xp','tr','done',","['xp','tr','vl','done',")
r("tnt:[['Πυροτεχνήματα'","vil:[['Εκδρομή','Κατάστρεψε ένα χωριό',1,80],['Χάρτης χωρίς χωριά','Κατάστρεψε 10 χωριά',10,300]],hse:[['Κατεδάφιση','Γκρέμισε 50 σπίτια',50,120]],tnt:[['Πυροτεχνήματα'")
r("wave:['Τελείωσε {n} παρέες',[8,18,32]]}","wave:['Τελείωσε {n} παρέες',[8,18,32]],hse:['Γκρέμισε {n} σπίτια στο χωριό',[5,12,20]]}")
# ---------- σελίδα
s=s.replace("room(0)","room(HOME[look])")
r("function room(i){if(i===curR)return;","window.PLC={};const PQ={};function needP(i,cb){if(i<3||PLC[i])return cb();if(PQ[i])return PQ[i].push(cb);PQ[i]=[cb];const e=document.createElement('script');e.src='art/p'+i+'.js';e.onload=()=>{const L=PQ[i];delete PQ[i];L.forEach(f=>f())};e.onerror=()=>{delete PQ[i]};document.head.append(e)}\nfunction room(i){wantR=i;if(i===curR)return;if(i>2&&!PLC[i]){needP(i,()=>{if(wantR==i)room(i)});if(curR<0)room0(0);return}room0(i)}\nlet wantR=-1;function room0(i){")
r("flo.material.map=FT[i]=FT[i]||tex(ART.floor[i]);","flo.material.map=FT[i]=FT[i]||tex(i>2?PLC[i].f:ART.floor[i]);")
r("CT[i]=CT[i]||tex(ART.cam[i]);const c=RC[i];","CT[i]=CT[i]||tex(i>2?PLC[i].c:ART.cam[i]);pmat.uniforms.w.value=i>2?1:0;const c=RC[i];flo.material.color.setHex(c[3]||0x8c868e);sun.color.setHex(c[4]||0xb8c8f0);")
r("uniforms:{t:{value:null},","uniforms:{w:{value:0},t:{value:null},")
r("fragmentShader:'uniform sampler2D t;","fragmentShader:'uniform float w;uniform sampler2D t;")
r("smoothstep(.72,.86,l));","smoothstep(.72,.86,l)*(1.-w));k=mix(k,c.rgb*vec3(.66,.64,.68),w);")
r("const RC=[[0xff8a3c,0x8c9ad0,0xffffff],[0x7dff9a,0x8cc0b8,0xb0ffc0],[0xff6a24,0xc08a80,0xffc8a0]];","const RC=[[0xff8a3c,0x8c9ad0,0xffffff],[0x7dff9a,0x8cc0b8,0xb0ffc0],[0xff6a24,0xc08a80,0xffc8a0],[0xffa050,0x9ab4e0,0xffffff,0x8e96a4,0xc8dcff],[0xffa850,0x86a8c8,0xffffff,0xa8a098],[0xffa040,0x86b89a,0xffffff,0xb4b0a0,0xb0dcd0],[0xffa850,0xc8a880,0xffffff,0xa09a92,0xe0d4c0],[0xffa050,0x98a8d8,0xffffff,0x8e8a90],[0xffa050,0x98a4d0,0xffffff,0x9c989c],[0xffa050,0x98a8d0,0xffffff,0xb0a8a0]];")
r("if(G.on&&(gT-=dt)<0)","if(G.on&&(gT-=dt)<0)")
r("case'wave':for(const h of G.H)needV(h.c);","case'wave':if(G.wave<3)needP(HOME[G.mon],()=>{});for(const h of G.H)needV(h.c);")
r("R()<.3&&curR==2)","R()<.3&&curR==2)")
r(";for(const[a,m,e]of geoms(D,'props'))if(a==n)",";for(const[a,m,e]of geoms(HB(b)?ART.M.houses:D,HB(b)?'houses':'props'))if(a==n)")
r("v.scale.setScalar(b.k=='tnt'?1.5:1.35);","v.scale.setScalar(HB(b)?1:b.k=='tnt'?1.5:1.35);")
r("if(b.k=='tnt'&&R()<.12)","if(HB(b)){b.sh=Math.max(0,(b.sh||0)-dt);v.rotation.z=b.sh?Math.sin(T*70)*.05:0;v.position.y=b.sh?-.03:0;if(b.k=='bel')v.rotation.x=(G.vil&&G.vil.bell>8.2)?Math.sin(T*16)*.05:0;if(b.fire)for(let i=0;i<2;i++)if(R()<.7)part(b.x+(R()-.5)*b.rad*1.7,1.2+R()*1.2,b.z+(R()-.5)*b.rad*1.4,(R()-.5)*.6,2+R()*1.6,0,.7,2,R()<.3?0x3a3230:R()<.5?0xff5a10:0xffa030,-1)}if(b.k=='tnt'&&R()<.12)")
# ερείπια
r("if(b.dead||menu){if(v){S.remove(v);BV.delete(b.id)}continue}","if(b.dead&&HB(b)&&!menu){if(!v||!v.userData.rub){if(v)S.remove(v);v=new THREE.Group;v.userData.rub=1;for(const[a,m,e]of geoms(ART.M.houses,'houses'))if(a=='prub'){const x=new THREE.Mesh(e,VM[m]);x.castShadow=x.receiveShadow=true;v.add(x)}v.position.set(b.x,0,b.z);v.rotation.y=b.a;v.scale.setScalar(b.k=='hal'?1.35:b.k=='bel'?.65:1);S.add(v);BV.set(b.id,v)}if(R()<.18)part(b.x+(R()-.5)*2,.5,b.z+(R()-.5)*1.6,0,1.6,0,1,2.2,R()<.5?0x4a4440:0xff6a1a,-1);continue}if(b.dead||menu){if(v){S.remove(v);BV.delete(b.id)}continue}")
r("SH={","SH={vil:0xc8b890,vig:0x6a2a34,");r("CN={","CN={vil:['χωρικός','χωρικοί'],vig:['γιαγιά','γιαγιάδες'],")
r("h.gear?COL[h.gear]:h.flee?","h.gear?COL[h.gear]:isV(h)?0x2a2620:h.flee?")
r("$('wv').textContent='Παρέα '+Math.min(8,G.wave+1)+'/8';","$('wv').textContent=G.vil?'Σπίτια '+G.B.filter(b=>HB(b)&&b.dead).length+'/8':'Παρέα '+Math.min(8,G.wave+1)+'/8';")
r("$('obs').textContent=G.on?(fl?","$('obs').textContent=G.on&&G.vil?(G.vil.nx<4?'Έρχεται φρουρά!':G.B.some(b=>b.k=='bel'&&!b.dead)?'Σπάσε την καμπάνα':'Γκρέμισέ τα όλα'):G.on?(fl?")
r("if(G.on)for(const h of L.filter(h=>h.flee&&h.wait<=0))","if(G.on&&!G.vil)for(const h of L.filter(h=>h.flee&&h.wait<=0))")
r("if(G.on&&!live().some(o=>!o.flee||o.wait>0)&&!live().length){","if(G.on&&!G.vil&&!live().some(o=>!o.flee||o.wait>0)&&!live().length){")
# γεγονότα
r(" case'crit':",""" case'vil':clean();room(VR);needV('vil');needV('vig');for(const c of['war','arc','thf','heal','kam'])needV(c);msg(vName(G.vil.lv)+'!',1900);break;
 case'guard2':msg(e.bell?'Η καμπάνα έφερε φρουρά!':'Έρχεται φρουρά!',1100);break;
 case'ding':for(const f of[523,1046,1390])snd(f,f*.995,1.3,.13,'sine');setTimeout(()=>{for(const f of[523,1046])snd(f,f*.995,1.1,.1,'sine')},420);break;
 case'hitb':{const b=e.b;for(let i=0;i<9;i++)part(b.x+(R()-.5)*b.rad*1.5,.6+R()*1.4,b.z+(R()-.5)*b.rad*1.5,(R()-.5)*5,2+R()*3,(R()-.5)*5,.7,1.7,i%3?0x8a8074:0x5a3a22,11);sfx('crack',.55,.7);shake=Math.max(shake,.14);break}
 case'fall':{const b=e.b;for(let i=0;i<54;i++){const a=R()*6.28,q=R()*5;part(b.x+(R()-.5)*b.rad*2,.4+R()*2.2,b.z+(R()-.5)*b.rad*2,Math.cos(a)*q,1+R()*5,Math.sin(a)*q,.8+R()*.6,2.6,i%4==0?0xff7a2a:i%2?0x7a7068:0x4a3a2c,7)}ring(b.x,b.z,b.rad*2,0xc8b89a,.45);shake=.6;stop=Math.max(stop,.06);snd(120,26,.8,.5,'sine');sfx('crack',1,.45);sfx('crack',.8,.6,.12);if(b.k=='bel'){snd(700,180,1.6,.3,'triangle');msg('Σώπασε η καμπάνα',1200)}else if(b.k=='hal')msg('Έπεσε το δημαρχείο!',1300);break}
 case'vwin':msg('Δεν έμεινε τίποτα',1800);sfx('roar',1,1);slm=1;setTimeout(over,2100);break;
 case'crit':""")
r("function over(){if(G.banked)return;","""function overV(){const b=bankV(),V=G.vil,n=G.B.filter(q=>HB(q)&&q.dead).length;save();
 $('pap').innerHTML=`<header>Η Φωνή του Χωριού</header><h2>${G.win?'Δεν υπάρχει πια χωριό':'Το χωριό άντεξε!'}</h2><p>${G.win?'Αυτό είναι το τελευταίο φύλλο της εφημερίδας για τους κατοίκους: '+vName(V.lv)+'. Τα γραφεία μας κάηκαν.':'Γκρέμισες '+n+' από τα 8 κτίρια. Οι κάτοικοι χτίζουν πιο χοντρούς τοίχους.'} Έφαγες ${G.tot} σε ${Math.floor(G.t/60)}:${String(G.t%60|0).padStart(2,'0')}.</p>
 <p style="font-size:20px"><b>+${bones(b)}</b> για τη φωλιά. Έχεις ${sv.bones}.</p><p>${G.lv1>G.lv0?`<b>Επίπεδο ${G.lv1}!</b> Έχεις ${ptsOf(G.mon)==1?'έναν πόντο':ptsOf(G.mon)+' πόντους'} για ικανότητες.`:`Επίπεδο ${G.lv1}.`}</p>${G.win?`<p>Κανείς δεν έμεινε να θυμάται πώς πολεμάς. Επόμενο: <b>${vName(sv.vl)}</b>.</p>`:''}
 <div class="pick"><button class="go" id="ov1" style="text-align:center;background:var(--red)">${G.win?'Στο επόμενο':'Πάλι'}</button>${ptsOf(G.mon)>0?`<button id="ov3"><b>Ικανότητες</b><span>Έχεις πόντους να δώσεις</span></button>`:''}<button id="ov2"><b>Πίσω στη φωλιά</b><span>Τέρατα, φωλιά και παρέες ηρώων</span></button></div>`;
 show('news');const at=performance.now(),ok=f=>()=>{if(performance.now()-at>350)f()};$('ov1').onclick=ok(beginV);if($('ov3'))$('ov3').onclick=ok(()=>{look=G.mon;menu();tab=0;tree()});$('ov2').onclick=ok(menu)}
function over(){if(G.banked)return;if(G.vil)return overV();""")
r("function begin(){","function beginV(){needP(VR,()=>{});show();clean();gm=0;look=sv.mon;setMon(sv.mon);village(sv.mon,sv.vl||1);bts();inp.b=null;inp.q=null;for(const b of bubs)b.d.remove();bubs=[]}\nconst vOpen=()=>sv.st.vil||Object.values(sv.best).some(v=>v>=4)||Object.values(sv.xp||{}).some(x=>lvOf(x)>2);\nfunction begin(){")
r("$('nestb').onclick=nest;","$('nestb').onclick=nest;$('vilb').onclick=()=>{if(!sv.own[look])return toast('Ξύπνα πρώτα αυτό το τέρας');if(!vOpen())return toast('Τελείωσε 4 παρέες για να βρεις τον δρόμο');sv.mon=look;try{ac=ac||new(window.AudioContext||webkitAudioContext);ac.resume();initS();loadR(sv.mon)}catch(e){}beginV()};")
r('<button class="go alt" id="nestb"></button>','<button class="go vb" id="vilb">Χωριό</button><button class="go alt" id="nestb"></button>')
r("$('nestb').innerHTML='Φωλιά ('+sv.bones+')'","$('vilb').innerHTML='Χωριό '+(sv.vl||1);$('vilb').style.opacity=own&&vOpen()?1:.5;$('nestb').innerHTML='Φωλιά <small>'+sv.bones+'</small>'")
r("</style>","#menu .two{display:grid;grid-template-columns:1.25fr 1fr 1fr;gap:7px}#menu .two .go{padding-left:4px;padding-right:4px;font-size:21px;white-space:nowrap;margin:0;width:100%}#menu .two .vb{background:#c4632a;color:#fff}#nestb small{font-size:15px;font-weight:600}\n</style>")
# πίσω από το μενού: ο τόπος του τέρατος
r("},own:{","},own:{") if False else None
s=s.replace('.bub{position:absolute;left:0;top:0;','.bub{position:absolute;left:0;top:-300px;margin-top:300px;') if 0 else s
r("case'esc':msg('Ξέφυγε! Θα τα πει όλα');","case'esc':if(G.vil)break;msg('Ξέφυγε! Θα τα πει όλα');")
r("Μετακομίζεις στην <b>κρύπτη με τις αράχνες</b>. Οι ιστοί καθυστερούν όλους, κι εσένα. Έρχεται και <b>μπουρλοτιέρης</b>","Αλλάζεις μέρος. Έρχεται και <b>μπουρλοτιέρης</b>")
r("Μετακομίζεις στο <b>καζάνι με τη λάβα</b>. Σπρώξε τους μέσα, αλλά μην πατήσεις κι εσύ.","Φτάνεις στην τελευταία αίθουσα. Πιο πίσω δεν έχει.")
r("Ρίξε {n} ήρωες στη λάβα","Ρίξε {n} ήρωες σε λάκκο")
# γλώσσα
r('<button id="b_rage"','<button id="b_rage"')
r("<title>","<script data-l>try{const w=localStorage.teras_lang||(location.protocol=='file:'||localStorage.teras2||/^el/i.test(navigator.language||'el')?'':'en');if(w&&w!=document.documentElement.lang)location.replace(w=='en'?'en.html':'index.html')}catch(e){}</script>\n<title>")
r('<p id="how"></p>','<p id="how"></p><button id="lang">English</button>')
r("$('nestb').onclick=nest;","$('nestb').onclick=nest;$('lang').onclick=()=>{const w=document.documentElement.lang=='en'?'el':'en';save();try{localStorage.teras_lang=w}catch(e){}location.href=w=='en'?'en.html':'index.html'};")
r("</style>","#lang{background:none;border:1px solid #5a4a6a;border-radius:7px;color:#cfc4dc;min-height:40px;padding:0 14px;font:600 14px 'Sofia Sans',sans-serif}\n</style>")
# οι εικόνες του τόπου ετοιμάζονται πριν αλλάξει το σκηνικό
r("e.onload=()=>{const L=PQ[i];delete PQ[i];L.forEach(f=>f())}","e.onload=()=>{FT[i]=tex(PLC[i].f);CT[i]=tex(PLC[i].c);let n=0;const ok=t=>t.image&&t.image.complete,go=()=>{if(n++<100&&!(ok(FT[i])&&ok(CT[i])))return setTimeout(go,30);const L=PQ[i];delete PQ[i];L.forEach(f=>f())};go()}")
r("function needP(i,cb){if(i<3||PLC[i])return cb();","function needP(i,cb){if(i<3||PLC[i]&&!PQ[i])return cb();")
r("if(i>2&&!PLC[i]){","if(i>2&&(!PLC[i]||PQ[i])){")
r("let wantR=-1;","let wantR=-1;window.__room=()=>curR;")
r("max-width:190px;width:max-content}","max-width:190px;width:max-content;transform:translate(-999px,0)}")
