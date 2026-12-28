# δέκατο στάδιο: υπερεπίθεση ανά τέρας, κινήσεις με βάρος, μάθημα
r("function berserk(){","""// [όνομα, εξήγηση, [[χρόνος,τι,...]]]. Η ζημιά είναι ποσοστό της ζωής τους, οι αρχηγοί τρώνε το ένα τέταρτο
const SUP={drak:['Κάτω από το κρεβάτι','Χέρια βγαίνουν από το πάτωμα και τους τραβάνε κάτω.',[[0,'dark'],[.35,'fx','hands'],[.85,'all',.4,'arc'],[1.25,'all',.5,'ring'],[1.25,'quake']]],
mino:['Ο λαβύρινθος κλείνει','Πέντε εφορμήσεις στη σειρά, από τοίχο σε τοίχο.',[[.1,'dash',.55,'dash'],[.4,'dash',.55,'dash'],[.7,'dash',.55,'dash'],[1,'dash',.55,'dash'],[1.3,'dash',.55,'dash']]],
medu:['Το τελευταίο βλέμμα','Όλοι γίνονται πέτρα. Μετά σπάνε.',[[.15,'fx','flash',0xb8ffb0],[.25,'stone',2.6],[1.15,'all',.85,'gaze'],[1.15,'quake']]],
cycl:['Κατολίσθηση','Το μισό βουνό πέφτει μέσα στη σπηλιά.',[[.1,'fx','rocks'],[.6,'tgt',.45,'ring'],[.95,'tgt',.45,'ring'],[1.3,'all',.2,'ring'],[1.3,'quake']]],
kali:['Κάηκε το τηγάνι','Λάδι παντού, και μια σπίθα.',[[.1,'fx','oil'],[.6,'fx','fire'],[.7,'all',.45,'cone'],[1.05,'fx','fire'],[1.1,'all',.45,'cone']]],
harp:['Μάτι του κυκλώνα','Τους σηκώνει όλους στον αέρα και τους αφήνει.',[[.05,'fx','tor'],[.2,'lift'],[1.25,'all',.85,'ring'],[1.25,'quake']]],
chup:['Ως την τελευταία σταγόνα','Το αίμα τους έρχεται σε σένα από μόνο του.',[[.15,'fx','drain'],[.4,'all',.3,'arc'],[.7,'fx','drain'],[.8,'all',.3,'arc'],[1.15,'all',.25,'arc'],[1.2,'heal',55]]],
cerb:['Άνοιξαν οι πύλες','Τρία σαγόνια βγαίνουν από τον Άδη.',[[0,'dark'],[.25,'jaws',.6,3.1],[.65,'jaws',.6,3.1],[1.05,'jaws',.6,3.1]]],
nemea:['Ως την Κόρινθο','Τρεις βρυχηθμοί. Στον τρίτο δεν μένει κανείς όρθιος.',[[.1,'roar'],[.15,'all',.25,'dash'],[.55,'roar'],[.6,'all',.25,'dash'],[1,'roar'],[1.05,'all',.4,'dash'],[1.05,'quake']]],
yeti:['Πέφτει το βουνό','Χιονοστιβάδα από άκρη σε άκρη.',[[.1,'sweep',.85,'ring',0xeaf4ff]]],
golem:['Τρέμει η Πράγα','Το πάτωμα σπάει προς όλες τις μεριές.',[[.3,'cracks',.45],[.75,'cracks',.45],[1.2,'all',.25,'ring'],[1.2,'quake']]],
kram:['Όλοι στο καλάθι','Οι αλυσίδες τους φέρνουν όλους κοντά σου.',[[.15,'rope'],[.3,'pull'],[.55,'rope'],[.95,'all',.8,'exec'],[.95,'quake']]],
talos:['Καμίνι του Ηφαίστου','Πυρώνει μέχρι να λιώσουν οι πανοπλίες.',[[.1,'fx','flash',0xff8a30],[.4,'fx','fire'],[.45,'all',.4,'cone'],[.9,'fx','fire'],[.95,'all',.45,'cone']]],
joro:['Δείπνο στον ιστό','Τους τυλίγει όλους και διαλέγει.',[[.1,'fx','web'],[.2,'daze',2.4],[.75,'all',.35,'arc'],[1.15,'all',.5,'exec']]],
oni:['Οκτώ κολάσεις','Ανοίγει το πάτωμα και βγαίνει φωτιά.',[[.25,'cracks',.35],[.5,'fx','fire'],[.7,'cracks',.35],[1,'fx','fire'],[1.1,'all',.3,'cone'],[1.1,'quake']]],
fenr:['Ράγκναροκ','Σβήνουν τα άστρα. Μια δαγκωνιά για τον καθένα.',[[0,'dark'],[.2,'bite',.85],[.45,'bite',.85],[.7,'bite',.85],[.95,'bite',.85],[1.2,'bite',.85],[1.45,'bite',.85]]],
hydra:['Εννιά στόματα','Πρώτα η ανάσα, μετά τα κεφάλια.',[[.05,'fx','cloud',0x7ac83a],[.4,'all',.35,'pool'],[.75,'jaws',.5,2.6],[1.05,'jaws',.5,2.6],[1.35,'jaws',.5,2.6]]],
nian:['Παραμονή Πρωτοχρονιάς','Τους κάνει πυροτεχνήματα.',[[.15,'tgt',.5,'ring','bang'],[.55,'tgt',.5,'ring','bang'],[.95,'all',.3,'ring'],[.95,'fx','bang'],[.95,'quake']]],
mant:['Βροχή από καρφιά','Τρεις βεντάλιες, προς κάθε μεριά.',[[.15,'fx','spikes'],[.25,'all',.3,'arc'],[.6,'fx','spikes'],[.7,'all',.3,'arc'],[1.05,'fx','spikes'],[1.15,'all',.35,'arc']]],
skyl:['Έξι σύντροφοι','Ένα στόμα για τον καθένα.',[[.1,'fx','tent',0x3a5a5e],[.35,'jaws',.65,2.2],[.6,'jaws',.65,2.2],[.85,'jaws',.65,2.2],[1.1,'jaws',.65,2.2],[1.35,'jaws',.65,2.2]]],
ammit:['Η ζυγαριά','Οι καρδιές τους βγαίνουν μόνες τους.',[[0,'dark'],[.35,'fx','hearts'],[.75,'all',.85,'arc'],[.8,'heal',45]]],
baba:['Κυριακάτικο τραπέζι','Το σπίτι χοροπηδάει πάνω τους, τέσσερις φορές.',[[.1,'hop',.65],[.5,'hop',.65],[.9,'hop',.65],[1.3,'hop',.65]]],
groot:['Κανείς δεν γύρισε πλούσιος','Η σπηλιά ανοίγει από κάτω και κλείνει.',[[.2,'quake'],[.35,'jaws',.55,3.4],[.8,'jaws',.55,3.4],[1.25,'all',.3,'ring'],[1.25,'quake']]],
krak:['Αγκαλιά του βυθού','Οκτώ πλοκάμια σφίγγουν μαζί.',[[.1,'fx','tent',0x7a3040],[.45,'pull'],[.95,'jaws',.6,4.2],[1.35,'all',.4,'exec'],[1.35,'quake']]]};
function sdm(h,f,g){if(h.dead||h.out)return;h.la=0;h.sgk=g;h.hp-=h.max*f*(isB(h)?.24:1)*(isB(h)?1:h.sr=h.sr||.88+R()*.5);if(h.hp<=0)kill(h)}
const inR=()=>live().filter(h=>h.wait<=0&&h.z>-8.6);
function supStep(dt){const m=G.m,u=m.sup;u.t+=dt;const S=SUP[G.mon][2];
 while(u.i<S.length&&S[u.i][0]<=u.t){const[,o,a,b,c]=S[u.i++],L=inR();
  if(o=='all')for(const h of L)sdm(h,a,b);
  if(o=='tgt')for(const h of L){ev('sfx',{n:c||'rock1',x:h.x,z:h.z});sdm(h,a,b)}
  if(o=='fx')ev('sfx',{n:a,c:b,L});if(o=='dark'||o=='roar'||o=='quake')ev('sfx',{n:o});
  if(o=='stone')for(const h of L){h.stone=a*(isB(h)?.4:1);h.wind=0}
  if(o=='daze')for(const h of L)h.stun=Math.max(h.stun,a*(isB(h)?.4:1));
  if(o=='heal')heal(a);if(o=='rope')ev('rope',{L,c:0x5a5a62});
  if(o=='pull')for(const h of L)if(!isB(h)){const q=Math.atan2(h.x-m.x,h.z-m.z);h.pl={x:m.x+Math.sin(q)*1.5,z:m.z+Math.cos(q)*1.5}}
  if(o=='lift')for(const h of L)h.lf=1.05;
  if(o=='cracks'){const q=R()*.8;for(let i=0;i<4;i++)ev('crack',{x:m.x,z:m.z,dir:q+i*1.57,L:9,W:1.3});for(const h of L)sdm(h,a,'ring');ev('sfx',{n:'quake'})}
  if(o=='jaws'){const t=L.filter(h=>!h.jw)[0]||L[R()*L.length|0]||{x:m.x+(R()-.5)*5,z:m.z-2};t.jw=1;ev('sfx',{n:'jaws',x:t.x,z:t.z,r:b});for(const h of L)if(hyp(h.x-t.x,h.z-t.z)<b)sdm(h,a,'exec')}
  if(o=='bite'||o=='hop'){const t=L.sort((x,y)=>(x.jw||0)-(y.jw||0)||hyp(x.x-m.x,x.z-m.z)-hyp(y.x-m.x,y.z-m.z))[0];if(t){t.jw=(t.jw||0)+1;const q=Math.atan2(t.x-m.x,t.z-m.z);m.dir=q;ev('puff',{x:m.x,z:m.z});m.x=clamp(t.x-Math.sin(q)*.9,-5.6,5.6);m.z=clamp(t.z-Math.cos(q)*.9,-7.6,7.8);u.pz=1;if(o=='hop'){ev('boom',{x:m.x,z:m.z,r:3,c:0xffc070});for(const h of L)if(hyp(h.x-m.x,h.z-m.z)<3)sdm(h,a,'ring')}else sdm(t,a,'exec')}}
  if(o=='dash'){const t=L.sort(()=>R()-.5)[0],q=t?Math.atan2(t.x-m.x,t.z-m.z):R()*6.3,x=m.x,z=m.z;m.dir=q;let n=0;while(n++<40&&Math.abs(m.x)<5.5&&m.z>-7.6&&m.z<7.8||n<4){m.x=clamp(m.x+Math.sin(q)*.45,-5.7,5.7);m.z=clamp(m.z+Math.cos(q)*.45,-7.8,8)}ev('sfx',{n:'trail',x,z,X:m.x,Z:m.z});for(const h of L){const dx=m.x-x,dz=m.z-z,l=dx*dx+dz*dz||1,k=clamp(((h.x-x)*dx+(h.z-z)*dz)/l,0,1);if(hyp(h.x-x-dx*k,h.z-z-dz*k)<1.7)sdm(h,a,'dash')}}
  if(o=='sweep'){u.sw={z:-9,f:a,g:b};ev('sfx',{n:'wave',c})}}
 if(u.sw){u.sw.z+=dt*15;for(const h of inR())if(!h.swp&&h.z<u.sw.z){h.swp=1;sdm(h,u.sw.f,u.sw.g)}}
 for(const h of live()){if(h.pl){h.x+=(h.pl.x-h.x)*Math.min(1,dt*9);h.z+=(h.pl.z-h.z)*Math.min(1,dt*9)}if(h.lf>0)h.lf-=dt}
 if(u.t>=1.75){for(const h of G.H){h.pl=null;h.jw=h.swp=h.sr=0;h.lf=0;h.sgk=''}m.sup=null;for(const h of inR()){kick(h,7);daze(h,.6)}}}
function berserk(){""")
r("heal(16);for(const a of AK)m.cd[a]=0;st('rage');ev('rage');for(const h of live())if(h.wait<=0&&hyp(h.x-m.x,h.z-m.z)<4){kick(h,9);daze(h,.7)}panic(m.x,m.z,6,1.2);return true}","heal(16);m.act=null;m.y=0;for(const a of AK)m.cd[a]=0;st('rage');ev('rage');m.sup={t:0,i:0};if(G.tu)G.tu.use='rage';G.Z=[];panic(m.x,m.z,9,2.4);return true}")
r("m.rg=8+t_('rd');","m.rg=6.5+t_('rd');")
r("G.t+=dt;G.wt+=dt;","G.t+=dt;if(m.sup){supStep(dt);return}G.wt+=dt;")
s=s.replace("function hurtM(d,ty){const m=G.m,","function hurtM(d,ty){const m=G.m;if(m.sup)return;const ",1)
r("const p=v.userData,m=G.m,kk=","const p=v.userData,m=G.m,kk=h.sgk?h.sgk:")
r("G.on=true;if(G.wx)ev('wx');","m.sup=null;G.on=true;if(G.wx)ev('wx');")
# ---------- εικόνα
r("case'rage':msg('ΟΡΓΗ!',1100);","case'rage':msg(SUP[G.mon][0]+'!',1700);$('msg').classList.add('sup');setTimeout(()=>$('msg').classList.remove('sup'),1700);")
r("</style>","#msg.sup{color:#ff4a34!important;font-size:clamp(34px,11vw,64px);text-shadow:0 0 26px #a00,0 3px 0 #2a0000}\n</style>")
r(" case'cure':"," case'sfx':supFx(e);break;\n case'cure':")
r("const ZM=[],BV=new Map,","""const SX=[];const addX=(o,L,f)=>{S.add(o);SX.push({o,l:L,L,f});return o};
const TEN=(()=>{const c={};return col=>c[col]||(c[col]=(()=>{const P=[];for(let i=0;i<=16;i++){const t=i/16;P.push(new THREE.Vector3(Math.sin(t*3.6)*.75*t,t*4.2-Math.max(0,t-.72)*5,Math.cos(t*2.4)*.5*t))}const g=new THREE.TubeGeometry(new THREE.CatmullRomCurve3(P),34,.36,9),a=g.attributes.position,v=new THREE.Vector3,cv=new THREE.CatmullRomCurve3(P),q=new THREE.Vector3;for(let i=0;i<a.count;i++){const t=Math.floor(i/10)/34;cv.getPointAt(t,q);v.fromBufferAttribute(a,i).sub(q).multiplyScalar(1-t*.88).add(q);a.setXYZ(i,v.x,v.y,v.z)}g.computeVertexNormals();return g})())})();
function jawsO(r){const g=new THREE.Group,A_=new THREE.Group,B_=new THREE.Group,tm=mat(0xe8dcc0,{roughness:.35}),gm_=mat(0x4a0508,{roughness:.25});for(const[p,sg]of[[A_,1],[B_,-1]]){const t=mk(p,'Torus',[r*.92,r*.2,8,30,Math.PI],gm_);t.rotation.x=-1.57;t.rotation.z=sg>0?0:Math.PI;for(let i=0;i<11;i++){const a=(i+.5)/11*Math.PI*sg,h=r*(.42+.24*((i*7)%5)/5),c=mk(p,'Cone',[r*.085,1,7],tm,Math.cos(a)*r*.9,h*.45,-Math.sin(a)*r*.9);c.scale.y=h;c.rotation.x=Math.sin(a)*.25*-1}}g.add(A_,B_);g.userData={A_,B_};return g}
function handO(){const g=new THREE.Group,d=mat(0x0c0a0e,{roughness:.8}),c=mat(0x7a1210,{roughness:.35});const am=mk(g,'Cylinder',[.13,.22,1.7,8],d,0,-.7,0),pl=mk(g,'Sphere',[.25,10,8],d,0,.2,0);pl.scale.set(1,.8,.7);g.userData.f=[];for(let i=0;i<5;i++){const f=new THREE.Group;f.position.set((i-2)*.13,.32,i==0||i==4?.05:0);const a=mk(f,'Cylinder',[.045,.06,.5,6],d,0,.24,0),b=mk(f,'Cone',[.05,.36,6],c,0,.62,.05);b.rotation.x=.4;f.rotation.z=(2-i)*.16;g.add(f);g.userData.f.push(f)}return g}
function supFx(e){const m=G.m,n=e.n,L=(e.L||live().filter(h=>h.wait<=0));
 if(n=='dark'){wdk=1.6;sfx('roar',.7,ROARP()*.5);return}
 if(n=='quake'){shake=1.1;stop=Math.max(stop,.09);snd(90,24,1.1,.6,'sine');ring(m.x,m.z,8,0xff4a20,.7);for(let i=0;i<50;i++){const a=R()*6.28,q=R()*7;part(m.x+Math.cos(a)*q,.1,m.z+Math.sin(a)*q,0,3+R()*5,0,.8,2,i%3?0x4a4038:0x8a0c10,12)}for(let i=0;i<8;i++)splat(m.x+(R()-.5)*9,m.z+(R()-.5)*9,.5+R()*.7);return}
 if(n=='roar'){sfx('roar',1,ROARP()*.8);shake=.6;for(let i=0;i<3;i++)setTimeout(()=>ring(m.x,m.z,7+i*2,0xffc870,.6),i*90);return}
 if(n=='flash'){wfl=1.6;ring(m.x,m.z,11,e.c,.8);snd(300,1800,.5,.2,'triangle');for(let i=0;i<60;i++){const a=i/60*6.28;part(m.x,1.4,m.z,Math.cos(a)*13,1,Math.sin(a)*13,.7,1.8,e.c,1)}return}
 if(n=='trail'){for(let i=0;i<=22;i++){const k=i/22,x=e.x+(e.X-e.x)*k,z=e.z+(e.Z-e.z)*k;part(x+(R()-.5),.3,z+(R()-.5),(R()-.5)*3,2+R()*3,(R()-.5)*3,.6,2,i%2?0x6a5a4a:0xff5a20,5);if(i%3==0)splat(x,z,.35)}shake=.7;sfx('crack',.7,.7);sfx('roar',.35,ROARP()*1.2);return}
 if(n=='rock1'||n=='bang'){const C=[0xff3a30,0xffd040,0x50e0ff,0x7aff60,0xff70e0];if(n=='rock1'){const o=new THREE.Mesh(gg('Dodecahedron',.95,0),VM.stoneF||mat(0x5a5650,{roughness:1}));o.castShadow=true;o.position.set(e.x,.4,e.z);o.rotation.set(R()*3,R()*3,0);addX(o,1.1,(k,o)=>{o.position.y=k<.12?9*(1-k/.12)+.4:.4-Math.max(0,k-.75)*4});burst(e.x,.4,e.z,16,0x8a8074,6,1.8);sfx('crack',.5,.7)}else{const c=C[R()*5|0];for(let i=0;i<46;i++){const a=R()*6.28,b=R()*3.14;part(e.x,2.2,e.z,Math.cos(a)*Math.sin(b)*9,Math.cos(b)*9,Math.sin(a)*Math.sin(b)*9,.9,1.5,i%3?c:0xffffff,7)}snd(1200,80,.5,.4,'',1);wfl=.6}return}
 if(n=='bang'){return}
 if(n=='jaws'){const o=jawsO(e.r);o.position.set(e.x,-e.r,e.z);o.rotation.y=R()*3;addX(o,.75,(k,o)=>{const u=k<.3?k/.3:k<.62?1:1-(k-.62)/.38,c=k<.3?0:Math.min(1,(k-.3)/.1);o.position.y=-e.r*.9+u*e.r*.95;o.userData.A_.rotation.x=-c*1.05;o.userData.B_.rotation.x=c*1.05});setTimeout(()=>{sfx('chew',1,.6);sfx('squish',.8,.7);shake=Math.max(shake,.5);for(let i=0;i<4;i++)splat(e.x+(R()-.5)*e.r,e.z+(R()-.5)*e.r,.7);pool(e.x,e.z,1.3)},190);sfx('roar',.4,ROARP()*1.3);return}
 if(n=='hands'){for(const h of L)for(let i=0;i<(isB(h)?4:3);i++){const o=handO(),a=i*2.1+R(),q=.75;o.position.set(h.x+Math.cos(a)*q,-2,h.z+Math.sin(a)*q);o.rotation.set(0,-a-1.57,0);const lean=.35;addX(o,1.35,(k,o)=>{const u=k<.2?k/.2:k<.7?1:1-(k-.7)/.3,c=k<.3?0:Math.min(1,(k-.3)/.15);o.position.y=-2+u*2.1-(k>.35?.25*Math.sin(k*40)*.2:0);o.rotation.x=-lean*c;for(const f of o.userData.f)f.rotation.x=-.3-c*.9});dot(h.x+Math.cos(a)*q,h.z+Math.sin(a)*q,.5,'#050304')}sfx('scream',.6,.8);snd(60,40,1.2,.4,'sine');return}
 if(n=='tent'){const N=8;for(let i=0;i<N;i++){const h=L[i%Math.max(1,L.length)],o=new THREE.Mesh(TEN(e.c),mat(e.c,{roughness:.3,envMap:ENV,envMapIntensity:.6}));o.castShadow=true;o.position.set(h?h.x+(R()-.5)*1.6:m.x+Math.cos(i)*4,-5,h?h.z+(R()-.5)*1.6:m.z+Math.sin(i)*4);const s0=.8+R()*.5,p0=R()*6;o.scale.setScalar(s0);addX(o,1.7,(k,o)=>{const u=k<.16?k/.16:k<.8?1:1-(k-.8)/.2;o.position.y=-5+u*4.9;o.rotation.y=p0+Math.sin(k*9+p0)*.7;o.rotation.x=Math.sin(k*14+p0)*.25;o.rotation.z=Math.cos(k*11+p0)*.22});burst(o.position.x,.3,o.position.z,10,0x4a7a8a,5,1.6)}snd(180,50,.9,.4,'',1);return}
 if(n=='wave'){const g=new THREE.Group,mt=new THREE.MeshStandardMaterial({color:lc(e.c),roughness:.7,transparent:true,opacity:.96});for(let i=0;i<26;i++){const q=new THREE.Mesh(gg('Dodecahedron',.9,1),mt);q.position.set(-7+i*.56,.5+R()*1.3,R()*1.8-.9);q.scale.setScalar(.8+R()*.8);q.userData.r=R()*6;q.castShadow=true;g.add(q)}g.position.z=-9.5;addX(g,1.45,(k,g)=>{g.position.z=-9.5+k*21;for(const q of g.children){q.rotation.x=k*14+q.userData.r}for(let i=0;i<7;i++)part((R()-.5)*14,R()*2,g.position.z+R(),(R()-.5)*3,2+R()*3,5,.6,2.2,e.c,7)});snd(70,30,1.8,.6,'',1);shake=.9;return}
 if(n=='tor'){const g=new THREE.Group;for(let i=0;i<9;i++){const q=new THREE.Mesh(gg('Torus',1,.13,6,30),new THREE.MeshBasicMaterial({color:0xb8c8d8,transparent:true,opacity:.35,depthWrite:false}));q.position.y=i*.6;q.rotation.x=1.57;q.scale.setScalar(.6+i*.42);g.add(q)}g.position.set(m.x,0,m.z);addX(g,1.5,(k,g)=>{g.children.forEach((q,i)=>{q.position.x=Math.sin(k*20+i*.6)*.3;q.rotation.z=k*30;q.material.opacity=.4*(1-k)});for(let i=0;i<9;i++){const a=R()*6.28,q=1+R()*4;part(m.x+Math.cos(a)*q,R()*5,m.z+Math.sin(a)*q,-Math.sin(a)*12,3,Math.cos(a)*12,.35,1.4,i%3?0xa8b0b8:0xf0ece0,0)}});snd(200,500,1.4,.4,'',1);return}
 if(n=='fire'){sfx('roar',.3,ROARP());wfl=.7;for(let i=0;i<150;i++){const a=R()*6.28,q=Math.sqrt(R())*8;part(clamp(m.x+Math.cos(a)*q,-6.4,6.4),.1,clamp(m.z+Math.sin(a)*q,-8.8,8.8),(R()-.5)*1.5,4+R()*7,(R()-.5)*1.5,.7+R()*.4,2.6,i%4==0?0xffe070:i%3?0xff6a18:0xff2a08,1)}snd(400,50,.9,.45,'',1);return}
 if(n=='oil'){for(let i=0;i<9;i++)splat((R()-.5)*11,(R()-.5)*14,1.1+R()*.7,'#160f06');snd(300,120,.5,.3,'',1);return}
 if(n=='drain'){for(const h of L)for(let i=0;i<34;i++){const k=R()*.35;setTimeout(()=>{const t=.35+R()*.2;part(h.x,1.3,h.z,(m.x-h.x)/t,(1.6-1.3)/t+2,(m.z-h.z)/t,t,1.5,pick(BC),11,0)},k*600)}sfx('squish',.8,.6);sfx('chew',.5,1.4);return}
 if(n=='hearts'){for(const h of L){const o=new THREE.Group,q=mk(o,'Sphere',[.2,10,8],MEAT);q.scale.set(1,1.15,.8);mk(o,'Cylinder',[.05,.06,.2,6],GUT,.05,.24,0);o.position.set(h.x,1.2,h.z);const x=h.x,z=h.z;addX(o,.85,(k,o)=>{const b=Math.max(0,(k-.35)/.65);o.position.set(x+(m.x-x)*b*b,1.2+Math.sin(Math.min(1,k/.35)*1.57)*1.6*(1-b),z+(m.z-z)*b*b);o.scale.setScalar(1.2+Math.sin(k*50)*.2);part(o.position.x,o.position.y,o.position.z,(R()-.5),-1,(R()-.5),.8,.9,pick(BC),10,1)});spray(h.x,1.3,h.z,(R()-.5),(R()-.5),26,6)}snd(70,50,.2,.6,'sine');setTimeout(()=>snd(70,50,.2,.6,'sine'),260);return}
 if(n=='web'){for(const h of L){const o=new THREE.Mesh(gg('Sphere',.95,12,9),new THREE.MeshBasicMaterial({color:0xf0ece0,wireframe:true,transparent:true,opacity:.85}));o.position.set(h.x,1.2,h.z);o.scale.set(1,1.4,1);const q=o.material;addX(o,1.3,(k,o)=>{o.scale.setScalar(1.7-Math.min(1,k*4)*.75);o.scale.y*=1.35;q.opacity=.85*(1-Math.max(0,k-.7)/.3)})}ring(m.x,m.z,8,0xf0ece0,.6);snd(900,2400,.4,.15,'',1);return}
 if(n=='cloud'){for(let i=0;i<16;i++){const q=new THREE.Sprite(new THREE.SpriteMaterial({map:FGT,color:e.c,transparent:true,opacity:0,depthWrite:false}));const a=i/16*6.28,d=2+R()*4;q.position.set(m.x,1.2,m.z);addX(q,1.7,(k,q)=>{const u=Math.min(1,k*3);q.position.set(m.x+Math.cos(a)*d*u,1.1,m.z+Math.sin(a)*d*u);q.scale.setScalar(2+u*5);q.material.opacity=.55*Math.sin(Math.min(1,k)*3.14)})}snd(500,90,1.2,.35,'',1);return}
 if(n=='spikes'){for(let i=0;i<30;i++){const a=i/30*6.28+R()*.1,o=new THREE.Mesh(gg('Cone',.07,1.1,6),mat(0x2a1a12,{roughness:.4}));o.rotation.order='YXZ';o.rotation.set(1.57,a,0);addX(o,.5,(k,o)=>o.position.set(m.x+Math.sin(a)*k*13,1.3,m.z+Math.cos(a)*k*13))}snd(1500,300,.3,.3,'',1);return}}
let wdk=0;
const ZM=[],BV=new Map,""")
r("wk+=((V?V[6]:1)-wk)*Math.min(1,dt*1.6);","wdk=Math.max(0,wdk-dt);wk+=((wdk>0?.12:V?V[6]:1)-wk)*Math.min(1,dt*(wdk>0?9:1.6));")
r(" goreStep(dt);"," goreStep(dt);for(let i=SX.length;i--;){const q=SX[i];q.l-=dt;if(q.l<=0){S.remove(q.o);SX.splice(i,1);continue}q.f(1-q.l/q.L,q.o)}")
r("v.position.set(h.x,0,h.z);","v.position.set(h.x,h.lf>0?Math.sin(Math.min(1,(1.05-h.lf)/.8)*1.57)*3.6:0,h.z);if(h.lf>0)v.rotation.y+=dt*9;")
# τι κάνει η οργή, στο μενού
r("<b>${AK.map(a=>M.at[a].n).join(', ')}.</b>`;","<b>${AK.map(a=>M.at[a].n).join(', ')}.</b> Στην οργή: <b class=\"rg\">${SUP[k][0]}.</b>`;")
r("</style>","#mdesc .rg{color:#ff6a52}\n</style>")
r("return h+row('Ήρωες που έφαγε',q.k)","return h+row('Ήρωες που έφαγε',q.k)")
r("$('mys').innerHTML=stats(look);","$('mys').innerHTML=`<p style=\"margin:0 0 12px\"><b>${SUP[look][0]}.</b> ${SUP[look][1]}</p>`+stats(look);")
# ---------- κινήσεις με βάρος: ελατήριο σε κάθε άρθρωση, γέρσιμο στην επιτάχυνση, τίναγμα στο χτύπημα
r("const ZM=[],BV=new Map,","""const SPK=['x','y','z'];function spring(st,o,k,z,dt){const r=o.rotation;let q=st.get(o);if(!q){st.set(o,q=[r.x,r.y,r.z,0,0,0]);return}const c=2*Math.sqrt(k)*z,n=dt>.02?2:1,d=Math.min(dt,.05)/n;for(let i=0;i<3;i++){const a=SPK[i],t=r[a];for(let j=0;j<n;j++){q[i+3]+=((t-q[i])*k-q[i+3]*c)*d;q[i]+=q[i+3]*d}if(Math.abs(q[i]-t)>3||q[i]!==q[i]){q[i]=t;q[i+3]=0}r[a]=q[i]}}
const kickS=(st,o,x,z=0)=>{const q=st.get(o);if(q){q[3]+=x;q[5]+=z}};
const ML={x:0,z:0,vx:0,vz:0,ax:0,az:0,hp:0,sq:0,sv:0,st:0};
function lively(dt,m,menu,QD){const st=mp.sp||(mp.sp=new Map),d=Math.max(dt,.001);const vx=(m.x-ML.x)/d,vz=(m.z-ML.z)/d;ML.x=m.x;ML.z=m.z;const cl=v=>clamp(v,-9,9);ML.ax+=((cl(vx)-ML.vx)*4-ML.ax)*Math.min(1,dt*10);ML.az+=((cl(vz)-ML.vz)*4-ML.az)*Math.min(1,dt*10);ML.vx+=(cl(vx)-ML.vx)*Math.min(1,dt*9);ML.vz+=(cl(vz)-ML.vz)*Math.min(1,dt*9);
 if(!menu&&!m.act&&!m.sup){const s=Math.sin(mon.rotation.y),c=Math.cos(mon.rotation.y),f=ML.ax*s+ML.az*c,l=ML.ax*c-ML.az*s,k=QD?.25:.6;mp.b.rotation.x+=clamp(f*.022,-.3,.3)*k;mp.b.rotation.z+=clamp(-l*.022,-.3,.3)*k;const n=near(9);if(n&&!me_l()){const q=Math.atan2(n.x-m.x,n.z-m.z)-mon.rotation.y,a=Math.atan2(Math.sin(q),Math.cos(q));mp.h.rotation.y+=clamp(a,-.75,.75)*.7}}
 if(m.sup&&!menu){const t=m.sup.t,k=Math.min(1,t/.2),e=t>1.5?1-(t-1.5)/.25:1;mp.l.rotation.set(-2.5*k*e,0,-.75*k*e+Math.sin(T_()*30)*.06);mp.r.rotation.set(-2.5*k*e,0,.75*k*e-Math.sin(T_()*30)*.06);mp.h.rotation.x=-.55*k*e;mp.j.rotation.x=.75*k*e;mp.b.rotation.x=-.22*k*e;if(QD){mp.b.rotation.x=-.35*k*e;mp.l.rotation.x=mp.r.rotation.x=-.8*k*e;mp.l.rotation.z=mp.r.rotation.z=0}}
 if(m.hp<ML.hp-3&&!menu){const z=(R()-.5)*7;kickS(st,mp.b,-5,z);kickS(st,mp.h,7,-z);ML.sv-=1.6}ML.hp=m.hp;
 const kk=m.act||m.sup?760:210;for(const j of['b','h','j','l','r','fl','fr'])spring(st,mp[j],j[0]=='f'?900:j=='j'?700:kk,j=='l'||j=='r'?.42:.55,dt);
 // βήμα: πάτημα με βάρος
 if(m.mv&&!m.act&&!menu){const p=Math.sin(T_()*(QD?14:12));if(p*(ML.st||1)<0){ML.st=p<0?-1:1;ML.sv-=.9;if(R()<.6){for(let i=0;i<3;i++)part(m.x+(R()-.5)*.9,.08,m.z+(R()-.5)*.9,(R()-.5)*2,1+R(),(R()-.5)*2,.35,1.1,0x5a5048,4);snd(70,40,.09,.11,'sine')}}}
 ML.sv+=(-ML.sq*340-ML.sv*17)*Math.min(dt,.03);ML.sq+=ML.sv*Math.min(dt,.03);ML.sq=clamp(ML.sq,-.16,.16);mp.g.scale.set(1-ML.sq*.55,1+ML.sq,1-ML.sq*.55)}
let TT0=0;const T_=()=>TT0,me_l=()=>curM=='hydra'||curM=='krak'||curM=='baba';
function livelyH(v,p,h,m,dt,T){const st=p.sp||(p.sp=new Map);p.sw=Math.max(0,(p.sw||0)-dt);if(p.w0>0&&!(h.wind>0)&&!h.grab)p.sw=.24;p.w0=h.wind;if(h.stone>0)return;
 if(!h.grab&&!(h.th>0)){if(p.sw>0){const k=Math.sin((1-p.sw/.24)*3.14);p.a.rotation.x=.75-(p.sw/.24)*.4;p.b.rotation.x+=.42*k;p.o.rotation.x-=.5*k}else if(h.wind>0){p.b.rotation.x-=.16;p.a.rotation.z=.25}else if(!h.mv){p.b.position.y+=Math.sin(T*2.4+h.id)*.018;p.a.rotation.x+=Math.sin(T*2.4+h.id)*.07;p.b.rotation.z+=Math.sin(T*1.3+h.id*2)*.03}else p.b.rotation.z+=Math.sin(T*(h.flee?19:12)+h.id)*.07;
  if(p.hd&&!h.flee&&!(h.stun>0))p.hd.rotation.set(-.12,Math.sin(T*1.7+h.id*3)*.16,0);else if(p.hd&&h.flee)p.hd.rotation.set(.1,Math.sin(T*5+h.id)*.8,0)}
 if(p.h0!==undefined&&h.hp<p.h0-1){const f=Math.min(1,(p.h0-h.hp)/h.max*3);kickS(st,p.b,-9*f-3,(R()-.5)*9);if(p.hd)kickS(st,p.hd,-14*f,(R()-.5)*12);kickS(st,p.a,-8,5);kickS(st,p.o,-8,-5)}p.h0=h.hp;
 for(const j of['b','a','o'])spring(st,p[j],p.sw>0||h.wind>0||h.grab?620:260,.5,dt);if(p.hd)spring(st,p.hd,240,.35,dt)}
const ZM=[],BV=new Map,""")
r(" slash.userData.t=Math.max(0,"," TT0=T;lively(dt,m,menu,QD);\n slash.userData.t=Math.max(0,")
r("  const wo=G.exc<=0&&G.on&&weakOne(h);","  livelyH(v,p,h,m,dt,T);const wo=G.exc<=0&&G.on&&weakOne(h);")
# ---------- μάθημα
r("function beginS(i){","""// μάθημα: ένα πράγμα τη φορά, και προχωράει μόλις το κάνεις
const dum=(c,x,z,o)=>{const h=Object.assign(mkh(c),{x,z,cd:999,sp:0,sp1:1,dm:1,coward:false},o);G.H.push(h);needV(c);return h};
const TUT=[{t:'Σύρε το δάχτυλο όπου θέλεις για να περπατήσεις',pc:'Περπάτα με WASD ή τα βέλη',i(q){q.x=G.m.x;q.z=G.m.z},ok:q=>hyp(G.m.x-q.x,G.m.z-q.z)>2.2},
 ...['claw','fire','stomp','charge'].map(a=>({b:a,i(q){G.H=[];dum('war',-1.2,-1);dum('arc',1.4,-1.6);if(a=='charge')dum('war',0,-4);G.m.cd[a]=0;q.n=0},ok:q=>q.use==a&&!G.m.act})),
 {t:'Κόκκινη νεκροκεφαλή: είναι έτοιμος για εκτέλεση. Πλησίασε και πάτα το πρώτο κουμπί. Παίρνεις και ζωή',b:'claw',i(q){G.H=[];G.exc=0;G.m.hp=G.m.max*.6;const h=dum('war',.6,-1.5);h.hp=h.max*.12},ok:q=>!live().length},
 {t:'Ο γραφιάς το σκάει! Όποιος ξεφύγει λέει στους επόμενους πώς πολεμάς. Πιάσ’ τον πριν βγει από την πόρτα',i(q){G.H=[];const h=dum('scr',2.5,4.5);h.sp=1.5;h.flee=true;h.hp=h.max*.5},ok:q=>!live().length,no:q=>G.esc>0},
 {t:'Η οργή γέμισε. Πάτα το κόκκινο κουμπί για την υπερεπίθεση',b:'rage',i(q){G.H=[];G.m.act=null;for(let i=0;i<6;i++)dum(i%2?'war':'arc',Math.cos(i)*3,-1.5+Math.sin(i)*2.5);G.rage=100},ok:q=>q.use=='rage'&&!G.m.sup}];
function beginT(){show();clean();gm=0;look=sv.mon='drak';setMon('drak');fresh('drak',0);G.tu={i:-1,w:0};G.room=0;PIL=ROOMS[0].pil;G.m.x=0;G.m.z=3;G.on=true;G.H=[];G.exc=0;room(0);needV('war');needV('arc');needV('scr');bts();inp.b=null;inp.q=null;for(const b of bubs)b.d.remove();bubs=[];tuN()}
function tuN(){const u=G.tu;u.i++;u.use='';u.w=0;G.esc=0;const S=TUT[u.i];document.querySelectorAll('.tuh').forEach(e=>e.classList.remove('tuh'));if(!S){$('tu').hidden=true;sv.tut=1;save();G.on=false;msg('Είσαι έτοιμος',1500);setTimeout(()=>{G.tu=null;begin()},1500);return}S.i&&S.i(u);const fine=matchMedia('(pointer:fine)').matches,at=S.b&&A[S.b];$('tut').textContent=S.t?(fine&&S.pc||S.t):'Πάτα «'+at.n+'»';$('tuc').textContent=(u.i+1)+' από '+TUT.length;$('tu').hidden=false;const b=S.b&&$('b_'+S.b);if(b)b.classList.add('tuh')}
function tuStep(dt){const u=G.tu,S=TUT[u.i];if(!S||!G.on)return;G.m.hp=Math.max(G.m.hp,G.m.max*.4);if(G.m.act&&!G.m.a0)u.use=G.m.act.a;if(G.m.sup)u.use='rage';if(u.done){if((u.done-=dt)<=0){u.done=0;tuN()}return}if(S.no&&S.no(u)){G.esc=0;S.i(u);return}if(S.ok(u)){u.done=.8;snd(700,1100,.22,.14,'triangle')}}
$('tux').onclick=()=>{$('tu').hidden=true;sv.tut=1;save();G.on=false;G.tu=null;menu()};
function beginS(i){""")
r('<div class="scr" id="story">','<div id="tu" hidden><b id="tut"></b><span><i id="tuc"></i><button id="tux">Παράλειψη</button></span></div>\n<div class="scr" id="story">')
r("</style>","#tu{position:fixed;left:12px;right:12px;top:96px;max-width:440px;margin:0 auto;background:#efe3c2;color:#241c1a;border-radius:10px;padding:13px 15px;z-index:6;box-shadow:0 8px 30px #000a;font:600 17px/1.35 'Sofia Sans',sans-serif}#tu[hidden]{display:none}#tu b{display:block;font-weight:800}#tu span{display:flex;justify-content:space-between;align-items:center;margin-top:7px}#tu i{font-style:normal;font-size:14px;opacity:.7}#tu button{background:none;color:#8a1a1a;font-weight:800;min-height:40px;padding:0 4px;text-decoration:underline}@keyframes tuh{50%{transform:scale(1.13);filter:brightness(1.7)}}.tuh{animation:tuh .7s infinite}.lg{display:grid;grid-template-columns:1fr 1fr;gap:7px}\n</style>")
r('<button id="lang">English</button>','<span class="lg"><button id="lang">English</button><button id="tutb">Μάθημα</button></span>')
s=s.replace("#lang{background:none","#lang,#tutb{background:none")
r("$('nestb').onclick=nest;","$('nestb').onclick=nest;$('tutb').onclick=()=>{try{ac=ac||new(window.AudioContext||webkitAudioContext);ac.resume();initS();loadR('drak')}catch(e){}beginT()};")
r("initS();loadR(sv.mon)}catch(e){}begin()};","initS();loadR(sv.mon)}catch(e){}if(!sv.tut&&!sv.runs&&sv.mon=='drak')beginT();else begin()};")
r(" if(G.on&&G.st_)stStep();"," if(G.on&&G.tu)tuStep(dt);else if(G.on&&G.st_)stStep();")
r("['xp','tr','sm','sy',","['xp','tr','sm','sy','tut',")
s=s.replace("if(G.on&&!G.vil&&!live().some(o=>!o.flee||o.wait>0)&&!live().length)","if(G.on&&!G.vil&&!G.tu&&!live().some(o=>!o.flee||o.wait>0)&&!live().length)")
r("function vow(h){if(G.vil||G.st_)return;","function vow(h){if(G.vil||G.st_||G.tu)return;")
r("function sm=","function sm=") if 0 else None
r("function kill(h){if(h.dead)return;h.dead=true;{","function kill(h){if(h.dead)return;h.dead=true;if(G.tu){h.hp=0;ev('kill',{h});if(h.exec)heal(12);return}{")
r("$('wv').textContent=","$('wv').textContent=G.tu?'Μάθημα':")
r("$('obs').textContent=G.on&&G.st_","$('obs').textContent=G.tu?'':G.on&&G.st_")
r("if(G.on&&G.wx)msg(WN[G.wx],2200)","if(G.on&&G.wx&&!G.m.sup&&!(G.m.rg>0))msg(WN[G.wx],2200)")
s=s.replace("(1+.1*G.rank)","(1+.17*G.rank)").replace("(1+.03*G.rank)","(1+.055*G.rank)")
