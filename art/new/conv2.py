# --- αίμα: σφραγίδες με ακανόνιστο σχήμα
r("dc.width=576;dc.height=816;const dg","dc.width=720;dc.height=1020;const dg")
r("new THREE.MeshStandardMaterial({map:dt_,transparent:true,roughness:.22,metalness:.1,depthWrite:false})","new THREE.MeshPhongMaterial({map:dt_,transparent:true,color:0xb0a0a0,specular:0x3a3030,shininess:70,depthWrite:false})")
r("dg.ellipse((x+7.2)*40,(z+10.2)*40,r*40,r*40*(.75+R()*.35)","dg.ellipse((x+7.2)*50,(z+10.2)*50,r*50,r*50*(.75+R()*.35)")
r("const RED=['#74060a','#880910','#960b11','#620408'];","const RED=['#4c0306','#5a0408','#660609','#3e0204'];")
r("function splat(x,z,r,c){","""const STP=Array.from({length:7},(_,k)=>{const N=150,c=document.createElement('canvas');c.width=c.height=N;const g=c.getContext('2d'),I=g.createImageData(N,N),B=[];for(let i=0;i<7;i++){const a=R()*6.3,d=R()*.2;B.push([.5+Math.cos(a)*d,.5+Math.sin(a)*d,.07+R()*.07])}
 for(let i=0;i<17;i++){const a=R()*6.3,d=.2+R()*.27,w=.008+R()*.022,n=R()<.6?5:1;for(let j=0;j<n;j++){const e=n>1?.12+(d-.12)*j/(n-1):d;B.push([.5+Math.cos(a)*e,.5+Math.sin(a)*e,n>1?w*(j==n-1?1.25:.62):w])}}
 for(let y=0;y<N;y++)for(let x=0;x<N;x++){let f=0;const u=(x+.5)/N,v=(y+.5)/N;for(const b of B){const p=u-b[0],q=v-b[1];f+=b[2]*b[2]/(p*p+q*q+1e-5)}const a=clamp((f-.86)*7,0,1),e=clamp((f-.9)*1.1,0,1),t=.62+.38*e+(R()-.5)*.05,i=(y*N+x)*4;I.data.set([86*t+20*e*e,3*t,7*t,a*236],i)}g.putImageData(I,0,0);return c});
function splat(x,z,r,c){if(!c){const s=r*(3.7+R()*.9)*50;dg.save();dg.translate((x+7.2)*50,(z+10.2)*50);dg.rotate(R()*6.3);dg.globalAlpha=.94;dg.drawImage(pick(STP),-s/2,-s/2,s,s*(.8+R()*.3));dg.restore();dirty=1;return}""")
s=s.replace("+7.2)*40","+7.2)*50").replace("+10.2)*40","+10.2)*50").replace("0,0,575)","0,0,575)").replace(",575),",",719),").replace(",815),1,1)",",1019),1,1)").replace("dg.clearRect(0,0,576,816)","dg.clearRect(0,0,720,1020)")
r("const BC=[0x9c0a10,0x7a060b,0xb80e14];","const BC=[0x5e0408,0x480306,0x78070c];")
r("new THREE.IcosahedronGeometry(.16,0)","new THREE.IcosahedronGeometry(.125,0)")
r("const skin=(o,m)=>o.traverse(e=>{if(e.isMesh&&!e.userData.keep)e.material=m})","const skin=(o,m)=>o.traverse(e=>{if(e.isMesh&&!e.userData.keep){if(e.material==VM.hair)e.visible=false;e.material=m}})")
r("CHAR=mat(0x17110f,{roughness:1}),MEAT=mat(0x8a1016,{roughness:.25}),BONE=mat(0xe8dcc0),GUT=mat(0xb5474c,{roughness:.2})","CHAR=mat(0x17110f,{roughness:1}),MEAT=mat(0x5c080c,{roughness:.22,envMap:ENV,envMapIntensity:.7}),BONE=mat(0xb8a988,{roughness:.6}),GUT=mat(0x8a3238,{roughness:.16,envMap:ENV,envMapIntensity:.8})")
s=s.replace("stump(p.b,0,1.14,0,1.6)","stump(p.b,0,1.31,0,1.1)").replace("stump(p.b,0,1.14,0,1.4)","stump(p.b,0,1.31,0,1)").replace("stump(p.b,.36,.98,0,.9)","stump(p.b,.33,1.2,0,.8)").replace("stump(p.hd,0,-.25,0,1.4)","stump(p.hd,0,-.05,0,1)").replace("stump(p.hd,0,-.25,0,1.3)","stump(p.hd,0,-.05,0,1)")
r("k=h.exec?'exec'","k=h.exec?'exec'") ;r("k=='arc'||k==''||k=='dash'&&R()<.3","k=='arc'||k==''||k=='dash'&&R()<.3||k=='swing'&&R()<.4||k=='eat'")
r("k!='cone'&&k!='beam'&&k!='pool'","k!='pool'")
# ήρωες πετρωμένοι
r("if(o.isMesh&&o.material.isMeshStandardMaterial||o.userData.m0){if(st_){o.userData.m0=o.material;o.material=STONE}else if(o.userData.m0){o.material=o.userData.m0;o.userData.m0=null}}","if(o.isMesh&&(o.material.isMeshStandardMaterial||o.userData.m0)){if(st_){o.userData.m0=o.material;if(o.material==VM.hair)o.visible=false;o.material=STONE}else if(o.userData.m0){o.material=o.userData.m0;o.visible=true;o.userData.m0=null}}")
# χτύπημα με νύχια: τρεις γρατζουνιές
r("const sect=(r0,r1,w)=>","const claws3=(L,W)=>{const P=[],I=[];for(let k=0;k<3;k++){const r0=L*(.52+.19*k),n=26,b=P.length/3;for(let i=0;i<=n;i++){const t=i/n,a=-W*(1-.06*k)+2*W*(1-.06*k)*t,w=.1*Math.sin(Math.PI*t)**.7*(1.2-.15*k);for(const q of[-1,1])P.push(Math.cos(a)*(r0+q*w),Math.sin(a)*(r0+q*w),0);if(i<n)I.push(b+2*i,b+2*i+1,b+2*i+2,b+2*i+1,b+2*i+3,b+2*i+2)}}const g=new THREE.BufferGeometry;g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setIndex(I);return g};\nconst sect=(r0,r1,w)=>")
r("new THREE.MeshBasicMaterial({color:0xfff3d8,transparent:true,opacity:0,side:2,depthWrite:false})","new THREE.MeshBasicMaterial({color:0xff5a4a,transparent:true,opacity:0,side:2,depthWrite:false,blending:THREE.AdditiveBlending})")
r("slash.position.set(m.x,.9,m.z)","slash.position.set(m.x,1.15,m.z)")
cut("const beam=new THREE.Mesh","const claws3=")
# --- γεγονότα
r("if(k=='cone')snd(900,200,.75,.3,'',1);if(k=='beam')snd(500,900,.9,.12,'sawtooth');","if(k=='swing'||k=='eat')sfx('roar',.4,ROARP()*1.1);")
r("case'grab':say(h,pick(LINES.grab),0,1);","case'toss':snd(500,120,.3,.2,'',1);if(R()<.6)sfx('scream',.4,1.1);break;case'kill2':break;case'grab':say(h,pick(LINES.grab),0,1);")
r("A[e.a].kind=='cone'||A[e.a].kind=='beam'?4:e.wk?26:14","e.wk?26:14")
# --- κάμερα
i=s.index("let VW=0,VH=0;const camP");j=s.index("addEventListener('resize',fit);fit();")
s=s[:i]+"""let VW=0,VH=0,POR=1,cD=30;const camP=new THREE.Vector3,camT=new THREE.Vector3(0,0,2),DIR=new THREE.Vector3(0,.82,.572);
function fit(){VW=innerWidth;VH=innerHeight;ren.setSize(VW,VH,false);POR=VH>VW;const hh=POR?Math.min(VH*.86,VW*1.75):VH;cam.aspect=VW/hh;cam.setViewOffset(VW,hh,0,POR?-34:0,VW,VH);cam.updateProjectionMatrix();
 // πλάτος που φαίνεται γύρω από το τέρας: 10 μέτρα σε όρθιο κινητό, λίγο πιο πολλά σε πλατιά οθόνη
 const t=Math.tan(18*Math.PI/180);cD=Math.max((POR?10.2:15)/2/(t*cam.aspect),POR?0:(12.5)/2/t)}
function eye(dt,menu){if(menu){const k=POR?1:.8;camT.set(POR?0:-2.5,1.75,-4.4);cam.position.set(camT.x+.5,3.1,-4.4+(POR?7.6/Math.min(1,cam.aspect*1.05):7.4)*k);cam.lookAt(camT.x,POR?1.15:1.6,-4.4);camP.copy(cam.position);return}
 const m=G.m,hw=Math.tan(18*Math.PI/180)*cD*cam.aspect,lx=Math.max(0,X+.9-hw),k=Math.min(1,dt*5||1);const lz=POR?4.6:5.2;camT.x+=(clamp(m.x*.9,-lx,lx)-camT.x)*k;camT.z+=(clamp(m.z-1.1,-lz,lz)-camT.z)*k;camT.y=0;
 if(eye.m){camT.x=clamp(m.x,-lx,lx);camT.z=clamp(m.z-1.1,-lz,lz)}cam.position.copy(camT).addScaledVector(DIR,cD);cam.lookAt(camT);camP.copy(cam.position)}
"""+s[j:]
cut(" shake=Math.max(0,shake-dt);zz+="," ren.render(S,cam);"," shake=Math.max(0,shake-dt);eye(dt,menu);eye.m=menu;zz+=((m.act&&m.act.h&&m.act.k!='swing'&&sv.gore?1:0)-zz)*Math.min(1,dt*9);if(zz>.01){const f=cam.getWorldDirection(new THREE.Vector3).multiplyScalar(zz*cD*.26);cam.position.add(f)}if(shake>0){cam.position.x+=(R()-.5)*shake*.6;cam.position.y+=(R()-.5)*shake*.6}\n")
# --- τέρας
r("const TM={};function draw(dt,T){const m=G.m;","const TM={};function draw(dt,T){const m=G.m;if(!mp){ren.render(S,cam);return}")
cut(" for(const f of S.userData.fl)"," const menu=")
s=s.replace(" const menu="," for(const[f,h,o]of TORCH){const k=1+Math.sin(T*11+o)*.08+Math.sin(T*23+o*3)*.06;f.scale.set(.5*(2-k),1.05*k,1);h.material.opacity=.4+k*.14}LAV.forEach((n,i)=>n.material.opacity=.55+Math.sin(T*1.7+i*2)*.25);\n const menu=",1)
r("mon.rotation.y=menu?Math.sin(T*.6)*.25:","mon.rotation.y=menu?Math.sin(T*.6)*.22+.05:ac0=='swing'?m.dir:");r("let dd=Math.atan2(","const ac0=m.act&&m.act.k;let dd=Math.atan2(")
r("mon.position.set(0,0,-4.4);mon.scale.setScalar(1.75)}else mon.scale.setScalar(.92);","mon.position.set(0,0,-4.4);mon.scale.setScalar(1)}else mon.scale.setScalar(1.04);")
cut(" mp.fl.rotation.x=w*.7;"," if(ac_){const kd=",""" const me_=curM=='medu',br=Math.sin(T*2.2);mp.fl.rotation.x=w*.7;mp.fr.rotation.x=-w*.7;mp.b.position.set(0,Math.abs(w)*.07+br*.025,0);mp.b.rotation.set(m.mv?.1:0,0,w*.05);mp.l.rotation.set(-w*.5,0,0);mp.r.rotation.set(w*.5,0,0);mp.j.rotation.x=.05+br*.05;mp.h.rotation.set(menu?.02:0,0,0);mp.g.rotation.set(0,me_&&m.mv?Math.sin(T*7)*.16:0,0);mon.rotation.x=0;
 if(menu){const P={drak:[[-1.2+br*.06,.2,-.1],[-.3,0,.2],[.05,-.05,0]],mino:[[-.9+br*.06,0,-.35],[-.1,0,.1],[.1,-.08,0]],medu:[[-.5+br*.08,0,-.55],[-.7-br*.08,0,.45],[0,Math.sin(T*.9)*.15,0]],cycl:[[-1.1+br*.06,0,-.35],[-.25,0,.12],[.08,-.1,0]]}[curM];if(P){mp.l.rotation.set(...P[0]);mp.r.rotation.set(...P[1]);mp.h.rotation.set(...P[2])}}
 mp.eye.forEach((e,i)=>e.material.opacity=(curM=='drak'?.62:.4)+Math.sin(T*3+i)*.1);
""")
r("mp.l.rotation.set(-1.75*k,0,e?-1.5:.35);mp.r.rotation.set(-1.75*k,0,e?1.5:-.35);mp.j.rotation.x=.7","mp.l.rotation.set(-1.45*k,0,e?-1.2:.25);mp.r.rotation.set(-1.45*k,0,e?1.2:-.25);mp.j.rotation.x=.5")
r("rt=mp.w||m.n3%2","rt=curM=='mino'||curM=='cycl'||m.n3%2");r("mp.b.rotation.x=k*.35;mp.h.rotation.x=k*.5;mp.sn&&mp.sn.forEach(q=>q.scale.setScalar(1+k*.9))","mp.b.rotation.x=k*.42;mp.b.position.z=k*.5;mp.h.rotation.x=k*.5;mp.h.scale.setScalar(1+k*.28)")
r("s.rotation.set(-2*k,0,(rt?1:-1)*(1-at/D.dur*2)*1.1)","s.rotation.set(-1.75*k,(rt?-1:1)*k*.3,(rt?1:-1)*(1-at/D.dur*2)*1.15)")
r("if(kd=='cone'||kd=='beam'||kd=='gaze'||kd=='roar'){mp.j.rotation.x=kd=='gaze'||kd=='beam'?.1:.6;mp.h.rotation.x=-.12;mp.l.rotation.x=mp.r.rotation.x=.7}","""if(kd=='gaze'||kd=='roar'){const k=Math.sin(Math.min(1,at/.5)*3.14);mp.j.rotation.x=kd=='gaze'?.1:.45*k;mp.h.rotation.x=kd=='gaze'?.12:-.35*k;mp.l.rotation.set(.6*k,0,-.5*k);mp.r.rotation.set(.6*k,0,.5*k);mp.b.rotation.x=kd=='gaze'?.25*k:-.15*k}
  if(kd=='swing'){const k=Math.min(1,at/.14);mp.l.rotation.set(-1.5*k,0,.28);mp.r.rotation.set(-1.5*k,0,-.28);mp.b.rotation.x=.12;mp.h.rotation.x=-.1;mp.j.rotation.x=.4}
  if(kd=='eat'){const k=Math.min(1,at/.2),e=ac_.bit?Math.max(0,1-(at-.62)*3):0,n=ac_.bit?Math.abs(Math.sin(at*16))*.4:at>.3?.55:0;mp.l.rotation.set((ac_.bit?-1.2*e:-1.75)*k,0,.35);mp.r.rotation.set((ac_.bit?-1.2*e:-1.75)*k,0,-.35);mp.j.rotation.x=n;mp.h.rotation.x=ac_.bit?-.1:-.2;mp.b.rotation.x=ac_.bit?-.05:-.12}""")
