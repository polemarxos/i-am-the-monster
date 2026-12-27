import json,base64,sys,re
s=open('../teras/index.html').read()
def r(a,b):
    global s
    assert a in s,a[:80];s=s.replace(a,b,1)
b64=lambda f:base64.b64encode(open(f,'rb').read()).decode()
r("// --- τα τέρατα\n","""// --- νέα γραφικά
const NEW=window.LOOK!==0;
if(NEW){for(const o of S.children.slice())if(o.isMesh||o.isGroup)S.remove(o);for(const g of RG)S.remove(g);for(const k in TR)S.remove(TR[k])}
const tex=u=>{const t=new THREE.TextureLoader().load(u);t.encoding=THREE.sRGBEncoding;t.anisotropy=8;return t};
let ENV=null;if(NEW){const c=document.createElement('canvas');c.width=256;c.height=128;const g=c.getContext('2d'),l=g.createLinearGradient(0,0,0,128);l.addColorStop(0,'#8fa4d0');l.addColorStop(.42,'#3a3a52');l.addColorStop(.55,'#5a2f1a');l.addColorStop(1,'#120c0c');g.fillStyle=l;g.fillRect(0,0,256,128);for(const x of[30,95,160,225]){const q=g.createRadialGradient(x,62,0,x,62,20);q.addColorStop(0,'#fff0c0');q.addColorStop(.3,'#ff9a3a');q.addColorStop(1,'#ff6a0000');g.fillStyle=q;g.fillRect(x-24,30,48,60)}g.fillStyle='#dfe8ff';g.fillRect(100,4,60,16);const t=new THREE.CanvasTexture(c);t.mapping=THREE.EquirectangularReflectionMapping;t.encoding=THREE.sRGBEncoding;ENV=new THREE.PMREMGenerator(ren).fromEquirectangular(t).texture}
const torch=[];if(NEW){
 S.background.set(0x050406);
 const fl=new THREE.Mesh(new THREE.PlaneGeometry(14.4,20.4),new THREE.MeshBasicMaterial({map:tex(window.ART.floor),toneMapped:false}));fl.rotation.x=-Math.PI/2;S.add(fl);S.userData.floor=fl;
 const sh=new THREE.Mesh(new THREE.PlaneGeometry(14.4,20.4),new THREE.ShadowMaterial({opacity:.55}));sh.rotation.x=-Math.PI/2;sh.position.y=.018;sh.receiveShadow=true;S.add(sh);
 const pc=new THREE.PerspectiveCamera(44,.75,.1,100);pc.position.set(0,30*.84,30*.55);pc.lookAt(0,0,-.2+0);pc.updateMatrixWorld();pc.updateProjectionMatrix();
 const pm=new THREE.ShaderMaterial({uniforms:{t:{value:tex(window.ART.cam)},m:{value:new THREE.Matrix4().multiplyMatrices(pc.projectionMatrix,pc.matrixWorldInverse)}},vertexShader:'uniform mat4 m;varying vec4 q;void main(){vec4 w=modelMatrix*vec4(position,1.);q=m*w;gl_Position=projectionMatrix*viewMatrix*w;}',fragmentShader:'uniform sampler2D t;varying vec4 q;void main(){vec4 c=texture2D(t,q.xy/q.w*.5+.5);if(c.a<.5)discard;gl_FragColor=vec4(c.rgb,1.);}'});
 const px=(k,a,x,y,z)=>{const m=new THREE.Mesh(new THREE[k+'Geometry'](...a),pm);m.position.set(x,y,z);S.add(m);return m};
 for(const s of[-1,1]){px('Box',[1.3,2.1,23],s*(X+.66),1.05,-.2);px('Box',[1.6,.24,23],s*(X+.62),.12,-.2);for(const q of[-8.3,-3.3,2.9,7.9])px('Box',[.72,2.56,1.1],s*(X-.02),1.28,q);px('Box',[6.6,4.5,1.2],s*5.1,2.2,-Z-.72);px('Box',[.8,3.2,1.1],s*1.85,1.6,-Z-.4);px('Box',[.14,3,1.4],s*1.68,1.5,-Z+.55);
  px('Box',[1.75,.32,1.75],s*4.2,.16,-2.6);px('Cylinder',[.62,.84,.4,28],s*4.2,.5,-2.6);px('Cylinder',[.56,.6,2,28],s*4.2,1.6,-2.6);px('Cylinder',[.8,.6,.4,28],s*4.2,2.7,-2.6);px('Box',[1.7,.26,1.7],s*4.2,2.98,-2.6)}
 px('Box',[4.6,1.6,1.1],0,3.6,-Z-.7);px('Plane',[3.4,3.6],0,1.7,-Z-1.45);{const f=px('Plane',[3.4,1.7],0,.0,-Z-.75);f.rotation.x=-Math.PI/2};px('Box',[4.4,.28,2.2],0,.14,Z-.7);px('Box',[3.2,.28,1.5],0,.4,Z-.45);
 const gc=document.createElement('canvas');gc.width=gc.height=128;const g=gc.getContext('2d'),q=g.createRadialGradient(64,64,0,64,64,64);q.addColorStop(0,'rgba(255,190,90,1)');q.addColorStop(.18,'rgba(255,120,30,.65)');q.addColorStop(.5,'rgba(255,80,10,.16)');q.addColorStop(1,'rgba(255,60,0,0)');g.fillStyle=q;g.fillRect(0,0,128,128);const gt=new THREE.CanvasTexture(gc);S.userData.gt=gt;
 const fc=document.createElement('canvas');fc.width=64;fc.height=128;{const g=fc.getContext('2d');for(const[w,h,c]of[[26,112,'#ff5a10'],[18,84,'#ff9a20'],[10,52,'#ffe58a']]){g.fillStyle=c;g.filter='blur(2px)';g.beginPath();g.moveTo(32,126-h);g.bezierCurveTo(32+w*.6,126-h*.55,32+w,118-h*.2,32,126);g.bezierCurveTo(32-w,118-h*.2,32-w*.5,126-h*.6,32,126-h);g.fill()}}const ft=new THREE.CanvasTexture(fc);ft.encoding=THREE.sRGBEncoding;
 for(const[x,y,z]of[...[-1,1].flatMap(s=>[-8.3,-3.3,2.9,7.9].map(q=>[s*(X-.42),2,q])),[-3.1,2.7,-Z+.12],[3.1,2.7,-Z+.12]]){const f=new THREE.Sprite(new THREE.SpriteMaterial({map:ft,depthWrite:false,transparent:true,toneMapped:false}));f.center.set(.5,.08);f.position.set(x,y+.1,z);f.scale.set(.5,1,1);S.add(f);const h=new THREE.Sprite(new THREE.SpriteMaterial({map:gt,blending:THREE.AdditiveBlending,depthWrite:false,transparent:true}));h.position.set(x,y+.5,z);h.scale.setScalar(3.4);S.add(h);torch.push([f,h,R()*9])}
 S.traverse(o=>{if(o.isHemisphereLight){o.color.set(0x8c9ad0);o.groundColor.set(0x3a2018);o.intensity=.95}if(o.isDirectionalLight){o.color.set(0xcfdcff);o.intensity=1.9}});
 for(const s of[-1,1]){const p=new THREE.PointLight(0xff8a3c,1.5,17,1.4);p.position.set(s*6.4,3,0);S.add(p)}const p=new THREE.PointLight(0xffc48a,1.6,13,1.3);p.position.set(0,3,-Z+.4);S.add(p)}
// μοντέλα από Blender: κομμάτια με χρώμα και σκιά ανά κορυφή
const MM={};const VM={matte:new THREE.MeshStandardMaterial({vertexColors:true,roughness:.82,emissive:0x000000}),metal:new THREE.MeshStandardMaterial({vertexColors:true,roughness:.33,metalness:.92,envMap:ENV,envMapIntensity:1.5}),glow:new THREE.MeshBasicMaterial({vertexColors:true,toneMapped:false})};
function rig(n){const D=window.ART.models[n],G=MM[n]=MM[n]||D.parts.map(q=>{const g=new THREE.BufferGeometry;g.setAttribute('position',new THREE.Float32BufferAttribute(q.v,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(q.n,3));g.setAttribute('color',new THREE.Float32BufferAttribute(q.c,3));if(q.t)g.setAttribute('uv',new THREE.Float32BufferAttribute(q.t,2));g.setIndex(q.i);return[q.p,q.k,g]}),o={};
 for(const[p,k,g]of G){const w=o[p]=o[p]||new THREE.Group,m=new THREE.Mesh(g,k=='lava'?LAVA():VM[k]);m.castShadow=m.receiveShadow=k!='glow';w.add(m)}for(const p in o)o[p].position.fromArray(D.piv[p]);return o}
// μαύρη τρίχα με κόκκινο φως στην άκρη
VM.fur=new THREE.MeshStandardMaterial({vertexColors:true,roughness:.8,envMap:ENV,envMapIntensity:.22});const rim=(m,p,k)=>{m.onBeforeCompile=s=>{s.fragmentShader=s.fragmentShader.replace('#include <emissivemap_fragment>',`float rm=pow(1.-abs(dot(normalize(vViewPosition),normal)),${p});totalEmissiveRadiance+=vec3(1.,.03,.02)*rm*${k};`)};m.customProgramCacheKey=()=>'rim'+k;return m};VM.claw=rim(VM.fur.clone(),'3.6','.95');rim(VM.fur,'4.2','.4');
// υφή χωρίς UV: τρεις προβολές με αληθινή κλίση επιφάνειας
const NT={};for(const k in window.ART.tex){const t=new THREE.TextureLoader().load(window.ART.tex[k]);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=8;if(k=='hair')t.encoding=THREE.sRGBEncoding;NT[k]=t}
const tri=(m,t,s,k,o={})=>{m.onBeforeCompile=q=>{q.uniforms.nt={value:NT[t]};q.vertexShader=q.vertexShader.replace('#include <common>','#include <common>\\nvarying vec3 vO;varying vec3 vNo;varying mat3 vNM;').replace('#include <begin_vertex>','#include <begin_vertex>\\nvO=position;vNo=normal;vNM=normalMatrix;');
 q.fragmentShader=q.fragmentShader.replace('#include <common>','#include <common>\\nuniform sampler2D nt;varying vec3 vO;varying vec3 vNo;varying mat3 vNM;vec3 tN;float tH;').replace('#include <color_fragment>',`#include <color_fragment>\\n{vec3 n=normalize(vNo),w=pow(abs(n),vec3(5.));w/=w.x+w.y+w.z;vec3 p=vO*${s};vec3 a=texture2D(nt,p.zy).rgb,b=texture2D(nt,p.xz).rgb,c=texture2D(nt,p.xy).rgb;tH=a.b*w.x+b.b*w.y+c.b*w.z;a.xy=a.xy*2.-1.;b.xy=b.xy*2.-1.;c.xy=c.xy*2.-1.;tN=normalize(n+${k}*(vec3(0.,a.y,a.x)*w.x+vec3(b.x,0.,b.y)*w.y+vec3(c.xy,0.)*w.z));diffuseColor.rgb*=${o.lo||'.35'}+${o.hi||'1.1'}*tH;${o.col||''}}`)
 .replace('#include <roughnessmap_fragment>',`float roughnessFactor=clamp(roughness+${o.ro||'.0'}*(tH-.5),.05,1.);`).replace('#include <normal_fragment_maps>','normal=normalize(vNM*tN);').replace('#include <emissivemap_fragment>',`totalEmissiveRadiance+=vec3(.30,.38,.62)*pow(1.-abs(dot(normalize(vViewPosition),normal)),4.)*${o.rim||'.1'};`)};m.customProgramCacheKey=()=>'tri'+t+k;return m};
const SM=(r,e,m=0)=>new THREE.MeshStandardMaterial({vertexColors:true,roughness:r,metalness:m,envMap:ENV,envMapIntensity:e});
VM.skin=tri(SM(.6,.3),'skin','1.05','.6',{ro:'.5'});VM.skinf=tri(SM(.5,.35),'skin','1.3','.22',{ro:'.3',lo:'.6',hi:'.65'});VM.scale=tri(SM(.4,.75),'scale','1.5','1.0',{ro:'-.35',lo:'.22',hi:'1.15'});VM.pelt=tri(SM(.88,.2),'fur','1.7','.8',{lo:'.25',hi:'.9'});VM.stone=tri(SM(.95,.12),'stone','.7','1.0');VM.wood=tri(SM(.85,.15),'wood','.9','.8',{lo:'.4'});
VM.metal2=tri(SM(.36,1.35,.95),'metal','.8','.55',{ro:'.35',lo:'.45',hi:'.8',col:'float pa=smoothstep(.62,.8,tH+.12*(1.-abs(n.y)));diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.07,.16,.13),pa*.75);'});
VM.horn=tri(SM(.5,.45),'wood','1.6','.5',{lo:'.5',hi:'.7'});VM.tooth=SM(.28,.7);VM.wet=SM(.16,1);
VM.hair=new THREE.MeshStandardMaterial({vertexColors:true,roughness:.72,envMap:ENV,envMapIntensity:.25,map:NT.hair,alphaTest:.38,side:THREE.DoubleSide});VM.hair.onBeforeCompile=q=>{q.fragmentShader=q.fragmentShader.replace('#include <normal_fragment_begin>','vec3 normal=normalize(vNormal);vec3 geometryNormal=normal;')};VM.hairr=VM.hair.clone();VM.hairr.roughness=.85;VM.hairr.onBeforeCompile=q=>{q.fragmentShader=q.fragmentShader.replace('#include <normal_fragment_begin>','vec3 normal=normalize(vNormal);vec3 geometryNormal=normal;').replace('#include <emissivemap_fragment>','totalEmissiveRadiance+=vec3(1.,.03,.02)*pow(1.-abs(dot(normalize(vViewPosition),normal)),2.6)*.42;')};VM.hairr.customProgramCacheKey=()=>'hairr';
let lvm;function LAVA(){if(lvm)return lvm;lvm=new THREE.MeshStandardMaterial({vertexColors:true,map:LV.map,emissiveMap:LV.emissiveMap,emissive:0xffffff,emissiveIntensity:1.6,roughness:.78,envMap:ENV,envMapIntensity:.12});
 lvm.onBeforeCompile=s=>{s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\\nvarying vec3 vO;varying vec3 vNo;').replace('#include <begin_vertex>','#include <begin_vertex>\\nvO=position;vNo=normal;');
  const T='vec3 tw=pow(abs(normalize(vNo)),vec3(5.));tw/=tw.x+tw.y+tw.z;';const f=(n)=>`(texture2D(${n},vO.zy*.62)*tw.x+texture2D(${n},vO.xz*.62)*tw.y+texture2D(${n},vO.xy*.62)*tw.z)`;
  s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\\nvarying vec3 vO;varying vec3 vNo;').replace('#include <map_fragment>',T+`vec4 tx=mapTexelToLinear(${f('map')});diffuseColor.rgb*=tx.rgb*.85;`).replace('#include <emissivemap_fragment>',`vec4 ex=emissiveMapTexelToLinear(${f('emissiveMap')});totalEmissiveRadiance*=ex.rgb;`)};return lvm}
// --- τα τέρατα
""")
r("function beast(k){if(k=='drak'&&NEWLOOK)return lavaBeast();","""function newDrak(){const o=rig('drak'),g=new THREE.Group,q={g},b=new THREE.Group;g.add(b);q.b=b;b.add(o.b,o.h,o.l,o.r);o.j.position.sub(o.h.position);o.h.add(o.j);g.add(o.fl,o.fr);Object.assign(q,{h:o.h,j:o.j,l:o.l,r:o.r,fl:o.fl,fr:o.fr,t:[],bl:[]});
 const e=new THREE.Sprite(new THREE.SpriteMaterial({map:S.userData.gt,blending:THREE.AdditiveBlending,depthWrite:false,transparent:true}));e.material=new THREE.SpriteMaterial({map:S.userData.gt,color:0xff2010,blending:THREE.AdditiveBlending,depthWrite:false,transparent:true});e.material.opacity=.3;e.position.set(0,.27,.62);e.scale.set(1.5,.7,1);o.h.add(e);g.userData.nw=1;return q}
function beast(k){if(k=='drak'&&NEW)return newDrak();if(k=='drak'&&NEWLOOK)return lavaBeast();""")
r("const SKIN=[","function heroNew(h){const g=new THREE.Group,p=g.userData,b=new THREE.Group,o=rig(h.c);g.add(b);p.b=b;b.add(o.b,o.hd,o.a,o.o,o.l,o.r);p.hd=o.hd;p.a=o.a;p.l=o.l;p.r=o.r;if(o.w){o.w.position.sub(o.a.position);o.a.add(o.w)}p.g={};for(const k of AK)p.g[k]=new THREE.Group;return[g,p,b]}\nconst SKIN=[")
i=s.index("function hero(h){const g=new THREE.Group,p=g.userData");j=s.index(" p.ring=mk(g,'Ring'",i);old=s[i:j]
body=old[len("function hero(h){"):]
# παλιός δρόμος σε δική του συνάρτηση
s=s[:i]+"function hero(h){let g,p,b;if(NEW&&window.ART.models[h.c])[g,p,b]=heroNew(h);else[g,p,b]=heroOld(h);\n"+s[j:]
k=s.index("function hero(h){let g,p,b;");s=s[:k]+"function heroOld(h){"+body+" return[g,p,b]}\n"+s[k:]
r("else b.scale.setScalar(1.28)","else b.scale.setScalar(NEW&&window.ART.models[h.c]?1.34:1.28)")
r("LV.emissiveIntensity=","for(const[f,h,o]of torch){const k=1+Math.sin(T*11+o)*.08+Math.sin(T*23+o*3)*.06;f.scale.set(.5*(2-k),1.05*k,1);h.material.opacity=.62+k*.2-.2}if(lvm)lvm.emissiveIntensity=1.5+Math.sin(T*2.6)*.4;LV.emissiveIntensity=")
r("<body>","<body>\n<script src=\"art.js\"></script>")
r("#hud{position:fixed;inset:0;pointer-events:none}","#hud{position:fixed;inset:0;pointer-events:none}\n#c{filter:contrast(1.04)}#vg{position:fixed;inset:0;pointer-events:none;background:radial-gradient(ellipse at 50% 42%,#0000 48%,#000000a8 100%)}")
r('<div id="hud">','<div id="vg"></div><div id="hud">')
r("curR=i;RG.forEach","curR=i;if(window.LOOK!==0)return;RG.forEach")
r("for(const s of[-1,1])for(const z of[-8.6,-3.4,3,8]){","if(!NEW)for(const s of[-1,1])for(const z of[-8.6,-3.4,3,8]){")
r("new THREE.MeshStandardMaterial({map:dt_,transparent:true,roughness:.22,metalness:.1,depthWrite:false})","window.LOOK===0?new THREE.MeshStandardMaterial({map:dt_,transparent:true,roughness:.22,metalness:.1,depthWrite:false}):new THREE.MeshLambertMaterial({map:dt_,transparent:true,color:0x9a8a8a,depthWrite:false})")
r("const NEWLOOK=window.LOOK!==0;","const NEWLOOK=true;")
open('look3.html','w').write(s)
