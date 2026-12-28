# τέταρτο στάδιο: οργή, σπάσιμο, ο ήρωας που γυρίζει, ήρωες των μύθων, αποστολές
# ---------- κανόνες
r("boss:{hp:560,sp:3,keep:1.7,b:1,n:'Ο Εκλεκτός'}","boss:{hp:560,sp:3,keep:1.7,b:1,f:17,n:'Ο Εκλεκτός'},the:{hp:560,sp:3.4,keep:1.6,b:1,f:15,n:'Ο Θησέας'},per:{hp:500,sp:3.3,keep:1.7,b:1,f:15,n:'Ο Περσέας'},her:{hp:690,sp:2.7,keep:1.8,b:1,f:22,n:'Ο Ηρακλής'},ody:{hp:510,sp:3,keep:5.6,b:1,f:1,n:'Ο Οδυσσέας'}")
r("const SWAPS=","""const FB=c=>!!CLS[c].f,MYB={mino:'the',medu:'per',harp:'per',cerb:'her',hydra:'her',nemea:'her',cycl:'ody',skyl:'ody'},finalB=()=>MYB[G.mon]||(G.rank&&R()<.6?['the','per','her','ody'][R()*4|0]:'boss');
const SWAPS=""")
r("SWAPS[c][R()*SWAPS[c].length|0]:c);","SWAPS[c][R()*SWAPS[c].length|0]:c=='boss'?finalB():c);")
s=s.replace("(h.c=='boss'?30:isB(h)?10:1)","(FB(h.c)?30:isB(h)?10:1)").replace("cn?(h.c=='boss'?.3:.2)","cn?(FB(h.c)?.3:.2)").replace("(c!='boss'&&rk(8)?1.6:1)","(!d.f&&rk(8)?1.6:1)")
r("if(h.c=='boss'&&d<3&&m.y<1)hurtM(17);","if(CLS[h.c].f>1&&d<3&&m.y<1)hurtM(CLS[h.c].f);")
r("if(h.c=='boss'){if(d<2.4)","if(CLS[h.c].f>1){if(d<2.4)");r("else if(d<8){h.wind=.85;h.mode='dash';h.cd=2.6}}","else if(d<8&&h.c!='her'){h.wind=.85;h.mode='dash';h.cd=2.6}}\n   if(h.c=='ody'&&d<10){h.wind=.55;h.cd=2.1}")
r("if(h.c=='arc')G.P.push(","if(h.c=='ody')for(const q of[-.22,0,.22]){const g=Math.atan2(dx,dz)+q;G.P.push({id:G.id++,x:h.x,z:h.z,vx:Math.sin(g)*10,vz:Math.cos(g)*10,t:2.2,d:9})}\n    if(h.c=='arc')G.P.push(")
r("  // η Γιατρίνα σηκώνει","""  // τα κόλπα των ηρώων των μύθων
  if(FB(h.c)&&h.c!='boss'){h.mir=Math.max(0,(h.mir||0)-dt);h.gt-=dt;if(h.gt<=0&&!(h.wind>0)&&!(h.dash>0)){h.gt=6.8;
    if(h.c=='the'&&d<9){G.P.push({id:G.id++,net:2,x:h.x,z:h.z,vx:dx/d*11,vz:dz/d*11,t:1,d:2});ev('sp',{h})}
    if(h.c=='per'){h.mir=2.4;ev('sp',{h})}
    if(h.c=='her'){h.wind=.95;h.mode='slam';ev('sp',{h})}
    if(h.c=='ody'){const o=L.filter(o=>o!==h&&!o.dead&&o.wait<=0&&!o.grab&&!o.flee),t=o[R()*o.length|0]||{x:clamp(-m.x,-5,5),z:clamp(-m.z,-7,7)},x=h.x,z=h.z;ev('puff',{x,z});ev('puff',{x:t.x,z:t.z});h.x=t.x;h.z=t.z;if(t.id){t.x=x;t.z=z}ev('sp',{h});continue}}}
  if(h.mode=='slam'){h.wind-=dt;if(h.wind<=0){h.mode='';h.cd=1.2;ev('boom',{x:h.x,z:h.z,r:3.7,c:0xe0b060});smash(h.x,h.z,3.7);if(d<3.8&&m.y<1){hurtM(21);if(!(m.rg>0))m.stun=Math.max(m.stun,.45);if(!G.on)return}}continue}
  // η Γιατρίνα σηκώνει""")
