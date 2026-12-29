# ---------- γραφικά, ήχοι, μενού για το τρίτο στάδιο (τρέχει μέσα από το conv3)
LN={}
for l in json.load(open('/home/claude/vo/lines.json'))+json.load(open('/home/claude/vo/lines2.json'))+json.load(open('/home/claude/vo/lines3.json'))+json.load(open('/home/claude/vo/lines4.json'))+json.load(open('/home/claude/vo/lines5.json'))+json.load(open('/home/claude/vo/lines6.json'))+json.load(open('/home/claude/vo/lines7.json'))+json.load(open('/home/claude/vo/lines8.json'))+json.load(open('/home/claude/vo/lines9.json')):LN.setdefault(l['c'],{}).setdefault(l['k'],[]).append([l['id'],l['el']])
r("const IC={","""const IC={wing:'<path fill="currentColor" d="M2 6c8-3 15 0 20 9-4-2-6-2-8-1 0 3-1 5-3 7 0-3-1-5-3-6-2 1-3 2-4 4 0-5-1-9-2-13z"/>',fist:'<path fill="currentColor" d="M4 9c0-2 3-3 4-1 0-3 4-3 4-1 1-2 4-2 4 1 2-1 4 0 4 2v5c0 4-3 6-8 6s-8-2-8-6z"/>',ball:'<path fill="currentColor" d="M8 3a5 5 0 1 1 0 10A5 5 0 0 1 8 3zm9 8a4 4 0 1 1 0 8 4 4 0 0 1 0-8zM6 16a3 3 0 1 1 0 6 3 3 0 0 1 0-6z"/>',shield:'<path fill="currentColor" d="M12 1l9 3v7c0 6-4 10-9 12-5-2-9-6-9-12V4z"/>',chain:'<path d="M3 7a4 4 0 0 1 8 0 4 4 0 0 1-8 0zM13 17a4 4 0 0 1 8 0 4 4 0 0 1-8 0zM9 10l6 5" fill="none" stroke="currentColor" stroke-width="2.8"/>',flame:'<path fill="currentColor" d="M12 1c1 5 7 8 7 14a7 7 0 0 1-14 0c0-3 2-4 3-7 1 1 2 2 2 4 2-3 3-6 2-11z"/>',web:'<path d="M12 1v22M2 6l20 12M22 6L2 18M12 6l5 3v6l-5 3-5-3V9zM12 2l9 5v10l-9 5-9-5V7z" fill="none" stroke="currentColor" stroke-width="1.7"/>',spin:'<path d="M12 3a9 9 0 1 1-9 9M12 8a4 4 0 1 1-4 4M12 0v6l-4-3z" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"/>',spikes:'<path fill="currentColor" d="M12 1l2.500 14h-5zM3 4l7 12-4 2zM21 4l-7 12 4 2zM7 20h10v2H7z"/>',wave:'<path d="M1 17c4 0 4-12 11-12 5 0 6 6 2 6M1 21c5 0 6-3 11-3s6 3 11 3" fill="none" stroke="currentColor" stroke-width="2.800" stroke-linecap="round"/>',heart:'<path fill="currentColor" d="M12 22C4 16 1 12 1 8c0-6 8-7 11-2 3-5 11-4 11 2 0 4-3 8-11 14z"/>',""")
r("{drak:1,mino:.86,medu:1.75,cycl:.68}[G.mon]","({mino:.86,medu:1.75,cycl:.68,kali:1.6,harp:1.9,chup:1.7,cerb:.9,nemea:.95,yeti:.75,golem:.55,kram:.85,talos:.6,joro:1.8,oni:.78,fenr:.88,hydra:1.15,nian:1.05,mant:1.2,skyl:1.45,ammit:.72,baba:.62,groot:.58,krak:.66}[G.mon]||1)")
# ---------- ατάκες και φωνές
cut("LINES={","const d_=","""LN="""+json.dumps(LN,ensure_ascii=False,separators=(',',':'))+""",used={};
// οι φωνές είναι ένα αρχείο ανά ήρωα και φορτώνουν όταν έρχεται
window.VO={};const VQ={},VB={};let VA=[],vk=1;function needV(c){if(VQ[c])return;VQ[c]=1;const s=document.createElement('script');s.src='art/v_'+c+'.js';s.onerror=()=>{VQ[c]=0};document.head.append(s)}
function voice(id,h,force){const D=window.VO[id.slice(0,-2)];if(!ac||!mst||mute||!sv.vo||!D||!D[id])return;if(VA.length>=(force?3:2))return;const q={h,id};VA.push(q);const off=()=>{VA=VA.filter(o=>o!==q)};
 const go=b=>{if(q.stop)return off();const s=ac.createBufferSource(),g=ac.createGain();s.buffer=b;g.gain.value=1.5;s.connect(g);let n=g;if(ac.createStereoPanner&&h){const p=ac.createStereoPanner();p.pan.value=clamp((h.x-G.m.x)/9,-.6,.6);g.connect(p);n=p}n.connect(mst);q.s=s;q.g=g;s.onended=off;s.start();const u=bubs.find(o=>o.id==id);if(u)u.l=Math.max(u.l,b.duration+.3)};
 if(VB[id])return go(VB[id]);const s=atob(D[id]),u=new Uint8Array(s.length);for(let i=0;i<s.length;i++)u[i]=s.charCodeAt(i);const ok=b=>{const K=Object.keys(VB);if(K.length>60)delete VB[K[0]];VB[id]=b;go(b)};try{const p=ac.decodeAudioData(u.buffer,ok,off);p&&p.catch&&p.catch(off)}catch(e){off()}}
// όποιος πεθαίνει κόβεται στη μέση
function hush(h){for(const q of VA)if(!h||q.h===h&&!q.keep){q.stop=1;if(q.s)try{q.g.gain.setTargetAtTime(0,ac.currentTime,.03);q.s.stop(ac.currentTime+.15)}catch(e){}}}
function talk(h,k,force,as){const c=as||h.c,L=LN[c]&&LN[c][k];if(!L)return;const u=used[c+k]=(used[c+k]||[]).filter((_,i,a)=>a.length<L.length);let p=L.filter(l=>!u.includes(l[0]));if(!p.length)p=L;const l=pick(p);u.push(l[0]);if(!say(h,l[1],0,force,l[0]))return;voice(l[0],h,force)}
""")
r("function say(o,t,me,force){if(!force&&(sayT>0||bubs.length>2))return;sayT=1.1;","function say(o,t,me,force,id){if(!force&&(sayT>0||bubs.length>2))return false;sayT=1.3;")
r("bubs.push({o,d,l:1.9,w:0,h:0})}","bubs.push({o,d,id,l:1.4+t.length*.035,w:0,h:0});return true}")
cut("case'in':if(isB(h))","case'atk':{","case'in':if(isB(h))talk(h,'in',1);else if(R()<.45)talk(h,'in');break;\n ")
r("say(h,pick(LINES.grab),0,1)","talk(h,'grab',1)");r("say(h,pick(LINES.fear))","talk(h,'fear')")
r("say(h,pick(LINES.stuck),0,1)","talk(h,'stuck',1)");r("say(h,pick(LINES.raise),0,1)","if(e.by)talk(e.by,'raise',1);setTimeout(()=>{if(!h.dead&&!h.out)talk(h,'raised',1,'doc')},1500)")
r("case'neigh':snd(900,500,.35,.1,'sawtooth');break;case'tired':say(h,pick(['Ουφ… ένα λεπτό.','Το άλογο λαχάνιασε!']),0,1);break;","case'neigh':snd(900,500,.35,.1,'sawtooth');if(R()<.7)talk(h,'dash',1);break;case'tired':talk(h,'tired',1);break;")
r("if(R()<.35)say(h,pick(LINES.counter))","if(R()<.4)talk(h,'ctr')");r("if(R()<.12)say(h,e.wk?pick(LINES.weak):pick(A[e.a].say))","if(isB(h)&&h.hp<h.max*.35&&!h.lw&&h.hp>0){h.lw=1;talk(h,'low',1)}else if(R()<.16)talk(h,e.wk&&R()<.7?'weak':'hit')")
r("say(h,pick(e.full?LINES.full:LINES.flee),0,1)","talk(h,'flee',1)")
r("case'swap':say(h,A[h.gear].sw,0,1);","case'swap':talk(h,'sw'+h.gear,1);");r("case'swing':snd(700,250,.07,.05,'',1);","case'swing':snd(700,250,.07,.05,'',1);if(h.c=='hun')talk(h,'net');else if(R()<.17)talk(h,'atk');")
r("case'heal':for","case'heal':if(e.by&&R()<.3)talk(e.by,'heal');for")
r("case'kill':killS(h);","case'kill':killS(h);hush(h);if(isB(h)){const q=LN[h.c].die,l=pick(q);voice(l[0],h,1);const u=VA[VA.length-1];if(u&&u.id==l[0])u.keep=1}else{const o=live().filter(o=>o.wait<=0&&!o.grab&&!o.flee);if(o.length&&R()<.33){const w=pick(o);setTimeout(()=>{if(!w.dead&&!w.out&&G.on)talk(w,'ally')},650)}}")
r("msg('Σε νίκησαν');setTimeout(over,1500);break;","msg('Σε νίκησαν');{const w=live().filter(o=>o.wait<=0);if(w.length)setTimeout(()=>{if(w[0])talk(pick(w),'win',1)},500)}setTimeout(over,2300);break;")
# νέα γεγονότα
r(" case'spit':burst(e.x,.2,e.z,16,0x8fe04a,4);break;",""" case'spit':burst(e.x,.2,e.z,16,e.c||0x8fe04a,4);break;
 case'bite1':snd(900-e.i*60,160,.1,.12,'',1);slash.userData.t=.16;if(e.i==0&&R()<.3)sfx('roar',.25,ROARP()*1.3);break;
 case'rope':for(const h of e.L)ROPE.push({h,l:.55,c:e.c});snd(260,900,.22,.16,'sawtooth');snd(1200,300,.25,.12,'',1);break;
 case'clang':if(R()<.8){snd(2300,1500,.12,.12,'triangle');snd(3100,2200,.09,.05,'square')}burst(m.x+(R()-.5)*1.2,1.4,m.z+.4,6,0xffd98a,5,.8);break;
 case'guard':sfx('roar',.6,ROARP());ring(m.x,m.z,2.6,0xffc85a,.5);break;
 case'net':say(m,'Δίχτυ!',1,1);snd(500,200,.25,.15,'',1);break;
 case'dodge':talk(h,'dodge',1);snd(600,1500,.12,.1,'triangle');for(let i=0;i<8;i++)part(h.x,.8,h.z,(R()-.5)*3,R()*2,(R()-.5)*3,.4,1,0x5e544e,2);break;
 case'steal':talk(h,'steal');snd(1300,2100,.09,.1,'triangle');for(let i=0;i<e.b*2;i++)part(m.x,1.5,m.z,(h.x-m.x)*2+R()-.5,3,(h.z-m.z)*2+R()-.5,.6,1.3,0xe8dcc0,9);break;
 case'song':talk(h,'song');ring(h.x,h.z,7.5,0xffcf5a,.7);[392,494,587,784].forEach((f,i)=>setTimeout(()=>snd(f,f,.22,.07,'triangle'),i*110));break;
 case'fuse':talk(h,'boom',1);snd(1800,2600,.9,.05,'',1);break;
 case'kaboom':ring(e.x,e.z,2.7,0xffa03c,.45);for(let i=0;i<46;i++){const a=R()*6.28,v=3+R()*8;part(e.x,.7,e.z,Math.cos(a)*v,2+R()*6,Math.sin(a)*v,.5+R()*.5,2.2,i%3?0xff8a2a:0x3a3230,5)}splat(e.x,e.z,1.1,'#0d0908');shake=.55;snd(180,30,.6,.5,'sine');snd(900,60,.5,.45,'',1);sfx('crack',.8,.6);break;""")
