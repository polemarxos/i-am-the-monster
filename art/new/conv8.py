# έβδομο στάδιο: ένας ήρωας από τον μύθο κάθε τέρατος, μεγάλωμα που φαίνεται, στατιστικά
r("ody:{hp:510,sp:3,keep:5.6,b:1,f:1,n:'Ο Οδυσσέας'}","""ody:{hp:510,sp:3,keep:5.6,b:1,f:1,n:'Ο Οδυσσέας'},
 dig:{hp:640,sp:2.9,keep:1.7,b:1,f:20,n:'Ο Διγενής Ακρίτας'},zet:{hp:500,sp:3.7,keep:1.7,b:1,f:15,n:'Ο Ζήτης'},mdi:{hp:480,sp:2.7,keep:5.4,b:1,f:1,n:'Η Μήδεια'},vid:{hp:660,sp:2.8,keep:1.7,b:1,f:20,n:'Ο Βίνταρ'},bru:{hp:600,sp:2.9,keep:1.7,b:1,f:18,n:'Ο Μπρούντσβικ'},mom:{hp:500,sp:3.5,keep:1.6,b:1,f:15,n:'Ο Μομοτάρο'},rai:{hp:540,sp:3.4,keep:1.6,b:1,f:17,n:'Ο Ράικο'},zho:{hp:660,sp:2.7,keep:1.7,b:1,f:20,n:'Ο Ζονγκ Κούι'},ros:{hp:680,sp:2.9,keep:1.7,b:1,f:21,n:'Ο Ροστάμ'},stn:{hp:480,sp:2.8,keep:5.4,b:1,f:1,n:'Ο Σέτνε'},iva:{hp:540,sp:3.4,keep:1.6,b:1,f:16,n:'Ο πρίγκιπας Ιβάν'},hei:{hp:560,sp:3.3,keep:1.6,b:1,f:16,n:'Ο Χέιτσι-Εϊμπίμπ'},unp:{hp:490,sp:3.3,keep:5.6,b:1,f:1,n:'Ο Ουναπού'},beo:{hp:680,sp:2.8,keep:1.7,b:1,f:21,n:'Ο Μπέογουλφ'},tel:{hp:520,sp:2.9,keep:5.8,b:1,f:1,n:'Ο Γουλιέλμος Τέλλος'},gsr:{hp:640,sp:3,keep:1.7,b:1,f:18,n:'Ο Γκέσαρ'}""")