r("mp.j.rotation.x=.6}if(kd=='rock')","mp.j.rotation.x=.5}if(kd=='rock')")
r("mp.fr.rotation.x=-1.5*k;mp.b.position.y+=k*.35;mp.l.rotation.z=-1.6*k;mp.r.rotation.z=1.6*k","mp.fr.rotation.x=-1.2*k;mp.b.position.y+=k*.25;mp.l.rotation.set(-2.2*k,0,-.3*k);mp.r.rotation.set(-2.2*k,0,.3*k);mp.b.rotation.x=ac_.done?.35:-.2*k")
r("mp.l.rotation.z=-1.8;mp.r.rotation.z=1.8;mp.fl.rotation.x=mp.fr.rotation.x=.7","mp.l.rotation.z=-1.3;mp.r.rotation.z=1.3;mp.fl.rotation.x=mp.fr.rotation.x=.7")
r("if(kd=='dash'){mon.rotation.x=0;mp.b.rotation.x=.55;mp.h.rotation.x=.4;","if(kd=='dash'){mp.b.rotation.x=.5;mp.b.position.y-=.12;mp.h.rotation.x=curM=='mino'?.55:.15;")
cut(" const bm=ac_&&ac_.k=='beam'"," slash.userData.t=Math.max")
r("glow.intensity=ac_&&ac_.a=='fire'?2.6:.9;S.userData.lava.forEach((n,i)=>n.scale.setScalar(n.userData.r*(.62+Math.sin(T*1.7+i*2)*.16)));","glow.intensity=curR==2?1:.5;")
# --- ήρωες
r("for(const k in p.g)p.g[k].visible=h.gear==k;","if(h.gear&&!p.g[h.gear])p.gear(h.gear);for(const k in p.g)if(p.g[k])p.g[k].visible=h.gear==k;")
r("const s=h.mv?Math.sin(T*(h.flee?19:12)+h.id):0;","const s=h.mv?Math.sin(T*(h.flee?19:12)+h.id):0;p.o.rotation.x=h.flee?-2.4-s*.4:s*.4+(h.gear=='fire'?-.7:0);")
r("(sp?.42:0)+Math.abs(s)*.08","(sp?.46:0)+Math.abs(s)*.08")
r("if(h.grab){const k=Math.min(1,(m.act?m.act.t:0)/.25);h.gy=1.35*k;v.position.y=h.gy;v.rotation.y=m.dir+Math.PI;","if(h.th>0&&!h.grab){p.b.rotation.x=T*13}if(h.grab){const sw=ac0=='swing',k=Math.min(1,(m.act?m.act.t:0)/.25);h.gy=(sw?1.15:ac0=='eat'?1.75:1.3)*k;v.position.y=h.gy;v.rotation.y=m.dir+(sw?0:Math.PI);p.b.rotation.x=sw?1.45*k:ac0=='eat'?-.35:0;")
r("p.hb.position.y=2.6","p.hb.position.y=3.05");r("p.sk.position.y=3.35","p.sk.position.y=3.75")
r("p.ring=mk(g,'Ring',[.44,.56,24],new THREE.MeshBasicMaterial({color:0xffffff}),0,.03,0)","p.ring=mk(g,'Ring',[.5,.57,30],new THREE.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:.75,depthWrite:false}),0,.03,0)")
r("0x7be07b,depthTest","0xb9c4a8,depthTest");r("k<.4?0xff5a4a:0x7be07b","k<.4?0xe03020:0xb9c4a8");r("[.94,.08]","[.96,.055]");r("[1,.13]","[1,.09]")
r("h.gear?COL[h.gear]:h.flee?0xff3b30:0x8a7a9a","h.gear?COL[h.gear]:h.flee?0xff3b30:0x5a4e58")
r("mk(S,'Dodecahedron',[.75,0],0x8b8496)","mk(S,'Dodecahedron',[.8,1],mat(0x4a464c,{roughness:.95,flatShading:true}))")
# βέλη προς όποιον φεύγει έξω από την οθόνη
r(" sayT-=dt;const v=new THREE.Vector3;",""" {const A_=document.querySelectorAll('#hud .arr'),v=new THREE.Vector3;let n=0;if(G.on)for(const h of L.filter(h=>h.flee&&h.wait<=0)){if(n>2)break;v.set(h.x,1,h.z).project(cam);if(Math.abs(v.x)<.94&&v.y<.8&&v.y>-1)continue;const x=clamp((v.x+1)/2*VW,28,VW-28),y=clamp((1-v.y)/2*VH,110,VH-200),e=A_[n++];e.style.display='block';e.style.transform=`translate(${x-17}px,${y-17}px) rotate(${Math.atan2((1-v.y)/2*VH-VH*.45,(v.x+1)/2*VW-VW/2)}rad) scale(${1+Math.sin(T*9)*.12})`}for(;n<3;n++)A_[n].style.display='none'}
 sayT-=dt;const v=new THREE.Vector3;""")