r("const w=1.25*(G.mut.stompB?1.35:1)","const w=(e.W||1.25)*(G.mut.stompB?1.35:1)");r("new THREE.MeshBasicMaterial({map:GT,color:0xff3a10,","new THREE.MeshBasicMaterial({map:GT,color:e.wet?0x3a86b8:0xff3a10,");r("{dg.lineCap='round';","if(!e.wet){dg.lineCap='round';");r("i%3?0x4e4640:0xff5a1a","e.wet?(i%2?0x9fd0e8:0x4a88b0):G.mon=='yeti'?0xe6eef5:i%3?0x4e4640:0xff5a1a")
r("const HV=new Map,PV=new Map,QV=new Map,FX=[];","""const HV=new Map,PV=new Map,QV=new Map,SV=new Map,FX=[],ROPE=[];
const dsc=f=>{const c=document.createElement('canvas');c.width=c.height=256;const g=c.getContext('2d');g.translate(128,128);f(g);const t=new THREE.CanvasTexture(c);t.encoding=THREE.sRGBEncoding;return t};
const blobT=(a,b)=>dsc(g=>{const q=g.createRadialGradient(-30,-34,8,0,0,122);q.addColorStop(0,b);q.addColorStop(.35,a);q.addColorStop(1,a);g.fillStyle=q;g.beginPath();for(let i=0;i<=60;i++){const t=i/60*6.283,r=104+10*Math.sin(t*3+1)+8*Math.sin(t*7);g.lineTo(Math.cos(t)*r,Math.sin(t)*r)}g.fill()});
const WEBT=[dsc(g=>{g.strokeStyle='#f1efe6';g.lineCap='round';for(let i=0;i<12;i++){const a=i/12*6.283;g.lineWidth=3;g.beginPath();g.moveTo(0,0);g.lineTo(Math.cos(a)*124,Math.sin(a)*124);g.stroke()}for(let k=1;k<8;k++){g.lineWidth=2.2;g.beginPath();for(let i=0;i<=12;i++){const a=i/12*6.283,r=k*16,b=a-.262;if(i)g.quadraticCurveTo(Math.cos(b)*r*.86,Math.sin(b)*r*.86,Math.cos(a)*r,Math.sin(a)*r);else g.moveTo(Math.cos(a)*r,Math.sin(a)*r)}g.stroke()}}),blobT('#3a2408','#c08a2a'),blobT('#07070c','#39405e')];
const NETM=new THREE.MeshBasicMaterial({color:0x9a8052,wireframe:true}),netM=new THREE.Mesh(new THREE.SphereGeometry(1.55,14,9),NETM);netM.scale.y=1.15;netM.visible=false;S.add(netM);""")
r(" goreStep(dt);\n",""" for(const p of G.S){let v=SV.get(p.id);if(!v){v=new THREE.Group;if(G.mon=='yeti')mk(v,'Dodecahedron',[.3,1],p.c);else mk(v,'Cone',[.09,1,6],p.c).rotation.x=1.57;v.rotation.y=Math.atan2(p.vx,p.vz);S.add(v);SV.set(p.id,v)}v.position.set(p.x,1.05,p.z)}
 for(const[id,v]of SV)if(!G.S.some(p=>p.id==id)){S.remove(v);SV.delete(id)}
 for(let i=ROPE.length;i--;){const o=ROPE[i];o.l-=dt;if(o.l<=0||!G.on){if(o.m)S.remove(o.m);ROPE.splice(i,1);continue}if(!o.m)o.m=mk(S,'Cylinder',[.07,.1,1,7],o.c);const a=new THREE.Vector3(m.x,1.5,m.z),b=new THREE.Vector3(o.h.x,1.05,o.h.z),d=b.clone().sub(a);o.m.position.copy(a).addScaledVector(d,.5);o.m.scale.set(1,d.length(),1);o.m.quaternion.setFromUnitVectors(up_,d.normalize())}
 netM.visible=m.net>0&&!menu;if(netM.visible){netM.position.set(m.x,1.3,m.z);netM.rotation.y=Math.sin(T*22)*.12}
 if(m.guard>0&&R()<.6){const a=R()*6.28;part(m.x+Math.cos(a)*1.3,.4+R()*2.4,m.z+Math.sin(a)*1.3,0,1.2,0,.4,1,0xffd070,0)}
 goreStep(dt);\n""")