r("MYB={mino:'the',medu:'per',harp:'per',cerb:'her',hydra:'her',nemea:'her',cycl:'ody',skyl:'ody'},finalB=()=>MYB[G.mon]||(G.rank&&R()<.6?['the','per','her','ody'][R()*4|0]:'boss');","""MYB={mino:'the',medu:'per',harp:'zet',cerb:'her',hydra:'her',nemea:'her',cycl:'ody',skyl:'ody',kali:'dig',talos:'mdi',fenr:'vid',golem:'bru',oni:'mom',joro:'rai',nian:'zho',mant:'ros',ammit:'stn',baba:'iva',groot:'hei',chup:'unp',krak:'beo',kram:'tel',yeti:'gsr'},ALLB=[...new Set(Object.values(MYB))],
// κόλπα: slam χτύπημα στο πάτωμα, hop σάλτο, rain βροχή από πάνω, call φωνάζει βοήθεια, net δίχτυ ή λάσο, mir ασπίδα, warp αλλάζει θέση, cure γιατρεύει, rise σηκώνεται ξανά
PW={dig:['slam','hop'],zet:['hop','rain'],mdi:['rain','cure'],vid:['hop','slam'],bru:['call','slam'],mom:['call','hop'],rai:['rain','warp'],zho:['net','slam'],ros:['net','hop'],stn:['mir','rain'],iva:['warp','call'],hei:['hop','rain'],unp:['warp','rain'],beo:['slam','hop'],tel:['rain','call'],gsr:['call','rain']},CALL={bru:['war'],mom:['war','thf','arc'],iva:['hun'],tel:['arc'],gsr:['war','arc']},RNG={ody:1,mdi:1,stn:1,unp:1,tel:1},finalB=()=>MYB[G.mon]||(G.rank&&R()<.75?ALLB[R()*ALLB.length|0]:'boss');""")
r("if(h.c=='ody'&&d<10)","if(RNG[h.c]&&d<10)")
r("if(h.c=='ody')for(const q of","if(RNG[h.c])for(const q of")
r("h.gt=6.8;\n","""h.gt=6.8;
    const pw=PW[h.c];if(pw){h.pi=(h.pi||0)+1;const k=pw[h.pi%2];h.gt=5.6;
     if(k=='slam'){h.wind=.95;h.mode='slam'}
     if(k=='net')G.P.push({id:G.id++,net:2,x:h.x,z:h.z,vx:dx/d*11,vz:dz/d*11,t:1,d:2});
     if(k=='mir')h.mir=2.4;
     if(k=='hop'){h.hop={x:h.x,z:h.z,tx:clamp(m.x,-5.8,5.8),tz:clamp(m.z,-7.5,8),t:0};G.Z.push({x:h.hop.tx,z:h.hop.tz,r:2.3,t:1.05,d:15,by:h,st:.35})}
     if(k=='rain')for(let i=0;i<4;i++)G.Z.push({x:clamp(m.x+(i?(R()-.5)*6:0),-6,6),z:clamp(m.z+(i?(R()-.5)*6:0),-8,8),r:1.45,t:1.1+i*.16,d:9,by:h,st:0,sk:1});
     if(k=='cure'){for(const o of L)if(!o.dead&&o.wait<=0){o.hp=Math.min(o.max,o.hp+o.max*(o===h?.08:.35));ev('cure',{h:o})}}
     if(k=='call'){const n=G.H.filter(o=>!o.dead&&!o.out).length;for(const c of CALL[h.c])if(n<9){const a=R()*6.3,o=mkh(c);o.x=clamp(h.x+Math.cos(a)*1.4,-6,6);o.z=clamp(h.z+Math.sin(a)*1.4,-8,8);G.H.push(o);ev('puff',{x:o.x,z:o.z})}}
     if(k=='warp'){const x=h.x,z=h.z;h.x=clamp(m.x+(R()<.5?-1:1)*(RNG[h.c]?5:2.2),-6,6);h.z=clamp(m.z+(R()-.5)*(RNG[h.c]?8:3),-8,8);ev('puff',{x,z});ev('puff',{x:h.x,z:h.z})}
     ev('sp',{h});if(k=='warp')continue}
""")
r("  if(h.mode=='slam'){h.wind-=dt;","""  if(h.c=='hei'&&!h.rose&&h.hp<h.max*.35){h.rose=1;ev('puff',{x:h.x,z:h.z});h.hp=h.max*.7;h.x=clamp(-m.x,-5,5);h.z=clamp(-m.z,-7,7);ev('puff',{x:h.x,z:h.z});ev('sp',{h});continue}
  if(h.hop){const q=h.hop;q.t+=dt;if(q.t>.45){if(!q.j){q.j=1;h.air=.6}const e=Math.min(1,(q.t-.45)/.6);h.x=q.x+(q.tx-q.x)*e;h.z=q.z+(q.tz-q.z)*e;if(e>=1){h.hop=null;h.cd=.8}}continue}
  if(h.mode=='slam'){h.wind-=dt;""")
r("G.t+=dt;G.wt+=dt;","""G.t+=dt;G.wt+=dt;
 for(let i=G.Z.length;i--;){const q=G.Z[i];q.t-=dt;if(q.by.dead||q.by.grab){G.Z.splice(i,1);continue}if(q.t<=0){G.Z.splice(i,1);ev('boom',{x:q.x,z:q.z,r:q.r,c:SHZ[q.by.c]||0xffc060});if(hyp(m.x-q.x,m.z-q.z)<q.r+.45&&m.y<1.1){hurtM(q.d);if(q.st&&!(m.rg>0))m.stun=Math.max(m.stun,q.st);if(!G.on)return}}}""")