s=s.replace('<div class="arr"></div>','<div class="arr"><svg width="34" height="34" viewBox="0 0 34 34"><path d="M31 17 9 5l5 12-5 12z" fill="#ff3b30" stroke="#1a0606" stroke-width="2"/></svg></div>')
r("b.o===m?3.6:isB(b.o)?4.2:2.7","b.o===m?3.7:isB(b.o)?4.6:3.1")
r("sun.castShadow=false}","sun.castShadow=false;TL.forEach(t=>t.visible=false)}")
r("const IC={axe:","const IC={grab:'<path d=\"M6 13V6.5a1.7 1.7 0 0 1 3.4 0V11M9.4 11V4.2a1.7 1.7 0 0 1 3.4 0V11M12.800 11V5.200a1.700 1.700 0 0 1 3.400 0V12M16.200 12V7.500a1.600 1.600 0 0 1 3.200 0V15c0 5-3 7-7 7-4.500 0-6-2.500-8.800-7.500-.9-1.700 1.100-3 2.400-1.500\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.2\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/>',bite:'<path fill=\"currentColor\" d=\"M2 4h20v5l-2.500 4L17 9l-2.500 5L12 9l-2.500 5L7 9l-2.500 4L2 9zM2 21h20v-4l-2.500-3-2.500 4-2.500-4-2.500 4-2.500-4L7 18l-2.500-4L2 17z\"/>',axe:")
r("new THREE.MeshPhongMaterial({map:dt_,transparent:true,color:0xb0a0a0,specular:0x3a3030,shininess:70,depthWrite:false})","new THREE.MeshBasicMaterial({map:dt_,transparent:true,color:0xe8e0e0,depthWrite:false,toneMapped:false})")
r("if(!v)HV.set(h.id,v=hero(h));","if(v&&v.userData.c!=h.c){S.remove(v);v=null}if(!v){HV.set(h.id,v=hero(h));v.userData.c=h.c}")
r("mon.scale.setScalar(1.04)","mon.scale.setScalar(1.22)")
r("(POR?10.2:15)","(POR?9.4:15)")
s=s.replace("0xa892bd","0x5e544e")
r("new THREE.MeshBasicMaterial({color:lc(0xff7a1e),transparent:true,depthWrite:false})","new THREE.MeshBasicMaterial({map:GT,color:0xff3a10,blending:THREE.AdditiveBlending,transparent:true,depthWrite:false})")
r("q.scale.set(w*1.3,e.L,1)","q.scale.set(w*1.9,e.L*1.15,1);{dg.lineCap='round';for(let b=0;b<3;b++){let a=0,o=(b-1)*.35;const P=d=>[(e.x+Math.sin(e.dir)*d+Math.cos(e.dir)*o+7.2)*50,(e.z+Math.cos(e.dir)*d-Math.sin(e.dir)*o+10.2)*50];dg.strokeStyle='#050303';let p=P(a);while(a<e.L){a+=.25+R()*.3;o+=(R()-.5)*.5;const q=P(Math.min(a,e.L));dg.lineWidth=(b==1?9:5)*(1-a/e.L*.7);dg.beginPath();dg.moveTo(...p);dg.lineTo(...q);dg.stroke();p=q}}dirty=1}")
r("i%3?0x8a7a9a:0xff8a3a","i%3?0x4e4640:0xff5a1a")
r("0xe9c13b});blast(m.x,m.z,r,a,D.d,D.st)","0x9a8a78});blast(m.x,m.z,r,a,D.d,D.st)")
r("const HO=","const DARKF=new THREE.Color(6.5,7.2,9.5);const HO=")
r("hairM(SM(1,.05,0,Object.assign({color:0xd4dcff},HO))","hairM(SM(1,.05,0,Object.assign({color:DARKF},HO))")
r("new THREE.IcosahedronGeometry(.125,0),new THREE.MeshBasicMaterial()","new THREE.IcosahedronGeometry(.105,0),new THREE.MeshLambertMaterial({color:0x6a6a6a,emissive:0x080404})")
r("function begin(){","function begin(){for(const i of[1,2]){FT[i]=FT[i]||tex(ART.floor[i]);CT[i]=CT[i]||tex(ART.cam[i])}")
r("position.y+=(R()-.5)*shake*.6}\n ren.render(S,cam);","position.y+=(R()-.5)*shake*.6}\n if(!window.__nr)ren.render(S,cam);")
r("p.sk.scale.setScalar(.95+Math.sin(T*9)*.12)","p.sk.scale.setScalar(.72+Math.sin(T*9)*.09)")
r("[[0,1,.3],[.9,1,.95]]","[[0,1,.2],[.93,1,.6]]");r("q.k=='acid'?0x8fe04a","q.k=='acid'?0x5f9a24")

r("b.d.style.transform=`translate(${x}px,${y}px)`;return true})","for(const o of BP)if(Math.abs(o[0]+o[2]/2-x-b.w/2)<(o[2]+b.w)/2+4&&Math.abs(o[1]-y)<b.h+3)y=o[1]-b.h-4;BP.push([x,y,b.w]);b.d.style.transform=`translate(${x}px,${Math.max(60,y)}px)`;return true})")
r("bubs=bubs.filter(b=>{b.l-=dt;","const BP=[];bubs=bubs.filter(b=>{b.l-=dt;");r("const x=clamp((v.x+1)/2*VW-b.w/2,6,VW-b.w-6),y=clamp(","let x=clamp((v.x+1)/2*VW-b.w/2,6,VW-b.w-6),y=clamp(")
r("LAV.forEach((n,i)=>n.material.opacity=.55","LAV.forEach((n,i)=>n.material.opacity=.38")
r("</style>","@media(orientation:landscape){#menu>div{margin-left:4vw;margin-right:auto;max-width:44vw}}\n</style>")
r("window.__tick=tick;","window.__tick=tick;window.__inf=()=>ren.info.render;")