r("mk(v,'Cylinder',[.04,.04,.9,5],0xf3e6c6).rotation.x=1.57;mk(v,'Cone',[.1,.25,5],0xff5a4a,0,0,.5).rotation.x=1.57;","if(p.net){const n=new THREE.Mesh(gg('Sphere',.55,8,6),NETM);v.add(n)}else{mk(v,'Cylinder',[.04,.04,.9,5],0xf3e6c6).rotation.x=1.57;mk(v,'Cone',[.1,.25,5],0xff5a4a,0,0,.5).rotation.x=1.57}")
r("v.position.set(q.x,0,q.z);S.add(v);QV.set(q.id,v)}","if(q.k=='web'){const e=new THREE.Mesh(gg('Plane',2,2),new THREE.MeshBasicMaterial({map:WEBT[q.v],transparent:true,depthWrite:false,opacity:.95}));e.rotation.x=-1.57;e.rotation.z=q.id;e.position.y=.06;e.scale.setScalar(q.r);v.add(e)}v.position.set(q.x,0,q.z);S.add(v);QV.set(q.id,v)}")
r("0x5f9a24:q.k=='rock'","0x5f9a24:q.k=='web'?0xb8b4a8:q.k=='rock'");r("else if(q.k=='acid'){","else if(q.k=='web'){v.children[2].material.opacity=Math.min(.95,q.t)}else if(q.k=='acid'){")
# κινήσεις
r("const w=m.mv?Math.sin(T*12):0,ac_=m.act","const QD=QUAD.has(curM);const w=m.mv?Math.sin(T*(QD?14:12)):0,ac_=m.act")
r("const TM={};","const QUAD=new Set(['cerb','nemea','fenr','nian','mant','ammit','groot']),HEAD=new Set(['medu','hydra','cerb','fenr','mant','ammit','skyl','joro','groot','krak']);const TM={};")
r("if(G.mon=='medu'){mp.b.rotation.x=k*.42;","if(HEAD.has(curM)){mp.b.rotation.x=k*(QD?.1:.42);")
r(" if(m.stun>0){mp.h.rotation.z","""  if(kd=='flurry'){const n=A.claw.nn,q=at/(A.claw.dur)*n,f=Math.sin((q%1)*3.14),z=(q|0)%2?1:-1;if(HEAD.has(curM)){mp.h.rotation.set(f*.4,z*f*.4,0);mp.h.position.z=(mp.hz=mp.hz===undefined?mp.h.position.z:mp.hz)+f*.45;mp.j.rotation.x=.55*(1-f);mp.b.rotation.x=f*.1}const s=z>0?mp.r:mp.l;s.rotation.set(-1.6*f,0,z*(1-(q%1)*2)*.9);if(!QD)mp.b.rotation.y=z*f*.35}
  if(kd=='carry'){mp.l.rotation.z=-1.1+Math.sin(T*26)*.6;mp.r.rotation.z=1.1-Math.sin(T*26)*.6;mp.fl.rotation.x=mp.fr.rotation.x=.5;mp.b.rotation.x=.25}
  if(kd=='pull'){const k=Math.sin(Math.min(1,at/.55)*3.14);mp.l.rotation.set(-1.5*k,0,.2);mp.r.rotation.set(-1.5*k,0,-.2);mp.b.rotation.x=-.25*k;mp.h.rotation.x=.2*k;mp.j.rotation.x=.4*k}
  if(kd=='volley'){const k=Math.sin(Math.min(1,at/.42)*3.14);mp.l.rotation.set(-2.2*k,0,-.3*k);mp.r.rotation.set(-2.2*k,0,.3*k);mp.b.rotation.x=(at<.16?-.3:.35)*k;mp.h.rotation.x=.2*k}
  if(kd=='guard'){mp.b.rotation.x=-.18;mp.h.rotation.x=-.3;mp.j.rotation.x=.5}
  if(kd=='spin'){mon.rotation.y+=dt*17;mp.l.rotation.set(-.3,0,-1.2);mp.r.rotation.set(-.3,0,1.2);if(R()<.8)part(m.x+(R()-.5)*3,.2,m.z+(R()-.5)*3,(R()-.5)*5,1.5,(R()-.5)*5,.4,1.3,curM=='krak'||curM=='skyl'?0x7fb4cc:0x5e544e,2)}
  if(kd=='trap'){mp.h.rotation.x=.25;mp.j.rotation.x=.5;mp.b.rotation.x=.12}
  if(QD){mp.b.rotation.x*=.4;mp.l.rotation.x*=.62;mp.r.rotation.x*=.62;mp.l.rotation.z*=.4;mp.r.rotation.z*=.4;if((kd=='eat'||kd=='swing'||kd=='exec')){mp.b.rotation.x=-.16;mp.l.rotation.x=mp.r.rotation.x=-.55}}}else if(mp.hz!==undefined)mp.h.position.z=mp.hz;
 if(QD&&m.mv)mp.b.rotation.x=.03;
 if(m.stun>0){mp.h.rotation.z""")
