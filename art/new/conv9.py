# όγδοο στάδιο: επίθεση στο κάστρο, καιρός
r(" {n:'Το χωριό',pil:[],pit:[]}];"," {n:'Το χωριό',pil:[],pit:[]},\n {n:'Το κάστρο',pil:[],pit:[]}];")
r("gsr:{hp:640,","bas:{hp:820,sp:2.7,keep:1.7,b:1,f:22,n:'Ο Βασιλιάς'},gsr:{hp:640,");r("gsr:['call','rain']}","gsr:['call','rain'],bas:['call','slam']}");r("gsr:['war','arc']}","gsr:['war','arc'],bas:['war','kam']}")
# κάθε πέμπτος στόχος είναι κάστρο
r("function village(mon,lv){","""const CNAMES=['Κάστρο του Κοτόπουλου','Πέτρινη Μύτη','Κάστρο της Πεθεράς','Αετοφωλιά','Κάστρο με Θέα'],isC=l=>l%5==0,tName=l=>isC(l)?CNAMES[(l/5-1)%5]+(l>25?' '+(Math.ceil(l/25)):''):vName(l-Math.floor(l/5));
function castle_(mon,lv){fresh(mon,0);G.vil={lv,par:0,nx:12,bell:99,cas:1};G.rank=0;G.room=10;PIL=[];const m=G.m;m.x=0;m.z=7;const f=(1+.045*(lv-1))*(VBF[mon]||2)*.8;
 const L=[['cto',-5,-1.2,0,105,1.15],['cto',5,-1.2,0,105,1.15],['cwa',-2.95,-1.2,0,60,1.15],['cwa',2.95,-1.2,0,60,1.15],['cga',0,-1.2,0,95,1.25],['cto',-5,-6.6,.4,105,1.15],['cto',5,-6.6,-.4,105,1.15],['cke',0,-5.9,0,270,1.9]];
 for(const[k,x,z,a,h,rd]of L)G.B.push({id:G.id++,r:10,k,x,z,a,hp:h*f,max:h*f,rad:rd,cd:2+R()*2});
 for(const[k,x,z]of[['tnt',-2.6,1.2],['meat',3.4,3.4],['pot',-4.6,3.6],['tnt',2.6,-3.6],['meat',-3.6,-3.8],['meat',-2.2,4.6]])G.B.push({id:G.id++,r:10,k,x,z,a:R()*6});
 for(let i=0;i<4;i++)put_(i<2?'war':'arc',{x:-3+i*2,z:1+R()*2});G.on=true;ev('vil')}
function village(mon,lv){if(isC(lv))return castle_(mon,lv);""")
r("const V=G.vil;V.nx-=dt;","""const V=G.vil;V.nx-=dt;if(V.cas){for(const b of G.B)if(b.k=='cto'&&!b.dead&&(b.cd-=dt)<=0){b.cd=4+R()*1.6;const m=G.m,dx=m.x-b.x,dz=m.z-b.z,d=hyp(dx,dz)||1;if(d<11&&!(m.hid>0))G.P.push({id:G.id++,x:b.x+dx/d*1.3,z:b.z+dz/d*1.3,vx:dx/d*9,vz:dz/d*9,t:1.6,d:4})}
  const ke=G.B.find(b=>b.k=='cke');if(!V.king&&ke&&ke.hp<ke.max*.55){V.king=1;put_('bas',{x:0,z:-3.4});ev('king')}}""")
