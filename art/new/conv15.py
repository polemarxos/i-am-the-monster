# δέκατο τέταρτο στάδιο: μεταμόρφωση, κρανία, φωλιά που χτίζεται, κύκλοι στον χάρτη
STARJS=open('star.js').read();_h,_t=STARJS.split('let ST=')
# ---- κανόνες
r("const canT=(L,i)=>","""// αστέρια: κάθε ένα +8% ζωή και ζημιά, και μία ικανότητα που μένει για πάντα
const starOf=k=>(sv.sr||{})[k]||0,Lk=k=>[...((sv.tr||{})[k]||[]),...((sv.ks||{})[k]||[])],SRB=[300,500,800,1200,1700],cy_=()=>sv.cy||0,
skl=n=>{if(n>0){sv.sk=(sv.sk||0)+n;G.sk=(G.sk||0)+n}},skN=n=>n==1?'1 κρανίο':n+' κρανία',pSk=k=>{const l=sv.nest[k]||0;return l>=5&&l<NEST[k][2]?l-4:0},L3=(a,l,s)=>l<4?a[l]:a[3]+s*(l-3),
reborn=(k,keep)=>{const s=starOf(k);if(s>4||lvOf((sv.xp||{})[k]||0)<20||sv.bones<SRB[s]||(sv.sk||0)<s+1)return false;sv.bones-=SRB[s];sv.sk-=s+1;(sv.sr=sv.sr||{})[k]=s+1;sv.xp[k]=0;sv.ks=sv.ks||{};if(keep!=null)(sv.ks[k]=sv.ks[k]||[]).push(keep);(sv.tr=sv.tr||{})[k]=[];st('sr');if(s==4)st('sr5');return true};
const canT=(L,i)=>""")
r("const TT_=sumT(mon,(sv.tr||{})[mon]);A=bakeA(mon,TT_);const hp=M.hp+12*(n.hp||0)+(TT_.hp||0);","const TT_=sumT(mon,Lk(mon)),sB=1+.08*starOf(mon);A=bakeA(mon,TT_);const hp=Math.round((M.hp+12*(n.hp||0)+(TT_.hp||0))*sB);")
r("pw:1+.05*(n.pw||0)","pw:(1+.05*Math.min(5,n.pw||0)+.03*Math.max(0,(n.pw||0)-5))*sB")
r("(1+.04*(G.n.sp||0))","(1+.04*Math.min(3,G.n.sp||0)+.012*Math.max(0,(G.n.sp||0)-3))")
r("m.hp=m.max*.4;m.stun=0;ev('revive')","m.hp=m.max*Math.min(1,.34+.06*G.n.rev);m.stun=0;ev('revive')")
r("raw(h,[0,10,17,25][G.n.spike])","raw(h,L3([0,10,17,25],G.n.spike,6))");r("[0,3,5,8][G.n.bat]","L3([0,3,5,8],G.n.bat,1.6)")
r("h.sp0<.55*(G.n.door||0)","h.sp0<L3([0,.55,1.1,1.65],G.n.door||0,.15)");r("1-.13*G.n.oil","1-L3([0,.13,.26,.39],G.n.oil,.03)")
for a,b in [("'+12 ζωή',5,20","'+12 ζωή',10,20"),("'+5% ζημιά σε όλες τις επιθέσεις',5,25","'+5% ζημιά σε όλες τις επιθέσεις, +3% από το 6',10,25"),("'+4% ταχύτητα',3,30","'+4% ταχύτητα, +1,2% από το 4',10,30"),("'Μία φορά σε κάθε παιχνίδι ξανασηκώνεσαι με 40% ζωή',1,220","'Μία φορά σε κάθε παιχνίδι ξανασηκώνεσαι με 40% ζωή, +6% σε κάθε επίπεδο',10,70"),("τρυπάνε όποιον περνάει',3,35","τρυπάνε όποιον περνάει',10,35"),("κοντά στην πόρτα και αργούν',3,30","κοντά στην πόρτα και αργούν',10,30"),("με το πόμολο πριν βγουν',3,40","με το πόμολο πριν βγουν',10,40"),("όταν δεν φεύγει κανείς',3,45","όταν δεν φεύγει κανείς',10,45"),("Στο 2 διαλέγεις από 4 μεταλλάξεις',2,60","Στο 2 διαλέγεις από 4 μεταλλάξεις, από το 3 +3% κόκαλα',10,60")]:r(a,b)
r("return l>=NEST[k][2]?0:Math.round(NEST[k][3]*1.4/5)*5*(l+1)}","return l>=NEST[k][2]?0:Math.round(NEST[k][3]*1.4*(l+1)*(1+Math.pow(l/LRP,1.5))/5)*5},LRP=7.8")
s=s.replace("(1+.2*G.rank)*(1+.15*AK","(1+.2*G.rank)*(1+.03*Math.max(0,(G.n.spy||0)-2))*(1+.15*AK")
r("(sv.bones>=0","(sv.bones>=0") if 0 else None
# κρανία
r("sv.bones+=40+30*G.dg}","sv.bones+=40+30*G.dg}skl(1);")
r("if(w&&rb){delete sv.wr[n];","if(w&&(nw||rb))skl(WM[n][0]=='c'||WM[n][0]=='g'?3+cy_():rb?1:0);if(w&&rb){delete sv.wr[n];")
r("if(nw){sv.gd[o]=1;G.bones+=300;","if(G.win)skl(nw?3:1);if(nw){sv.gd[o]=1;G.bones+=300;")
# κύκλοι
s=s.replace("G.xk=XK[n];","G.xk=XK[n]+3.5*cy_();").replace("G.xk=XK[27];G.gd.hp=G.gd.max=Math.round(G.gd.max*(1+.1*XK[27]))","G.xk=XK[27]+3.5*cy_();G.gd.hp=G.gd.max=Math.round(G.gd.max*(1+.1*G.xk))")
r("wmPay=n=>wmReb(n)?20+5*n:30+9*n+(WM[n][0]=='c'?60:WM[n][0]=='g'?300:0)","wmPay=n=>Math.round((wmReb(n)?20+5*n:30+9*n+(WM[n][0]=='c'?60:WM[n][0]=='g'?300:0))*(1+.5*cy_()))")
r("n=sv.wm||0,k=n-Object.keys(sv.wr||{}).length;","n=cy_()?28:sv.wm||0,k=n-Object.keys(sv.wr||{}).length;")
r("dgOpen=d=>!d||","dgOpen=d=>!d||sv.cy||");r("wmLv=n=>1+Math.floor(n*.7)","wmLv=n=>cy_()?20:1+Math.floor(n*.7)")
r("(lvOf(sv.xp[o]||0)<wmLv(n)?2:1));","(lvOf(sv.xp[o]||0)<wmLv(n)?2:1)*(1+.25*cy_()));")
r("if(!sv.v12&&sv.runs){","if(!sv.v13&&sv.runs){sv.v13=1;let q=Object.keys(sv.dc||{}).length+3*Object.keys(sv.gd||{}).length;for(const n of[8,17,26,27])if((sv.wm||0)>n)q+=3;sv.sk=(sv.sk||0)+q}if(!sv.v12&&sv.runs){")
r("free:[['Σπασμένες αλυσίδες'","sr:[['Ξαναγεννημένο','Μεταμόρφωσε ένα τέρας',1,100],['Κόλαση στη γη','Κάνε 30 μεταμορφώσεις',30,1000]],sr5:[['Πέντε αστέρια','Φέρε ένα τέρας στα 5 αστέρια',1,500],['Στρατός της κόλασης','Φέρε 10 τέρατα στα 5 αστέρια',10,2500]],cyc:[['Πάλι από την αρχή','Ξεκίνα δεύτερο κύκλο στον χάρτη',1,200]],free:[['Σπασμένες αλυσίδες'")
# ---- υλικά: δεύτερη σειρά μόνο για το μεταμορφωμένο τέρας
r("const tri=(m,key,t,s,k,o={})=>fxm(m,key,q=>{q.uniforms.nt={value:NT[t]};",_h+"const tri=(m,key,t,s,k,o={})=>{const X=STARB;return fxm(m,X?key+'S':key,q=>{q.uniforms.nt={value:NT[t]};if(X){q.uniforms.sS=SU.s;q.uniforms.sT=SU.t}")
r("uniform sampler2D nt;varying vec3 vO;varying vec3 vNo;varying mat3 vNM;vec3 tN;float tH;'","uniform sampler2D nt;varying vec3 vO;varying vec3 vNo;varying mat3 vNM;vec3 tN;float tH;'+(X?'uniform float sS;uniform float sT;float gN;float gB;float gC;':'')")
r("tH;${o.col||''}}`)","tH;${o.col||''}}`+(X?SFX_C:''))")
r("o.em||RIM('.30,.38,.62','4.',o.rim||'.12'))});","(o.em||RIM('.30,.38,.62','4.',o.rim||'.12'))+(X?SFX_E:''))})};")
r("const hairM=(m,key,em)=>fxm(m,key,q=>{q.fragmentShader=q.fragmentShader","const hairM=(m,key,em)=>{const X=STARB;return fxm(m,X?key+'S':key,q=>{if(X){q.uniforms.sS=SU.s;q.fragmentShader=q.fragmentShader.replace('#include <common>','#include <common>\\nuniform float sS;').replace('#include <color_fragment>','#include <color_fragment>\\n'+SFX_H)}q.fragmentShader=q.fragmentShader")
r(".replace('#include <emissivemap_fragment>',em||'')});",".replace('#include <emissivemap_fragment>',em||'')})};")
_i=s.index("const VM={matte:");_e=s.index("};\n",_i)+3;_v=s[_i:_e];s=s[:_i]+"const mkVM=()=>("+_v[len("const VM="):].rstrip()[:-1]+");const VM=mkVM();let VMS=null;\n"+s[_e:]
r("const m=new THREE.Mesh(g,red&&{hair:VM.hairr,fur:VM.furr}[k]||VM[k]);","const vk=red&&{hair:'hairr',fur:'furr'}[k]||k,m=new THREE.Mesh(g,VM[vk]);m.userData.vk=vk;")
r("const kn=Object.keys(VM).find(k=>VM[k]===o.material);","const kn=o.userData.vk;")
_t=_t.replace("const k=Object.keys(VM).find(k=>VM[k]===c.material);","const k=c.userData.vk;").replace("ST.m==0","false").replace("ST.m==1","true").replace("ST.m==2","false").replace("[ST.m]","[1]").replace("ST.m?","true?").replace("{s:0,m:0}","{s:0}")
_t=_t.replace("const key=curM+ST.s+ST.m;if(key==stK||!mp||!mp.root)return;stK=key;","if(!mp||!mp.root||!mp.eye)return;ST.s=stP==null?starOf(curM):stP;const key=curM+ST.s;if(key==stK)return;stK=key;hotL=[];if(ST.s&&!VMS){STARB=true;VMS=mkVM();STARB=false}mp.g.traverse(o=>{const k=o.isMesh&&o.userData.vk;if(k&&!o.userData.m0)o.material=(ST.s&&VMS[k]||VM)[k]||o.material});mp.eye.forEach(e=>{e.userData.c0=e.userData.c0||e.material.color.clone();e.material.color.copy(e.userData.c0)});")
_t=_t.replace("(ST.s&&VMS[k]||VM)[k]","ST.s?VMS[k]:VM[k]").replace("SU.m.value=ST.m;","").replace("mp.eye.forEach(e=>{e.material=e.material.clone();e.material.color.set(ec);0})","mp.eye.forEach(e=>e.material.color.set(ec))")
_t=_t[:_t.index("window.__star=")]+"window.__star=v=>{stP=v;stK=''};\n"
assert "ST.m" not in _t,_t[_t.index("ST.m")-60:][:120]
# φλόγες με χρώμα και τρεμόπαιγμα
_t=_t.replace("hot=new THREE.MeshBasicMaterial({color:lc(0xff6a18),toneMapped:false})","hot=HOTM")
_t=_t.replace("g.computeVertexNormals();const o=new THREE.Mesh(g,m);o.castShadow=true;return o}\nfunction rag","g.computeVertexNormals();const o=new THREE.Mesh(g,m);if(m===HOTM){const C=new Float32Array(P.count*3);for(let i=0;i<=N;i++)for(let j=0;j<=7;j++){const t=i/N,k=(i*8+j)*3;C[k]=t<.75?1:1-(t-.75)*2;C[k+1]=.62*Math.pow(1-t,1.4)+.05;C[k+2]=.16*Math.pow(1-t,3)}g.setAttribute('color',new THREE.BufferAttribute(C,3));g.translate(-pts[0][0],-pts[0][1],-pts[0][2]);o.position.set(...pts[0]);hotL.push(o)}else o.castShadow=true;return o}\nfunction rag",1)
r("let curM='',wantM='';","const HOTM=new THREE.MeshBasicMaterial({vertexColors:true,toneMapped:false});let hotL=[],stP=null;let ST="+_t+"let curM='',wantM='';")
s=s.replace("grow_();mon.scale","grow_();star_();mon.scale").replace("{grow_();const gs=","{grow_();star_();const gs=")
r("mp.eye.forEach((e,i)=>e.material.opacity=","if(ST.s){SU.t.value=T;hotL.forEach((o,i)=>{o.scale.set(1,.86+.2*Math.sin(T*9+i*2.1)+.1*Math.sin(T*17+i),1)});if(R()<.05*ST.s){const mx=mon.position.x,mz=mon.position.z;part(mx+(R()-.5)*2,1+R()*2.2,mz-.4+(R()-.5),(R()-.5)*.5,1.6+R(),(R()-.5)*.3,.9,.8,R()<.5?0xff4a10:0xffa030,-1)}}mp.eye.forEach((e,i)=>e.material.opacity=")
# ---- οθόνες
r("'wmap','dung']","'wmap','dung','star']")
r("const menu=$('menu').classList.contains('on')||","const menu=$('menu').classList.contains('on')||$('star').classList.contains('on')||")
r('<div class="scr" id="dung">','<div class="scr" id="star"><div id="srb"></div></div>\n<div class="scr" id="dung">')
r('<button id="lvb"></button>','<button id="lvb"></button><button id="stb"></button>')
r("$('stob').innerHTML='Ιστορία","{const e=$('stb'),S=starOf(k),L=lvOf((sv.xp||{})[k]||0),q=own&&S<5&&L>19;e.style.display=q?'':'none';e.innerHTML=q?`<b>${'★'.repeat(S+1)}</b> Μεταμόρφωση`:''}$('stob').innerHTML='Ιστορία")
r("$('mland').innerHTML=`<b>${M.n}</b>, ${M.land}`","$('mland').innerHTML=`<b>${M.n}</b>${starOf(k)?' <i class=\"srs\">'+'★'.repeat(starOf(k))+'</i>':''}, ${M.land}`")
r("$('dgn').innerHTML=MON[k].n+'<small>","$('dgn').innerHTML=MON[k].n+(starOf(k)?' <i class=\"srs\">'+'★'.repeat(starOf(k))+'</i>':'')+'<small>")
r("<span>${MON[k].n}<small>Επίπεδο ${lv}</small></span>","<span>${MON[k].n}${starOf(k)?' <i class=\"srs\">'+'★'.repeat(starOf(k))+'</i>':''}<small>Επίπεδο ${lv}</small></span>")
s=s.replace("<b>+${bones(b)}</b> για τη φωλιά. Έχεις ${sv.bones}.</p>","<b>+${bones(b)}</b> για τη φωλιά. Έχεις ${sv.bones}.${G.sk?`<br><b class=\"skp\">+${skN(G.sk)}</b>. Έχεις ${sv.sk}.`:''}</p>")
r("</style>",""".srs{font-style:normal;color:#ff9a2e;letter-spacing:1px;font-weight:800}.paper .srs,#wmc .srs{color:#c4480a}.skp{color:#a01c1c}
#stb{display:block;width:100%;min-height:48px;margin:0 0 8px;border:0;border-radius:7px;background:linear-gradient(#e2560f,#8f1a06);color:#fff;font:900 22px 'Sofia Sans Extra Condensed',sans-serif}#stb b{color:#ffd27a;letter-spacing:2px}
#star{padding:0;background:linear-gradient(#0000 34%,#0b0608 62%)!important;overflow-y:auto}#srb{margin-top:40vh;background:#efe3c4;color:#241c1a;padding:14px 16px 18px;border-top:5px solid #c4480a;min-height:60vh;font:400 15.5px/1.35 'Sofia Sans',sans-serif}#srb>*{max-width:560px;margin-left:auto;margin-right:auto}#srb h2{margin:0 auto 4px;font:900 30px/1 'Sofia Sans Extra Condensed',sans-serif}#srb p{margin:0 auto 9px}#srb .sg{display:grid;grid-template-columns:1fr 1fr;gap:7px;margin:0 auto 12px}#srb .sg button{text-align:left;border:2px solid #0003;border-radius:8px;background:#fff6;color:#241c1a;padding:8px 10px;font:400 14px/1.25 'Sofia Sans',sans-serif}#srb .sg b{display:block;font-weight:800;font-size:15.5px}#srb .sg .on{border-color:#c4480a;background:#ffd9ae}#srb .two{position:sticky;bottom:0;background:#efe3c4;padding:8px 0 10px;box-shadow:0 0 0 6px #efe3c4}#srb .go{margin:0;width:100%;color:#fff}#srb .two p{grid-column:1/3;margin:0;text-align:center}#srb .go.f{background:linear-gradient(#e2560f,#8f1a06);color:#fff;font-size:24px}#srb .go:disabled{opacity:.45}
#nl .rm{position:relative;border-radius:9px;overflow:hidden;background:#15101a;color:#fff;margin:0 0 11px}#nl .rm>i{display:block;height:118px;background:#0a070b center/cover}#nl .rm h4{position:absolute;left:12px;top:84px;margin:0;font:900 26px/1 'Sofia Sans Extra Condensed',sans-serif;text-shadow:0 2px 0 #000,0 0 14px #000}#nl .rm h4 small{font-size:17px;opacity:.9}#nl .rm>div{padding:9px 12px 12px;display:grid;grid-template-columns:minmax(0,1fr) auto;gap:4px 12px;align-items:center;font:400 14.5px/1.3 'Sofia Sans',sans-serif}#nl .rm s{grid-column:1/3;text-decoration:none;display:flex;gap:3px}#nl .rm s u{flex:1;height:7px;border-radius:2px;background:#ffffff24}#nl .rm s u.f{background:#ff7a2a}#nl .rm button{min-height:48px;min-width:96px;border:0;border-radius:8px;background:var(--red);color:#fff;font:800 17px/1.1 'Sofia Sans',sans-serif}#nl .rm button small{display:block;font-size:13.5px;font-weight:700;color:#ffd9ae}#nl .rm button:disabled{background:#3a3040;color:#b9aec2}#nl .rm button:disabled small{color:#b9aec2}#wmcy{width:100%;min-height:46px;margin-top:8px;border:0;border-radius:8px;background:linear-gradient(#e2560f,#8f1a06);color:#fff;font:800 18px 'Sofia Sans',sans-serif}
</style>""")
# δέντρο: οι μόνιμες φαίνονται και μετράνε ως σκαλοπάτι
r("const k=look,L=(sv.tr=sv.tr||{})[k]=sv.tr[k]||[],p=ptsOf(k),y=$('tree').scrollTop;","const k=look;(sv.tr=sv.tr||{})[k]=sv.tr[k]||[];const K_=(sv.ks||{})[k]||[],L=Lk(k),p=ptsOf(k),y=$('tree').scrollTop;")
r('aria-pressed="${on}"><b>${q[0]}</b>','aria-pressed="${on}"><b>${q[0]}${K_.includes(i)?\' <i class="srs">★</i>\':\'\'}</b>')
r("const i=+b.dataset.i,l=sv.tr[k];if(l.includes(i)){const r=l.filter(q=>q!=i);if(r.some(q=>!canT(r,q)))","const i=+b.dataset.i,l=sv.tr[k];if(K_.includes(i))return toast('Αυτή είναι δική σου για πάντα');if(l.includes(i)){const r=l.filter(q=>q!=i),rk_=[...r,...K_];if(r.some(q=>!canT(rk_,q)))")
r("if(!canT(l,i))return toast('Πάρε πρώτα","if(!canT(L,i))return toast('Πάρε πρώτα")
# φωλιά
_a=s.index("function nest(){");_b=s.index("$('nestb').onclick=nest;",_a)
s=s[:_a]+r"""let lrQ=null;function needR(f){if(window.LRI)return f();if(lrQ)return;lrQ=1;const e=document.createElement('script');e.src='art/lr.js';e.onload=()=>{lrQ=null;f()};e.onerror=()=>{lrQ=null};document.head.append(e)}
const stgR=l=>l?l>9?4:l>6?3:l>3?2:1:0;
function nest(){show('nest');$('nb').innerHTML=bones(sv.bones)+'<br>'+skN(sv.sk||0);const fk=sv.mon,fl=lvOf((sv.xp||{})[fk]||0),fp=fl>19?0:100*fl;
 let h=`<h3>Τάισμα</h3><div class="nu"><span><b>${MON[fk].n}, επίπεδο ${fl}</b><br>Ανεβαίνει ένα επίπεδο</span><button data-n="_f" aria-label="Τάισμα" ${!fp||fp>sv.bones?'disabled':''}>${fp||'Γέμισε'}</button></div>`;
 for(const c of['Σώμα','Παγίδες','Βοηθοί']){h+=`<h3>${c}</h3>`;for(const k in NEST)if(NEST[k][4]==c){const[n,d,mx]=NEST[k],l=sv.nest[k]||0,p=price(k),q=pSk(k);h+=`<div class="rm"><i data-r="${k}${stgR(l)}"></i><h4>${n} <small>${l||''}</small></h4><div><s>${Array.from({length:mx},(_,i)=>`<u class="${i<l?'f':''}"></u>`).join('')}</s><span>${d}</span><button data-n="${k}" aria-label="${n}" ${!p||p>sv.bones||q>(sv.sk||0)?'disabled':''}>${p||'Τέλειο'}${q?`<small>${skN(q)}</small>`:''}</button></div></div>`}}
 $('nl').innerHTML=h;$('nl').querySelectorAll('button').forEach(b=>b.onclick=()=>{const y=$('nest').scrollTop;if(b.dataset.n=='_f'){if(!fp||fp>sv.bones)return;sv.bones-=fp;sv.xp=sv.xp||{};sv.xp[fk]=LVX[fl];save();sfx('chew',.8,.7);nest();$('nest').scrollTop=y;return}const k=b.dataset.n,p=price(k),q=pSk(k),o=stgR(sv.nest[k]||0);if(!p||p>sv.bones||q>(sv.sk||0))return;sv.bones-=p;sv.sk=(sv.sk||0)-q;sv.nest[k]=(sv.nest[k]||0)+1;save();snd(300,700,.2,.12,'triangle');if(stgR(sv.nest[k])!=o){sfx('crack',.8,.6);toast(NEST[k][0]+': μεγάλωσε')}nest();$('nest').scrollTop=y});
 needR(()=>$('nl').querySelectorAll('i[data-r]').forEach(e=>{const r=e.dataset.r;e.style.backgroundImage=`url(${LRI[r.slice(0,-1)][+r.slice(-1)]})`}))}
// μεταμόρφωση: πάνω βλέπεις πώς θα γίνει, κάτω διαλέγεις τι κρατάς
let srK=null;function star(){const k=look,S=starOf(k),L=((sv.tr||{})[k]||[]),K_=(sv.ks||{})[k]||[],n=S+1;show('star');stP=n;const need=L.length>0;if(srK!=null&&!L.includes(srK))srK=null;const ok=sv.bones>=SRB[S]&&(sv.sk||0)>=n&&(!need||srK!=null),y=$('star').scrollTop;
 $('srb').innerHTML=`<h2>${MON[k].n} <i class="srs">${'★'.repeat(n)}</i></h2><p>Ξαναγεννιέται στο επίπεδο 1, πιο δυνατό για πάντα: <b>+${n*8}% ζωή και ζημιά</b> συνολικά, και η όψη που βλέπεις. Οι 20 πόντοι σβήνουν, αλλά <b>μία ικανότητα μένει</b>${K_.length?', μαζί με όσες κράτησες πριν':''}.</p>${need?`<p><b>Ποια κρατάς;</b></p><div class="sg">${L.map(i=>{const q=TN[k][i/10|0].l[i%10];return`<button data-i="${i}" class="${i==srK?'on':''}"><b>${q[0]}</b>${nodeText(k,q[1])}</button>`}).join('')}</div>`:'<p>Δεν έχεις δώσει πόντους, άρα δεν θα κρατήσεις καμία. Πήγαινε πρώτα στις ικανότητες.</p>'}<div class="two"><p>Κοστίζει <b>${bones(SRB[S])}</b> και <b>${skN(n)}</b>. Έχεις ${sv.bones} και ${skN(sv.sk||0)}.</p><button class="go" id="srx">Πίσω</button><button class="go f" id="srg" ${ok?'':'disabled'}>Μεταμόρφωση</button></div>`;$('star').scrollTop=y;
 $('srb').querySelectorAll('.sg button').forEach(b=>b.onclick=()=>{srK=+b.dataset.i;const y=$('star').scrollTop;star();$('star').scrollTop=y});$('srx').onclick=()=>menu();$('srg').onclick=()=>{if(!reborn(k,need?srK:null))return;srK=null;save();menu();sfx('roar',1,.55);sfx('crack',1,.4);shake=1.4;wfl=1.2;for(let i=0;i<90;i++)part((R()-.5)*3,R()*3,-4.4+(R()-.5)*2,(R()-.5)*5,3+R()*5,(R()-.5)*4,1.2,1.2,R()<.5?0xff4a10:0xffc040,2);toast(MON[k].n+': ξαναγεννήθηκε')}}
$('stb').onclick=()=>{srK=null;$('star').scrollTop=0;star()};
"""+s[_b:]
r("function menu(){show('menu');","function menu(){stP=null;show('menu');")
# κύκλος
r("Math.min(28,d)+' από 28';","(cy_()?'Κύκλος '+(cy_()+1)+', ':'')+Math.min(28,d)+' από 28';")
r("'Ξανά':'Επίθεση'}</button></div>`;","'Ξανά':'Επίθεση'}</button></div>${d>27?`<button id=\"wmcy\">Νέος κύκλος: πιο δυνατοί εχθροί, +50% κόκαλα, +1 κρανίο</button>`:''}`;if($('wmcy')){let a=0;$('wmcy').onclick=()=>{if(!a){a=1;$('wmcy').textContent='Όλος ο χάρτης ξαναχτίζεται. Πάτα ξανά για ναι';return}sv.cy=cy_()+1;sv.wm=0;sv.wr={};sv.wq=0;st('cyc');save();sfx('roar',1,.6);wmap()}}")
r("${Math.min(28,sv.wm||0)","${Math.min(28,sv.wm||0)") if "${Math.min(28,sv.wm||0)" in s else None
r("function spy(){","function spy(){if(!G.next)return'';")
r("+(r&&r<9?' Άνοιξε","+(r&&r<9&&!cy_()?' Άνοιξε")