r("const cn=h.gear==a,","if(h.mir>0){ev('mirror',{h});G.seen[a]+=base*.3;hurtM(5);if(A[a].kind=='gaze'&&!(G.m.rg>0))G.m.stun=1.5;return true}const cn=h.gear==a,")
# βαρέλια, κιούπια, κρέας
cut("function boom(h){","function kill(h){","""function boom(h){ev('kaboom',{x:h.x,z:h.z});blow(h.x,h.z,h,32,h.self?20:9)}
function blow(x,z,by,d,dm){const m=G.m;smash(x,z,2.4);for(const o of live())if(o!==by&&o.wait<=0&&!o.grab&&hyp(o.x-x,o.z-z)<2.7){const l=hyp(o.x-x,o.z-z)||1;o.kx=(o.x-x)/l*(isB(o)?2:7);o.kz=(o.z-z)/l*(isB(o)?2:7);daze(o,.8);raw(o,isB(o)?d*.55:d);if(o.dead)st('tnt')}if(m.y<1.2&&hyp(x-m.x,z-m.z)<2.3)hurtM(dm)}
// ό,τι σπάει: κιούπι = κόκαλα, κρέας = ζωή, βαρέλι = έκρηξη
function smash(x,z,r){for(const b of G.B)if(!b.dead&&hyp(b.x-x,b.z-z)<r+.35){b.dead=true;st('brk');ev('brk',{b});if(b.k=='pot')G.bones+=2;if(b.k=='meat')heal(13);if(b.k=='tnt'){ev('kaboom',{x:b.x,z:b.z});blow(b.x,b.z,null,40,8)}}}
function props(){const rm=ROOMS[G.room],n=4+(R()*3|0);G.B=G.B.filter(b=>!b.dead&&b.r==G.room);for(let t=0;t<90&&G.B.length<n;t++){const x=(R()*2-1)*5.7,z=-6.4+R()*13.4;if(Math.abs(x)<1.7&&z<-5||hyp(x-G.m.x,z-G.m.z)<2.6||rm.pit.some(p=>hyp(x-p[0],z-p[1])<p[2]+1)||rm.pil.some(p=>hyp(x-p[0],z-p[1])<1.8)||G.B.some(b=>hyp(x-b.x,z-b.z)<1.9))continue;const q=R();G.B.push({id:G.id++,r:G.room,k:q<.45?'pot':q<.64?'meat':'tnt',x,z,a:R()*6.3})}}
// οργή: γεμίζει με χτυπήματα, δικά σου και δικά τους
const rg=v=>{if(!(G.m.rg>0))G.rage=Math.min(100,G.rage+v)};
function berserk(){const m=G.m;if(!G.on||G.rage<100||m.rg>0||m.act&&m.act.h)return false;G.rage=0;m.rg=8;m.stun=0;m.net=0;heal(16);for(const a of AK)m.cd[a]=0;st('rage');ev('rage');for(const h of live())if(h.wait<=0&&hyp(h.x-m.x,h.z-m.z)<4){kick(h,9);daze(h,.7)}panic(m.x,m.z,6,1.2);return true}
let st=()=>{};
""")
r("daze=(h,t)=>{","daze=(h,t)=>{");r("H:[],P:[],S:[],Q:[]","H:[],P:[],S:[],B:[],rage:0,Q:[]")
r("m.act=null;m.stun=0;m.guard=m.net=0;","m.act=null;m.stun=0;m.guard=m.net=0;m.rg=Math.min(m.rg||0,.01);props();")
r("G.seen[a]+=base;h.la=a;","if(G.m.rg>0)d*=1.4;rg(d*.034);G.seen[a]+=base;h.la=a;")
r("if(m.guard>0&&ty!='tick')","rg(d*.13);if(m.rg>0)d*=.6;if(m.guard>0&&ty!='tick')")
r("if(p.net){m.net=1.25;","if(p.net&&m.rg>0)ev('clang');else if(p.net){m.net=p.net>1?1.6:1.25;")
r("m.net=Math.max(0,(m.net||0)-dt);","m.net=Math.max(0,(m.net||0)-dt);if(m.rg>0){m.rg-=dt;if(m.rg<=0)ev('calm')}")
r("m.cd[a]=Math.max(0,m.cd[a]-dt)","m.cd[a]=Math.max(0,m.cd[a]-dt*(m.rg>0?1.4:1))")
r("*(m.net>0?0:1)*dt;","*(m.net>0?0:1)*(m.rg>0?1.2:1)*dt;")
r("if(m.stun>0)m.stun-=dt;else if(m.act)act(dt,ix,iz);","if(m.stun>0&&!(m.rg>0))m.stun-=dt;else if(m.act)act(dt,ix,iz);")
r(" if(!G.on)return;\n // παγίδες και νυχτερίδα",""" if(!G.on)return;
 if(m.act&&G.B.length){const D=A[m.act.a],k=m.act.k,R_={arc:D.L,flurry:D.L,swing:D.L,spin:D.L,dash:1.5}[k];if(R_&&(m.act.done||k=='flurry'||k=='spin'||k=='dash'))for(const b of G.B)if(!b.dead&&hyp(b.x-m.x,b.z-m.z)<R_+.3&&(k=='spin'||k=='dash'||k=='swing'||adiff(Math.atan2(b.x-m.x,b.z-m.z),m.dir)<(D.W||1.2)+.25))smash(b.x,b.z,.05);
  if(k=='line'&&m.act.done&&!m.act.sm){m.act.sm=1;for(const b of G.B){const dx=b.x-m.x,dz=b.z-m.z,f=dx*Math.sin(m.dir)+dz*Math.cos(m.dir),q=Math.abs(dx*Math.cos(m.dir)-dz*Math.sin(m.dir));if(!b.dead&&f>0&&f<D.L&&q<D.W+.3)smash(b.x,b.z,.05)}}if(!G.on)return}
 // παγίδες και νυχτερίδα""")
