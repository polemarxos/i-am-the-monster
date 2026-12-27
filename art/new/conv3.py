# τρίτο στάδιο: 20 τέρατα, 4 νέοι ήρωες, ατάκες με φωνή. index.html (από conv.py) -> index.html
import json
s=open('index.html').read()
def r(a,b,n=1):
    global s
    assert a in s,'ΛΕΙΠΕΙ: '+a[:110];s=s.replace(a,b,n)
def cut(a,b,new=''):
    global s
    i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
# ---------- κανόνες: τέρατα
r("const GEAR={",open('lands.js').read()+"const GEAR={")
r("hp:206,sp:5.4","hp:240,sp:5.4");r("d:15,L:3.7,W:.75","d:16.5,L:3.7,W:.8");r("hp:272,sp:4.25","hp:284,sp:4.25")
r("chew:['Αχόρταγο','{fire}: σε γιατρεύει διπλά και ξαναπεινάς πιο γρήγορα',['cycl']]","chew:['Αχόρταγο','{fire}: σε γιατρεύει διπλά και ξαναπεινάς πιο γρήγορα',kindM('fire','eat').filter(k=>MON[k].at.fire.heal!==0)]")
r("['drak','mino','medu']],","kindM('fire','swing','roar','gaze','pull','volley','pool')],")
r("fireG:['Μύλος','{fire}: τον στριφογυρίζεις διπλάσιο χρόνο',['drak']]","fireG:['Μύλος','{fire}: τον στριφογυρίζεις διπλάσιο χρόνο',kindM('fire','swing')]")
r("stompP:['Ρουφήχτρα','{stomp}: τους τραβάει πρώτα κοντά σου',['drak']]","stompP:['Ρουφήχτρα','{stomp}: τους τραβάει πρώτα κοντά σου',kindM('stomp','ring')]")
# ζημιά που τρως
r("function hurtM(d){const m=G.m;d*=DMG*(rk(3)?1.15:1);","""function hurtM(d,ty){const m=G.m,p=G.M.ps;if(ty=='arrow'&&p.arrow){ev('clang');return}d*=DMG*(rk(3)?1.15:1);if(p.hard&&ty!='tick')d=Math.max(1,d-p.hard);
 if(m.guard>0&&ty!='tick'){d*=.15;ev('clang');if(!G.ref){G.ref=1;const h=near(A.stomp.L||2.8);if(h&&h.gear!='stomp'){hit(h,'stomp',A.stomp.d);kick(h,5)}G.ref=0}}
 """)