r("H:[],P:[],S:[],","H:[],Z:[],P:[],S:[],");r("G.H=[];G.P=[];","G.H=[];G.Z=[];G.P=[];")
r("function wave(){","""const SHZ={zet:0x9adcff,mdi:0x7dff6a,rai:0xe8e2d0,stn:0xffd060,hei:0xffa050,unp:0x5affc0,tel:0xffffff,gsr:0xe0b850};
function mkh(c){const d=CLS[c],hp=d.hp*(1+.1*G.rank)*HPK*(1+HPN*4)*.6;return{id:G.id++,c,x:0,z:0,hp,max:hp,sp:d.sp*(.94+R()*.12),dir:0,wait:0,cd:1+R()*1.5,wind:0,stun:0,stone:0,burn:0,gear:null,flee:false,coward:false,hurt:0,kx:0,kz:0,dg:c=='thf'?1:0,loot:0,song:0,side:R()<.5?-1:1,air:0,gt:3,mv:0,tired:0,rt:6,sp0:0,raised:1}}
function wave(){""")
# ---------- στατιστικά ανά τέρας
r("function kill(h){if(h.dead)return;h.dead=true;","const sm=()=>{sv.sm=sv.sm||{};return sv.sm[G.mon]=sv.sm[G.mon]||{k:0,b:0,g:0,w:0,v:0,t:0,m:0,x:0,a:{}}};\nfunction kill(h){if(h.dead)return;h.dead=true;{const q=sm();q.k++;if(isB(h))q.b++;if(h.exec)q.x++;q.m=Math.max(q.m,G.tot+1);const a=h.exec?'claw':h.la;if(a&&A[a])q.a[a]=(q.a[a]||0)+1}")
r("sv.xp=sv.xp||{};{const x=sv.xp[G.mon]||0,","{const q=sm();q.g++;if(G.win){q.w++;q.t=q.t?Math.min(q.t,G.t):G.t}}sv.xp=sv.xp||{};{const x=sv.xp[G.mon]||0,")
r("if(G.win){st('vil');","if(G.win){sm().v++;st('vil');")
r("['xp','tr','vl',","['xp','tr','sm','vl',")
r('<p id="myt"></p>','<p id="myt"></p><div id="mys"></div>')
r("$('myt').textContent=MYTH[look];","$('myt').textContent=MYTH[look];$('mys').innerHTML=stats(look);")
r("let tab=0;const ptsOf","""const mt_=t=>Math.floor(t/60)+':'+String(t%60|0).padStart(2,'0');
function stats(k){const q=(sv.sm||{})[k],B=MYB[k],row=(a,b)=>`<div class="sr"><span>${a}</span><b>${b}</b></div>`;let h=B?row('Εχθρός από τον μύθο',CLS[B].n.replace(/^[ΟΗ] /,'')):'';if(!q||!q.k)return h+row('Δεν έχεις παίξει ακόμα με αυτό το τέρας','');
 const f=AK.slice().sort((a,b)=>(q.a[b]||0)-(q.a[a]||0))[0];return h+row('Ήρωες που έφαγε',q.k)+row('Αρχηγοί',q.b)+row('Εκτελέσεις',q.x)+row('Πιο πολλοί σε ένα παιχνίδι',q.m)+row('Νίκες',q.w+' στα '+q.g)+(q.t?row('Πιο γρήγορη νίκη',mt_(q.t)):'')+(q.v?row('Χωριά που έκαψε',q.v):'')+(q.a[f]?row('Αγαπημένη επίθεση',MON[k].at[f].n):'')}
let tab=0;const ptsOf""")
r("</style>",".sr{display:flex;justify-content:space-between;gap:12px;padding:7px 0;border-top:1px solid #0002;font:400 15px 'Sofia Sans',sans-serif}.sr b{font-weight:800;text-align:right}#mys{margin:4px 0 16px}\n</style>")
# ---------- ήρωες: ένα αρχείο ο καθένας
r("function hero(h){","""const HQ={};function needH(c,f){if(ART.M[c]){f&&f();return true}if(!HQ[c]){HQ[c]=[];const e=document.createElement('script');e.src='art/h_'+c+'.js';e.onload=()=>{const L=HQ[c];L.forEach(f=>f())};e.onerror=()=>{HQ[c]=0};document.head.append(e)}if(f)HQ[c].push(f);return false}
function hero(h){""")
r("if(!v){HV.set(h.id,v=hero(h));","if(!v){if(!needH(h.c))continue;HV.set(h.id,v=hero(h));")
r("case'wave':if(G.wave<3)","case'wave':if(MYB[G.mon])needH(MYB[G.mon]);if(MYB[G.mon])needV(MYB[G.mon]);for(const h of G.H)needH(h.c);if(G.next)for(const c of G.next.list)needH(c);if(G.wave<3)")
r("the:0x2c5a9a,per:0xcfe0ea,","dig:0x7a1f22,zet:0xb8d4e0,mdi:0x4a2458,vid:0x4a5258,bru:0x1f3f7a,mom:0xe8e0d4,rai:0x7a1822,zho:0x8a1a1c,ros:0xc8883a,stn:0x2f6a9a,iva:0xb02430,hei:0xa8763e,unp:0x2a8a7a,beo:0x7a2a22,tel:0x4a5a34,gsr:0xc9a050,the:0x2c5a9a,per:0xcfe0ea,")
r("HK={boss:2.1,","HK={boss:2.1,dig:2.1,zet:1.95,mdi:1.9,vid:2.2,bru:2.05,mom:1.8,rai:2.05,zho:2.25,ros:2.25,stn:1.95,iva:1.95,hei:1.95,unp:1.9,beo:2.25,tel:1.95,gsr:2.1,")
r("CN={","CN=Object.assign(Object.fromEntries(Object.keys(PW).map(k=>[k,[CLS[k].n.replace(/^[ΟΗ] /,'')]])),{")
i=s.index("CN=Object.assign(");j=s.index("}",s.index("scr:[",i));s=s[:j+1]+")"+s[j+1:]
r("FBT={boss:","""FBT={dig:'Κατεβάζει το ρόπαλο στο πάτωμα και πηδάει πάνω σου. Μη στέκεσαι μέσα στον κύκλο.',zet:'Πετάει. Πέφτει από ψηλά και ρίχνει ριπές ανέμου.',mdi:'Ρίχνει δηλητήριο από μακριά και γιατρεύει τους άλλους. Ξεκίνα από αυτήν.',vid:'Φοράει το πιο χοντρό παπούτσι του κόσμου. Αν πηδήξει, φύγε από κάτω.',bru:'Φωνάζει ενισχύσεις και χτυπάει το πάτωμα με το σπαθί.',mom:'Φέρνει παρέα: σκύλο, μαϊμού και φασιανό. Τουλάχιστον έτσι τους λέει.',rai:'Ρίχνει βέλη στον ουρανό και εμφανίζεται πίσω σου.',zho:'Σε δένει και μετά κατεβάζει το σπαθί. Κυνηγάει τέρατα από επάγγελμα.',ros:'Σε πιάνει με το λάσο του και πηδάει πάνω σου.',stn:'Όταν σηκώνει το βιβλίο, ό,τι του κάνεις γυρίζει πάνω σου. Περίμενε να το κλείσει.',iva:'Αλλάζει θέση σαν λύκος και φέρνει κυνηγούς.',hei:'Έχει πεθάνει πολλές φορές και ξανασηκώνεται. Θα χρειαστεί δεύτερη προσπάθεια.',unp:'Φυσάει βελάκια από μακριά και δεν μένει ποτέ στο ίδιο σημείο.',beo:'Παλεύει με τα χέρια, με το σπαθί και με ό,τι βρει. Πρόσεχε τον κύκλο.',tel:'Δεν αστοχεί ποτέ. Μη μένεις στη θέση σου.',gsr:'Βασιλιάς με στρατό. Φωνάζει πολεμιστές και ρίχνει κοντάρια από ψηλά.',boss:""")
s=s.replace("Έρχεται ${CLS[c].n.replace('Ο ','ο ')}.","Έρχεται ${CLS[c].n.replace(/^Ο /,'ο ').replace(/^Η /,'η ')}.")
# ---------- εικόνα: κύκλοι προειδοποίησης, γιατρειά
r(" case'sp':"," case'cure':for(let i=0;i<9;i++)part(h.x+(R()-.5),.5+R()*1.5,h.z+(R()-.5),0,2,0,.8,1.1,0x7dff8a,-1);break;\n case'sp':")
r(" // ήρωες\n for(const h of G.H){"," // κύκλοι: εδώ θα πέσει κάτι\n {let i=0;for(const q of menu?[]:G.Z){let e=ZM[i++];if(!e){e=new THREE.Group;const a=new THREE.Mesh(gg('Ring',.93,1,44),new THREE.MeshBasicMaterial({color:0xff4a30,transparent:true,opacity:.95,depthWrite:false,toneMapped:false})),b=new THREE.Mesh(gg('Circle',1,44),new THREE.MeshBasicMaterial({color:0xff2a18,transparent:true,opacity:.3,depthWrite:false,toneMapped:false}));a.rotation.x=b.rotation.x=-1.57;b.position.y=-.005;e.add(a,b);e.userData.b=b;S.add(e);ZM.push(e)}e.visible=true;q.t0=q.t0||q.t;e.position.set(q.x,.075,q.z);e.scale.setScalar(q.r);e.userData.b.scale.setScalar(Math.max(.05,1-q.t/q.t0));if(q.sk&&q.t<.28)for(let k=0;k<2;k++)part(q.x+(R()-.5)*q.r,q.t*22,q.z+(R()-.5)*q.r,0,-16,0,.2,1.3,SHZ[q.by.c]||0xffffff,0)}for(;i<ZM.length;i++)ZM[i].visible=false}\n // ήρωες\n for(const h of G.H){")
r("const BV=new Map,","const ZM=[],BV=new Map,")
# ---------- μεγάλωμα: στο 5 ουλές και αγκάθια, στο 10 πιο πολλά, στο 15 κρανία ηρώων, στο 20 όλα μαζί και σπίθες
r("let curM='',wantM='';","""const GRO={};let grK='';const stg=l=>l>=20?4:l>=15?3:l>=10?2:l>=5?1:0,GSC=[1,1.04,1.09,1.14,1.22];
const SPG=(()=>{const g=new THREE.ConeGeometry(.085,1,8,6),P=g.attributes.position;for(let i=0;i<P.count;i++){const t=P.getY(i)+.5;P.setZ(i,P.getZ(i)-.2*t*t)}g.computeVertexNormals();return g})();
const SKG=(()=>{const g=new THREE.Group;return()=>{const q=new THREE.Group,b=mat(0x7d6e50,{roughness:.7}),k=mat(0x0a0606,{roughness:1});mk(q,'Sphere',[.17,12,9],b,0,.05,0).scale.set(.9,1,1.05);mk(q,'Box',[.16,.1,.14],b,0,-.1,.07);for(const s of[-1,1])mk(q,'Sphere',[.052,8,6],k,s*.065,.04,.145);mk(q,'Cone',[.022,.05,3],k,0,-.02,.17);return q}})();
function grow_(){const l=lvOf((sv.xp||{})[curM]||0),n=stg(l),key=curM+n;if(key==grK||!mp)return;grK=key;for(const k in GRO)GRO[k].forEach(o=>o.parent&&o.parent.remove(o));delete GRO[curM];if(!n||!mp.b)return;
 // σημεία στην πλάτη και στους ώμους, από το ίδιο το μοντέλο
 const C=[],box=new THREE.Box3,v=new THREE.Vector3,w=new THREE.Vector3;const src=mp.bd||mp.b;src.traverse(o=>{if(!o.isMesh||!o.geometry.attributes.normal||o.userData.keep)return;const kn=Object.keys(VM).find(k=>VM[k]===o.material);if(['wet','glow','tooth'].includes(kn))return;let q=o,ok=0;while(q){if(q===mp.root)ok=1;q=q.parent}if(!ok)return;const P=o.geometry.attributes.position,N=o.geometry.attributes.normal,st=Math.max(1,P.count/500|0);for(let i=0;i<P.count;i+=st){v.fromBufferAttribute(P,i);w.fromBufferAttribute(N,i).normalize();box.expandByPoint(v);C.push([v.clone(),w.clone()])}});
 if(!C.length)return;const H_=box.max.y-box.min.y||1,W_=Math.max(box.max.x-box.min.x,.5),D_=box.max.z-box.min.z||1;const good=C.filter(([p,q])=>p.z<box.min.z+D_*.56&&(q.z<.25)&&(q.y>.2||q.z<-.2)&&p.y>box.min.y+H_*.45&&Math.abs(p.x-(box.min.x+box.max.x)/2)<W_*.42);let sd=7;const rr=()=>(sd=(sd*16807)%2147483647)/2147483647;good.sort(()=>rr()-.5);
 const want=[0,12,20,28,40][n],gap=[0,.34,.28,.24,.2][n]*Math.max(1,H_/2.2),pts=[];for(const c of good){if(pts.length>=want)break;if(pts.every(p=>p[0].distanceTo(c[0])>gap))pts.push(c)}
 const L=GRO[curM]=[],m=new THREE.MeshStandardMaterial({color:lc(n>3?0x2a1c18:0x6a583e),roughness:.5,metalness:0,envMap:ENV,envMapIntensity:.35,emissive:lc(n>3?0x3a0804:0)}),I=new THREE.InstancedMesh(SPG,m,pts.length),o=new THREE.Object3D,sz=[0,.42,.55,.66,.85][n]*Math.max(.8,H_/2.4);I.castShadow=true;I.frustumCulled=false;
 pts.forEach(([p,q],i)=>{const d=q.clone().multiplyScalar(.45);d.x+=p.x/W_*1.5;d.y+=.75;d.z-=.4;d.normalize();const h=sz*(.65+rr()*.7);o.quaternion.setFromUnitVectors(up_,d);o.position.copy(p).addScaledVector(d,h*.42);o.scale.set(1+h*.6,h,1+h*.6);o.updateMatrix();I.setMatrixAt(i,o.matrix);if(n>2&&i<(n>3?5:3)){const k=SKG();k.position.copy(p).addScaledVector(d,h*.72);k.rotation.set(-.2,(p.x>0?1:-1)*.5+3.14*(d.z<-.6?1:0),(rr()-.5)*.5);mp.root.add(k);L.push(k)}});mp.root.add(I);L.push(I)}
let curM='',wantM='';""")
r("mp=BST[k]=BST[k]||beast(k);mon.add(mp.g)","mp=BST[k]=BST[k]||beast(k);mon.add(mp.g);grK=''")
r("const D=ARTM[k],o=rig(D,k,k=='drak'),g=new THREE.Group,b=new THREE.Group,q={g,b};","const D=ARTM[k],o=rig(D,k,k=='drak'),g=new THREE.Group,b=new THREE.Group,q={g,b,root:o.b};")
r("mon.scale.setScalar(1)}else mon.scale.setScalar(rs_+=((m.rg>0?1.58:1.22)-rs_)*Math.min(1,dt*7));","grow_();mon.scale.setScalar(GSC[stg(lvOf((sv.xp||{})[curM]||0))])}else{grow_();const gs=GSC[stg(lvOf((sv.xp||{})[curM]||0))];mon.scale.setScalar(rs_+=((m.rg>0?1.58:1.22)*gs-rs_)*Math.min(1,dt*7));if(gs>1.2&&R()<.35)part(m.x+(R()-.5)*1.8,1+R()*2.2,m.z+(R()-.5)*1.4,(R()-.5)*.4,1.4,0,1,.7,R()<.5?0xff4a10:0xffa030,-1)}")
r(" case'vil':"," case'gro':break;\n case'vil':")
# μήνυμα μετά τη μάχη
s=s.replace("${G.lv1>G.lv0?`<b>Επίπεδο ${G.lv1}!</b>","${stg(G.lv1)>stg(G.lv0)?'<b>Το τέρας σου μεγάλωσε!</b> Κοίτα το στο μενού. ':''}${G.lv1>G.lv0?`<b>Επίπεδο ${G.lv1}!</b>")
r("const HQ={};","window.__needH=c=>needH(c);window.__grow=()=>grK;const HQ={};")
s=s.replace("Ο Εκλεκτός έπεσε και το χωριό αποφάσισε","Ο τελευταίος ήρωας έπεσε και το χωριό αποφάσισε")