r("function blast(x,z,r,a,d,st,kk){","function blast(x,z,r,a,d,st,kk){smash(x,z,r);")
r("if(h.th>0){h.th-=dt;","if(h.th>0){h.th-=dt;smash(h.x,h.z,.7);if(h.dead)continue;")
r("p.t-=dt;for(const h of live())if(p.t>0&&h.wait","p.t-=dt;smash(p.x,p.z,.15);for(const h of live())if(p.t>0&&h.wait")
# ο ήρωας που γυρίζει
r("function plan(){","""const NMS={war:['Μπάμπης','Σταύρος','Θανάσης','Τάσος'],arc:['Λευτέρης','Άρης','Στέλιος'],mag:['Προκόπης','Ευριπίδης','Σωκράτης'],heal:['Τασία','Φροσύνη','Ευτυχία'],thf:['Λάκης','Σπύρος'],bar:['Ορέστης','Μελέτης'],hun:['Γιάννης','Μήτσος'],kam:['Φώτης','Πέτρος']};
function vow(h){if(!NMS[h.c]||h.raised)return;if(h.rv){sv.ret=Object.assign({},h.rv,{n:h.rv.n+1});G.sworn=sv.ret;return}if(!sv.ret&&!G.sworn&&!(G.rv0>0&&R()<.5)){const L=NMS[h.c];sv.ret=G.sworn={c:h.c,nm:L[R()*L.length|0],n:1,at:G.wave}}}
function plan(){""")
r(" G.next={list,gear}}"," let ri=-1;if(sv.ret&&!G.met&&G.wave>=2&&G.wave!=sv.ret.at+1&&(R()<.5||G.wave==6)){ri=list.length;list.push(sv.ret.c);const b=AK.slice().sort((p,q)=>G.know[q]-G.know[p])[0];if(sv.ret.c!='kam'&&G.know[b])gear[ri]=b}G.next={list,gear,ri}}")
r("const{list,gear}=G.next;","const{list,gear,ri}=G.next;")
r(" const m=G.m;m.x=0;m.z=r==1?5:3.5;"," if(ri>=0&&sv.ret){const h=G.H[ri];h.rv=sv.ret;G.met=1;h.hp=h.max=h.max*(1.5+.3*Math.min(4,sv.ret.n));h.coward=false;h.wait=1.2;h.sp*=1.12}\n const m=G.m;m.x=0;m.z=r==1?5:3.5;")
r("h.out=true;G.esc++;","h.out=true;G.esc++;vow(h);")
r("if(h.c=='kam'&&!h.raised)boom(h);","if(h.rv){G.bones+=8+4*h.rv.n;sv.ret=null;G.sworn=null;st('ret');ev('retd',{h})}if(FB(h.c))st('fb');if(isB(h))st('boss');st('k_'+h.c);st('kill');if(h.exec)st('exec');if(h.lv>0)st('pit');if(h.c=='kam'&&!h.raised)boom(h);")
r("ev('toss',{h})","st('toss');ev('toss',{h})")
r("G.wave++;heal(G.m.max","if(!G.esc)st('clean');st('wave');if(G.esc==0)G.cl=(G.cl||0)+1;G.wave++;heal(G.m.max")
r("function bank(){if(G.banked)return;G.banked=true;","function bank(){if(G.banked)return;G.banked=true;if(G.win){st('win');if(G.rank>=5)st('win5');if((G.cl||0)>=8)st('perf')}")
r("HPK=2,HPN=.195,DMG=1.43","HPK=2.18,HPN=.2,DMG=1.55")
# ---------- αποστολές και επιτεύγματα (στη σελίδα, όχι στους κανόνες)
MIS=r'''
const MIS={exec:['Κάνε {n} εκτελέσεις',[12,25,45]],kill:['Φάε {n} ήρωες',[40,90,160]],k_arc:['Φάε {n} τοξότες',[8,16,30]],k_mag:['Φάε {n} μάγους',[5,10,18]],k_scr:['Πιάσε {n} γραφιάδες',[4,8,14]],k_thf:['Πιάσε {n} κλέφτες',[3,6,10]],k_bar:['Κλείσε το στόμα σε {n} βάρδους',[2,5,9]],tnt:['Ανατίναξε {n} ήρωες με βαρέλια',[4,9,18]],brk:['Σπάσε {n} πράγματα',[12,30,60]],rage:['Μπες σε οργή {n} φορές',[3,7,14]],clean:['Τελείωσε {n} παρέες χωρίς να ξεφύγει κανείς',[4,9,16]],boss:['Νίκησε {n} αρχηγούς',[2,5,9]],pit:['Ρίξε {n} ήρωες στη λάβα',[2,5,9]],wave:['Τελείωσε {n} παρέες',[8,18,32]]},MRW=[45,85,140];
const ACH={win:[['Το χωριό παραδίνεται','Νίκησε μία φορά',1,60],['Τύραννος','Νίκησε 10 φορές',10,200]],kill:[['Χορτάτο','Φάε 100 ήρωες',100,40],['Άπατο στομάχι','Φάε 1000 ήρωες',1000,250]],exec:[['Χασάπης','Κάνε 50 εκτελέσεις',50,60],['Αριστοτέχνης','Κάνε 300 εκτελέσεις',300,200]],tnt:[['Πυροτεχνήματα','Ανατίναξε 25 ήρωες',25,80]],brk:[['Γενική καθαριότητα','Σπάσε 100 πράγματα',100,80]],rage:[['Θυμάμαι και θυμώνω','Μπες σε οργή 25 φορές',25,80]],ret:[['Αυτή τη φορά για πάντα','Φάε κάποιον που γύρισε να σε εκδικηθεί',1,50],['Λογαριασμοί κλειστοί','Φάε 10 που γύρισαν',10,150]],fb:[['Κακός εκλεκτός','Νίκησε έναν τελικό αρχηγό',1,50]],k_the:[['Ο Λαβύρινθος κέρδισε','Φάε τον Θησέα',1,80]],k_per:[['Ράγισε ο καθρέφτης','Φάε τον Περσέα',1,80]],k_her:[['Ο άθλος που δεν βγήκε','Φάε τον Ηρακλή',1,80]],k_ody:[['Ποιος τον έφαγε; Κανένας','Φάε τον Οδυσσέα',1,80]],perf:[['Κανείς δεν έμαθε ποτέ','Νίκησε χωρίς να ξεφύγει κανείς',1,200]],win5:[['Τρόμος με πτυχίο','Νίκησε σε βαθμό 5 ή πάνω',1,150]],own:[['Παρέα τεράτων','Ξύπνα 6 τέρατα',6,100],['Πανσπερμία','Ξύπνα 12 τέρατα',12,200],['Ολόκληρο το βιβλίο','Ξύπνα και τα 24 τέρατα',24,500]]};
sv.st=sv.st||{};sv.ac=sv.ac||{};let NEWS=[];
function missions(){sv.ms=(sv.ms||[]).filter(m=>MIS[m.k]&&m.p<m.n);let g=0;while(sv.ms.length<3&&g++<50){const k=pick(Object.keys(MIS));if(sv.ms.some(m=>m.k==k)||sv.lastM==k)continue;const l=Math.min(2,(sv.md||0)/6|0);sv.ms.push({k,n:MIS[k][1][l],p:0,w:MRW[l]})}}
missions();const mt=m=>MIS[m.k][0].replace('{n}',m.n);
function prize(t,w){sv.bones+=w;NEWS.push([t,w]);if(typeof toast=='function')toast(t+': +'+w+' κόκαλα')}
function chk(k){for(const[i,a]of(ACH[k]||[]).entries())if(!sv.ac[k+i]&&(k=='own'?Object.keys(sv.own).length:sv.st[k]||0)>=a[2]){sv.ac[k+i]=1;prize('«'+a[0]+'»',a[3])}}
st=(k,n=1)=>{sv.st[k]=(sv.st[k]||0)+n;for(const m of sv.ms)if(m.k==k&&m.p<m.n){m.p+=n;if(m.p>=m.n){sv.md=(sv.md||0)+1;sv.lastM=k;prize(mt(m),m.w)}}chk(k)};
'''
r("const save=()=>",MIS+"const save=()=>")
r("if(o.done)sv.done=o.done;","for(const k of['done','st','ac','ms','md','lastM','ret'])if(o[k])sv[k]=o[k];")
r("const vl=()=>","let toT;function toast(t){const e=$('toast');e.textContent=t;e.style.opacity=1;e.style.transform='none';clearTimeout(toT);toT=setTimeout(()=>{e.style.opacity=0;e.style.transform='translateY(-12px)'},2600);snd(660,990,.16,.1,'triangle');setTimeout(()=>snd(990,1320,.2,.1,'triangle'),130)}const vl=()=>")
r("</style>","#toast{position:fixed;left:50%;top:104px;margin-left:-160px;width:320px;text-align:center;background:#e9c13b;color:#241c1a;font-weight:800;font-size:16px;line-height:1.25;border-radius:8px;padding:9px 12px;opacity:0;transform:translateY(-12px);transition:.25s;pointer-events:none;z-index:9}\n#b_rage{position:absolute;left:-30px;top:52px;width:70px;height:70px;border-radius:50%;padding:4px;color:#ff5a3a;background:conic-gradient(#ff3b22 var(--p,0%),#ffffff26 0);touch-action:none}#b_rage i{display:grid;place-items:center;width:100%;height:100%;border-radius:50%;background:#1d1021}#b_rage svg{width:36px;height:36px;opacity:.55}#b_rage small{position:absolute;bottom:-4px;left:50%;transform:translateX(-50%);font-size:13px;line-height:1;background:#120c18;color:#fff;border-radius:5px;padding:3px 6px;font-style:normal}#b_rage.go_{box-shadow:0 0 26px #ff2a1a}#b_rage.go_ i{background:#c4141c;color:#fff}#b_rage.go_ svg{opacity:1}\n#rv{position:fixed;inset:0;pointer-events:none;opacity:0;background:radial-gradient(ellipse at 50% 45%,#0000 40%,#c80c0c99 100%)}\n.ms{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:4px 12px;padding:9px 0;border-top:1px solid #241c1a33;font-size:16px;line-height:1.3}.ms u{grid-column:1/-1;height:9px;border:2px solid var(--pink);text-decoration:none;display:block}.ms u i{display:block;height:100%;background:var(--red)}.ms b{font-weight:800}.ms.dn{opacity:.62}.ms span{white-space:nowrap}\n.tag{position:absolute;left:0;top:0;font:800 15px/1 \"Sofia Sans\",sans-serif;color:#ffd9c9;text-shadow:0 0 4px #000,0 1px 3px #000,0 0 8px #a00;white-space:nowrap;display:none}\n</style>")
r('<div class="scr" id="myth">','<div class="scr" id="miss"><div class="paper"><div class="lh"><h2>Αποστολές</h2><b id="msb"></b></div><div id="msl"></div><button class="go" id="msx" style="color:#fff;margin-top:14px">Πίσω</button></div></div>\n<div id="rv"></div><div id="toast" role="status"></div>\n<div class="scr" id="myth">')
r("'pause','myth']","'pause','myth','miss']");r("||$('myth').classList.contains('on')","||$('myth').classList.contains('on')||$('miss').classList.contains('on')")
r('<button id="mythb">Ο μύθος</button>','<span class="mbs"><button id="mythb">Ο μύθος</button><button id="missb">Αποστολές</button></span>')
r("#mythb{","#menu .mbs{display:flex;gap:6px}#mythb,#missb{")
r("$('myx').onclick=()=>menu();","$('myx').onclick=()=>menu();$('msx').onclick=()=>menu();\nfunction miss(){chk('own');missions();save();$('msb').textContent=bones(sv.bones);let h=sv.ms.map(m=>`<div class=\"ms\"><b>${mt(m)}</b><span>+${m.w}</span><u><i style=\"width:${Math.min(100,m.p/m.n*100)}%\"></i></u></div>`).join('');const A_=[];for(const k in ACH)ACH[k].forEach((a,i)=>A_.push([k,i,a]));const dn=A_.filter(q=>sv.ac[q[0]+q[1]]).length;h+=`<h2 style=\"margin-top:18px\">Επιτεύγματα ${dn}/${A_.length}</h2>`+A_.map(([k,i,a])=>{const v=k=='own'?Object.keys(sv.own).length:sv.st[k]||0,d=sv.ac[k+i];return`<div class=\"ms ${d?'dn':''}\"><span style=\"white-space:normal\"><b>${a[0]}</b><br>${a[1]}</span><span>${d?'Έγινε':'+'+a[3]}</span>${!d&&a[2]>1?`<u><i style=\"width:${Math.min(100,v/a[2]*100)}%\"></i></u>`:''}</div>`}).join('');$('msl').innerHTML=h;show('miss')}$('missb').onclick=miss;")
# ---------- κουμπί οργής
r("$('btns').innerHTML=AK.map(","$('btns').innerHTML='<button id=\"b_rage\" aria-label=\"Οργή\"><i><svg viewBox=\"0 0 24 24\" aria-hidden=\"true\">'+IC.flame+'</svg></i><small>Οργή</small></button>'+AK.map(")
r("const held={};","$('btns').addEventListener('pointerdown',e=>{if(e.target.closest('#b_rage')){e.preventDefault();berserk()}});const held={};")
r("const KM={","addEventListener('keydown',e=>{if(e.code=='KeyR'&&!paused)berserk()});const KM={")
r(" for(const a of AK){const b=$('b_'+a);b.querySelector"," {const b=$('b_rage'),v=m.rg>0?m.rg/8*100:G.rage;b.style.setProperty('--p',v+'%');b.classList.toggle('go_',G.rage>=100||m.rg>0)}$('rv').style.opacity=m.rg>0&&hud?.75+Math.sin(T*7)*.2:0;\n for(const a of AK){const b=$('b_'+a);b.querySelector")
# ---------- γραφικά
r("SH={war:","SH={the:0x2c5a9a,per:0xcfe0ea,her:0xa8762e,ody:0x7a2a22,war:");r("HK={boss:2.1,","HK={boss:2.1,the:1.95,per:1.95,her:2.3,ody:1.95,")
r("CN={war:","CN={the:['Θησέας'],per:['Περσέας'],her:['Ηρακλής'],ody:['Οδυσσέας'],war:")
s=s.replace("h.c=='boss'?3.2:1.9","FB(h.c)?3.2:1.9")
r("mon.scale.setScalar(1.22)","mon.scale.setScalar(rs_+=((m.rg>0?1.58:1.22)-rs_)*Math.min(1,dt*7))")
r("const QUAD=new Set","let rs_=1.22;const QUAD=new Set")
r("glow.intensity=curR==2?1:.5;","glow.intensity=m.rg>0?2.6:curR==2?1:.5;glow.color.setHex(m.rg>0?0xff1a0a:0xff5a22);if(m.rg>0&&!menu){for(let i=0;i<2;i++){const a=R()*6.28,q=.5+R()*.8;part(m.x+Math.cos(a)*q,.6+R()*2.6,m.z+Math.sin(a)*q,0,2.5+R()*2,0,.45,1.3,i?0xff2a10:0xff8a2a,-2)}}")
r(" // ήρωες\n for(const h of G.H){let v",""" // ό,τι σπάει
 for(const b of G.B){let v=BV.get(b.id);if(b.dead||menu){if(v){S.remove(v);BV.delete(b.id)}continue}if(!v){const D=ART.M.props,n='p'+b.k;v=new THREE.Group;for(const[a,m,e]of geoms(D,'props'))if(a==n){const x=new THREE.Mesh(e,VM[m]);x.castShadow=x.receiveShadow=true;v.add(x)}v.position.set(b.x,0,b.z);v.rotation.y=b.a;v.scale.setScalar(b.k=='tnt'?1.5:1.35);S.add(v);BV.set(b.id,v)}if(b.k=='tnt'&&R()<.12)part(b.x+.1,1.75,b.z,(R()-.5),1.5,(R()-.5),.3,.7,0xffc040,4)}
 for(const[id,v]of BV)if(!G.B.some(b=>b.id==id)){S.remove(v);BV.delete(id)}
 // ήρωες
 for(const h of G.H){let v""")