r("if(!G.B.some(b=>HB(b)&&!b.dead)){G.on=false;","if(!G.B.some(b=>HB(b)&&!b.dead)&&!(V.cas&&live().some(h=>h.c=='bas'))){G.on=false;")
r("G.bones+=(b.k=='hal'?10:b.k=='bel'?4:4)","G.bones+=(b.k=='hal'?10:b.k=='cke'?22:b.k=='cto'?7:4)")
r("if(b.k!='bel')out(b,b.k=='hal'?4:2)","if(b.k!='bel'&&b.k!='cwa'&&b.k!='cga')out(b,b.k=='hal'||b.k=='cke'?4:b.k=='cto'?1:2)")
r("b.k!='bel'){b.half=1;b.fire=1;out(b,1)}","b.k!='bel'){b.half=1;b.fire=b.k!='cwa'&&b.k!='cga';if(!G.vil.cas)out(b,1)}")
s=s.replace("if(G.win)G.bones+=20+8*V.lv;","if(G.win)G.bones+=20+8*V.lv+(V.cas?70:0);")
r("if(G.win){sm().v++;st('vil');","if(G.win){sm().v++;st('vil');if(V.cas)st('cas');")
r("hse:[['Κατεδάφιση'","cas:[['Πολιορκία του ενός','Κατάστρεψε ένα κάστρο',1,150],['Χωρίς βασιλιάδες','Κατάστρεψε 5 κάστρα',5,500]],hse:[['Κατεδάφιση'")
# σελίδα
r("needP(VR,()=>{});show();clean();","{const q=isC(sv.vl||1);needP(q?10:VR,()=>{});if(q){needS(()=>{});needH('bas');needV('bas')}}show();clean();")
r("case'vil':clean();room(VR);","case'king':msg('Βγήκε ο Βασιλιάς!',1700);sfx('scream',.5,.8);break;\n case'vil':clean();room(G.room);")
r("msg(vName(G.vil.lv)+'!',1900);","msg(tName(G.vil.lv)+'!',1900);")
s=s.replace("vName(V.lv)","tName(V.lv)").replace("vName(sv.vl)","tName(sv.vl)")
r("$('vilb').innerHTML='Χωριό '+(sv.vl||1);","$('vilb').innerHTML=isC(sv.vl||1)?'Κάστρο':'Χωριό '+((sv.vl||1)-Math.floor((sv.vl||1)/5));")
r("'Έπεσε το δημαρχείο!',1300)","'Έπεσε το δημαρχείο!',1300);else if(b.k=='cke')msg('Έπεσε το παλάτι!',1300);else if(b.k=='cga')msg('Άνοιξε η πύλη!',1100)")
r("$('wv').textContent=G.vil?'Σπίτια '","$('wv').textContent=G.vil?(G.vil.cas?'Κάστρο ':'Σπίτια ')")
r("G.B.some(b=>b.k=='bel'&&!b.dead)?'Σπάσε την καμπάνα':'Γκρέμισέ τα όλα')","G.B.some(b=>b.k=='bel'&&!b.dead)?'Σπάσε την καμπάνα':G.vil.cas&&live().some(h=>h.c=='bas')?'Φάε τον Βασιλιά':'Γκρέμισέ τα όλα')")
s=s.replace("${G.win?'Δεν υπάρχει πια χωριό':'Το χωριό άντεξε!'}","${V.cas?(G.win?'Δεν υπάρχει πια κάστρο':'Το κάστρο άντεξε!'):G.win?'Δεν υπάρχει πια χωριό':'Το χωριό άντεξε!'}")
# μοντέλα του κάστρου σε δικό τους αρχείο
r("const HQ={};","const HQ={};let sQ=null;function needS(f){if(ART.M.castle)return f();if(sQ)return sQ.push(f);sQ=[f];const e=document.createElement('script');e.src='art/castle.js';e.onload=()=>{const L=sQ;sQ=null;L.forEach(f=>f())};e.onerror=()=>{sQ=null};document.head.append(e)}\nconst BSET=b=>b.k[0]=='c'?'castle':'houses';")
r("geoms(HB(b)?ART.M.houses:D,HB(b)?'houses':'props')","geoms(HB(b)?ART.M[BSET(b)]:D,HB(b)?BSET(b):'props')")
r("for(const[a,m,e]of geoms(ART.M.houses,'houses'))if(a=='prub')","for(const[a,m,e]of geoms(ART.M[BSET(b)],BSET(b)))if(a==(BSET(b)=='castle'?'pcru':'prub'))")
r("v.scale.setScalar(b.k=='hal'?1.35:","v.scale.setScalar(b.k=='hal'?1.35:b.k=='cke'?1.5:b.k=='cwa'||b.k=='cga'?.85:")
# ---------- καιρός
r("function wave(){","""// κάθε τόπος έχει τον δικό του καιρό. Μετράει και για τους δύο
const WX={3:'sno',4:'sto',5:'fog',6:'san',7:'win',8:'rai_',1:'dar',0:'dar'},WN={sno:'Χιονοθύελλα! Οι ήρωες περπατάνε αργά',sto:'Καταιγίδα! Πρόσεχε τους κεραυνούς',fog:'Ομίχλη! Σε βλέπουν μόνο από κοντά',san:'Αμμοθύελλα! Ο αέρας σπρώχνει',win:'Δυνατός αέρας! Τα βέλη στραβώνουν',rai_:'Βροχή! Το αίμα γλιστράει',dar:'Έσβησαν τα κεριά! Τρομάζουν πιο εύκολα'};
function wx(dt){const m=G.m,w=G.wx;if(!w)return;G.wxt=(G.wxt||0)-dt;
 if(w=='sto'&&G.wxt<=0){G.wxt=2.1+R()*1.2;const L=live().filter(h=>h.wait<=0),t=L.length&&R()<.55?L[R()*L.length|0]:{x:clamp(m.x+(R()-.5)*7,-6,6),z:clamp(m.z+(R()-.5)*7,-8,8)};G.Z.push({x:t.x,z:t.z,r:1.7,t:1,d:10,bolt:1,by:G})}
 if((w=='san'||w=='win')&&G.wxt<=0){G.wxt=5+R()*3;G.gu=1.5;G.ga=R()*6.3;ev('gust')}
 if(G.gu>0){G.gu-=dt;const k=(w=='san'?2.1:1.2)*dt,x=Math.cos(G.ga)*k,z=Math.sin(G.ga)*k*.5;if(!m.act){m.x+=x*.7;m.z+=z*.7;push(m,.9)}for(const h of live())if(h.wait<=0&&!h.grab&&!h.flee){h.x+=x*1.5;h.z+=z*1.5;push(h,.35)}if(w=='win')for(const p of G.P){p.vx+=Math.cos(G.ga)*9*dt;p.vz+=Math.sin(G.ga)*9*dt}}}
function wave(){""")
r("G.on=true;ev('wave',","G.wx=n&&n!=2&&n!=5&&!G.st_&&R()<(hm==r?.5:.22)?WX[r]||'':'';if(G.wxf)G.wx=G.wxf;G.wxt=2;G.gu=0;G.on=true;if(G.wx)ev('wx');ev('wave',")
r("G.t+=dt;G.wt+=dt;","G.t+=dt;G.wt+=dt;if(G.wx)wx(dt);")
r("if(hyp(m.x-q.x,m.z-q.z)<q.r+.45&&m.y<1.1){","if(q.bolt){ev('bolt',{x:q.x,z:q.z});smash(q.x,q.z,1.5);for(const h of live())if(h.wait<=0&&!h.grab&&hyp(h.x-q.x,h.z-q.z)<q.r){daze(h,1);raw(h,34)}}if(hyp(m.x-q.x,m.z-q.z)<q.r+.45&&m.y<1.1){")
s=s.replace("c:SHZ[q.by.c]||0xffc060","c:q.bolt?0xbfdcff:SHZ[q.by.c]||0xffc060")
r("m.hid>0&&!isB(h)&&h.c!='scr'","(m.hid>0||G.wx=='fog'&&d>5&&!G.vil)&&!isB(h)&&h.c!='scr'")
r("slow=(acid?","slow=(G.wx=='sno'?.8:G.wx=='rai_'&&h.flee?.72:1)*(acid?")
r("h.coward&&h.hp<h.max*.4)","h.coward&&h.hp<h.max*(G.wx=='dar'?.6:.4))")
# εικόνα του καιρού
r("const ZM=[],BV=new Map,","""const WN_=240,wq=new THREE.InstancedMesh(new THREE.BoxGeometry(1,1,1),new THREE.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:.6,depthWrite:false,toneMapped:false}),WN_);wq.frustumCulled=false;wq.visible=false;S.add(wq);
const wp=Array.from({length:WN_},()=>[R()*16-8,R()*10,R()*22-10,R()]),wo=new THREE.Object3D,FGT=dsc_(),FGS=Array.from({length:12},()=>{const q=new THREE.Sprite(new THREE.SpriteMaterial({map:FGT,transparent:true,opacity:0,depthWrite:false,fog:false}));q.scale.set(9,5,1);q.position.set(R()*16-8,.8+R()*1.2,R()*20-9);q.userData.v=.3+R()*.5;S.add(q);return q});
function dsc_(){const c=document.createElement('canvas');c.width=c.height=128;const g=c.getContext('2d'),q=g.createRadialGradient(64,64,4,64,64,62);q.addColorStop(0,'rgba(255,255,255,.9)');q.addColorStop(.5,'rgba(255,255,255,.35)');q.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=q;g.fillRect(0,0,128,128);return new THREE.CanvasTexture(c)}
// τύπος: [χρώμα, πλάτος, μήκος, πτώση, πλάγια, διαφάνεια, φως, ομίχλη, χρώμα ομίχλης]
const WV={sno:[0xf4f8ff,.055,.055,3.2,3.4,.9,.85,.2,0xcfe0f4],sto:[0xa8c4e4,.018,.75,17,2.4,.42,.5,.1,0x4a5a74],rai_:[0xa8c4e4,.016,.6,15,.8,.38,.66,.08,0x4a5a74],fog:[0xffffff,0,0,0,0,0,.72,.5,0x8fa89c],san:[0xd8b070,.03,.5,.5,13,.5,.8,.4,0xb88a4c],win:[0xb8b08a,.05,.12,.9,9,.7,.95,0,0],dar:[0xffffff,0,0,0,0,0,.34,0,0]};let wk=1,wfl=0,SN0=0,HM0=0;
function wdraw(dt,menu){if(!SN0){SN0=sun.intensity;HM0=hemi.intensity}const w=menu?'':G.wx,V=WV[w];wk+=((V?V[6]:1)-wk)*Math.min(1,dt*1.6);wfl=Math.max(0,wfl-dt*3);sun.intensity=SN0*wk+wfl*3;hemi.intensity=HM0*wk+wfl*1.5;
 for(const q of FGS){const o=q.material,t=V?V[7]*(q.userData.v+.35):0;o.opacity+=(t-o.opacity)*Math.min(1,dt*1.5);q.visible=o.opacity>.01;if(q.visible){if(V&&V[8])o.color.setHex(V[8]);q.position.x+=dt*(w=='san'?5:q.userData.v);if(q.position.x>10)q.position.x=-10}}
 wq.visible=!!(V&&V[1]);if(!wq.visible)return;wq.material.color.setHex(V[0]);wq.material.opacity=V[5];const gx=G.gu>0?Math.cos(G.ga)*2:1,ho=w=='san'||w=='win';
 for(let i=0;i<WN_;i++){const p=wp[i];p[1]-=V[3]*dt*(.7+p[3]*.6);p[0]+=V[4]*dt*(.6+p[3]*.7)*gx+(w=='sno'?Math.sin(T*2+i)*dt:0);if(p[1]<0){p[1]=10;p[0]=R()*18-9}if(p[0]>9)p[0]-=18;if(p[0]<-9)p[0]+=18;wo.position.set(p[0]+(cam.position.x||0)*.4,p[1],p[2]);wo.rotation.set(0,0,ho?1.5:w=='sno'?0:-Math.atan2(V[4]*gx,V[3])*-1);wo.scale.set(V[1],V[2]*(.7+p[3]*.6),V[1]);wo.updateMatrix();wq.setMatrixAt(i,wo.matrix)}wq.instanceMatrix.needsUpdate=true}
const ZM=[],BV=new Map,""")
r(" // κύκλοι: εδώ θα πέσει κάτι\n"," wdraw(dt,menu);\n // κύκλοι: εδώ θα πέσει κάτι\n")
r(" case'cure':"," case'wx':setTimeout(()=>{if(G.on&&G.wx)msg(WN[G.wx],2200)},1500);if(G.wx!='dar'&&G.wx!='fog')snd(400,120,2.2,.1,'',1);break;\n case'gust':snd(700,160,1.4,.2,'',1);break;\n case'bolt':wfl=1;shake=Math.max(shake,.35);for(let i=0;i<26;i++)part(e.x+(R()-.5)*.35,i*.45,e.z+(R()-.5)*.35,0,0,0,.22,2.2,0xdff0ff,0);burst(e.x,.4,e.z,22,0xbfe0ff,7,1);snd(90,30,1.1,.5,'sine');snd(1800,90,.7,.4,'',1);break;\n case'cure':")
r("q.e_&&0","q.e_&&0") if 0 else None
r("const RC=[","const RC=window.__RC=[")
s=s.replace("[0xffa050,0x98a8d0,0xffffff,0xb0a8a0]];","[0xffa050,0x98a8d0,0xffffff,0xb0a8a0],[0xffa050,0x98a4d0,0xffffff,0x9a989c]];")
r("window.__room=","window.__wx=w=>{G.wxf=w;G.wx=w};window.__room=")
r("V.nx=(bell?13.5:19)-Math.min(4,V.lv*.4);","V.nx=(bell?13.5:V.cas?23:19)-Math.min(4,V.lv*.4);")
r("b.dead=true;st('brk');st('hse');","b.dead=true;st('brk');st('hse');if(G.vil.cas)heal(G.m.max*(b.k=='cwa'?.07:.15));")