r("m.hp-=0,hurtM(9*dt)","hurtM(9*dt,'tick')");r("if(mp_&&!rm.web)","if(mp_&&!rm.web&&!G.M.ps.lava&&!G.M.ps.fly)")
r("(mp_&&rm.web?.6:1)*dt;m.x+=ix*s","(mp_&&rm.web&&!G.M.ps.web&&!G.M.ps.fly?.6:1)*(G.M.ps.hunt&&live().some(h=>h.flee)?G.M.ps.hunt:1)*(m.net>0?0:1)*dt;m.x+=ix*s")
r("G.exc=Math.max(0,G.exc-dt);","G.exc=Math.max(0,G.exc-dt);m.guard=Math.max(0,(m.guard||0)-dt);m.net=Math.max(0,(m.net||0)-dt);if(G.M.ps.regen&&m.hp<m.max)m.hp=Math.min(m.max,m.hp+G.M.ps.regen*dt);")
r("hurtM(p.d);p.t=0;if(!G.on)return}","if(p.net){m.net=1.25;hurtM(2);ev('net')}else hurtM(p.d,'arrow');p.t=0;if(!G.on)return}")
r("G.bones+=(h.c=='boss'?30:isB(h)?10:1)*(1+.2*G.rank)","G.bones+=((h.c=='boss'?30:isB(h)?10:1)+(h.loot||0))*(1+(G.M.ps.bones||0))*(1+.2*G.rank)")
r("if(G.mut.amok)G.m.fast=2;","if(G.mut.amok||G.M.ps.amok)G.m.fast=2;if(h.c=='kam'&&!h.raised)boom(h);")
r("function kill(h){","""// το βαρέλι σκάει όπου πέσει ο μπουρλοτιέρης: χτυπάει φίλους και εχθρούς
function boom(h){ev('kaboom',{x:h.x,z:h.z});const m=G.m,own=h.self;for(const o of live())if(o!==h&&o.wait<=0&&!o.grab&&hyp(o.x-h.x,o.z-h.z)<2.7){const l=hyp(o.x-h.x,o.z-h.z)||1;o.kx=(o.x-h.x)/l*(isB(o)?2:7);o.kz=(o.z-h.z)/l*(isB(o)?2:7);daze(o,.8);raw(o,isB(o)?18:32)}if(m.y<1.2&&hyp(h.x-m.x,h.z-m.z)<2.3)hurtM(own?20:9)}
function kill(h){""")
# χτύπημα: πάθη των τεράτων, ο κλέφτης ξεγλιστράει μία φορά
r("let d=base*G.pw*(h.tired>0?1.5:1)","if(h.dg&&!h.grab&&!(h.stun>0)){h.dg=0;h.kx=(R()<.5?-1:1)*9;h.fi=1;h.dq=G.t;ev('dodge',{h});return false}\n let d=base*G.pw*(G.M.ps.rage?1+G.M.ps.rage*(1-G.m.hp/G.m.max):1)*(h.tired>0?1.5:1)")
r("else if(G.mut.clawV)heal(d*.12)}","else if(G.mut.clawV||G.M.ps.life)heal(d*((G.mut.clawV?.12:0)+(G.M.ps.life||0)))}if(G.M.ps.bleed&&a=='fire'&&!cn)h.burn=Math.max(h.burn,G.M.ps.bleed);")
r("{h.fear=t;h.fi=t+5;","{t*=G.M.ps.fear||1;h.fear=t;h.fi=t+5;")
r("G.exc=EXCD;","G.exc=EXCD*(G.M.ps.exc||1);");r("kill(h);heal(12);","kill(h);heal(12*(G.M.ps.excH||1));")
# επιθέσεις
r("}else m.cd[a]=Math.min(m.cd[a],1)}\n  const h=c.h;if(!h)break;if(h.dead||h.out)","}else{m.cd[a]=Math.min(m.cd[a],1);c.t=Math.max(c.t,D.dur-.2)}}\n  const h=c.h;if(!h)break;if(h.dead||h.out)")
r("const gr=c.kind=='swing'||c.kind=='eat';","const gr=c.kind=='swing'||c.kind=='eat'||c.kind=='carry';")
r("if(c.t>=D.dur&&!c.h){m.act=null;m.y=0}}","""if(c.t>=D.dur&&!c.h){m.act=null;m.y=0}}
const mspin=(ix,iz,v,dt)=>{G.m.x+=ix*v*dt;G.m.z+=iz*v*dt;push(G.m,.9)};""")
r("if(M.chew)m.cd[a]*=.7}else{h.exec=false;heal(5);","if(M.chew)m.cd[a]*=.7}else{h.exec=false;heal(D.heal===0?0:5);")
r("heal((M.chew?2:1)*(6+m.max*.02));","heal((M.chew?2:1)*(G.M.ps.eatH||1)*(D.heal===0?0:D.heal||6+m.max*.02));")
r("m.act={a,k:c.kind,","m.act={a,k:c.kind,ic:c.ic,")
r(" case'gaze':if(now)",""" case'flurry':{const i=c.i||0;if(i<D.nn&&c.t>=.07+i*(D.dur-.1)/D.nn){c.i=i+1;m.n3++;ev('bite1',{i});const x2=M.claw3&&m.n3%3==0?2:1;for(const h of live())if(inCone(h,D.L,D.W)&&!(h.cb&&h.cb==c.id_)){const cn=hit(h,a,D.d*x2);if(cn)h.cb=c.id_=c.id_||G.id++;kick(h,D.k)}}break}
 case'carry':{if(now){c.done=true;const h=prey(D.rng+.6);if(h&&h.gear=='fire'){hit(h,a,D.d*.5);hurtM(5);m.stun=.35;c.t=99}else if(h&&isB(h)){hit(h,a,D.d*.8);kick(h,5);c.t=D.dur}else if(h){h.grab=true;h.wind=0;h.kx=h.kz=0;c.h=h;ev('grab',{h})}else{m.cd[a]=Math.min(m.cd[a],1);c.t=D.dur}}
  const h=c.h;if(!h)break;if(h.dead){c.h=null;c.t=99;break}const k=Math.min(1,(c.t-D.hit)/(D.dur-D.hit));m.y=Math.sin(Math.min(1,k*1.15)*Math.PI*.5)*3.4;mspin(ix,iz,6.5,dt);h.x=m.x+Math.sin(m.dir)*.35;h.z=m.z+Math.cos(m.dir)*.35;h.gy=Math.max(0,m.y-.9);
  if(k>=1){c.h=null;h.grab=false;h.gy=0;const x=h.x,z=h.z;ev('boom',{x,z,r:D.r*fw,c:0xb8a890});h.la=a;hit(h,a,D.d);if(!h.dead)daze(h,1.4);for(const o of live())if(o!==h&&o.wait<=0&&hyp(o.x-x,o.z-z)<D.r*fw){if(!hit(o,a,D.d*.55)){daze(o,.9);const l=hyp(o.x-x,o.z-z)||1;o.kx=(o.x-x)/l*5;o.kz=(o.z-z)/l*5}}c.t=99}break}
 case'pull':if(now){c.done=true;const L=live().filter(h=>inCone(h,D.L*fw,D.W*fw)&&!h.grab).sort((p,q)=>hyp(p.x-m.x,p.z-m.z)-hyp(q.x-m.x,q.z-m.z)).slice(0,D.nn+(M.fireW?1:0));ev('rope',{L,c:D.c});for(const h of L)if(!hit(h,a,D.d)&&!h.dead){const dx=m.x-h.x,dz=m.z-h.z,l=hyp(dx,dz)||1,f=Math.max(0,l-1.9)*6.4*(isB(h)?.35:1);h.kx=dx/l*f;h.kz=dz/l*f;daze(h,D.st)}}break;
 case'volley':if(now){c.done=true;const n=D.nn+(M.fireW?2:0);for(let i=0;i<n;i++){const g=m.dir+(i/(n-1)*2-1)*D.W*.5;G.S.push({id:G.id++,x:m.x+Math.sin(g)*.8,z:m.z+Math.cos(g)*.8,vx:Math.sin(g)*D.v,vz:Math.cos(g)*D.v,t:D.L/D.v,d:D.d,a,st:D.st,c:D.c})}}break;
 case'guard':if(now){c.done=true;m.guard=D.t*sb;ev('guard')}break;
 case'spin':{mspin(ix,iz,D.v,dt);const q=c.t/.3|0;for(const h of live())if(h.wait<=0&&!h.grab&&!c.s.has(h.id+'_'+q)&&hyp(h.x-m.x,h.z-m.z)<D.L+(isB(h)?.4:0)){c.s.add(h.id+'_'+q);if(hit(h,a,D.d)){if(!h.dead&&h.gear==a){spiked();c.t=99;break}}else{daze(h,cs||.25);kick(h,3);if(M.charge2)m.cd[a]=Math.min(m.cd[a],D.cd/2)}}break}
 case'trap':if(now){c.done=true;G.Q.push({k:'web',x:c.tx,z:c.tz,r:D.r*sb,t:6,s:new Set,d:D.d,st:D.st,v:D.oil?1:D.ink?2:0,id:G.id++});ev('spit',{x:c.tx,z:c.tz,c:D.oil?0x3a2a10:D.ink?0x101018:0xe8e6dc})}break;
 case'gaze':if(now)""")
