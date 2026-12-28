# εικοστό πρώτο στάδιο: Η Κάθοδος, 30 όροφοι κάτω από το βουνό, και ο Χάρος
import json as _j
KX=_j.load(open('kx.json'))
r("bas:{hp:820,","xar:{hp:1500,sp:2.6,keep:1.9,b:1,f:22,n:'Ο Χάρος'},bas:{hp:820,")
r("bas:['call','slam']}","bas:['call','slam'],xar:['call','warp']}")
r("bas:['war','kam']}","bas:['war','kam'],xar:['war','thf','war']}")
r("bas:['Ο βασιλιάς θυμήθηκε","xar:['Ο Χάρος έβγαλε το δρεπάνι',['cross','ring'],0x7ad8ff],bas:['Ο βασιλιάς θυμήθηκε")
r("gsr:0xe0b850","gsr:0xe0b850,xar:0x7ad8ff")
r("gsr:0xc9a050","gsr:0xc9a050,xar:0x16131a")
r("gsr:2.1,the:","gsr:2.1,xar:2.4,the:")
r("function bankT(){","const KX="+_j.dumps(KX)+""";
const KN=30,kdLv=f=>Math.min(20,6+Math.floor(f*.5)),kdXk=f=>KX[0]+(KX[1]-KX[0])*f/29+(f%5==4?KX[2]:0)+(f==29?KX[3]:0),KRM=[0,1,5,6,7,4,2,3,8,1,6,2],KRU=['dark','glass','rage','swarm','mem','clock'],kdRest=.2;
// κάθε όροφος βγαίνει από τον σπόρο της καθόδου, άρα μένει ίδιος όσες φορές κι αν γυρίσεις
function kdF(f,sd){let q=(sd*9301+f*49297+233)%2147483647||1;const rr=()=>(q=(q*16807)%2147483647)/2147483647;for(let i=0;i<4;i++)rr();const p=a=>a[rr()*a.length|0],bf=f%5==4,P=['war','war','arc','thf','war'].concat(f>4?['mag','heal','bar']:[],f>9?['hun','kam','mag']:[],f>16?['kni','hun']:[]),grp=n=>{const L=[];let k=0;while(L.length<n){const c=p(P);if((c=='kni'||c=='heal'||c=='bar')&&L.includes(c))continue;L.push(c)}return L};
 let sh=ALLB.slice(),z=(sd*7919+17)%2147483647;for(let i=sh.length;i--;){z=(z*16807)%2147483647;const j=z%(i+1);[sh[i],sh[j]]=[sh[j],sh[i]]}
 const bs=f==29?['xar']:bf?sh.slice((f/5|0)*2,(f/5|0)*2+(f>17?2:1)):[],n=4+Math.min(3,f/7|0),gr=bf?(f>9&&f<29?[grp(3)]:[]):f<20?[grp(n-(f<8?0:1))]:[grp(n-2),grp(n-2)],ru=!bf&&f>2&&rr()<.35+f*.012?p(KRU):'';
 return{bs,ru,rm:f==29?11:KRM[(f/5|0)*2+f%2],list:[...bs,...grp(bf?(f==29?0:2):n+(ru=='swarm'?3:0))],gr}}
const kdOn=()=>!!sv.ty,kdOk=k=>sv.own[k]&&!(sv.kd.out||[]).includes(k),kdHp=k=>{const v=(sv.kd.hp||{})[k];return v===undefined?1:v};
function kd_(mon){const K=sv.kd,f=K.f,F=kdF(f,K.sd);fresh(mon,0);G.vil=null;G.kd={f};G.st_=Object.assign(goal('k'),{i:1,rm:F.rm,gr:F.gr.map(g=>g.slice())});G.xk=kdXk(f)+FMK*.4*fm_();G.wave=Math.min(6,1+Math.floor(f/5));AK.forEach(a=>G.know[a]=0);G.cu=F.ru?[F.ru]:[];if(cu_('mem'))for(const a of AK)G.know[a]=1;G.next={list:F.list.slice(),gear:{},ri:-1};wave();G.m.hp=Math.max(1,G.m.max*kdHp(mon));
 const B=G.kd.bs=G.H.filter(h=>F.bs.includes(h.c));B.forEach((h,i)=>{if(h.c=='xar')h.hp=h.max=h.max*KX[4];else if(B.length>1)h.hp=h.max=h.max*.62;const q=K.bh?K.bh[i]:1;if(q<=0){h.dead=true;h.wait=0}else if(q<1){h.hp=h.max*q;if(q<.5){h.p2=1;h.g2=2}}});G.H=G.H.filter(h=>!h.dead)}
function bankK(){if(G.banked)return;G.banked=true;const K=sv.kd,o=G.mon,f=G.kd.f,w=G.win,bf=f%5==4,x=(sv.xp=sv.xp||{})[o]||0,l0=lvOf(x);K.hp=K.hp||{};K.out=K.out||[];
 const g=Math.round(((w?50+13*f:20+5*f)*(bf&&w?1.5:1)+G.tot*2)*(l0<kdLv(f)?2:1));G.lv0=l0;sv.xp[o]=Math.min(LVX[19],x+g);G.lv1=lvOf(sv.xp[o]);G.xg=sv.xp[o]-x;
 for(const k in MON)if(sv.own[k]&&k!=o&&!K.out.includes(k))K.hp[k]=Math.min(1,kdHp(k)+kdRest);
 if(w){K.hp[o]=Math.min(1,G.m.hp/G.m.max+.12);G.bones+=30+8*f+(bf?60:0);K.bh=null;if(bf&&f<29)skl(2);K.f=f+1;sv.kb=Math.max(sv.kb||0,K.f);st('kd');if(f==29){G.k1=!sv.kw;sv.kw=(sv.kw||0)+1;skl(G.k1?30:12);G.bones+=G.k1?3000:1200;st('kdw');G.kn=K.out.length;sv.kd=null}}
 else{K.out.push(o);if(bf)K.bh=G.kd.bs.map((h,i)=>h.dead?0:Math.max(.06,h.hp/h.max)).concat();if(!Object.keys(MON).some(kdOk)){G.kx=1;sv.kd=null}}
 const b=Math.round(G.bones);sv.bones+=b;sv.runs++;return b}
function bankT(){""")
# αρχηγοί που είχαν πεθάνει σε προηγούμενη προσπάθεια μετράνε ως νεκροί
r("K.bh=G.kd.bs.map((h,i)=>h.dead?0:","K.bh=G.kd.bs.map(h=>h.dead||h.hp<=0?0:")
r("*1.6;Object.assign(h,{x:0,z:-Z-1.2","*1.6;if(G.kd){h.hp=h.max=h.max*(1+.17*xk())}Object.assign(h,{x:0,z:-Z-1.2")
r("function over(){if(G.banked)return;","function over(){if(G.banked)return;if(G.kd)return overK();")
r("ty:[['Πατροκτόνος'","kd:[['Κατεβαίνω','Καθάρισε 10 ορόφους της Καθόδου',10,300],['Κάτω κι άλλο','Καθάρισε 100 ορόφους της Καθόδου',100,1500]],kdw:[['Μαρμαρένια αλώνια','Φάε τον Χάρο',1,2000],['Ο Χάρος σε ξέρει','Φάε τον Χάρο 5 φορές',5,5000]],ty:[['Πατροκτόνος'")
# σκηνικό κορυφής και χωρίς θεό
r("$('wv').textContent=G.gd?","$('wv').textContent=G.kd?'Όροφος '+(G.kd.f+1):G.gd?")
r("<b>μπλε φλόγα</b>. Φαίνεται από το πρώτο αστέρι.</p>`:''}","<b>μπλε φλόγα</b>. Φαίνεται από το πρώτο αστέρι.</p>`:''}${w&&f?'<p class=\"fr\">Εκεί που στεκόταν άνοιξε μια τρύπα. Άνοιξε <b>η Κάθοδος</b>.</p>':''}")
# οθόνη
_t=s.index('<div class="scr p" id="sett">');s=s[:_t]+f'''<div class="scr p" id="kath">{hd("kax","<h2>Η Κάθοδος</h2>",chr(60)+"span class=cur id=kac></span>")}<div class="bd" id="kab"></div><div class="kf"><button class="go" id="kag"></button></div></div>
'''+s[_t:]
r("'ros','sett'])$(k)","'ros','sett','kath'])$(k)")
r('<button id="tyb"></button>','<div class="pr" id="egr"><button id="tyb"></button><button class="pl" id="kdb"></button></div>')
r(" for(const e of['start','stob','tyb','lvb'])","{const o=kdOn(),K=sv.kd;$('kdb').hidden=!o;$('egr').className=o?'pr':'on1';$('egr').style.display=godsN()?'':'none';if(o)pl('kdb','stair','Κάθοδος',K?'Όροφος '+(K.f+1)+' από '+KN:sv.kw?'Χάρος: '+sv.kw+(sv.kw==1?' φορά':' φορές'):'Νέο')}\n for(const e of['start','stob','tyb','lvb'])")
r("const I_={","const I_={stair:'"+'<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M2 3h6v5h5v5h5v5h4v3h-7v-5h-5v-5H5V6H2zM17 2h3v5h2.500L18.500 11.500 14.500 7H17z"/></svg>'+"',")
r("function beginTy(){","""let kaS=null,kaQ=0;
function kath(){show('kath');const y=$('kath').scrollTop,K=sv.kd;$('kac').innerHTML=cur();const b=$('kag');
 if(!K){const L=[0,10,20].filter(f=>f<=(sv.kb||0));kaQ=L.includes(kaQ)?kaQ:0;$('kab').innerHTML=`<p>Κάτω από το βουνό του Τυφώνα υπάρχουν τριάντα όροφοι. Στον τελευταίο περιμένει ο Χάρος.</p><p>Κατεβαίνεις με <b>όλα σου τα τέρατα</b>. Σε κάθε όροφο στέλνεις ένα. Κρατάει τις πληγές του, και ξεκουράζεται όσο παίζουν τα άλλα. <b>Όποιο πέσει δεν ξαναπαίζει</b> ως το τέλος της καθόδου.</p><p>Κάθε πέντε ορόφους περιμένουν αρχηγοί. Αν χάσεις, οι πληγές τους μένουν για το επόμενο τέρας.</p><p>Παίρνουν πολύ XP, διπλό όσα είναι σε μικρό επίπεδο. Ό,τι κερδίσουν το κρατάνε, ακόμα κι αν πέσουν.</p>${sv.kb?`<p>Πιο βαθιά ως τώρα: <b>όροφος ${sv.kb}</b>.${sv.kw?` Έφαγες τον Χάρο: <b>${sv.kw}</b>.`:''}</p>`:''}${L.length>1?`<h3>Από πού ξεκινάς</h3><div class="ks">${L.map(f=>`<button data-f="${f}" class="${f==kaQ?'on':''}">Όροφος ${f+1}</button>`).join('')}</div>`:''}`;$('kab').querySelectorAll('.ks button').forEach(e=>e.onclick=()=>{kaQ=+e.dataset.f;kath()});b.disabled=false;b.textContent='Κατέβα';b.onclick=()=>{sv.kd={f:kaQ,out:[],hp:{},sd:1+(Math.random()*1e6|0)};save();kath()};return}
 const f=K.f,F=kdF(f,K.sd),O=Object.keys(MON).filter(k=>sv.own[k]),nm=F.bs.map((c,i)=>CLS[c].n+(K.bh&&K.bh[i]<1?K.bh[i]<=0?' (έπεσε)':` (${Math.round(K.bh[i]*100)}% ζωή)`:'')).join(' και '),hs=[...new Set([...F.list,...F.gr.flat()])].filter(c=>!F.bs.includes(c)),di=DG.findIndex(D=>D[2]==F.rm);if(!kaS||!kdOk(kaS))kaS=kdOk(sv.mon)?sv.mon:O.filter(kdOk).sort((a,b)=>lvOf((sv.xp||{})[b]||0)-lvOf((sv.xp||{})[a]||0))[0];
 $('kab').innerHTML=`<div class="kp">${Array.from({length:KN},(_,i)=>`<i class="${i<f?'d':i==f?'n':''}${i%5==4?' b':''}"></i>`).join('')}</div><div class="kc"><i id="kai"></i><h3>Όροφος ${f+1}</h3><div><p>${f==29?'Εδώ δεν υπάρχει πόρτα. Μόνο ένα αλώνι από μάρμαρο, κι εκείνος.':ROOMS[F.rm].n+'.'} ${nm?`<em>${nm}.</em>`:''} ${hs.length?'Εχθροί: '+hs.map(c=>CN[c][1]||CN[c][0]).join(', ')+'.':''}</p>${F.ru?`<p><em>${CU[F.ru][0]}.</em> ${CU[F.ru][1]}.</p>`:''}<small>Για επίπεδο ${kdLv(f)} και πάνω. ${f==29?skN(sv.kw?12:30):f%5==4?skN(2)+' και '+bones(90+8*f):bones(30+8*f)}.</small></div></div>
 <h3>Ποιον στέλνεις; <small>${O.filter(kdOk).length} όρθιοι από ${O.length}</small></h3><div class="kg">${O.map(k=>{const ok=kdOk(k),h=kdHp(k),t=starOf(k);return`<button data-k="${k}" class="${k==kaS?'on':''} ${ok?'':'ko'}" ${ok?'':'disabled'} aria-label="${MON[k].n}"><i class="po" data-p="${k}"></i><em>${lvOf((sv.xp||{})[k]||0)}</em>${t?`<s>${'★'.repeat(t)}</s>`:''}${ok?`<u><i style="width:${Math.round(h*100)}%" class="${h<.35?'lo':''}"></i></u>`:I_.skull}<b>${MON[k].n.replace(/^Το /,'')}</b></button>`}).join('')}</div><button class="gh" id="kaz">Τέλος καθόδου</button>`;pors($('kab'));if(f==29)$('kai').style.backgroundImage='url(XARI)';if(di>=0)needD(()=>{const e=$('kai');if(e)e.style.backgroundImage=`url(${DGP[di]})`});
 $('kab').querySelectorAll('.kg button').forEach(e=>e.onclick=()=>{kaS=e.dataset.k;const y=$('kath').scrollTop;kath();$('kath').scrollTop=y});{let a=0;$('kaz').onclick=()=>{if(!a){a=1;$('kaz').textContent='Χάνεις τη θέση σου, όχι το XP. Πάτα ξανά για ναι';return}sv.kd=null;save();kath()}}
 b.disabled=!kaS;b.textContent=kaS?'Στείλε: '+MON[kaS].n:'Κανείς δεν έμεινε';b.onclick=()=>{try{ac=ac||new(window.AudioContext||webkitAudioContext);ac.resume();initS();loadR(kaS)}catch(e){}sv.mon=kaS;save();beginK()}}
function beginK(){const F=kdF(sv.kd.f,sv.kd.sd);needP(F.rm,()=>{});for(const c of F.bs){needH(c);needV(c)}for(const c of[...F.list,...F.gr.flat()])needV(c);show();clean();gm=0;look=sv.mon;setMon(sv.mon);kd_(sv.mon);bts();inp.b=null;inp.q=null;for(const b of bubs)b.d.remove();bubs=[]}
$('kdb').onclick=()=>kath();$('kax').onclick=()=>menu();
function overK(){const b=bankK(),w=G.win,f=G.kd.f,o=G.mon,E=w&&f==29,X=G.kx;save();const L=sv.kd?Object.keys(MON).filter(kdOk).length:0;
 $('pap').innerHTML=`<header>Τα νέα του Κάτω Κόσμου</header><h2>${E?'Ο Χάρος πέθανε':w?'Όροφος '+(f+1)+': άδειος':X?'Τέλος της καθόδου':MON[o].n+' έπεσε'}</h2><p>${E?(G.k1?'Στα μαρμαρένια αλώνια, εκεί που δεν κέρδισε κανείς, τον έφαγες με το ράσο. Από σήμερα κανείς δεν ξέρει ποιος μαζεύει τους πεθαμένους. Αύριο θα έρθει άλλος, με το ίδιο όνομα.':'Τον έφαγες πάλι. Θα έρθει άλλος. Πάντα έρχεται άλλος.')+(G.kn?` Όσα τέρατα έπεσαν στον δρόμο (${G.kn}) ανεβαίνουν τώρα μαζί σου.`:' Δεν έχασες ούτε ένα τέρας.'):w?(f%5==4?'Οι αρχηγοί έμειναν κάτω. Η σκάλα συνεχίζει.':'Κανείς δεν ανέβηκε να πει τι έγινε. Η σκάλα συνεχίζει.'):X?`Δεν έμεινε κανένα τέρας όρθιο. Έφτασες στον όροφο ${f+1}. Ανεβαίνουν όλα πάλι επάνω, και κρατάνε το XP τους.`:'Δεν ξαναπαίζει ως το τέλος της καθόδου.'+(f%5==4?' Οι πληγές των αρχηγών μένουν για το επόμενο τέρας.':'')}</p>
 <p style="font-size:20px"><b>+${bones(b)}</b> για τη φωλιά. Έχεις ${sv.bones}.${G.sk?`<br><b class="skp">+${skN(G.sk)}</b>. Έχεις ${sv.sk}.`:''}</p>${G.xg?`<p>${MON[o].n}: <b>+${G.xg} XP</b>.${G.lv1>G.lv0?` <b>Επίπεδο ${G.lv1}!</b>`:''}</p>`:''}
 <div class="pick"><button class="go" id="ov1" style="text-align:center;background:var(--red)">${E||X?'Στο μενού':w?'Πιο κάτω':'Στείλε άλλο'}</button>${ptsOf(o)>0?`<button id="ov3"><b>Ικανότητες</b><span>Έχεις πόντους να δώσεις</span></button>`:''}<button id="ov2"><b>${E||X?'Πάλι από την αρχή':'Πίσω στο μενού'}</b><span>${E||X?'Νέα κάθοδος':'Η κάθοδος σε περιμένει εκεί που την άφησες'}</span></button></div>`;
 show('news');if(w)kaS=null;const at=performance.now(),ok=f=>()=>{if(performance.now()-at>350)f()};$('ov1').onclick=ok(E||X?menu:kath);if($('ov3'))$('ov3').onclick=ok(()=>{look=o;menu();tab=0;tree()});$('ov2').onclick=ok(E||X?()=>{menu();kath()}:menu)}
function beginTy(){""")
CSS="""#egr.on1{display:grid}#egr #tyb{width:100%;height:100%}#egr.pr #tyb{min-height:58px;font-size:19px}#egr.pr #tyb span{display:block;font-size:14px;margin-top:3px}#kdb .i{color:#7ad8ff}#kdb[hidden]{display:none}
#kath .kf{position:sticky;bottom:0;padding:10px 12px calc(12px + var(--sab));background:linear-gradient(#0f0b0d00,#0f0b0d 24%);margin-top:auto}#kath .kf .go{max-width:616px;display:block;margin:0 auto;color:#fff}#kath .kf .go:disabled{opacity:.45}#kath .bd{width:100%}
.kp{display:grid;grid-template-columns:repeat(30,1fr);gap:2px;align-items:end;margin-bottom:12px;height:16px}.kp i{height:8px;border-radius:2px;background:#3a2d32}.kp i.b{height:15px}.kp i.d{background:var(--red)}.kp i.n{background:#fff}
.kc{position:relative;border-radius:12px;overflow:hidden;background:var(--pn)}.kc>i{display:block;height:96px;background:linear-gradient(#2b3a44,#120e12) center/cover}.scr.p .kc h3{position:absolute;left:14px;top:62px;margin:0;font-size:29px;text-shadow:0 2px 0 #000,0 0 14px #000}.kc>div{padding:10px 14px 12px}.scr.p .kc p{margin:0 0 7px}.kc em{font-style:normal;font-weight:800;color:#ff8a70}.kc small{font-size:14.5px;color:var(--mu)}
.kg{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:6px}.kg button{position:relative;aspect-ratio:.86;padding:0;border-radius:10px;overflow:hidden;background:var(--pn);border:2px solid #0000}.kg .po{position:absolute;inset:0;border-radius:0;background-position:center 30%}.kg b{position:absolute;left:0;right:0;bottom:9px;padding:14px 2px 2px;font:900 16px/.98 var(--fc);color:#fff;background:linear-gradient(#0f0b0d00,#0f0b0de6 45%)}.kg em{position:absolute;left:4px;top:4px;min-width:22px;height:20px;padding:0 5px;border-radius:6px;background:#0f0b0dd9;font:800 13px/20px "Sofia Sans",sans-serif;color:#fff}.kg s{position:absolute;right:5px;top:3px;text-decoration:none;font-size:11px;letter-spacing:-1px;color:#ff9a2e;text-shadow:0 0 4px #000}.kg u{position:absolute;left:0;right:0;bottom:0;height:9px;background:#0f0b0d}.kg u i{display:block;height:6px;margin:0;border-radius:3px;background:#7bc96a}.kg u i.lo{background:#e9c13b}.kg .on{border-color:#fff}.kg .ko .po{filter:grayscale(1) brightness(.3)}.kg .ko .i{position:absolute;left:50%;top:38%;width:28px;height:28px;margin:-14px;color:#d9ccc4}.kg .ko b{color:var(--mu)}
.ks{display:grid;grid-auto-flow:column;gap:8px}.ks button{min-height:50px;border-radius:12px;background:var(--pn);font-weight:800}.ks .on{background:var(--ink);color:#221a1d}
@media(orientation:landscape){.kg{grid-template-columns:repeat(8,minmax(0,1fr))}}
"""
r("@media(max-height:700px){#menu .dk{gap:6px}",CSS+"@media(max-height:700px){#menu .dk{gap:6px}")
r(" if(G.on&&G.gd){const g=G.gd;if(g.Q"," if(G.on&&G.kd&&cu_('clock')&&G.wt>35&&(G.ck=(G.ck||0)-dt)<=0){G.ck=2.6;for(let i=0;i<3;i++)G.Z.push({x:clamp(m.x+(i?(R()-.5)*6:0),-6,6),z:clamp(m.z+(i?(R()-.5)*6:0),-8,8),r:1.35,t:1+i*.2,d:10,by:{c:'zet'},st:0,sk:1})}\n if(G.on&&G.gd){const g=G.gd;if(g.Q")
# το h.pl το χρησιμοποιούσε και η υπερεπίθεση: ο Ζήτης χανόταν (NaN)
r("if(k=='pull'){h.pl=1.5;","if(k=='pull'){h.wp=1.5;")
r("if(h.pl>0){h.pl-=dt;const dx=h.x-m.x","if(h.wp>0){h.wp-=dt;const dx=h.x-m.x")
r("if(h.pl<=0)p2mv(h,'ring')","if(h.wp<=0)p2mv(h,'ring')")

import base64 as _b,os as _o
s=s.replace('url(XARI)','url(data:image/webp;base64,'+_b.b64encode(open('xar.webp','rb').read()).decode()+')')