r("const HV=new Map,","const BV=new Map,HV=new Map,")
r("v.userData.c=h.c}const p=v.userData;","v.userData.c=h.c;if(h.rv){for(const[a,m,e]of geoms(ART.M.props,'props'))if(a=='gscar'){const x=new THREE.Mesh(e,VM[m]);v.userData.b.add(x)}}}const p=v.userData;if(h.c=='per')p.up=.35+Math.sin(T*3)*.1;if(h.mir>0&&R()<.7){const a=h.dir+(R()-.5)*1.6;part(h.x+Math.sin(a)*1.1,.6+R()*1.8,h.z+Math.cos(a)*1.1,0,.6,0,.35,1.1,0xdff0ff,0)}if(h.mode=='slam'){for(let i=0;i<3;i++){const a=R()*6.28;part(h.x+Math.cos(a)*3.7,.15,h.z+Math.sin(a)*3.7,0,.6,0,.3,1,0xff3b30,0)}}")
r("mk(v,'Cylinder',[.04,.04,.9,5],0xf3e6c6)","mk(v,'Cylinder',[.04,.04,.9,5],0xf3e6c6)")
# όνομα πάνω από όποιον γυρίζει
r(" sayT-=dt;const v=new THREE.Vector3;"," {const h=G.on&&L.find(h=>h.rv&&h.wait<=0),e=$('tag');if(h){const q=new THREE.Vector3(h.x,3.55,h.z).project(cam);e.textContent=h.rv.nm+(h.rv.n>1?', '+(h.rv.n+1)+'η φορά':'');e.style.display='block';e.style.transform=`translate(${(q.x+1)/2*VW}px,${(1-q.y)/2*VH}px) translate(-50%,-100%)`}else e.style.display='none'}\n sayT-=dt;const v=new THREE.Vector3;")
r('<div id="say">','<div class="tag" id="tag"></div><div id="say">') if '<div id="say">' in s else r('id="say"','id="say"')
# ---------- γεγονότα
r("{2:'Ο Σερ Καλπάκης!',5:'Η Γιατρίνα!',7:G.rank>9?'Δύο Εκλεκτοί!':'Ο Εκλεκτός!'}[G.wave]","{2:'Ο Σερ Καλπάκης!',5:'Η Γιατρίνα!',7:[...new Set(G.H.filter(h=>FB(h.c)).map(h=>CLS[h.c].n))].join(' και ')+'!'}[G.wave]")
r("msg({boss:'Έπεσε ο Εκλεκτός!',kni:'Έπεσε ο Σερ Καλπάκης!',doc:'Έπεσε η Γιατρίνα!'}[h.c])","msg('Έπεσε '+CLS[h.c].n.replace(/^Ο /,'ο ').replace(/^Η /,'η ')+'!')")
r("case'in':if(isB(h))talk(h,'in',1);","case'in':if(h.rv){talk(h,'ret',1);msg('Γύρισε '+(h.c=='heal'?'η ':'ο ')+h.rv.nm+'!',1700)}else if(isB(h))talk(h,'in',1);")
r(" case'bite1':",""" case'retd':setTimeout(()=>msg((h.c=='heal'?'Η ':'Ο ')+h.rv.nm+' δεν θα ξαναγυρίσει'),500);break;
 case'sp':talk(h,'sp',1);snd(500,1200,.25,.12,'triangle');break;
 case'mirror':burst(h.x,1.3,h.z,10,0xeaf6ff,5,.9);snd(2600,1700,.16,.14,'triangle');if(R()<.4)talk(h,'sp');break;
 case'puff':for(let i=0;i<22;i++)part(e.x+(R()-.5),.4+R()*1.6,e.z+(R()-.5),(R()-.5)*3,1+R()*2,(R()-.5)*3,.6,2.4,0x6a6670,0);snd(300,700,.18,.12,'',1);break;
 case'rage':msg('ΟΡΓΗ!',1100);sfx('roar',1,ROARP()*.8);sfx('roar',.8,ROARP()*.62,.05);ring(m.x,m.z,5,0xff2a1a,.6);ring(m.x,m.z,3,0xffa030,.45);burst(m.x,1.4,m.z,50,0xff3a1a,9,1.6);shake=.8;stop=.12;break;
 case'calm':snd(300,80,.5,.12,'sawtooth');break;
 case'brk':{const b=e.b,k=b.k;for(let i=0;i<16;i++)part(b.x,.5,b.z,(R()-.5)*7,2+R()*4,(R()-.5)*7,.8,1.6,k=='pot'?(i%3?0x8a4a26:0xe8dcc0):k=='meat'?(i%2?0x8a2a22:0x6b4526):0x7a3a1c,12);sfx('crack',.7,k=='pot'?1.5:.9);if(k=='pot')snd(1400,2100,.12,.1,'triangle');if(k=='meat'){sfx('chew',.5);for(let i=0;i<8;i++)part(m.x+R()-.5,1,m.z+R()-.5,0,2.4,0,.7,1,0x9dffb0,0)}break}
 case'bite1':""")