r("const r=D.L*fw;ev('boom',{x:m.x,z:m.z,r,c:0xffb45c,roar:1});blast(m.x,m.z,r,a,D.d,D.st,6)}","const r=D.L*(a=='fire'?fw:sb);ev('boom',{x:m.x,z:m.z,r,c:D.k?0xcfc8ba:0xffb45c,roar:1});blast(m.x,m.z,r,a,D.d,D.st,D.k||6);if(D.fear)panic(m.x,m.z,r,D.fear)}")
r("ev('crack',{x:m.x,z:m.z,dir:m.dir,L:D.L});","ev('crack',{x:m.x,z:m.z,dir:m.dir,L:D.L,W:D.W,wet:D.wet});")
r("G.Q.push({k:'acid',x:c.tx,z:c.tz,r:D.r*sb,","G.Q.push({k:'acid',a,x:c.tx,z:c.tz,r:D.r*(a=='fire'?fw:sb),")
r("hit(h,q.k=='lava'?'fire':'stomp',q.d||4)}}}","hit(h,q.a||'stomp',q.d||4)}}\n  if(q.k=='web')for(const h of live())if(h.wait<=0&&!q.s.has(h.id)&&!h.grab&&hyp(q.x-h.x,q.z-h.z)<q.r){q.s.add(h.id);if(!hit(h,'stomp',q.d)&&!h.dead){daze(h,q.st);h.kx=h.kz=0}}}")
r("q.k=='acid'&&h.gear!='stomp'&&","(q.k=='acid'||q.k=='web')&&h.gear!=(q.a||'stomp')&&")
r(" G.Q=G.Q.filter(q=>q.t>0);",""" for(const p of G.S){p.x+=p.vx*dt;p.z+=p.vz*dt;p.t-=dt;for(const h of live())if(p.t>0&&h.wait<=0&&!h.grab&&hyp(p.x-h.x,p.z-h.z)<.7+(isB(h)?.3:0)){p.t=0;if(!hit(h,p.a,p.d)&&!h.dead){daze(h,p.st);h.kx+=p.vx*.3;h.kz+=p.vz*.3}}for(const[a,b]of PIL)if(hyp(p.x-a,p.z-b)<.7)p.t=0}G.S=G.S.filter(p=>p.t>0);
 G.Q=G.Q.filter(q=>q.t>0);""")
