import re
s=open('old.html').read()
def r(a,b,n=1):
    global s
    assert a in s,'ΛΕΙΠΕΙ: '+a[:90];s=s.replace(a,b,n)
def cut(a,b,new=''):
    global s
    i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
# ================= κανόνες
cut("  fire:{n:'Φωτιά'","  stomp:{n:'Ποδάρα'","  fire:{n:'Άρπαγμα',ic:'grab',kind:'swing',cd:4.6,dur:.85,hit:.16,d:15,L:3,rng:2.6,head:'Αρπάζει έναν και χτυπάει τους άλλους με αυτόν!',say:['Με χρησιμοποίησε για ρόπαλο!','Άσ’ τον κάτω! Όχι πάνω μου!'],sw:'Αρπάζεις; Έχω καρφιά στην ασπίδα.'},\n")
r("sh:'αντιπυρικές ασπίδες'","sh:'ασπίδες με καρφιά'");r("claw:'Με τη φωτιά γίνονται φούρνοι.'","claw:'Οι βαριές αρματωσιές είναι τέλειο ρόπαλο: άρπαξέ τους.'")
r("d:'Ισορροπημένο. Καλό για αρχή.'","d:'Σκίζει με τα νύχια και χτυπάει τους ήρωες με τους φίλους τους.'")
cut("  fire:{n:'Ακτίνα'","  stomp:{n:'Βράχος'","  fire:{n:'Μπουκιά',ic:'bite',kind:'eat',cd:7,dur:1.15,hit:.22,d:80,L:3,rng:2.7,head:'Τρώει κόσμο!',say:['Τον έφαγε! Ολόκληρο!','Εγώ είμαι όλο κόκαλα!'],sw:'Πεινάς; Έχω καρφιά στην ασπίδα.'},\n")
r("sh:'καθρέφτες',hp:272","sh:'ασπίδες με καρφιά',hp:272");r("claw:'Με την ακτίνα λιώνουν.'","claw:'Οι αρματωσιές ανοίγουν σαν κονσέρβες: φάε τους.'")
r("d:'Αργός και βαρύς. Πετάει βράχους και πέφτει πάνω τους από ψηλά.'","d:'Αργός και βαρύς. Τρώει ήρωες για να γιατρευτεί και πετάει βράχους.'")
r("fireG:['Πίσσα','{fire}: το πάτωμα μένει να καίει',['drak','cycl']],fireW:['Παραπάνω απ’ όλα','{fire}: πιάνει 30% μεγαλύτερο χώρο']","fireG:['Μύλος','{fire}: τον στριφογυρίζεις διπλάσιο χρόνο',['drak']],chew:['Αχόρταγο','{fire}: σε γιατρεύει διπλά και ξαναπεινάς πιο γρήγορα',['cycl']],fireW:['Παραπάνω απ’ όλα','{fire}: πιάνει 30% μεγαλύτερο χώρο',['drak','mino','medu']]")
r("const t=near(c.kind=='ring'","const gr=c.kind=='swing'||c.kind=='eat';const t=gr?prey(c.rng+1.4):near(c.kind=='ring'")
r("function attack(a){","""// ποιον αρπάζει: πρώτα όποιον δεν έχει καρφιά στην ασπίδα, μετά τον πιο κοντινό
function prey(r){let b=null,bs=1e9;for(const h of live()){if(h.wait>0||h.grab)continue;const d=hyp(h.x-G.m.x,h.z-G.m.z);if(d>r)continue;const q=d+(h.gear=='fire'?9:0)+(isB(h)?4:0);if(q<bs){bs=q;b=h}}return b}
function toss(h,f,up){const m=G.m;h.grab=false;h.kx=Math.sin(m.dir)*f;h.kz=Math.cos(m.dir)*f;h.th=.5;h.ts=new Set([h.id]);h.air=.6;daze(h,1)}
function attack(a){""")
cut(" case'cone':case'beam':"," case'gaze':",""" case'swing':case'eat':{const eat=D.kind=='eat';if(now){c.done=true;const h=prey(D.rng+.6);
   if(h&&h.gear=='fire'){hit(h,a,D.d);hurtM(5);m.stun=.35;c.t=99}
   else if(h&&isB(h)){hit(h,a,eat?D.d*.45:D.d*1.5);kick(h,5);c.t=Math.max(c.t,D.dur-.25)}
   else if(h){h.grab=true;h.wind=0;h.kx=h.kz=0;c.h=h;c.d0=m.dir;ev('grab',{h,eat})}else m.cd[a]=Math.min(m.cd[a],1)}
  const h=c.h;if(!h)break;if(h.dead||h.out){c.h=null;if(!eat)c.t=99;break}
  if(eat){h.x=m.x+Math.sin(m.dir)*1.2;h.z=m.z+Math.cos(m.dir)*1.2;
   if(!c.bit&&c.t>.62){c.bit=true;const b=h.hp;h.exec=true;hit(h,a,D.d);if(h.dead){heal((M.chew?2:1)*(6+m.max*.02));ev('rip',{h});panic(m.x,m.z,4.5,1.2);if(M.chew)m.cd[a]*=.7}else{h.exec=false;heal(5);toss(h,9)}c.h=null}}
  else{const T=M.fireG?2:1,k=Math.min(1,(c.t-D.hit)/((D.dur-D.hit)*T));m.x+=ix*dt*2.4;m.z+=iz*dt*2.4;push(m,.9);m.dir=c.d0+k*Math.PI*2*(M.fireG?3:1.5);const r=1.9*fw;h.x=clamp(m.x+Math.sin(m.dir)*r,-X+.4,X-.4);h.z=clamp(m.z+Math.cos(m.dir)*r,-Z+.4,Z-.4);
   const q=(m.dir-c.d0)/(Math.PI*2)|0;for(const o of live())if(o!==h&&o.wait<=0&&!o.grab&&!c.s.has(o.id+'_'+q)&&hyp(o.x-m.x,o.z-m.z)<D.L*fw+(isB(o)?.4:0)&&adiff(Math.atan2(o.x-m.x,o.z-m.z),m.dir)<.7){c.s.add(o.id+'_'+q);if(!hit(o,a,D.d)){kick(o,6);daze(o,.5)}raw(h,D.d*.35);if(h.dead){ev('kill2',{h});c.h=null;c.t=99;return}}
   if(k<1&&M.fireG)c.t=Math.min(c.t,D.dur-.01+0*(c.w=(c.w||0)+dt)),c.t=c.w>D.dur?D.dur:c.t;
   if(k>=1||c.t+dt>=D.dur&&!M.fireG){c.h=null;const t=live().filter(o=>o!==h&&o.wait<=0).sort((p,q)=>hyp(p.x-m.x,p.z-m.z)-hyp(q.x-m.x,q.z-m.z))[0];m.dir=t?Math.atan2(t.x-m.x,t.z-m.z):c.d0;h.x=m.x+Math.sin(m.dir)*1.5;h.z=m.z+Math.cos(m.dir)*1.5;hit(h,a,D.d*1.4);if(!h.dead){toss(h,17);ev('toss',{h})}c.t=99}}break}
""")
# μύλος: απλός χρόνος
cut("   if(k<1&&M.fireG)c.t=","   if(k>=1","");r("const T=M.fireG?2:1,k=Math.min(1,(c.t-D.hit)/((D.dur-D.hit)*T))","const k=Math.min(1,(c.t-D.hit)/((D.dur-D.hit)*(M.fireG?2:1)))");r("if(k>=1||c.t+dt>=D.dur&&!M.fireG){c.h=null","if(k>=1){c.h=null")
r("if(c.t>=D.dur){m.act=null;m.y=0}}","if(c.t>=D.dur&&!c.h){m.act=null;m.y=0}}")
r("if(h.grab){h.mv=1;h.hurt=0;continue}","if(h.grab&&!(m.act&&m.act.h===h))h.grab=false;if(h.grab){h.mv=1;h.hurt=0;continue}if(h.th>0){h.th-=dt;for(const o of L)if(!o.dead&&o.wait<=0&&!o.grab&&!h.ts.has(o.id)&&hyp(o.x-h.x,o.z-h.z)<1.15){h.ts.add(o.id);hit(o,'fire',9);daze(o,.7);kick(o,4)}if(h.dead)continue}")
# ================= γραφικά
r("<body>","<body>\n<script src=\"art/base.js\"></script>")
r("#hud{position:fixed;inset:0;pointer-events:none}","#hud{position:fixed;inset:0;pointer-events:none}\n#vg{position:fixed;inset:0;pointer-events:none;background:radial-gradient(ellipse at 50% 45%,#0000 52%,#000000b8 100%)}.arr{position:absolute;left:0;top:0;width:34px;height:34px;display:none;filter:drop-shadow(0 2px 2px #000)}.arr svg{display:block}")
r('<div id="hud">','<div id="vg"></div><div id="hud"><div class="arr"></div><div class="arr"></div><div class="arr"></div>')
cut("const S=new THREE.Scene;","const lc=c=>",open('scene.js').read().split('//##1\n')[1].split('//##')[0])
cut("// πάτωμα με πλάκες","// παγίδες και νυχτερίδα",open('scene.js').read().split('//##2\n')[1].split('//##')[0])
cut("// θρόνος και κόκαλα","// --- ήρωες\n",open('scene.js').read().split('//##3\n')[1].split('//##')[0])
cut("const SKIN=[0xe8b48c"," p.ring=mk(g,'Ring'",open('scene.js').read().split('//##4\n')[1].split('//##')[0])
cut(" if(isB(h)){const k={boss:1.75","const HV=new Map",open('scene.js').read().split('//##5\n')[1].split('//##')[0])
cut("// κρανία σε παλούκια","let shake=0")
r("for(let i=0;i<24;i++)mk(TR.spike,'Cone',[.1,.6,6],0xb9c2cf","for(let i=0;i<24;i++)mk(TR.spike,'Cone',[.07,.62,7],0x6d747e")
r("[3.5,.24,.16],0x7a4a24","[3.5,.24,.16],0x3a2416");s=s.replace("0x4a2c5e","0x15101a").replace("0x6b3f86","0x2a1c28")
exec(open('conv2.py').read())
open('index.html','w').write(s)

exec(open('conv3.py').read())