# ---------- εφημερίδα
r("7:'<p><b>Έρχεται ο Εκλεκτός.</b> Μαθαίνει την ώρα της μάχης και αλλάζει εξοπλισμό.</p>'}","7:''},FBT={boss:'Μαθαίνει την ώρα της μάχης και αλλάζει εξοπλισμό.',the:'Σε δένει με τον μίτο του. Μετά ορμάει με το σπαθί.',per:'Όταν σηκώνει την ασπίδα του, ό,τι του κάνεις γυρίζει πάνω σου. Περίμενε να την κατεβάσει.',her:'Χτυπάει το πάτωμα με το ρόπαλο. Βγες από τον κύκλο.',ody:'Πετάει τρία βέλη μαζί και αλλάζει θέση με τους φίλους του.'}")
r("${NEXT[G.wave]||''}","${NEXT[G.wave]||''}${G.wave==7?[...new Set(G.next.list.filter(FB))].map(c=>`<p><b>Έρχεται ${CLS[c].n.replace('Ο ','ο ')}.</b> ${FBT[c]}</p>`).join(''):''}${G.sworn&&!G.sworn.said?(G.sworn.said=1,`<p><b>${(G.sworn.c=='heal'?'Η ':'Ο ')+G.sworn.nm}</b> γλίτωσε με μια ουλή και ορκίστηκε να γυρίσει.</p>`):G.next&&G.next.ri>=0&&sv.ret?`<p>Λένε πως μαζί τους έρχεται <b>${(sv.ret.c=='heal'?'η ':'ο ')+sv.ret.nm}</b>. Σε θυμάται.</p>`:''}")
r("$('memo').textContent=own&&ms.length?","missions();$('memo').textContent=own&&ms.length?")
r("if(h.dead||h.out||h.wait>0){if(v)","if(menu||h.dead||h.out||h.wait>0){if(v)")
r("#mythb,#missb{","#mythb,#missb{white-space:nowrap;padding:0 11px!important;")
# προτιμάει ατάκες που έχουν φωνή
r("if(!p.length)p=L;const l=pick(p);","if(!p.length)p=L;const D=window.VO[c];if(sv.vo&&D&&R()<.85){const q=p.filter(l=>D[l[0]]);if(q.length)p=q;else{const w=L.filter(l=>D[l[0]]);if(w.length)p=w}}const l=pick(p);")