s=s.replace("G.P=[];G.Q=[];","G.P=[];G.S=[];G.Q=[];");r("H:[],P:[],Q:[]","H:[],P:[],S:[],Q:[]")
r("m.act=null;m.stun=0;AK","m.act=null;m.stun=0;m.guard=m.net=0;AK")
r("*(M.trip?.6:1)*","*(M.trip?.6:1)*(G.M.ps.trip||1)*")
r("slow=(acid?(h.gear=='fire'?.35:.55):1)","slow=(acid?(h.gear=='fire'?.35:.55):1)*(h.song>0?1.2:1)*(G.M.ps.cold&&hyp(m.x-h.x,m.z-h.z)<4.5?G.M.ps.cold:1)")
# ---------- νέοι ήρωες
r("const daze=(h,t)=>{","const daze=(h,t)=>{if(h.dq===G.t)return;");r("function kick(h,f){","function kick(h,f){if(h.dq===G.t)return;")
r("G.Q.push({k:'spell',x:m.x+ix*1.2,z:m.z+iz*1.2,","ev('swing',{h});G.Q.push({k:'spell',x:m.x+ix*1.2,z:m.z+iz*1.2,");r("ev('heal',{h:w})","ev('heal',{h:w,by:h})")
r("heal:{hp:40,sp:2.6,keep:7},","heal:{hp:40,sp:2.6,keep:7},thf:{hp:38,sp:3.7,keep:1.25},bar:{hp:40,sp:2.6,keep:6.2},hun:{hp:46,sp:2.6,keep:5.2},kam:{hp:42,sp:3.3,keep:.6},")
cut("const WAVES=","const ROOMS=","""const WAVES=[['war','war','arc','scr'],['war','war','arc','arc','thf','scr'],['kni','war','arc','scr'],['war','war','war','kam','arc','arc','heal','scr'],
 ['war','war','war','hun','mag','mag','bar','heal','scr'],['doc','war','war','war','kam','arc','scr'],['war','war','war','thf','kam','mag','mag','hun','arc','bar','heal','scr'],['boss','war','war','arc','bar','heal']];
// κάθε παιχνίδι αλλάζει λίγο: κάποιοι απλοί έρχονται μεταμφιεσμένοι σε κάτι χειρότερο
const SWAPS={war:['thf','kam'],arc:['hun','thf'],mag:['arc','hun'],bar:['mag'],hun:['arc']};
""")
r("const n=G.wave,list=WAVES[n].slice();","const n=G.wave,list=WAVES[n].map((c,i)=>n>2&&SWAPS[c]&&R()<.18?SWAPS[c][R()*SWAPS[c].length|0]:c);")
r("list[i]!='scr'&&!CLS[list[i]].b)","list[i]!='scr'&&list[i]!='kam'&&!CLS[list[i]].b)")
r("kx:0,kz:0,side:","kx:0,kz:0,dg:c=='thf'?1:0,loot:0,song:0,side:")
r("h.c!='scr'&&h.coward&&","h.c!='scr'&&h.c!='kam'&&h.coward&&")
r("if(!h.flee&&!isB(h)&&fight<=1","if(!h.flee&&!isB(h)&&h.c!='kam'&&fight<=1")
r("h.cd-=dt;h.mv=0;","h.song=Math.max(0,h.song-dt);h.cd-=dt*(h.song>0?1.5:1);h.mv=0;if(h.fuse){h.fuse-=dt;if(h.fuse<=0){h.fuse=.01;h.hp=0;h.la=0;h.self=1;kill(h);if(!G.on)return;continue}}")
r("if(h.fear>0){h.fear-=dt;","if(h.fear>0&&h.fuse)h.fear=0;if(h.fear>0){h.fear-=dt;")
r("   if(h.c=='war'&&d<1.95)","""   if(h.c=='kam'&&d<2&&!h.fuse){h.fuse=.95;h.cd=9;ev('fuse',{h})}
   if(h.c=='thf'&&d<1.9){h.wind=.3;h.cd=1.9}
   if(h.c=='bar'){h.cd=4.4;h.wind=.3;const F=L.filter(o=>o!==h&&!o.dead&&o.wait<=0&&!o.flee&&hyp(o.x-h.x,o.z-h.z)<7.5);if(F.length){for(const o of F){o.song=3.2;o.fear=0}ev('song',{h})}else h.cd=1}
   if(h.c=='hun'&&d<8){h.wind=.6;h.cd=5.2}
   if(h.c=='war'&&d<1.95)""")
r("ev('swing',{h});if(!G.on)return}continue}","if(h.c=='hun')G.P.push({id:G.id++,net:1,x:h.x,z:h.z,vx:dx/d*8.5,vz:dz/d*8.5,t:1.3,d:2});if(h.c=='thf'&&d<2.3&&m.y<1){hurtM(4+G.wave*.3);if(!G.on)return;if(G.bones>=1){const b=Math.min(3,Math.floor(G.bones));G.bones-=b;h.loot+=b;ev('steal',{h,b})}if(h.loot>=6&&!h.flee){h.flee=true;ev('flee',{h})}}\n    ev('swing',{h});if(!G.on)return}continue}")
r("Object.assign(o,{dead:false,raised:true,","Object.assign(o,{dead:false,raised:true,fuse:0,")
r("const o=G.H.find(o=>o.dead&&o.c!='scr'&&!isB(o))","const o=G.H.find(o=>o.dead&&o.c!='scr'&&o.c!='kam'&&!isB(o))")
r('HPK=1.95,HPN=.19,DMG=1.4','HPK=2,HPN=.195,DMG=1.43')
exec(open('conv4.py').read())
open('index.html','w').write(s)
