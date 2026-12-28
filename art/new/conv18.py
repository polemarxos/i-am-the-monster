# δέκατο έβδομο στάδιο: αρχηγοί με δεύτερη φάση, και κατάρες στα μπουντρούμια
r("function kill(h){if(h.dead)return;","""// δεύτερη φάση στα μισά: [μήνυμα, δύο νέα κόλπα, χρώμα]
const P2={boss:['Ο Εκλεκτός θύμωσε. Δεν παίζει πια με τους κανόνες',['cross','hop3'],0xffe08a],the:['Ο Θησέας πέταξε το κουβάρι',['nets','line'],0xd8c0ff],per:['Ο Περσέας φόρεσε τα φτερωτά σανδάλια',['hop3','fan'],0x9ae0ff],her:['Ο Ηρακλής θύμωσε. Τώρα θέλει να σε πιάσει στα χέρια',['grab','ring'],0xffb060],ody:['Ο Οδυσσέας τέντωσε το τόξο που δεν λυγίζει κανείς',['volley','fan'],0xffd070],
dig:['Ο Διγενής θυμήθηκε πώς πάλεψε με τον Χάρο',['grab','cross'],0xff9060],zet:['Ο Ζήτης σήκωσε καταιγίδα',['pull','hop3'],0x9adcff],mdi:['Η Μήδεια άδειασε όλα τα φιαλίδια',['volley','ring'],0x7dff6a],vid:['Ο Βίνταρ έβγαλε το παπούτσι που σκίζει λύκους',['line','cross'],0xb0c8ff],bru:['Το λιοντάρι του Μπρούντσβικ ακούει',['ring','grab'],0xffc040],
mom:['Ο Μομοτάρο έφαγε το τελευταίο του γλυκό',['line','hop3'],0xff9ac0],rai:['Ο Ράικο τράβηξε το δεύτερο σπαθί',['cross','fan'],0xe8e2d0],zho:['Ο Ζονγκ Κούι άνοιξε την πύλη των δαιμόνων',['nets','volley'],0xff5040],ros:['Ο Ροστάμ δεν χάνει δεύτερη φορά',['grab','line'],0xffb070],stn:['Ο Σέτνε διάβασε την απαγορευμένη σελίδα',['volley','cross'],0xffd060],
iva:['Ο Ιβάν βρήκε την καρδιά μέσα στο αυγό',['ring','hop3'],0xff7060],hei:['Ο Χέιτσι-Εϊμπίμπ δεν πεθαίνει τόσο εύκολα',['ring','volley'],0xffa050],unp:['Ο Ουναπού παίζει την τελευταία μπάλα',['fan','line'],0x5affc0],beo:['Ο Μπέογουλφ θέλει να παλέψετε με γυμνά χέρια',['grab','ring'],0xc0d8ff],tel:['Ο Τέλλος βάζει δύο βέλη στο τόξο',['fan','volley'],0xffffff],gsr:['Ο Γκέσαρ κάλεσε το χιόνι',['line','ring'],0xe0f0ff],bas:['Ο βασιλιάς θυμήθηκε ότι ξέρει να πολεμάει',['cross','ring'],0xffd040]},
ph2=h=>{h.p2=1;h.hp=Math.max(h.hp,h.max*.5);h.inv=1.5;h.wind=0;h.mode='';h.dash=0;h.hop=null;h.stun=0;h.stone=0;h.burn=0;h.grab=false;h.flee=false;h.g2=2.4;h.sp*=1.18;const m=G.m,dx=m.x-h.x,dz=m.z-h.z,l=hyp(dx,dz)||1;if(l<4){m.x=clamp(m.x+dx/l*2.2,-6,6);m.z=clamp(m.z+dz/l*2.2,-8,8)}ev('ph2',{h})},
zn=(h,x,z,r,t,d,o)=>{if(Math.abs(x)<6.8&&Math.abs(z)<9)G.Z.push(Object.assign({x,z,r,t,d,by:h,st:0},o))},
p2mv=(h,k)=>{const m=G.m,dx=m.x-h.x,dz=m.z-h.z,d=hyp(dx,dz)||1,a0=Math.atan2(dx,dz),arr=(g,v,q)=>G.P.push({id:G.id++,x:h.x,z:h.z,vx:Math.sin(g)*v,vz:Math.cos(g)*v,t:2,d:q||8});
 if(k=='line')for(let i=1;i<9;i++)zn(h,h.x+Math.sin(a0)*i*1.55,h.z+Math.cos(a0)*i*1.55,1.05,.75+i*.07,14);
 if(k=='cross')for(let q=0;q<4;q++)for(let i=1;i<7;i++)zn(h,h.x+Math.sin(a0+q*1.571)*i*1.6,h.z+Math.cos(a0+q*1.571)*i*1.6,1,.85+i*.06,13);
 if(k=='ring'){for(let i=0;i<7;i++)zn(h,h.x+Math.sin(i*.898)*2.1,h.z+Math.cos(i*.898)*2.1,1.15,.8,14);for(let i=0;i<12;i++)zn(h,h.x+Math.sin(i*.524)*5,h.z+Math.cos(i*.524)*5,1.2,1.45,14)}
 if(k=='volley')for(let i=0;i<9;i++)zn(h,i?clamp(m.x+(R()-.5)*9,-6,6):m.x,i?clamp(m.z+(R()-.5)*9,-8,8):m.z,1.3,.95+i*.13,10,{sk:1});
 if(k=='fan')for(let i=-4;i<5;i++)arr(a0+i*.2,9.5);
 if(k=='nets')for(const i of[-.35,0,.35])G.P.push({id:G.id++,net:2,x:h.x,z:h.z,vx:Math.sin(a0+i)*11,vz:Math.cos(a0+i)*11,t:1,d:2});
 if(k=='hop3'){h.h3=3}
 if(k=='grab'&&d<9){h.wind=.6;h.mode='dash';h.gr=1}
 if(k=='pull'){h.pl=1.5;ev('boom',{x:h.x,z:h.z,r:5,c:0x9adcff,roar:1})}
 ev('sp',{h})},
p2st=(h,dt)=>{const m=G.m;if(h.inv>0){h.inv-=dt;return true}
 if(h.hold>0){h.hold-=dt;h.hn-=dt;if(m.rg>0||m.y>1||hyp(m.x-h.x,m.z-h.z)>3){h.hold=0;return false}m.net=Math.max(m.net,.2);if(h.hn<=0){h.hn=.33;hurtM(7);ev('boom',{x:m.x,z:m.z,r:1,c:0xff5030,roar:1})}return true}
 if(h.pl>0){h.pl-=dt;const dx=h.x-m.x,dz=h.z-m.z,l=hyp(dx,dz)||1;if(l>1.6&&!(m.rg>0)){m.x+=dx/l*3.4*dt;m.z+=dz/l*3.4*dt}if(h.pl<=0)p2mv(h,'ring');return true}
 if(h.h3>0&&!h.hop&&!(h.wind>0)){h.h3--;h.hop={x:h.x,z:h.z,tx:clamp(m.x,-5.8,5.8),tz:clamp(m.z,-7.5,8),t:.12};G.Z.push({x:h.hop.tx,z:h.hop.tz,r:2,t:.93,d:12,by:h,st:.2});return false}
 h.g2-=dt;if(h.g2<=0&&!(h.wind>0)&&!(h.dash>0)&&!h.hop){h.g2=4.6;h.i2=(h.i2||0)+1;p2mv(h,P2[h.c][1][h.i2%2])}return false},
// κατάρες: κάθε μία δίνει ένα κρανίο παραπάνω στη νίκη
CU={heal:['Ανοιχτή πληγή','Δεν γιατρεύεσαι ανάμεσα στις παρέες'],twob:['Διπλοί αρχηγοί','Στην τελευταία παρέα έρχεται και δεύτερος ήρωας των μύθων'],dark:['Τυφλή νύχτα','Βλέπεις μόνο λίγο γύρω σου'],glass:['Γυάλινο δέρμα','Παθαίνεις 40% πιο πολλή ζημιά'],rage:['Κρύο αίμα','Η οργή δεν γεμίζει'],swarm:['Ορδή','Τρεις ήρωες παραπάνω σε κάθε παρέα'],mem:['Σε ξέρουν','Ξεκινάνε με εξοπλισμό για όλες τις επιθέσεις σου'],clock:['Θυμωμένος ουρανός','Μετά από 35 δευτερόλεπτα σε κάθε παρέα πέφτουν κεραυνοί πάνω σου']},cu_=k=>!!(G&&G.cu&&G.cu.includes(k));
function kill(h){if(h.dead)return;if(P2[h.c]&&!h.p2&&!G.tu){ph2(h);return}""")
r("function raw(h,d){","function raw(h,d){if(h.inv>0)return;")
r("function sdm(h,f,g){if(h.dead||h.out","function sdm(h,f,g){if(h.dead||h.inv>0||h.out")
import re as _re
_m=_re.search(r"\nfunction hit\(([^)]*)\)\{",s);s=s[:_m.end()]+"if(h.inv>0)return false;"+s[_m.end():]
r("  // ο Εκλεκτός αλλάζει εξοπλισμό","  if(P2[h.c]&&!h.p2&&h.hp<h.max*.5&&!h.grab&&!G.tu)ph2(h);if(h.p2&&p2st(h,dt)){if(!G.on)return;continue}if(!G.on)return;\n  // ο Εκλεκτός αλλάζει εξοπλισμό")
r("h.hd=true;hurtM(h.c=='kni'?17:21);if(!G.on)return}","h.hd=true;if(h.gr&&!(m.rg>0)){h.gr=0;h.hold=1.35;h.hn=.1;h.dash=0}else hurtM(h.c=='kni'?17:21);if(!G.on)return}")
# κατάρες στους κανόνες
r("heal(G.m.max*(rk(5)||G.dg==6?.14:.28));","if(!cu_('heal'))heal(G.m.max*(rk(5)||G.dg==6?.14:.28));")
r("const rg=v=>{if(!(G.m.rg>0))","const rg=v=>{if(!(G.m.rg>0)&&!cu_('rage'))")
r("d*=DMG*(rk(3)?1.15:1)","d*=DMG*(cu_('glass')?1.4:1)*(rk(3)?1.15:1)")
r("dgList=(d,n)=>{","dgList=(d,n)=>{const L=dgL0(d,n),e=DG[d][4];if(cu_('swarm'))for(let i=0;i<3;i++)L.push(e[(n+i)%e.length]);if(cu_('twob')&&n==7)L.unshift(pickB(DG[d][5]));return L},pickB=x=>{const L=ALLB.filter(q=>!x.includes(q));return L[R()*L.length|0]},dgL0=(d,n)=>{")
r("G.bones+=4*(1+.2*G.rank);","if(cu_('mem'))for(const a of AK)G.know[a]=Math.max(1,G.know[a]);G.bones+=4*(1+.2*G.rank);")
r("else if(G.on&&!live().length){G.on=false;endWave()}","else if(G.on&&cu_('clock')&&G.wt>35&&(G.ck=(G.ck||0)-dt)<=0){G.ck=2.6;for(let i=0;i<3;i++)G.Z.push({x:clamp(m.x+(i?(R()-.5)*6:0),-6,6),z:clamp(m.z+(i?(R()-.5)*6:0),-8,8),r:1.35,t:1+i*.2,d:10,by:{c:'zet'},st:0,sk:1})}else if(G.on&&!live().length){G.on=false;endWave()}")
r("skl(1);","skl(1+(G.cu?G.cu.length:0));if(G.cu&&G.cu.length){st('cu',G.cu.length);if(G.cu.length>4)st('cu5')}")
r("cyc:[['Πάλι από την αρχή'","cu:[['Καταραμένο','Νίκησε με 10 κατάρες συνολικά',10,150]],cu5:[['Σαν να μην έφταναν','Νίκησε με 5 κατάρες μαζί',1,700]],cyc:[['Πάλι από την αρχή'")
# ---- εικόνα
r("G.xk=DK[G.dg]+FMK*fm_();","G.xk=DK[G.dg]+FMK*fm_();G.cu=(sv.cu||[]).slice();if(cu_('mem'))for(const a of AK)G.know[a]=Math.max(1,G.know[a]);")
r(" case'sp':"," case'ph2':{const h=e.h,c=P2[h.c][2];msg(P2[h.c][0],2600);slm=.8;shake=1;wfl=.45;sfx('roar',.7,1.25);snd(90,320,1.1,.35,'sawtooth');ring(h.x,h.z,4.2,c,.7);for(let i=0;i<46;i++){const a=R()*6.3,v=2+R()*5;part(h.x,1+R()*1.6,h.z,Math.sin(a)*v,2+R()*5,Math.cos(a)*v,1,.9,R()<.6?c:0xffffff,3)}talk(h,'sp',1);break}\n case'sp':")
r("const st_=h.stone>0;","if(h.p2&&!h.dead){const k=v.userData.k2=(v.userData.k2||1)+(1.16-(v.userData.k2||1))*.12;v.scale.setScalar(k);if(R()<.75)part(h.x+(R()-.5)*1.1,.3+R()*2,h.z+(R()-.5)*1.1,0,1.8+R()*1.4,0,.7,.75,P2[h.c][2],-1)}const st_=h.stone>0;")
r("</style>","#dark{position:fixed;inset:0;pointer-events:none;background:radial-gradient(circle at 50% 46%,#0000 17%,#000c 40%,#000 62%)}#dark[hidden]{display:none}#cub{width:100%;min-height:48px;border:0;border-radius:8px;margin:0 0 10px;background:#5a1414;color:#fff;font:800 18px 'Sofia Sans',sans-serif}#cul{display:grid;gap:7px;margin-bottom:14px}#cul[hidden]{display:none}#cul button{display:grid;grid-template-columns:1fr auto;gap:2px 10px;text-align:left;border:2px solid #0003;border-radius:8px;background:#fff6;color:#241c1a;padding:9px 12px;font:400 14.5px/1.3 'Sofia Sans',sans-serif}#cul b{font-weight:800;font-size:16px}#cul span{grid-column:1/3}#cul em{font-style:normal;font-weight:800;color:#a01c1c}#cul .on{background:#5a1414;color:#fff;border-color:#5a1414}#cul .on em{color:#ffb0a0}\n</style>")
_i=s.index('</canvas>')+9;s=s[:_i]+'<div id="dark" hidden></div>'+s[_i:]
r('<div id="dgl"></div>','<button id="cub"></button><div id="cul" hidden></div><div id="dgl"></div>')
r("function dung(){show('dung');","""let cuO=false;function curses(){const L=sv.cu=(sv.cu||[]).filter(k=>CU[k]);$('cub').textContent=L.length?`Κατάρες: ${L.length}, +${skN(L.length)} στη νίκη`:'Κατάρες: πιο δύσκολα, πιο πολλά κρανία';$('cul').hidden=!cuO;$('cul').innerHTML=Object.keys(CU).map(k=>`<button data-k="${k}" class="${L.includes(k)?'on':''}" aria-pressed="${L.includes(k)}"><b>${CU[k][0]}</b><em>+1 κρανίο</em><span>${CU[k][1]}</span></button>`).join('');$('cub').onclick=()=>{cuO=!cuO;curses()};$('cul').querySelectorAll('button').forEach(b=>b.onclick=()=>{const k=b.dataset.k;sv.cu=L.includes(k)?L.filter(q=>q!=k):[...L,k];save();snd(L.includes(k)?420:180,L.includes(k)?200:90,.25,.14,'sawtooth');curses()})}
function dung(){show('dung');curses();""")
r("mp.eye.forEach((e,i)=>e.material.opacity=","{const q=menu||!G.on||!cu_('dark');if($('dark').hidden!=q)$('dark').hidden=q}mp.eye.forEach((e,i)=>e.material.opacity=")
