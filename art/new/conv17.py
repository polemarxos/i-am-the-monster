# δέκατο έκτο στάδιο: διαφανές αντί να αναβοσβήνει, και κανένα κόλλημα
_a=s.index("if(m.hid>0){mon.visible=T*14%2>1.35;");
r("if(m.hid>0){mon.visible=T*14%2>1.35;","if(m.hid>0){")
r(".replace('#include <emissivemap_fragment>',em||'')})};",".replace('#include <emissivemap_fragment>',em||'').replace('#include <alphatest_fragment>','if(diffuseColor.a<.38*opacity)discard;')})};")
r("let curM='',wantM='';","""// φάντασμα: τα ίδια υλικά, διαφανή. Τα μάτια μένουν
const GHM=new Map;let ghA=0,ghOn=false;function ghostM(m){let c=GHM.get(m);if(!c){c=m.clone();c.onBeforeCompile=m.onBeforeCompile;c.customProgramCacheKey=m.customProgramCacheKey;c.transparent=true;GHM.set(m,c)}return c}
function ghost(dt,on){ghA+=((on?1:0)-ghA)*Math.min(1,dt*8);if(on&&ghA>.99)ghA=1;if(!on&&ghA<.02)ghA=0;const w=ghA>0;if(w){mon.traverse(o=>{if(o.isMesh&&!o.userData.gm){o.userData.gm=o.material;o.userData.gs=o.castShadow;o.material=ghostM(o.material);o.castShadow=false}else if(o.isMesh)o.material.opacity=1-.64*ghA})}else if(ghOn)mon.traverse(o=>{if(o.isMesh&&o.userData.gm){o.material=o.userData.gm;o.castShadow=o.userData.gs;o.userData.gm=null}});ghOn=w}
let curM='',wantM='';""")
r("if(key==stK)return;stK=key;","if(key==stK)return;if(ghOn){ghA=0;ghost(0,false)}stK=key;")
r("mon.visible=!(G.dead&&T%1>2);","mon.visible=!(G.dead&&T%1>2);ghost(dt,!menu&&m.hid>0);")
# αίμα στο πάτωμα: ως 12 φορές το δευτερόλεπτο, χωρίς μικρότερα αντίγραφα
r("dt_.encoding=THREE.sRGBEncoding;","dt_.encoding=THREE.sRGBEncoding;dt_.generateMipmaps=false;dt_.minFilter=THREE.LinearFilter;let dtT=0;")
r("if(dirty){dt_.needsUpdate=true;dirty=0}","if(dirty&&T-dtT>.08||T<dtT){dt_.needsUpdate=true;dirty=0;dtT=T}")
# πιο μαλακή παύση στα χτυπήματα
r("if(stop>0){stop-=dt;dt*=.12}","if(stop>0){if(stop>.12)stop=.12;stop-=dt;dt*=.45}")
# όλα τα υλικά έτοιμα από το μενού, ένα σε κάθε καρέ
r("function loop(t){requestAnimationFrame(loop);","""const WARM=(()=>{let L=null,i=0,W=null,wait=20;const B={transparent:true,depthWrite:false},A=THREE.AdditiveBlending,S_=o=>new THREE.Sprite(new THREE.SpriteMaterial(o));
 const mkL=()=>{const g=new THREE.PlaneGeometry(.01,.01),c=new Float32Array(g.attributes.position.count*3).fill(1);g.setAttribute('color',new THREE.BufferAttribute(c,3));const M=m=>new THREE.Mesh(g,m),I=m=>new THREE.InstancedMesh(g,m,1),b=o=>M(new THREE.MeshBasicMaterial(o)),t=(o,q)=>M(new THREE.MeshStandardMaterial(Object.assign({color:1,roughness:.8,flatShading:false},o))),e={envMap:ENV,envMapIntensity:.5};
  const q=[()=>S_({map:GT,blending:A,...B}),()=>S_({map:FGT,...B}),()=>S_({map:FGT,fog:false,...B}),()=>S_({map:GT,toneMapped:false,...B}),()=>S_({map:GT,depthTest:false}),()=>S_({map:flt,...B}),()=>S_({map:flt,toneMapped:false,...B}),()=>b({map:GT,blending:A,...B}),()=>b({...B}),()=>b({side:2,...B}),()=>b({side:2,blending:A,...B}),()=>b({toneMapped:false,...B}),()=>b({map:dt_,toneMapped:false,...B}),()=>b({map:GT,...B}),()=>b({map:flt,...B}),()=>b({map:flt,blending:A,...B}),()=>b({}),()=>b({toneMapped:false}),()=>b({vertexColors:true,toneMapped:false}),()=>t({}),()=>t({flatShading:true}),()=>t({transparent:true}),()=>t(e),()=>t({side:2}),()=>t({side:2,...e}),()=>M(new THREE.MeshLambertMaterial({color:1,emissive:1})),()=>I(t({}).material),()=>I(t(e).material),()=>I(b({}).material)];
  for(const k in VM)q.push(()=>M(VM[k]));for(const c of['war','arc','scr','heal','mag','thf','kam','bar','hun','kni','doc','boss','vil','vig','props'])q.push(()=>{if(ART.M[c])geoms(ART.M[c],c)});
  if(Object.values(sv.sr||{}).some(v=>v))q.push(()=>{if(!VMS){STARB=true;VMS=mkVM();STARB=false}for(const k in VMS)L.push(()=>M(VMS[k]))});return q};
 return()=>{if(i<0||G&&G.on||wait-->0)return;if(!L){if(!mp)return;L=mkL()}if(i>=L.length){i=-1;if(W)S.remove(W);return}if(!W){W=new THREE.Group;W.visible=false;S.add(W)}const o=L[i++]();if(o){W.add(o);try{ren.compile(S,cam)}catch(e){}W.remove(o)}}})();window.__warm=WARM;
function loop(t){requestAnimationFrame(loop);if(!window.__stop)WARM();""")