r("R()-.5,.4,1.4,0x5e544e,2)}}\n","R()-.5,.4,1.4,0x5e544e,2)}\n")
r("h.gy=(sw?1.15:ac0=='eat'?1.75:1.3)*k;","if(ac0!='carry')h.gy=(sw?1.15:ac0=='eat'?1.75:1.3)*k;")
r("(m.act&&m.act.h&&m.act.k!='swing'&&sv.gore?1:0)","(m.act&&m.act.h&&m.act.k!='swing'&&m.act.k!='carry'&&sv.gore?1:0)")
r("if(h.wind>0&&(h.c=='war'||isB(h)))","if(h.song>0&&R()<.05)part(h.x,2.4,h.z,0,1.2,0,.6,1,0xffcf5a,0);if(h.fuse){if(R()<.8)part(h.x,2.1,h.z,(R()-.5)*3,3,(R()-.5)*3,.3,1.1,0xffc040,5);p.ring.material.color.set(T*14%2>1?0xff3b30:0xffffff);p.ring.scale.setScalar(3.4);p.b.scale.setScalar(1.4*(1.05+Math.sin(T*40)*.07))}else if(h.wind>0&&(h.c=='war'||h.c=='thf'||isB(h)))")
r("k=h.exec?'exec':h.stone>0?'gaze':h.la?A[h.la].kind:'',big=","kk=h.exec?'exec':h.stone>0?'gaze':h.la?A[h.la].kind:'',k=h.self||h.c=='kam'?'ring':{flurry:'arc',volley:'arc',pull:'arc',spin:'arc',guard:'arc',trap:'arc',carry:'ring'}[kk]||kk,big=")
r("bite=G.mon!='mino'","bite=!['mino','golem','talos','kram'].includes(G.mon)")
r("heal:0xf0ead8,","heal:0xf0ead8,thf:0x4a4a55,bar:0xb8483c,hun:0x7a6238,kam:0xc8742a,")
r("heal:['θεραπεύτρια','θεραπεύτριες'],","heal:['θεραπεύτρια','θεραπεύτριες'],thf:['κλέφτης','κλέφτες'],bar:['βάρδος','βάρδοι'],hun:['κυνηγός','κυνηγοί'],kam:['μπουρλοτιέρης','μπουρλοτιέρηδες'],")
r("const NEXT={2:","const NEXT={1:'<p>Μαζί τους έρχεται <b>κλέφτης</b>. Αποφεύγει το πρώτο χτύπημα και σου παίρνει κόκαλα. Αν τον πιάσεις, τα παίρνεις πίσω.</p>',4:'<p>Έρχεται <b>κυνηγός με δίχτυ</b> και <b>βάρδος</b> που τους κάνει όλους πιο γρήγορους. Ξεκίνα από τον βάρδο.</p>',2:")
r("καθυστερούν όλους, κι εσένα.</p>'","καθυστερούν όλους, κι εσένα. Έρχεται και <b>μπουρλοτιέρης</b> με βαρέλι: ρίξ’ τον πάνω στους φίλους του.</p>'")
# φόρτωμα φωνών, τυχαίες κουβέντες
r("for(const i of[1,2]){FT[i]","needV('war');needV('arc');needV('scr');for(const i of[1,2]){FT[i]")
r("case'wave':","case'wave':for(const h of G.H)needV(h.c);if(G.H.some(h=>h.c=='doc'))needV('doc');for(const c of WAVES[Math.min(7,G.wave+1)])needV(c);")
r("step(dt,inp.x+kx,inp.z+kz);events();","step(dt,inp.x+kx,inp.z+kz);events();if(G.on&&(gT-=dt)<0){gT=3.5+R()*4;const L=live().filter(h=>h.wait<=0&&!h.flee&&!h.grab&&!(h.fear>0));if(L.length){const h=pick(L);talk(h,h.c=='scr'?(L.length==1?'alone':'note'):'gen')}}")
r("let last=0,T=0,","let gT=4,last=0,T=0,");r("sel:{},runs:0,gore:1}","sel:{},runs:0,gore:1,vo:1}")
r('<button id="gore">','<button id="voi"><b>Φωνές: ναι</b></button><button id="gore">')
r("const gl=()=>","const vl=()=>$('voi').firstChild.textContent='Φωνές: '+(sv.vo?'ναι':'όχι');vl();$('voi').onclick=()=>{sv.vo=sv.vo?0:1;vl();save();if(!sv.vo)hush()};const gl=()=>")
r("function pause(v){if(v&&!G.on)return;","function pause(v){if(v&&!G.on)return;if(v)hush();")
# μενού
cut("#mons{display:grid;","#rankb{","""#mons{display:grid;grid-auto-flow:column;grid-template-rows:repeat(2,1fr);grid-auto-columns:104px;gap:6px;overflow-x:auto;touch-action:pan-x;scrollbar-width:none;margin:0 -16px;padding:0 16px;scroll-padding:0 40%}#mons::-webkit-scrollbar{display:none}#mons button{background:#120c18cc;border-radius:7px;min-height:52px;padding:6px 5px;font-size:14px;line-height:1.12;touch-action:pan-x}#mons button span{display:block;font-weight:400;font-size:13px;color:#cfc4dc;margin-top:2px}#mons .on{background:#fff;color:#221a26}#mons .on span{color:#5b4a66}#mons .lk{background:#120c1899;color:#d6cce0}
#menu .mh{display:flex;justify-content:space-between;align-items:center;gap:10px;font-size:15px}#menu .mh b{font-weight:800}#mythb{background:#120c18cc;border:1px solid #ffffff55;border-radius:7px;min-height:40px;padding:0 14px;font-size:15px}
#myth .paper h2{margin-top:0}#myth .paper p{font-size:18px;line-height:1.5}
@media(orientation:landscape) and (max-height:520px){#mons{grid-template-rows:1fr}#menu #how,#menu #memo{display:none}#mons{margin:0;padding:0}}
""")
r('<p id="mdesc"></p>','<div class="mh"><span id="mland"></span><button id="mythb">Ο μύθος</button></div><p id="mdesc"></p>')
r('<div class="scr" id="pause">','<div class="scr" id="myth"><div class="paper"><h2 id="myn"></h2><p id="myt"></p><button class="go" id="myx" style="color:#fff">Πίσω</button></div></div>\n<div class="scr" id="pause">')
r("['menu','news','nest','pause']","['menu','news','nest','pause','myth']")
r("class=\"${q==k?'on':''}\"","class=\"${q==k?'on':sv.own[q]?'':'lk'}\"")
r("function menu(){show('menu');const k=look,",open('myths.js').read()+"$('mythb').onclick=()=>{$('myn').textContent=MON[look].n;$('myt').textContent=MYTH[look];show('myth')};$('myx').onclick=()=>menu();\nfunction menu(){show('menu');const sx=$('mons').scrollLeft,k=look,")
r(" $('mdesc').innerHTML=`${M.d} <b>"," {const o=$('mons'),b=o.querySelector('.on');o.scrollLeft=sx;const q=b.getBoundingClientRect(),w=o.getBoundingClientRect();if(q.left<w.left+10||q.right>w.right-10)o.scrollLeft+=q.left-w.left-w.width/2+52}$('mland').innerHTML=`<b>${M.n}</b>, ${M.land}`;\n $('mdesc').innerHTML=`${M.d} ${M.p||''} <b>")
r("menu=$('menu').classList.contains('on')||$('nest').classList.contains('on')","menu=$('menu').classList.contains('on')||$('nest').classList.contains('on')||$('myth').classList.contains('on')")
r("cam.setViewOffset(VW,hh,0,POR?-34:0,VW,VH);cam.updateProjectionMatrix();","fit.h=hh;eye.v=0;cam.setViewOffset(VW,hh,0,POR?-34:0,VW,VH);cam.updateProjectionMatrix();")
r("function eye(dt,menu){","function eye(dt,menu){if(!!eye.v!=!!menu){eye.v=menu;cam.setViewOffset(VW,fit.h,0,POR?(menu?VH*.15:-34):0,VW,VH);cam.updateProjectionMatrix()}")
exec(open('conv5.py').read())
exec(open('conv6.py').read())
exec(open('conv7.py').read())
exec(open('conv8.py').read())
exec(open('conv9.py').read())
exec(open('conv10.py').read())
exec(open('conv11.py').read())
exec(open('conv12.py').read())
exec(open('conv13.py').read())
exec(open('conv14.py').read())
exec(open('conv15.py').read())
exec(open('conv16.py').read())
exec(open('conv17.py').read())
exec(open('conv18.py').read())
exec(open('conv19.py').read())
exec(open('conv20.py').read())
exec(open('conv21.py').read())
exec(open('conv22.py').read())
exec(open('conv23.py').read())
exec(open('conv25.py').read())
exec(open('conv26.py').read())
import glob
VOK=[f[6:-3] for f in sorted(glob.glob('art/v_*.js'))]
r("window.VO={};","window.VO={};const VOK="+json.dumps(VOK)+";");r("function needV(c){if(VQ[c])return;","function needV(c){if(VQ[c]||!VOK.includes(c))return;")
if not VOK:r('<button id="voi">','<button id="voi" hidden style="display:none">')
